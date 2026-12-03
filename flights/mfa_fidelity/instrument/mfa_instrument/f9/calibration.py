"""mfa_instrument/f9/calibration.py — Flight 9 qualification, module Q2 (calibration half): the calibration
transformations of Contract F9 v0.7 §6.2, "fixed here, before any calibration output".

From a pool of (arm, level) elements, each the 40 integer tail-count maps of one configuration, this module derives
the two numbers the generator of §6.2 takes from calibration, by the transformations the contract fixes:

  σ_seed(p)   cells grouped by seed-mean occupancy into 50 bins of width 0.02; the bin's value is the median, over
              its cells in the pool, of the standard deviation (divisor 39) across seeds of the per-seed occupancy;
              an empty bin takes the linear interpolation of its nearest non-empty neighbours, or the nearest
              non-empty bin's value beyond the occupied range; σ_seed(p) is the value of p's bin.
  ρ₁, ℓ_c     ρ₁ = Σ r_s(i)·[r_s(i + e_x) + r_s(i + e_y)] / (2·Σ r_s(i)²), r_s = X_s − p̄, over all cells, seeds and
              pool elements, periodic neighbours, no spatial mean removed; ℓ_c = −1/ln ρ₁ if 0 < ρ₁ < 0.99, and 0
              (independent cells) if ρ₁ ≤ 0.
  stops       fewer than 5 non-empty bins; a zero denominator in ρ₁; ρ₁ ≥ 0.99.

QUALIFICATION AND APPARATUS, NEVER SCORED. Nothing here is called by the evaluator or touches a census record's
decision. WHICH ELEMENTS ARE IN THE POOL ("every realization arm and level of the calibration census") is the
calibration job's to establish; this module transforms the pool it is given and counts its elements.

DECLARED ARITHMETIC (build declarations of this module; the contract fixes the transformations, not these orders):
  1. THE BIN OF A VALUE. Bins are closed below and open above: bin k is [0.02k, 0.02(k + 1)), k = 0..49, and the
     last is closed at 1 (Mike's decision 4 of 2026-12-02; reading R1). THE EDGES ARE REPRESENTED AS FLOATS: edge k
     is the float64 nearest 0.02k, computed as k / 50, k = 1..49. A float p is in bin k when edge k ≤ p < edge
     k + 1: its bin is the number of edges not greater than p (numpy.searchsorted on the edge table, side "right").
     Nothing is rounded and no edge is moved: the float just below an edge is in the bin below it. The bin is not
     found by float division (floor(0.58 / 0.02) is 28 in float64). Consequences to know: the strip fixture's
     occupied value is the float 0.10 + 0.20, one unit in the last place above the float nearest 0.30, and is in
     bin 15; its base 0.10 is edge 5 itself and is in bin 5. A pool cell's seed-mean occupancy is T/40,000 for its
     integer count total T, and its bin is min(T // 800, 49), exactly; that is the bin of the float T / 40000.0
     under the rule above.
  2. THE CELL'S STANDARD DEVIATION, from integers: with c_s the cell's 40 tail counts, N = 40·Σc_s² − (Σc_s)² is an
     exact integer and the standard deviation (divisor 39) of c_s/1000 is sqrt(N / 1560) / 1000, in float64. Three
     IEEE operations on an exact integer; no library transcendental.
  3. THE MEDIAN of a bin is numpy.median of its cells' values (the mean of the two middle values for an even count).
  4. THE EMPTY-BIN RULE is applied in bin index: between non-empty bins a < k < b, v_a + (v_b − v_a)·(k − a)/(b − a).
  5. ρ₁ FROM INTEGERS. With R_s = 40·c_s − Σc_s (so r_s = R_s / 40,000), numerator Σ R_s(i)·[R_s(i + e_x) +
     R_s(i + e_y)] and Σ R_s(i)² are exact integers accumulated without rounding, e_x one cell along axis 0 and e_y
     one along axis 1, both periodic. ρ₁ = numerator / (2·Σ R²) is one float division of exact integers. The three
     comparisons that decide ℓ_c and the stops are made on the integers (ρ₁ ≤ 0; ρ₁ ≥ 0.99 as 100·numerator ≥
     99·2·ΣR²; a zero denominator), not on the rounded ratio.
  6. ℓ_c = −1.0 / math.log(ρ₁). This one value passes through the platform's logarithm; it is not claimed equal to
     the last bit across platforms.
  7. THE STOPS are reported together: a record lists every stop that applies, in the contract's order. A record with
     a stop is not usable by the generator.
  8. A RECORD'S IDENTITY IS OVER EVERY FIELD IT CARRIES, and `check_record` also requires the fields to agree with
     one another: a synthetic record carries no pool statistics; a pool record's empty bins are exactly the bins
     with no cells, its cell counts sum to 10,000 per pool element, its filled values follow declaration 4 from the
     non-empty ones, ρ₁ is its two integers' quotient, and ℓ_c follows ρ₁ (0.0 for a numerator ≤ 0; otherwise
     −1/ln ρ₁ to a relative 1e-12, since the logarithm is the platform's). This is integrity, not authentication:
     whoever can recompute the identity can write a consistent record of any values. That a record is the
     calibration census's is the runner's to establish.

A CALIBRATION RECORD is a plain dict with an identity (`record_sha256`) over its content, floats entering by their
hexadecimal form. Its `origin` is "pool" (made by `transform`) or "synthetic" (made by `synthetic_record` from
declared values, for tests and for cases with no noise). A job of record must refuse a synthetic record; that
refusal is the runner's. AN EMPTY POOL IS REFUSED, not turned into a stop: that the pool is the whole census is the
runner's to establish.
"""
from __future__ import annotations

import math
from typing import Dict, Iterable, List, Optional

import numpy as np

from . import config as C
from .config import F9ConfigError

N_BINS = 50
BIN_EDGES = tuple(k / 50 for k in range(1, N_BINS))   # edge k is the float64 nearest 0.02k, k = 1..49
BIN_COUNT_UNITS = 800                               # a cell's count total (of 40 × 1000) per bin: 0.02 × 40,000
MIN_NONEMPTY_BINS = 5
RHO1_STOP = (99, 100)                               # ρ₁ ≥ 0.99 stops
SD_DIVISOR = 39
STOP_FEW_BINS = "fewer than 5 non-empty bins"
STOP_ZERO_VARIANCE = "zero pooled residual variance"
STOP_RHO1 = "rho_1 >= 0.99"
ORIGIN_POOL, ORIGIN_SYNTHETIC = "pool", "synthetic"
KIND = "qualification and apparatus; never scored"

CALIBRATION_DECLARATION = (
    ("module", "f9.calibration"), ("version", C.F9_VERSION), ("contract", C.F9_CONTRACT_SHA256),
    ("bins", N_BINS), ("bin_rule", "[0.02k, 0.02(k+1)), the last closed at 1; edge k is the float k / 50; a float by numpy.searchsorted(edges, p, side='right'); a pool cell by min(T // 800, 49)"),
    ("cell_sd", "sqrt((40*sum(c^2) - sum(c)^2) / 1560) / 1000 from integer tail counts; divisor 39"),
    ("bin_value", "numpy.median over the bin's pool cells"),
    ("empty_bin", "linear in bin index between nearest non-empty neighbours; nearest non-empty value beyond the occupied range"),
    ("rho1", "R = 40*c - sum(c); sum R(i)*(R(i+e_x) + R(i+e_y)) / (2 * sum R^2); exact integers; e_x axis 0, e_y axis 1, periodic; no spatial mean removed"),
    ("ell_c", "-1.0 / math.log(rho1) if 0 < rho1 < 0.99; 0.0 if rho1 <= 0; decided on the integers"),
    ("stops", (STOP_FEW_BINS, STOP_ZERO_VARIANCE, STOP_RHO1), MIN_NONEMPTY_BINS, RHO1_STOP),
    ("record", "identity over every field; fields checked for agreement with one another; ell_c against -1/ln(rho1) to a relative 1e-12"),
    ("origins", (ORIGIN_POOL, ORIGIN_SYNTHETIC)), ("kind", KIND),
)
CALIBRATION_DECLARATION_SHA256_LITERAL = "f7d416d65077fd09bef90f448e76e89b31bc0acfe6d1304656ef6ac6acaca5c9"


class F9CalibrationError(F9ConfigError):
    """A pool element, a calibration record or a value put to the σ_seed table is not what this module declares."""


def verify_calibration_declaration() -> str:
    C.verify_frozen_identity()
    if (C.F9_N_SEEDS, C.F9_TAIL_TICKS) != (40, 1000) or BIN_COUNT_UNITS * N_BINS != C.F9_N_SEEDS * C.F9_TAIL_TICKS or len(BIN_EDGES) != N_BINS - 1 or BIN_EDGES[4] != 0.1:
        raise F9CalibrationError("the bins do not tile [0, 1] in the registered units")
    lit = CALIBRATION_DECLARATION_SHA256_LITERAL
    if len(lit) != 64 or any(ch not in "0123456789abcdef" for ch in lit): raise F9CalibrationError("calibration declaration digest literal is not a 64-hex sha256")
    if C.frozen_digest(CALIBRATION_DECLARATION) != lit: raise F9CalibrationError("calibration declaration differs from its frozen literal digest")
    return lit


# ======================= the bin of a value =======================
def bins_of(p) -> np.ndarray:
    """The bin of each occupancy value in a float64 array (declaration 1). Values are finite and in [0, 1]."""
    a = np.asarray(p)
    if a.dtype != np.float64 or not bool(np.all(np.isfinite(a))) or (a.size and (float(a.min()) < 0.0 or float(a.max()) > 1.0)):
        raise F9CalibrationError("an occupancy put to the sigma_seed table is a finite float64 in [0, 1]")
    return np.searchsorted(np.array(BIN_EDGES, dtype=np.float64), a, side="right").astype(np.int64)


# ======================= the pool =======================
def _check_element(counts) -> np.ndarray:
    c = np.asarray(counts)
    if c.dtype.kind not in "iu" or c.shape != (C.F9_N_SEEDS, C.F9_GRID, C.F9_GRID) or int(c.min()) < 0 or int(c.max()) > C.F9_TAIL_TICKS:
        raise F9CalibrationError("a pool element is (n_seeds, L, L) integer tail counts in [0, tail]")
    return c.astype(np.int64)


def element_statistics(counts) -> Dict[str, object]:
    """One pool element's contribution: each cell's bin and standard deviation (declarations 1 and 2), and the two
    integer sums of ρ₁ (declaration 5)."""
    c = _check_element(counts)
    total = c.sum(axis=0)
    n = C.F9_N_SEEDS * (c * c).sum(axis=0) - total * total
    sd = np.sqrt(n.astype(np.float64) / float(C.F9_N_SEEDS * SD_DIVISOR)) / float(C.F9_TAIL_TICKS)
    r = C.F9_N_SEEDS * c - total[None, :, :]
    num = int((r * (np.roll(r, -1, axis=1) + np.roll(r, -1, axis=2))).sum())
    den = int((r * r).sum())
    return {"bins": np.minimum(total // BIN_COUNT_UNITS, N_BINS - 1), "sd": sd, "numerator": num, "sum_squares": den}


def fill_empty_bins(values: List[Optional[float]]) -> List[float]:
    """Declaration 4. `values` holds a float for each non-empty bin and None for each empty one; at least one float."""
    have = [k for k, v in enumerate(values) if v is not None]
    if not have: raise F9CalibrationError("no bin holds a cell")
    out: List[float] = []
    for k, v in enumerate(values):
        if v is not None: out.append(float(v)); continue
        below = [a for a in have if a < k]; above = [b for b in have if b > k]
        if below and above:
            a, b = below[-1], above[0]
            out.append(float(values[a] + (values[b] - values[a]) * ((k - a) / (b - a))))
        else:
            out.append(float(values[below[-1]] if below else values[above[0]]))
    return out


_FIELDS = ("origin", "sigma_seed", "bin_cells", "empty_bins", "pool_elements", "rho1_numerator", "rho1_sum_squares", "rho1", "ell_c", "stops", "declaration_sha256", "kind")


def _identity(rec: Dict[str, object]) -> str:
    """The record's identity: over every field it carries but the identity itself (declaration 8)."""
    hx = lambda x: None if x is None else float(x).hex()
    tup = lambda x: None if x is None else tuple(x)
    sig = rec["sigma_seed"]
    return C.frozen_digest((rec["origin"], None if sig is None else tuple(hx(v) for v in sig), tup(rec["bin_cells"]), tup(rec["empty_bins"]), rec["pool_elements"],
                            rec["rho1_numerator"], rec["rho1_sum_squares"], hx(rec["rho1"]), hx(rec["ell_c"]), tuple(rec["stops"]), rec["declaration_sha256"], rec["kind"]))


def transform(pool: Iterable) -> Dict[str, object]:
    """The calibration record of a pool: an iterable of (n_seeds, L, L) integer tail-count arrays, one per (arm, level)
    element. The pool is read once, element by element."""
    decl = verify_calibration_declaration()
    per_bin: List[List[np.ndarray]] = [[] for _ in range(N_BINS)]
    num = 0; den = 0; n_elements = 0
    for counts in pool:
        st = element_statistics(counts)
        b = st["bins"].ravel(); sd = st["sd"].ravel()
        for k in np.unique(b): per_bin[int(k)].append(sd[b == k])
        num += st["numerator"]; den += st["sum_squares"]; n_elements += 1
    if n_elements == 0: raise F9CalibrationError("an empty pool")
    cells = [int(sum(a.size for a in parts)) for parts in per_bin]
    medians: List[Optional[float]] = [float(np.median(np.concatenate(parts))) if parts else None for parts in per_bin]
    non_empty = sum(1 for v in medians if v is not None)
    stops: List[str] = []
    if non_empty < MIN_NONEMPTY_BINS: stops.append(STOP_FEW_BINS)
    rho1: Optional[float] = None; ell: Optional[float] = None
    if den == 0:
        stops.append(STOP_ZERO_VARIANCE)
    else:
        rho1 = num / (2 * den)
        if RHO1_STOP[1] * num >= RHO1_STOP[0] * 2 * den: stops.append(STOP_RHO1)
        elif num <= 0: ell = 0.0
        else: ell = -1.0 / math.log(rho1)
    rec: Dict[str, object] = {"origin": ORIGIN_POOL, "sigma_seed": fill_empty_bins(medians), "bin_cells": cells, "empty_bins": [k for k, v in enumerate(medians) if v is None],
                              "pool_elements": n_elements, "rho1_numerator": num, "rho1_sum_squares": den, "rho1": rho1, "ell_c": ell, "stops": stops,
                              "declaration_sha256": decl, "kind": KIND}
    rec["record_sha256"] = _identity(rec)
    return rec


def synthetic_record(sigma_seed, ell_c) -> Dict[str, object]:
    """A calibration record from declared values, marked synthetic: 50 σ_seed values and an ℓ_c. For tests and for
    constructions examined at zero noise. Not a calibration; a job of record refuses it (the runner's)."""
    decl = verify_calibration_declaration()
    rec: Dict[str, object] = {"origin": ORIGIN_SYNTHETIC, "sigma_seed": [float(v) for v in sigma_seed], "bin_cells": None, "empty_bins": None, "pool_elements": 0,
                              "rho1_numerator": None, "rho1_sum_squares": None, "rho1": None, "ell_c": float(ell_c), "stops": [], "declaration_sha256": decl, "kind": KIND}
    rec["record_sha256"] = _identity(rec)
    return check_record(rec)


def check_record(rec) -> Dict[str, object]:
    """A calibration record the generator may use: well formed, its identity recomputed over every field, its fields
    in agreement with one another (declaration 8), and no stop."""
    decl = verify_calibration_declaration()
    bad = F9CalibrationError
    if not isinstance(rec, dict) or set(rec) != set(_FIELDS) | {"record_sha256"}: raise bad("not a calibration record")
    if rec["origin"] not in (ORIGIN_POOL, ORIGIN_SYNTHETIC) or rec["declaration_sha256"] != decl or rec["kind"] != KIND: raise bad("a calibration record of another declaration")
    sig, ell, stops = rec["sigma_seed"], rec["ell_c"], rec["stops"]
    if not isinstance(stops, list) or any(s not in (STOP_FEW_BINS, STOP_ZERO_VARIANCE, STOP_RHO1) for s in stops): raise bad("stops are a list of the three declared stops")
    if not isinstance(sig, list) or len(sig) != N_BINS or any(type(v) is not float or not math.isfinite(v) or v < 0.0 for v in sig): raise bad("sigma_seed is 50 finite non-negative floats")
    if rec["record_sha256"] != _identity(rec): raise bad("a calibration record that is not its identity's")
    if stops: raise bad("the calibration stopped: " + "; ".join(stops))
    if type(ell) is not float or not math.isfinite(ell) or ell < 0.0: raise bad("ell_c is a finite non-negative float")
    if rec["origin"] == ORIGIN_SYNTHETIC:
        if (rec["bin_cells"], rec["empty_bins"], rec["pool_elements"], rec["rho1_numerator"], rec["rho1_sum_squares"], rec["rho1"]) != (None, None, 0, None, None, None):
            raise bad("a synthetic record carries no pool statistics")
        return rec
    cells, empty, n, num, den = rec["bin_cells"], rec["empty_bins"], rec["pool_elements"], rec["rho1_numerator"], rec["rho1_sum_squares"]
    if type(n) is not int or n < 1 or not isinstance(cells, list) or len(cells) != N_BINS or any(type(c) is not int or c < 0 for c in cells) or sum(cells) != n * C.F9_GRID * C.F9_GRID:
        raise bad("a pool record's bin counts are 50 non-negative integers summing to 10,000 cells per pool element")
    if empty != [k for k, c in enumerate(cells) if c == 0] or N_BINS - len(empty) < MIN_NONEMPTY_BINS: raise bad("a pool record's empty bins are the bins with no cells, and at least 5 bins hold cells")
    if sig != fill_empty_bins([None if k in empty else sig[k] for k in range(N_BINS)]): raise bad("a pool record's empty bins do not follow the empty-bin rule")
    if type(num) is not int or type(den) is not int or den <= 0 or RHO1_STOP[1] * num >= RHO1_STOP[0] * 2 * den or rec["rho1"] != num / (2 * den):
        raise bad("a pool record's rho_1 is the quotient of its two integers, below 0.99, with a positive denominator")
    if (ell != 0.0) if num <= 0 else not math.isclose(ell, -1.0 / math.log(rec["rho1"]), rel_tol=1e-12, abs_tol=0.0): raise bad("a pool record's ell_c does not follow its rho_1")
    return rec


def sigma_seed(rec, p) -> np.ndarray:
    """σ_seed at each value of a float64 occupancy array: the value of its bin (a step function; nothing is
    interpolated inside a bin)."""
    table = np.array(check_record(rec)["sigma_seed"], dtype=np.float64)
    return table[bins_of(p)]
