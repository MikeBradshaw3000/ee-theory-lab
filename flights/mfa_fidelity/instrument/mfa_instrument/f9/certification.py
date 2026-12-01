"""mfa_instrument/f9/certification.py — Flight 9 qualification, module Q1: the certified truth of
Contract F9 v0.7 §6.0, and the reference state of §6.2 row 15.

§6.0: "the truth is the joint discrepancy Δ* of §5.5 for the population target of the generator as
actually defined: the generator's population-mean map (after any clipping), 3×3-averaged, thresholded
at θ, traced into components, and minimized by brute force over the complete family of the index's
comparison array. A nominal shift, an injected displacement or the name of the index a map was
generated from is not the truth. Certification is done by code independent of the evaluator's pruned
search."

QUALIFICATION APPARATUS ONLY. Nothing here is scored, is called by the evaluator, or touches a census
record. The module holds no master, draws no random number, runs no dynamics and reads no file.

HOW INDEPENDENT THIS CODE IS (Mike's decision of 2026-11-30, "accept both": option B). The evaluator
is not imported. This module shares with the scored path exactly two placed things: the registered family
(`family.Family`: the levels of a comparison array and their masks, which are the registered objects
and no part of a search) and the edge tracing (`geometry.edge`: the bonds of a region and their
components by the corner convention of §5.5 step 3). Everything else is written here: the 3×3 mean,
the region at θ, the cell and bond counts of step 4, the torus distances by brute force over every
pair of bonds, the 0.95 quantile, the component terms, S, and the minimum over the family with every
contour examined in full (no pruning, no early exit, no distance grid). An error in the shared tracing
would be in both; an error in the evaluator's distances, quantile, component terms, pruning or
tie rule would not be here. The bond count of step 4 is counted here without the tracing and must
equal the traced edge's, or the call raises.

WHAT IT GIVES.
  `clipped_normal_mean(m, sigma)`: the population mean of clip(N(m, σ²), 0, 1), cell by cell: the
      formula of §6.2's generator declaration, μ = m·[Φ(b) − Φ(a)] − σ·[φ(b) − φ(a)] + 1 − Φ(b),
      a = −m/σ, b = (1 − m)/σ; μ = m where σ = 0.
  `certify_level(population, families)`: the truth of one level case for each index. `population`
      is the population-mean map as a float64 (L, L) array of probabilities, or an exact integer map
      `IntegerMap(total, units)` (the population occupancy is total/units cell by cell; used for the
      deterministic classes of §6.1, where no rounding should enter). Per index, by §7's order:
      an empty family is `no eligible contour` (L2); then the population region's own state, `no edge
      at θ` (L3) or `under-resolved` (L4); otherwise Δ* with its minimizing level (the lowest of a
      tie), the terms of S at that contour (both global terms, every resolved component's term on
      each side), whether Δ* ≤ ε, and the band of §6.2 that Δ* falls in, if any.
  `continuous_sample_geometry(maps)`, `sample_geometry(counts)` and `reference_state(...)`: §6.2
      row 15, condition (3): the reference state of a SAMPLE by §7's order, from the family (empty
      or not), the sample region's cell counts on each side and its bond count as recomputed here
      from the 40 seed maps, and the persisted counts of invalid, compatible and adverse resamples.
      The evaluator's own cause field is not an input. A sample has two representations, each with
      its own entry point and neither accepted by the other: the seed maps of §6.2's generator as
      generated, float64 occupancies in [0, 1] (`continuous_sample_geometry`, declaration 8), and
      integer tail counts (`sample_geometry`, exact; lattice samples and count fixtures).
  `band(delta)`: the level bands of §6.2: "0" = [0, 0.5]; "1.0" = [0.9, 1.1]; "between 1 and 2" =
      (1.1, 1.9); "2.0" = [1.9, 2.0]; "between 2 and 3" = (2.0, 2.9); "3.0" = [2.9, 3.5].

BUILD DECLARATIONS THIS MODULE MAKES, each for Mike's ratification with the governance record.
  1. Independence: as stated above (option B).
  2. The float population map. Its 3×3 mean is the nine periodic shifts summed in the order
     (di, dj) for di in (−1, 0, 1), dj in (−1, 0, 1), then divided by 9.0; the region is that mean
     ≥ 0.2 as floats, ties included, no tolerance. This is the accumulation the placed evaluator's
     box sum uses on integers and that M6 part 3 declared for the closure's map. A population map
     whose smoothed value at some cell is within rounding of θ is decided by that rounding
     (declaration 6 says what that can change); the record carries the number of cells within 1e-9
     of θ, a diagnostic that gates nothing. §6.2's two constant-map rows differ here: row 15's
     constant quota accepts only |a(c) − θ| ≥ 0.06; row 25 accepts only |a(c) − θ| < 0.06, values
     arbitrarily close to θ included. A constant map's region is empty or full on either row, so its
     type is `no edge at θ` both ways; which of the two it is, near θ, is decided by rounding.
  3. The integer population map. total/units is compared exactly: 3×3 sum · 10⁶ ≥ θ_micro · 9 ·
     units, on integers.
  4. Distances. Bond midpoints are held as doubled integer coordinates modulo 2L; the squared torus
     distance is an integer; d = sqrt(d²)/2 in float64. Q₀.₉₅ over n values is x[k] + (x[k+1] −
     x[k])·(r/20), k, r = divmod(19·(n − 1), 20) (x[k] alone when r = 0): linear interpolation
     between order statistics. Δ* ≤ ε is decided on those floats, with ε = 2.0.
  5. The minimizer of a tie is the lowest level (§5.5 step 7).
  6. Finite arithmetic, and what is not claimed. The clipped mean uses math.erf and math.exp cell by
     cell; it is reproducible to rounding and is NOT claimed bit-equal across machines.
     Certification of record is made on the canonical machine. The float region (declarations 2
     and 8) is decided on computed floats. Where a smoothed value is within rounding of θ, rounding
     can change the region itself, and with it the informative state, which components are
     checked, whether Δ* is computed at all, and so whether a candidate is accepted. That can happen
     with no Δ* near a band's end. L2's example (round 1, §4.1): occupancy 0.2 on 50 full rows and
     0.1 elsewhere is, as a float map, 0 cells and `no edge at θ` (the interior's computed mean is
     0.19999999999999998); as the exact map of the same occupancies it is 4,800 cells, two 100-bond
     components, informative, Δ* = 0 against the matching contour. The count of cells within 1e-9
     of θ is a diagnostic only: not an error bound, not a certificate of robustness. The clipped
     mean also cancels at small σ: at m = nextafter(0.2, 1), σ = 0.001 it returns
     0.19999999999999996 where the value to 17 digits is 0.20000000000000004; at m = 0, σ = 1e-20 it
     returns 0 where the expectation is about 3.989e-21. Small absolute errors, which a threshold
     can amplify. No exact classification of a population map or of a continuous sample is claimed.
     What is exact: the integer map and the integer sample (declaration 3), cell and bond counts,
     and squared distances. What is float after the region: d = sqrt(d²)/2, the interpolation of
     the 0.95 quantile (declaration 4), Δ* ≤ ε and the bands on those values, and a level's label
     (the placed terrain module's arithmetic).
  7. `reference_state` returns the contract's labels (§7): `no eligible contour`, `no edge at θ`,
     `under-resolved`, `unstable edge`, `finite resolution`. The placed evaluator names two of these
     in its own words (`no edge at theta`, `below the informative minimum`); translating an
     evaluator output for comparison is the harness's, by the placed outcome module's table. The
     rule is the same for both representations of a sample; it reads cell and bond counts only.
  8. The continuous sample. `continuous_sample_geometry(maps)` takes the 40 seed maps of §6.2's
     generator as generated, X_s = clip(μ⁰ + σ·Z_s, 0, 1) (contract line 312): a plain float64 numpy
     array (`numpy.ndarray` itself, no subclass) of shape (40, L, L), every value finite and in
     [0, 1]. Nothing is rounded, scaled or converted
     to counts. X_s stands where A(W = 1)/1,000 stands in §5.5 step 1 (line 207). Seed aggregation:
     all 40 maps are added in index order s = 0, 1, …, 39 into a float64 (L, L) accumulator that
     starts at zero, and the sum is divided by 40.0 (step 1's p̄). Spatial averaging and the
     threshold are declaration 2's, applied to p̄: the nine periodic shifts in (di, dj) order,
     divided by 9.0 (step 1's p̃, line 207), then ≥ 0.2 with ties in the computed array included and
     no tolerance (step 2, line 208). Cells are counted on each side and bonds are counted without
     the tracing (steps 3 and 4, lines 209 and 210), which is what row 15 asks the certifying code to
     recompute from the sample (line 370). The record also carries the number of cells within 1e-9
     of θ, a diagnostic that gates nothing. Anything else is refused: an input that is not a plain
     float64 numpy array (integers included; every array subclass included, a masked array among
     them, so that the values checked are the values summed: L2 round 2, R2-D1), a wrong number of
     dimensions, seed count or lattice size, a NaN or an infinity, or any value outside [0, 1] (a
     count-scaled array included).
     `sample_geometry` is unchanged, exact, and refuses floats. The two entries agree on samples
     whose values are multiples of 1/1,000 wherever no exact 3×3 mean is at θ; where one is at or
     within rounding of θ the continuous entry is decided by rounding, as declaration 6 says. (Forty
     maps of 0.2 at every cell sum in this order to more than 8, and the region is full; the float
     population map 0.2 has an empty one; forty count maps of 200 are an exact tie, and in.)

WHAT THIS MODULE DOES NOT DO. It does not generate a case, apply a row's acceptance rule, form an
arm or flight truth from level truths (§5.6 on certified levels: the harness's, with the placed
outcome rules), or know that a map is the population map of the generator named. A malformed input
raises; that is an apparatus failure, never a certified state.
"""
from __future__ import annotations

import math
from typing import Dict, List, NamedTuple, Optional, Tuple, Union

import numpy as np

from . import config as C
from . import family as F
from . import geometry as G
from . import terrain as T
from .config import F9ConfigError

KIND = "qualification apparatus; never scored"
THETA = C.F9_THETA_MICRO / C.MICRO_UNITS                       # 0.2
EPSILON = C.F9_EPSILON_MICRO / C.MICRO_UNITS                   # 2.0 cells
M_BONDS = C.F9_COMPONENT_MIN_BONDS                             # 40
QUANTILE = (19, 20)                                            # 0.95
NEAR_THETA = 1e-9
N_RESAMPLES = 1000
INVALID_MAX = 50                                               # more than this many invalid draws: unstable edge
SUPPORT_MIN = 950
BANDS: Tuple[Tuple[str, float, bool, float, bool], ...] = (     # name, low, low included, high, high included (§6.2)
    ("0", 0.0, True, 0.5, True), ("1.0", 0.9, True, 1.1, True), ("between 1 and 2", 1.1, False, 1.9, False),
    ("2.0", 1.9, True, 2.0, True), ("between 2 and 3", 2.0, False, 2.9, False), ("3.0", 2.9, True, 3.5, True),
)
CAUSE_NO_CONTOUR, CAUSE_NO_EDGE, CAUSE_UNDER_RESOLVED = "no eligible contour", "no edge at θ", "under-resolved"
CAUSE_UNSTABLE, CAUSE_FINITE_RESOLUTION = "unstable edge", "finite resolution"
PAIR_CHUNK = 4_000_000                                         # bond pairs held at once; memory only, no effect on any value

CERTIFICATION_DECLARATION = (
    ("module", "f9.certification"), ("version", C.F9_VERSION), ("contract", C.F9_CONTRACT_SHA256),
    ("independence", "no import of the evaluator; shares family.Family (levels, masks) and geometry.edge (bonds, components) only"),
    ("clipped_mean", "m*(Phi(b)-Phi(a)) - s*(phi(b)-phi(a)) + 1 - Phi(b); a=-m/s; b=(1-m)/s; m where s=0; math.erf, math.exp"),
    ("float_region", "nine periodic shifts summed in (di, dj) order for di, dj in (-1, 0, 1), / 9.0, >= 0.2; ties in; no tolerance"),
    ("integer_region", "3x3 sum * 10^6 >= theta_micro * 9 * units"),
    ("step4", "region and complement >= 100 cells; bonds >= 40; bonds counted here and required equal to the traced edge's"),
    ("distance", "doubled integer midpoints modulo 2L; every pair of bonds; d = sqrt(d2)/2"),
    ("quantile", "x[k] + (x[k+1]-x[k])*(r/20); k, r = divmod(19*(n-1), 20)"),
    ("S", "max of the two global terms and the term of every component of at least 40 bonds on each side; distances to the whole opposite edge"),
    ("minimum", "every registered contour examined in full; no pruning; no early exit; the lowest level keeps a tie"),
    ("epsilon", EPSILON), ("theta", THETA), ("component_min_bonds", M_BONDS), ("bands", BANDS),
    ("level_order", "L2 empty family; L3 no edge; L4 under-resolved; otherwise Delta*"),
    ("reference_state", "L2; L3; L4; L5 n_I > 50; n_C >= 950 compatible; n_A >= 950 adverse; otherwise unresolved (finite resolution)"),
    ("continuous_sample", "plain float64 ndarray, no subclass, (n_seeds, L, L) in [0, 1], unrounded; seed maps added in index order from zero, / 40.0; then float_region; cells and bonds counted"),
    ("integer_sample", "integer (n_seeds, L, L) tail counts in [0, tail]; summed over seeds; integer_region with units n_seeds * tail"),
    ("kind", KIND),
)
CERTIFICATION_DECLARATION_SHA256_LITERAL = "a46333aa7e08e2f226a01c128892c55100992fd6e15348af6fb4825955e77825"


class F9CertificationError(F9ConfigError):
    """An input outside the certifier's domain, an internal inconsistency, or a declaration that differs from its digest."""


class IntegerMap(NamedTuple):
    """An exact population map: occupancy total[i, j] / units at each cell."""
    total: np.ndarray
    units: int


def verify_certification_declaration() -> str:
    C.verify_frozen_identity()
    digest = C.frozen_digest(CERTIFICATION_DECLARATION)
    if digest != CERTIFICATION_DECLARATION_SHA256_LITERAL: raise F9CertificationError("the certification declaration differs from its frozen digest")
    if (THETA, EPSILON, M_BONDS, C.F9_INFORMATIVE_MIN_CELLS, C.F9_INFORMATIVE_MIN_BONDS, C.F9_GRID) != (0.2, 2.0, 40, 100, 40, 100):
        raise F9CertificationError("a registered resolution is not the one this module was declared for")
    return digest


# ======================= the population mean of the generator (§6.2) =======================
def _phi(x: float) -> float: return math.exp(-0.5 * x * x) / math.sqrt(2.0 * math.pi)


def _Phi(x: float) -> float: return 0.5 * (1.0 + math.erf(x / math.sqrt(2.0)))


def clipped_normal_mean(m, sigma) -> np.ndarray:
    """E[clip(N(m, σ²), 0, 1)] cell by cell (§6.2). `m` and `sigma` are float arrays of one shape; m in [0, 1], σ ≥ 0."""
    mm = np.asarray(m, dtype=np.float64); ss = np.asarray(sigma, dtype=np.float64)
    if mm.shape != ss.shape or not np.all(np.isfinite(mm)) or not np.all(np.isfinite(ss)) or (mm.size and (mm.min() < 0.0 or mm.max() > 1.0 or ss.min() < 0.0)):
        raise F9CertificationError("a pre-noise map is finite in [0, 1] and its sigma is finite, non-negative and of the same shape")
    out = np.empty(mm.shape, dtype=np.float64)
    flat_m, flat_s, flat_o = mm.ravel(), ss.ravel(), out.ravel()
    for i in range(flat_m.shape[0]):
        mu, s = float(flat_m[i]), float(flat_s[i])
        if s == 0.0:
            flat_o[i] = mu; continue
        a, b = -mu / s, (1.0 - mu) / s
        flat_o[i] = mu * (_Phi(b) - _Phi(a)) - s * (_phi(b) - _phi(a)) + 1.0 - _Phi(b)
    if out.size and (float(out.min()) < 0.0 or float(out.max()) > 1.0): raise F9CertificationError("a clipped mean left [0, 1]")
    return out


# ======================= steps 1 to 4 on a population map =======================
def box_sum(a: np.ndarray) -> np.ndarray:
    """The 3×3 periodic sum, in the declared order of accumulation (declaration 2)."""
    out = np.zeros_like(a)
    for di in (-1, 0, 1):
        for dj in (-1, 0, 1): out += np.roll(np.roll(a, di, axis=0), dj, axis=1)
    return out


def population_region(population: Union[np.ndarray, IntegerMap]) -> Tuple[np.ndarray, int]:
    """The region {3×3 mean ≥ θ} of a population map, and the number of cells within 1e-9 of θ (0 for an exact map)."""
    if isinstance(population, IntegerMap):
        tot = np.asarray(population.total)
        if tot.dtype.kind not in "iu" or tot.shape != (C.F9_GRID, C.F9_GRID) or type(population.units) is not int or population.units <= 0 \
                or int(tot.min()) < 0 or int(tot.max()) > population.units or population.units * 9 * C.MICRO_UNITS >= 2 ** 62:
            raise F9CertificationError("an integer population map is an (L, L) integer array of counts between 0 and its units")
        return box_sum(tot.astype(np.int64)) * C.MICRO_UNITS >= C.F9_THETA_MICRO * 9 * population.units, 0
    p = np.asarray(population)
    if p.dtype != np.float64 or p.shape != (C.F9_GRID, C.F9_GRID) or not np.all(np.isfinite(p)) or float(p.min()) < 0.0 or float(p.max()) > 1.0:
        raise F9CertificationError("a population map is a float64 (L, L) array of probabilities, or an IntegerMap")
    smooth = box_sum(p) / 9.0
    return smooth >= THETA, int((np.abs(smooth - THETA) <= NEAR_THETA).sum())


def count_bonds(mask: np.ndarray) -> int:
    """The number of unit boundary segments of a region on the torus, counted without tracing."""
    m = np.asarray(mask)
    if m.dtype != np.bool_ or m.shape != (C.F9_GRID, C.F9_GRID): raise F9CertificationError("a region is a boolean (L, L) array")
    return int((m != np.roll(m, -1, axis=0)).sum()) + int((m != np.roll(m, -1, axis=1)).sum())


def step4_state(cells_in: int, bonds: int) -> Optional[str]:
    """§5.5 step 4 and §7: None when informative, otherwise `no edge at θ` (L3) or `under-resolved` (L4)."""
    n = C.F9_N_CELLS
    if type(cells_in) is not int or type(bonds) is not int or not 0 <= cells_in <= n or bonds < 0: raise F9CertificationError("not a region's counts")
    if cells_in in (0, n):
        if bonds: raise F9CertificationError("an empty or full region with bonds")
        return CAUSE_NO_EDGE
    if cells_in < C.F9_INFORMATIVE_MIN_CELLS or n - cells_in < C.F9_INFORMATIVE_MIN_CELLS or bonds < C.F9_INFORMATIVE_MIN_BONDS: return CAUSE_UNDER_RESOLVED
    return None


class Bonds:
    """A region's edge for comparison: doubled integer midpoints modulo 2L, and each bond's component."""

    def __init__(self, mask: np.ndarray):
        e = G.edge(mask)
        doubled = np.rint(2.0 * e.points).astype(np.int64)
        if e.n_bonds and not np.array_equal(doubled / 2.0, e.points): raise F9CertificationError("a bond midpoint is not on the half-cell lattice")
        if e.n_bonds != count_bonds(mask): raise F9CertificationError("the traced edge and the counted bonds differ")
        self.xy = doubled
        self.component = np.asarray(e.component, dtype=np.int64)
        self.n = int(e.n_bonds)
        self.sizes = [int(k) for k in np.bincount(self.component)] if self.n else []


def quantile_95(values: np.ndarray) -> float:
    x = np.sort(np.asarray(values, dtype=np.float64))
    n = int(x.shape[0])
    if n == 0: raise F9CertificationError("no quantile of an empty set")
    k, r = divmod(QUANTILE[0] * (n - 1), QUANTILE[1])
    lo = float(x[k])
    return lo if r == 0 else lo + (float(x[k + 1]) - lo) * (r / QUANTILE[1])


def nearest_distances(a: Bonds, b: Bonds) -> Tuple[np.ndarray, np.ndarray]:
    """For every bond of a its distance to the nearest bond of b, and the reverse, by every pair, in cells."""
    if a.n == 0 or b.n == 0: raise F9CertificationError("a distance needs a bond on each side")
    period = 2 * C.F9_GRID
    best_a = np.full(a.n, np.iinfo(np.int64).max, dtype=np.int64); best_b = np.full(b.n, np.iinfo(np.int64).max, dtype=np.int64)
    step = max(1, PAIR_CHUNK // b.n)
    for start in range(0, a.n, step):
        d = np.abs(a.xy[start:start + step, None, :] - b.xy[None, :, :])
        d = np.minimum(d, period - d)
        d2 = (d * d).sum(axis=2)
        best_a[start:start + step] = d2.min(axis=1)
        np.minimum(best_b, d2.min(axis=0), out=best_b)
    return np.sqrt(best_a.astype(np.float64)) / 2.0, np.sqrt(best_b.astype(np.float64)) / 2.0


def _terms(dist: np.ndarray, side: Bonds) -> Tuple[float, List[Tuple[int, float]]]:
    comps = [(n, quantile_95(dist[side.component == k])) for k, n in enumerate(side.sizes) if n >= M_BONDS]
    return quantile_95(dist), comps


def joint_discrepancy(a: Bonds, b: Bonds) -> Dict[str, object]:
    """S(a, b) of §5.5 step 6 in full, with every term."""
    da, db = nearest_distances(a, b)
    ga, ca = _terms(da, a); gb, cb = _terms(db, b)
    return {"S": max([ga, gb] + [v for _, v in ca] + [v for _, v in cb]), "global_a": ga, "global_b": gb, "components_a": ca, "components_b": cb}


# ======================= the family, with every contour traced once =======================
class CertifiedFamily:
    """The registered family of a comparison array for certification: `family.Family`'s levels and masks, each
    contour's bonds held once. `terrain` and `composition`, when given, label a level by the placed `level_label`."""

    def __init__(self, omega: np.ndarray, terrain: Optional[str] = None, composition: Optional[str] = None):
        if (terrain is None) != (composition is None): raise F9CertificationError("a label needs a terrain and a composition")
        if terrain is not None and (terrain not in C.F9_TERRAINS or composition not in C.F9_COMPOSITIONS): raise F9CertificationError("not a declared terrain and composition")
        self.family = F.Family(omega)
        self.terrain, self.composition = terrain, composition
        self.levels = tuple(self.family.levels)
        self._bonds: Dict[int, Bonds] = {}

    def __len__(self) -> int: return len(self.levels)

    def bonds(self, k: int) -> Bonds:
        if k not in self._bonds: self._bonds[k] = Bonds(self.family.mask(self.levels[k]))
        return self._bonds[k]

    def label(self, k: int) -> Optional[float]:
        return None if self.terrain is None else float(T.level_label(self.terrain, self.composition, float(self.levels[k])))


def band(delta: float) -> Optional[str]:
    """The band of §6.2 that a certified Δ* falls in, or None."""
    if type(delta) is not float or not math.isfinite(delta) or delta < 0.0: raise F9CertificationError("not a discrepancy")
    for name, lo, lo_in, hi, hi_in in BANDS:
        if (delta > lo or (lo_in and delta == lo)) and (delta < hi or (hi_in and delta == hi)): return name
    return None


def certify_level(population: Union[np.ndarray, IntegerMap], families: Dict[str, CertifiedFamily]) -> Dict[str, object]:
    """The certified truth of one level case for each index (module docstring)."""
    verify_certification_declaration()
    if not isinstance(families, dict) or not families or any(type(k) is not str or not isinstance(v, CertifiedFamily) for k, v in families.items()):
        raise F9CertificationError("families is a non-empty dict of CertifiedFamily by index name")
    mask, near = population_region(population)
    cells_in = int(mask.sum()); bonds = count_bonds(mask)
    state = step4_state(cells_in, bonds)
    edge = Bonds(mask) if state is None else None
    out: Dict[str, object] = {"record": "F9CertifiedLevel", "kind": KIND, "exact_map": isinstance(population, IntegerMap),
                              "region_cells": cells_in, "complement_cells": C.F9_N_CELLS - cells_in, "bonds": bonds,
                              "component_sizes": None if edge is None else list(edge.sizes), "cells_within_1e-9_of_theta": near,
                              "informative": state is None, "cause": state, "epsilon": EPSILON, "indices": {}}
    for name, fam in families.items():
        if len(fam) == 0:                                                      # §7: L2 before the map's state
            out["indices"][name] = {"family_size": 0, "state": "unavailable", "cause": CAUSE_NO_CONTOUR, "delta": None, "within_epsilon": None, "band": None}
            continue
        if state is not None:
            out["indices"][name] = {"family_size": len(fam), "state": "not informative", "cause": state, "delta": None, "within_epsilon": None, "band": None}
            continue
        best = None; best_k = -1
        for k in range(len(fam)):                                              # every registered contour, in full
            s = joint_discrepancy(edge, fam.bonds(k))
            if best is None or s["S"] < best["S"]: best, best_k = s, k         # strictly below: the lowest level keeps a tie
        delta = float(best["S"])
        out["indices"][name] = {
            "family_size": len(fam), "examined": len(fam), "state": "certified", "cause": None, "delta": delta, "within_epsilon": bool(delta <= EPSILON),
            "band": band(delta), "level_index": best_k, "level": float(fam.levels[best_k]), "label": fam.label(best_k),
            "global_map": float(best["global_a"]), "global_contour": float(best["global_b"]),
            "components_map": [[int(n), float(v)] for n, v in best["components_a"]], "components_contour": [[int(n), float(v)] for n, v in best["components_b"]],
            "contour_bonds": fam.bonds(best_k).n, "contour_component_sizes": list(fam.bonds(best_k).sizes)}
    out["declaration_sha256"] = CERTIFICATION_DECLARATION_SHA256_LITERAL
    return out


# ======================= §6.2 row 15, condition (3): the reference state of a sample =======================
def continuous_sample_geometry(maps: np.ndarray) -> Dict[str, int]:
    """The region at θ of a sample as §6.2's generator makes it (declaration 8): 40 float64 seed maps of occupancies
    in [0, 1], unrounded. Not an entry for tail counts: integers and count-scaled values are refused. The input is
    `numpy.ndarray` itself: a subclass (a masked array is one) can answer the checks below from other values than
    the ones the sum reads, and is refused."""
    if type(maps) is not np.ndarray or maps.dtype != np.float64:
        raise F9CertificationError("a continuous sample is a plain float64 numpy array (no subclass, no masked array); tail counts go to sample_geometry")
    if maps.ndim != 3 or maps.shape != (C.F9_N_SEEDS, C.F9_GRID, C.F9_GRID):
        raise F9CertificationError("a continuous sample is (n_seeds, L, L)")
    if not bool(np.all(np.isfinite(maps))): raise F9CertificationError("a continuous sample is finite")
    if float(maps.min()) < 0.0 or float(maps.max()) > 1.0: raise F9CertificationError("a continuous sample is occupancies in [0, 1]")
    total = np.zeros((C.F9_GRID, C.F9_GRID), dtype=np.float64)
    for s in range(C.F9_N_SEEDS): total += maps[s]                             # every seed map, in index order
    mask, near = population_region(total / float(C.F9_N_SEEDS))
    cells_in = int(mask.sum())
    return {"region_cells": cells_in, "complement_cells": C.F9_N_CELLS - cells_in, "bonds": count_bonds(mask), "cells_within_1e-9_of_theta": near}


def sample_geometry(counts: np.ndarray) -> Dict[str, int]:
    """The region of a sample of seed maps at θ, recomputed here: (S, L, L) integer tail counts in [0, tail]."""
    c = np.asarray(counts)
    if c.dtype.kind not in "iu" or c.shape != (C.F9_N_SEEDS, C.F9_GRID, C.F9_GRID) or int(c.min()) < 0 or int(c.max()) > C.F9_TAIL_TICKS:
        raise F9CertificationError("a sample is (n_seeds, L, L) integer tail counts")
    mask, _ = population_region(IntegerMap(c.astype(np.int64).sum(axis=0), C.F9_N_SEEDS * C.F9_TAIL_TICKS))
    cells_in = int(mask.sum())
    return {"region_cells": cells_in, "complement_cells": C.F9_N_CELLS - cells_in, "bonds": count_bonds(mask)}


def reference_state(family_size: int, region_cells: int, bonds: int, n_invalid: Optional[int] = None, n_compatible: Optional[int] = None,
                    n_adverse: Optional[int] = None) -> Dict[str, object]:
    """The state §7's order gives one index on a sample: from the family's size, the sample region's counts, and, when
    the level was resampled, the three typed counts. Returns {"level", "result", "cause"}. The region's counts are
    `continuous_sample_geometry`'s for a sample of §6.2's generator, `sample_geometry`'s for tail counts."""
    if type(family_size) is not int or family_size < 0: raise F9CertificationError("not a family size")
    geometry = step4_state(region_cells, bonds)
    counts = (n_invalid, n_compatible, n_adverse)
    if family_size == 0: return {"level": "L2", "result": "not scored", "cause": CAUSE_NO_CONTOUR}
    if geometry is not None:
        if any(x is not None for x in counts): raise F9CertificationError("resample counts for a level that is not informative")
        return {"level": "L3" if geometry == CAUSE_NO_EDGE else "L4", "result": "not informative", "cause": geometry}
    if any(type(x) is not int or x < 0 for x in counts) or sum(counts) != N_RESAMPLES: raise F9CertificationError("an informative level carries three counts that sum to 1,000")
    if n_invalid > INVALID_MAX: return {"level": "L5", "result": "not informative", "cause": CAUSE_UNSTABLE}
    if n_compatible >= SUPPORT_MIN: return {"level": None, "result": "compatible", "cause": None}
    if n_adverse >= SUPPORT_MIN: return {"level": None, "result": "adverse", "cause": None}       # L7's label belongs to the own index: the harness's
    return {"level": "L6", "result": "unresolved", "cause": CAUSE_FINITE_RESOLUTION}
