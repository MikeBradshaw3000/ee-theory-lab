"""tests/test_f9_q2.py — Flight 9 qualification, module Q2: the calibration transformations (`f9/calibration.py`)
and the generators of contract §6.2 (`f9/generators.py`).

These tests establish: the bin of a value, the cell's standard deviation, the bin median, the empty-bin rule, ρ₁,
ℓ_c and the three stops, each against a separate plain computation or a constructed pool with a known answer; that
the noise has exactly the declared covariance (shown on the operator, not by sampling) and that a seed map is
clip(μ⁰ + σ·Z, 0, 1) of its own stream, unrounded; each construction against its recipe and, at zero noise, against
the certified values of Appendix A.10 through the placed certifier; the streams; the handoff of one sample object
to the certifier and to the evaluator; and that nothing placed is touched.

Every map here is SYNTHETIC and every calibration record is SYNTHETIC or made from a pool constructed in this file.
No run of the rule is made, no run record or probe output is read, and no canonical σ_seed or ℓ_c exists. No test
pins a sample's hash, depends on a random distribution's stream across numpy versions beyond a stated sampling
tolerance, or on bit-equality of `exp`, `log` or `erf` across platforms."""
import hashlib
import math
import os
import statistics
from fractions import Fraction

import numpy as np
import pytest

from mfa_instrument.f9 import calibration as K
from mfa_instrument.f9 import certification as Q
from mfa_instrument.f9 import config as C
from mfa_instrument.f9 import evaluator as E
from mfa_instrument.f9 import generators as G
from mfa_instrument.f9 import identities as I
from mfa_instrument.f9 import streams as R

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.join(HERE, "..", "mfa_instrument")
L, N, S, TAIL = C.F9_GRID, C.F9_N_CELLS, C.F9_N_SEEDS, C.F9_TAIL_TICKS
M = 4242                                                                    # a test master (below R.TEST_MASTER_LIMIT)
X, Y = np.meshgrid(np.arange(L), np.arange(L), indexing="ij")              # cell (i, j): x = i, y = j
ZERO = lambda: K.synthetic_record([0.0] * 50, 0.0)                          # no noise
TABLE = [0.02 + 0.001 * k for k in range(50)]                               # a synthetic sigma_seed table, declared here
NOISY = lambda ell=1.5: K.synthetic_record(TABLE, ell)


def _refused(fn, *a, **k):
    try: fn(*a, **k)
    except C.F9ConfigError: return True
    return False


@pytest.fixture(scope="module")
def arrays(tmp_path_factory):
    d = str(tmp_path_factory.mktemp("f9_identities_q2"))
    I.write_bundle(d)
    return I.load_bundle(d)[1]


_FAMS = {}
def _families(arrays, terrain):
    if terrain not in _FAMS: _FAMS[terrain] = {c: Q.CertifiedFamily(G.canonical_array(arrays, terrain, c), terrain, c) for c in C.F9_COMPOSITIONS}
    return _FAMS[terrain]


def _delta(pop, fams): return {n: i.get("delta") for n, i in Q.certify_level(pop, fams)["indices"].items()}


def _own_stream(key): return np.random.Generator(np.random.PCG64(np.random.SeedSequence(list(key))))


# ======================= declarations =======================
def test_declarations_registered_values_and_imports():
    assert K.verify_calibration_declaration() == K.CALIBRATION_DECLARATION_SHA256_LITERAL == C.frozen_digest(K.CALIBRATION_DECLARATION)
    assert G.verify_generator_declaration() == G.GENERATOR_DECLARATION_SHA256_LITERAL == C.frozen_digest(G.GENERATOR_DECLARATION)
    assert ("calibration", K.CALIBRATION_DECLARATION_SHA256_LITERAL) in G.GENERATOR_DECLARATION
    assert (K.N_BINS, K.MIN_NONEMPTY_BINS, K.RHO1_STOP, K.SD_DIVISOR) == (50, 5, (99, 100), 39) and K.BIN_EDGES == tuple(float(Fraction(k, 50)) for k in range(1, 50))
    assert (G.C0_RANGE, G.C1_RANGE, G.TRANSLATION_MAX, G.ADVERSE_SHIFT, G.EMPTY_MAP) == ((0.03, 0.10), (0.2, 0.6), 4, (3, 0), (0.03, 0.05))
    assert (G.CONSTANT_RANGE, G.SATURATED_RANGE, G.CONSTANT_INDEX_VALUE, G.ISLAND_HEIGHTS) == ((0.03, 0.40), (0.60, 1.00), 0.8, (10, 11, 12))
    assert G.B_SLOTS == ("TA", "TB", "TC", "TD-1-2", "TD-1-4", "TD-4-2", "TD-4-4") and G.D_ARMS == (("TB", "P"), ("TB", "H"))
    assert G.STATES == ("constant map", "saturated map", "empty region", "constant index")
    assert G.QUALIFICATION_STREAM_ROLE >= 2 ** 64 and G.QUALIFICATION_STREAM_ROLE != E.EVALUATOR_STREAM_ROLE
    rows = {r: (u, c, p) for r, u, c, p in G.ROWS}
    assert sorted(rows) == list(range(1, 26))
    assert {r for r, v in rows.items() if v[0] == "level"} == set(range(1, 16)) | {25} and {r for r, v in rows.items() if v[0] == "arm"} == {16, 17, 18, 19}
    assert {r for r, v in rows.items() if v[0] == "flight"} == {20, 21, 22, 23, 24}
    assert {r for r, v in rows.items() if v[1] == "translated"} == {1, 2, 3, 4, 5, 7} and rows[6][1] == "untranslated"
    assert {r: rows[r][2] for r in (8, 9, 10, 11, 12)} == {8: (11, False), 9: (12, False), 10: (10, False), 11: (11, True), 12: (12, True)}   # the table's rows 8 to 12
    assert rows[16][2] == (1.0,) and rows[17][2] == (1.5,) and rows[18][1:] == ("adverse", (1.0,)) and rows[19][1] == "low-information"
    src = {m: open(os.path.join(PKG, "f9", m + ".py"), encoding="utf-8").read() for m in ("calibration", "generators")}
    imports = lambda s: [ln.strip() for ln in s.splitlines() if ln.startswith(("from ", "import "))]
    assert imports(src["calibration"]) == ["from __future__ import annotations", "import math", "from typing import Dict, Iterable, List, Optional", "import numpy as np",
                                           "from . import config as C", "from .config import F9ConfigError"]
    assert imports(src["generators"]) == ["from __future__ import annotations", "import hashlib", "import os", "from typing import Dict, List, NamedTuple, Optional, Tuple",
                                          "import numpy as np", "from . import calibration as K", "from . import certification as Q", "from . import config as C",
                                          "from . import evaluator as E", "from . import identities as I", "from . import streams as R", "from .config import F9ConfigError"]
    for s in src.values():                                                 # the sample is never rounded or turned into counts; no probe output is read
        assert "np.rint(1000" not in s and "astype(np.int" not in s.split("def sample")[-1].split("\ndef ")[0] and "probe" not in s.lower()
    assert "evaluate_level" not in src["generators"] and "certify_level" not in src["generators"]      # the generator neither scores nor certifies a case


# ======================= calibration: the bin of a value =======================
def test_a_value_on_a_bin_edge_takes_the_bin_above_and_float_division_is_not_used():
    edge = lambda k: float(Fraction(k, 50))                                # the float nearest 0.02k
    one = lambda v: int(K.bins_of(np.array([v]))[0])
    for k in range(50): assert one(edge(k)) == k, k                        # an edge value takes the bin above it
    for k in range(1, 50):                                                 # and NO EDGE IS MOVED: the floats next to an edge fall either side of it
        assert one(float(np.nextafter(edge(k), 0.0))) == k - 1 and one(float(np.nextafter(edge(k), 1.0))) == k, k
    assert one(1.0) == 49 and one(float(np.nextafter(1.0, 0.0))) == 49 and one(0.0) == 0     # the last bin is closed at 1
    assert math.floor(0.58 / 0.02) == 28 and math.floor(0.94 / 0.02) == 46  # why float division is not used: it puts these one bin low
    assert [one(v) for v in (0.10, 0.30, 0.58, 0.94)] == [5, 15, 29, 47]
    assert 0.10 + 0.20 == float(np.nextafter(0.30, 1.0)) and one(0.10 + 0.20) == 15         # the strip fixture's occupied value, as the float it is
    # values near an edge are placed by their own value, not by a rounded one (L2 round 1, D1: 0.0999996 is below 0.10)
    assert [one(v) for v in (0.0999996, 0.0999994, 0.09999999999, 0.1000004, 0.119999, 0.1199999999, 0.0199994, 0.9999999)] == [4, 4, 4, 5, 5, 5, 0, 49]
    # the rule against a separate count, at many values, of the represented edges (each built from the rational k/50) that are not above the value
    vals = [((i * 7919) % 100003) / 100003.0 for i in range(2000)] + [edge(k) for k in range(50)]
    assert [one(v) for v in vals] == [sum(1 for k in range(1, 50) if v >= edge(k)) for v in vals]
    assert np.array_equal(K.bins_of(np.array(vals).reshape(50, 41)), np.array([sum(1 for k in range(1, 50) if v >= edge(k)) for v in vals]).reshape(50, 41))   # any shape
    for bad in (np.array([1.0000001]), np.array([-1e-9]), np.array([np.nan]), np.array([0.5], dtype=np.float32), np.array([1])):
        assert _refused(K.bins_of, bad)
    # a pool cell's bin is exact from its integer total, and is the bin of its seed-mean occupancy under the same rule
    for total in (0, 799, 800, 801, 3999, 4000, 4001, 23199, 23200, 39199, 39200, 39999, 40000):
        c = np.zeros((S, L, L), dtype=np.int64); q, r = divmod(total, S); c[:, 0, 0] = q; c[:r, 0, 0] += 1
        assert int(c[:, 0, 0].sum()) == total
        b = int(K.element_statistics(c)["bins"][0, 0])
        assert b == min(total // 800, 49) == min(int(Fraction(total, 40000) / Fraction(1, 50)), 49) == one(total / 40000.0), total
    assert all(min(t // 800, 49) == one(t / 40000.0) for t in range(0, 40001))     # every possible total


# ======================= calibration: a pool with a known answer =======================
def _pattern_pool():
    """Two elements. Every cell's 40 counts are one of a few declared patterns, placed by arithmetic; the two elements
    use different patterns, several of which share a bin with different standard deviations, in unequal numbers.
    Returns the pool and, per cell, its pattern as a list of 40 integers."""
    sets = ([[100] * 20 + [140] * 20, [120] * S, [110] * 20 + [130] * 20, [300 + 3 * s for s in range(S)], [0] * 39 + [1000], [600] * S, [1000] * S],
            [[80] * 20 + [160] * 20, [119] * 20 + [121] * 20, [80] * 20 + [160] * 20, [300 + 3 * s for s in range(S)], [610 - s for s in range(S)], [590] * 20 + [610] * 20, [1000] * S,
             [0] * 39 + [1000], [80] * 20 + [160] * 20])
    pool = []; cells = []
    for pats in sets:
        idx = (X * 7 + Y * 3) % len(pats)
        c = np.zeros((S, L, L), dtype=np.int64)
        for p, pat in enumerate(pats): c[:, idx == p] = np.array(pat, dtype=np.int64)[:, None]
        pool.append(c); cells += [pats[int(p)] for p in idx.ravel()]
    return pool, cells


def test_sigma_seed_is_the_bin_median_of_the_cell_standard_deviations():
    pool, cells = _pattern_pool()
    rec = K.transform(iter(pool))                                          # the pool is read once: an iterator is enough
    assert rec["origin"] == "pool" and rec["pool_elements"] == 2 and sum(rec["bin_cells"]) == 2 * N
    by_bin = {}
    for pat in cells:                                                      # a separate plain computation, cell by cell
        b = min(int(Fraction(sum(pat), 40000) / Fraction(1, 50)), 49)
        by_bin.setdefault(b, []).append(statistics.stdev([c / 1000.0 for c in pat]))
    assert sorted(by_bin) == [k for k in range(50) if k not in rec["empty_bins"]] and rec["bin_cells"] == [len(by_bin.get(k, [])) for k in range(50)]
    for b, sds in by_bin.items(): assert rec["sigma_seed"][b] == pytest.approx(statistics.median(sds), rel=1e-12, abs=1e-15), b
    six = by_bin[6]                                                         # a bin whose cells come from both elements with five different standard deviations
    assert len(set(round(v, 9) for v in six)) == 5 and abs(statistics.mean(six) - statistics.median(six)) > 1e-4
    assert statistics.median(six) != pytest.approx(statistics.median(six[:len(six) // 2]), rel=1e-6)          # and the median of the whole pool is not the first element's
    # exact cases: a constant cell has standard deviation 0; half at 100 and half at 140 has sqrt(40*20*20*... ) by hand
    st = K.element_statistics(pool[0])
    assert float(st["sd"][(X * 7 + Y * 3) % 7 == 5].max()) == 0.0
    n = 40 * (20 * 100 ** 2 + 20 * 140 ** 2) - (20 * 100 + 20 * 140) ** 2
    assert float(st["sd"][(X * 7 + Y * 3) % 7 == 0][0]) == math.sqrt(n / 1560.0) / 1000.0 == pytest.approx(statistics.stdev([0.1] * 20 + [0.14] * 20), rel=1e-12)
    # sigma_seed(p) is the value of p's bin: a step function
    p = np.array([[0.1, 0.119], [0.12, 0.1 + 0.2]])
    assert np.array_equal(K.sigma_seed(K.synthetic_record(TABLE, 0.0), p), np.array([[TABLE[5], TABLE[5]], [TABLE[6], TABLE[15]]]))


def test_an_empty_bin_is_interpolated_between_its_neighbours_or_takes_the_nearest_beyond_the_range():
    v = [None] * 50; v[5], v[9], v[20], v[21] = 0.10, 0.30, 0.50, 0.70
    out = K.fill_empty_bins(v)
    assert out[5] == 0.10 and out[9] == 0.30 and out[20] == 0.50 and out[21] == 0.70
    assert out[:5] == [0.10] * 5 and out[22:] == [0.70] * 28                 # beyond the occupied range: the nearest non-empty value
    assert out[6] == pytest.approx(0.15) and out[7] == pytest.approx(0.20) and out[8] == pytest.approx(0.25)
    assert [out[k] for k in range(10, 20)] == pytest.approx([0.30 + 0.20 * (k - 9) / 11 for k in range(10, 20)])
    assert _refused(K.fill_empty_bins, [None] * 50)
    rec = K.transform(_pattern_pool()[0])                                    # and in a record: every empty bin follows the rule from the non-empty ones
    have = [k for k in range(50) if k not in rec["empty_bins"]]
    assert rec["sigma_seed"] == K.fill_empty_bins([rec["sigma_seed"][k] if k in have else None for k in range(50)]) and len(have) >= 5 and rec["empty_bins"]


# ======================= calibration: rho_1, ell_c and the stops =======================
def _signed(sign_space):
    """An element whose residual is ±(a seed sign) × `sign_space` at every cell: counts 500 ± 100."""
    seed_sign = np.array([1 if s % 2 == 0 else -1 for s in range(S)], dtype=np.int64)
    return 500 + 100 * seed_sign[:, None, None] * sign_space[None, :, :].astype(np.int64)


def _blocks(period_x, period_y):
    """A ±1 pattern: + on the first half of each period, − on the second, along each axis (None: constant along it)."""
    sx = np.ones(L, dtype=np.int64) if period_x is None else np.where((np.arange(L) % period_x) < period_x // 2, 1, -1)
    sy = np.ones(L, dtype=np.int64) if period_y is None else np.where((np.arange(L) % period_y) < period_y // 2, 1, -1)
    return sx[:, None] * sy[None, :]


def test_rho_1_is_the_pooled_ratio_and_ell_c_follows_it():
    one = lambda el: K.transform([el])
    assert one(_signed(_blocks(2, 2)))["rho1"] == -1.0 and one(_signed(_blocks(2, 2)))["ell_c"] == 0.0        # a checkerboard: every neighbour opposite
    r = one(_signed(_blocks(2, None)))
    assert r["rho1"] == 0.0 and r["ell_c"] == 0.0 and K.STOP_RHO1 not in r["stops"]                             # opposite along x, equal along y: ρ₁ = 0, independent cells
    assert one(_signed(_blocks(4, 4)))["rho1"] == 0.0
    for p in (10, 20, 50):                                                   # blocks of half-period p/2 along both axes: ρ₁ = 1 − 4/p
        r = one(_signed(_blocks(p, p)))
        assert Fraction(r["rho1_numerator"], 2 * r["rho1_sum_squares"]) == 1 - Fraction(4, p)
        assert r["rho1"] == float(1 - Fraction(4, p)) and r["ell_c"] == pytest.approx(-1.0 / math.log(1 - 4 / p), rel=1e-12) and r["ell_c"] > 0.0
    # the pooled ratio is the ratio of pooled sums, not the mean of the elements' ratios
    a, b = _signed(_blocks(4, 4)), 500 + (_signed(_blocks(50, 50)) - 500) * 3
    ra, rb, rab = one(a), one(b), K.transform([a, b])
    assert rab["rho1_numerator"] == ra["rho1_numerator"] + rb["rho1_numerator"] and rab["rho1_sum_squares"] == ra["rho1_sum_squares"] + rb["rho1_sum_squares"]
    assert rb["rho1_sum_squares"] == 9 * ra["rho1_sum_squares"] and rab["rho1"] == pytest.approx((0.0 + 9 * 0.92) / 10) != pytest.approx((0.0 + 0.92) / 2)
    # against the contract's formula in plain floats, on counts with no structure (an arithmetic pattern), neighbours taken the other way round
    c = ((X[None] * 37 + Y[None] * 11 + np.arange(S)[:, None, None] * 101 + (X[None] * Y[None]) % 7 * 53) % 400 + 200).astype(np.int64)
    x = c / 1000.0; res = x - x.mean(axis=0)
    want = float((res * (np.roll(res, 1, axis=1) + np.roll(res, 1, axis=2))).sum() / (2.0 * (res * res).sum()))
    assert one(c)["rho1"] == pytest.approx(want, rel=1e-9, abs=1e-12)
    # no spatial mean is removed: a residual that is the same at every cell of a seed map gives ρ₁ = 1 (and stops)
    flat = one(_signed(_blocks(None, None)))
    assert flat["rho1"] == 1.0 and flat["stops"][-1] == K.STOP_RHO1


def test_the_three_stops_and_the_boundary_at_0_99():
    flat, near = _signed(_blocks(None, None)), _signed(_blocks(None, 100))    # ρ₁ = 1 and ρ₁ = 0.98
    r = K.transform([flat, near])
    assert Fraction(r["rho1_numerator"], 2 * r["rho1_sum_squares"]) == Fraction(99, 100) and K.STOP_RHO1 in r["stops"] and r["ell_c"] is None   # exactly 0.99 stops
    r = K.transform([flat, near, near])
    assert Fraction(r["rho1_numerator"], 2 * r["rho1_sum_squares"]) == Fraction(296, 300) and K.STOP_RHO1 not in r["stops"]                     # below it does not
    assert r["ell_c"] == pytest.approx(-1.0 / math.log(296 / 300), rel=1e-12)
    still = np.full((S, L, L), 500, dtype=np.int64)                          # no residual at all
    r = K.transform([still])
    assert r["stops"] == [K.STOP_FEW_BINS, K.STOP_ZERO_VARIANCE] and r["rho1"] is None and r["ell_c"] is None and r["rho1_sum_squares"] == 0
    four = _signed(_blocks(4, 4)) + (X[None] % 4) * 20                       # totals in four bins only
    r = K.transform([four])
    assert len(set(K.element_statistics(four)["bins"].ravel().tolist())) == 4 and r["stops"] == [K.STOP_FEW_BINS] and r["ell_c"] is not None
    five = _signed(_blocks(4, 4)) + (X[None] % 5) * 20
    assert K.transform([five])["stops"] == []                                # five non-empty bins are enough
    for stopped in (K.transform([still]), K.transform([four]), K.transform([flat])):
        assert _refused(K.check_record, stopped)                             # a record with a stop is not usable
        assert _refused(K.sigma_seed, stopped, np.array([0.5]))


def test_a_calibration_record_is_its_identity_and_a_pool_element_is_integer_counts():
    rec = K.synthetic_record(TABLE, 1.5)
    assert rec["origin"] == "synthetic" and rec["pool_elements"] == 0 and K.check_record(rec) is rec
    assert K.synthetic_record(TABLE, 1.5)["record_sha256"] == rec["record_sha256"] != K.synthetic_record(TABLE, 1.25)["record_sha256"]
    assert K.synthetic_record([TABLE[0] + 1e-17] + TABLE[1:], 1.5)["record_sha256"] != rec["record_sha256"]                 # floats enter the identity exactly
    assert _refused(K.check_record, {k: v for k, v in rec.items() if k != "kind"}) and _refused(K.check_record, None) and _refused(K.check_record, dict(rec, extra=1))
    for bad in ([-0.1] + TABLE[1:], TABLE[:49], [float("nan")] + TABLE[1:]): assert _refused(K.synthetic_record, bad, 1.0)
    for bad in (-1.0, float("inf"), float("nan")): assert _refused(K.synthetic_record, TABLE, bad)
    pooled = K.transform(_usable_pool())
    assert pooled["origin"] == "pool" and pooled["stops"] == [] and pooled["empty_bins"] and K.check_record(pooled) is pooled
    # EVERY FIELD IS IN THE IDENTITY: a change to any one field, the identity left as it was, is refused (L2 round 1, D2)
    changes = {"origin": lambda r: "pool" if r["origin"] == "synthetic" else "synthetic", "sigma_seed": lambda r: [r["sigma_seed"][0] + 0.5] + r["sigma_seed"][1:],
               "bin_cells": lambda r: [1] * 50 if r["bin_cells"] is None else r["bin_cells"][::-1], "empty_bins": lambda r: [1, 2],
               "pool_elements": lambda r: r["pool_elements"] + 1, "rho1_numerator": lambda r: 7, "rho1_sum_squares": lambda r: 11, "rho1": lambda r: 0.25, "ell_c": lambda r: 2.5,
               "stops": lambda r: [K.STOP_FEW_BINS], "declaration_sha256": lambda r: "0" * 64, "kind": lambda r: "scored", "record_sha256": lambda r: "0" * 64}
    assert set(changes) == set(rec) == set(pooled)
    for r in (rec, pooled):
        for field, change in changes.items():
            assert _refused(K.check_record, dict(r, **{field: change(r)})), (r["origin"], field)
            if field != "record_sha256": assert K._identity(dict(r, **{field: change(r)})) != r["record_sha256"], (r["origin"], field)     # the identity itself moves with every field
    two = sorted(range(50), key=lambda k: pooled["bin_cells"][k])[-2:]       # a change that leaves the fields in agreement is caught by the identity alone:
    shifted = list(pooled["bin_cells"]); shifted[two[0]] -= 1; shifted[two[1]] += 1      # one cell moved between two non-empty bins
    assert _refused(K.check_record, dict(pooled, bin_cells=shifted)) and _refused(K.check_record, dict(rec, ell_c=2.5)) and _refused(K.check_record, dict(rec, sigma_seed=TABLE[::-1]))
    # AND THE FIELDS MUST AGREE WITH ONE ANOTHER: a changed record whose identity is recomputed is still refused
    def forged(r, **kw):
        out = dict(r, **kw); out["record_sha256"] = K._identity(out); return out
    assert K.check_record(forged(pooled)) and K.check_record(forged(rec))                                                    # unchanged content, recomputed: accepted
    first_empty = pooled["empty_bins"][0]; cells = pooled["bin_cells"]; full = max(range(50), key=lambda k: cells[k])
    moved = list(cells); moved[full] -= 1; moved[first_empty] += 1
    sig_bad = list(pooled["sigma_seed"]); sig_bad[first_empty] += 0.01
    for kw in ({"empty_bins": pooled["empty_bins"][1:]}, {"empty_bins": []}, {"bin_cells": moved}, {"bin_cells": cells[:-1] + [cells[-1] + 1]}, {"pool_elements": pooled["pool_elements"] + 1},
               {"sigma_seed": sig_bad}, {"rho1": pooled["rho1"] + 0.01}, {"rho1_numerator": pooled["rho1_numerator"] + 1}, {"ell_c": pooled["ell_c"] * 1.001},
               {"rho1_sum_squares": 0}, {"rho1_numerator": pooled["rho1_sum_squares"] * 2, "rho1": 1.0}, {"origin": "synthetic"}, {"stops": [K.STOP_RHO1]}, {"stops": [K.STOP_FEW_BINS]}):
        assert _refused(K.check_record, forged(pooled, **kw)), kw
    # THE TOLERANCE ON ell_c IS 1e-12, RELATIVE (L2 round 2, C1): a recomputed record inside it is accepted, one outside it is refused
    assert pooled["rho1"] == 0.6 and pooled["ell_c"] == pytest.approx(-1.0 / math.log(0.6), rel=1e-12)
    for factor, accepted in ((1.0 + 5e-13, True), (1.0 - 5e-13, True), (1.0 + 2e-12, False), (1.0 - 2e-12, False), (1.0 + 5e-7, False), (1.0 - 5e-7, False)):
        changed = forged(pooled, ell_c=pooled["ell_c"] * factor)
        assert changed["ell_c"] != pooled["ell_c"] and _refused(K.check_record, changed) is (not accepted), factor
        assert _refused(K.check_record, dict(pooled, ell_c=pooled["ell_c"] * factor))                                        # and with the identity left as it was, refused either way
    for kw in ({"empty_bins": []}, {"bin_cells": [200] * 50}, {"pool_elements": 1}, {"rho1": 0.5}, {"rho1_numerator": 1}, {"rho1_sum_squares": 1}, {"origin": "pool"}, {"stops": ["x"]}, {"stops": [K.STOP_ZERO_VARIANCE]}):
        assert _refused(K.check_record, forged(rec, **kw)), kw
    ok = _pattern_pool()[0][0]
    for bad in (ok.astype(np.float64), ok[:39], ok[:, :99], np.where(ok == 1000, 1001, ok), ok - 200):
        assert _refused(K.transform, [bad])
    assert _refused(K.transform, [])                                        # an empty pool is refused, not turned into a stop


def _usable_pool():
    """One element with a positive ρ₁ below 0.99 and six non-empty bins: a pool whose record has no stop."""
    return [_signed(_blocks(10, 10)) + (X[None] % 6) * 40]


# ======================= the noise =======================
def _kernel(ell):
    d = np.arange(L); lag = np.minimum(d, L - d)
    return np.exp(-(lag[:, None] + lag[None, :]) / ell)                      # the declared correlation, as a function of the two wrapped lags


class _Fixed:
    """Stands where a stream stands, and returns a given array as its standard normals."""
    def __init__(self, w): self.w = w
    def standard_normal(self, shape): assert shape == (L, L); return self.w


def test_the_noise_operator_is_a_square_root_of_exactly_the_declared_covariance():
    for ell in (0.3, 1.5, 7.0, 40.0, 99.4):
        root = G.root_eigenvalues(ell)
        d = np.arange(L); lag = np.minimum(d, L - d)
        ring = np.exp(-lag[(d[:, None] - d[None, :]) % L] / ell)             # the ring's covariance matrix, written out
        lam = np.linalg.eigvalsh(ring)
        assert lam.min() > 0.0
        assert np.allclose(np.sort(root.ravel() ** 2), np.sort(np.multiply.outer(lam, lam).ravel()), rtol=1e-9, atol=1e-9)
        delta = np.zeros((L, L)); delta[0, 0] = 1.0
        col = G.unit_gaussian(_Fixed(delta), root)                           # one column of the operator A (it is circulant): A applied to a unit impulse
        cov = np.fft.ifft2(np.abs(np.fft.fft2(col)) ** 2).real               # (A·Aᵀ) as a function of lag: the covariance of Z = A·W
        assert np.allclose(cov, _kernel(ell), rtol=0, atol=1e-10)            # the declared correlation at every pair of wrapped lags
        assert abs(cov[0, 0] - 1.0) < 1e-10                                  # unit variance
        w = ((X * 31 + Y * 17) % 23 - 11.0) / 7.0                            # the operator is linear: A·w is the circular convolution of w with that column
        conv = np.fft.ifft2(np.fft.fft2(w) * np.fft.fft2(col)).real
        assert np.allclose(G.unit_gaussian(_Fixed(w), root), conv, atol=1e-9)
    assert G.root_eigenvalues(0.0) is None                                   # independent cells: no transform
    w = (X - Y) / 50.0
    assert G.unit_gaussian(_Fixed(w), None) is w
    for bad in (-1.0, float("nan"), float("inf"), 1, None): assert _refused(G.root_eigenvalues, bad)
    # the positivity stop: at an ell_c so large that the kernel is 1 at every lag in float64, the eigenvalues are not all positive
    assert _refused(G.root_eigenvalues, 1e17) and G.root_eigenvalues(99.4) is not None


def test_the_noise_drawn_from_streams_has_unit_variance_and_the_declared_neighbour_correlation():
    for ell in (0.0, 1.5):
        root = G.root_eigenvalues(ell); v = []; c1 = []; c2 = []
        for s in range(200):
            z = G.unit_gaussian(_own_stream([G.QUALIFICATION_STREAM_ROLE, M, 1, 0, 0, 0, 0, G.PURPOSE_NOISE, 0, s]), root)
            v.append((z * z).mean()); c1.append((z * np.roll(z, 1, axis=0)).mean()); c2.append((z * np.roll(z, 1, axis=1)).mean())
        want = 0.0 if ell == 0.0 else math.exp(-1.0 / ell)
        assert abs(np.mean(v) - 1.0) < 0.01 and abs(np.mean(c1) - want) < 0.01 and abs(np.mean(c2) - want) < 0.01     # sampling tolerances over 2,000,000 cells


# ======================= the sample law =======================
def _dense_root(ell):
    """A = C½ of the ring covariance by a dense eigendecomposition: another route to the same operator."""
    d = np.arange(L); lag = np.minimum(d, L - d)
    lam, vec = np.linalg.eigh(np.exp(-lag[(d[:, None] - d[None, :]) % L] / ell))
    return (vec * np.sqrt(lam)) @ vec.T


def test_a_seed_map_is_the_clipped_sum_of_its_own_stream_and_is_not_rounded(arrays):
    for row, ell in ((6, 1.5), (17, 4.0), (8, 0.0), (15, 1.5)):
        cand = G.candidate(M, row, 0, 2, arrays); cal = NOISY(ell)
        lv = cand.arms[0].levels[0 if cand.unit == "level" else 11]
        maps = G.sample(lv, cal)
        assert type(maps) is np.ndarray and maps.dtype == np.float64 and maps.shape == (S, L, L) and maps.flags["C_CONTIGUOUS"] and not maps.flags.writeable
        assert float(maps.min()) >= 0.0 and float(maps.max()) <= 1.0
        table = np.array(TABLE); edges = np.array([k / 50 for k in range(1, 50)])
        sig = lv.c_sigma * table[(lv.mu0[:, :, None] >= edges[None, None, :]).sum(axis=2)]      # σ = c_σ·σ_seed(μ⁰), written out: the bin is the number of edges not above the value
        assert np.array_equal(G.sigma(lv, cal), sig) and lv.c_sigma == (1.5 if row == 17 else 1.0)
        a = None if ell == 0.0 else _dense_root(ell)
        for s in (0, 1, 17, 39):
            key = [G.QUALIFICATION_STREAM_ROLE, M, row, 0, 2, 0, lv.level, G.PURPOSE_NOISE, s]       # the seed map's own key, written out
            w = _own_stream(key).standard_normal((L, L))
            z = w if a is None else a @ w @ a.T                              # Z by the dense route
            want = np.clip(lv.mu0 + sig * z, 0.0, 1.0)
            assert np.allclose(maps[s], want, rtol=0, atol=1e-10), (row, s)
            assert np.array_equal(maps[s] == 0.0, lv.mu0 + sig * z <= 0.0) or np.abs(lv.mu0 + sig * z)[maps[s] == 0.0].max() < 1e-9
        assert not np.allclose(maps * 1000.0, np.rint(maps * 1000.0), atol=1e-9)      # unrounded: not on the count grid
        assert len({hashlib.sha256(maps[s].tobytes()).hexdigest() for s in range(S)}) == S     # forty different maps
        again = G.sample(lv, cal)
        assert again is not maps and np.array_equal(again, maps)             # a function of the keys and the record


def test_without_noise_the_sample_is_the_pre_noise_map_and_the_population_is_the_clipped_mean(arrays):
    lv = G.candidate(M, 6, 0, 0, arrays).arms[0].levels[0]
    maps = G.sample(lv, ZERO())
    assert all(np.array_equal(maps[s], lv.mu0) for s in range(S)) and np.array_equal(G.population(lv, ZERO()), lv.mu0)   # "where σ_i = 0, μ_i = μ⁰_i"
    cal = NOISY()
    assert np.array_equal(G.population(lv, cal), Q.clipped_normal_mean(lv.mu0, G.sigma(lv, cal)))
    # the contract's example: at m = 0.03, σ = 0.10 the population mean is 0.0567, not 0.03
    flat = G.Level(0, np.full((L, L), 0.03), 1.0, (), lv.noise_key, lv.evaluator_key)
    pop = G.population(flat, K.synthetic_record([0.10] * 50, 0.0))
    assert round(float(pop[0, 0]), 4) == 0.0567 and float(pop.min()) == float(pop.max())
    # and the sample's mean over many cells approaches the population mean, not the pre-noise value
    big = G.sample(flat, K.synthetic_record([0.10] * 50, 0.0))
    assert abs(float(big.mean()) - float(pop[0, 0])) < 0.001 and abs(float(big.mean()) - 0.03) > 0.02
    assert _refused(G.sample, lv, dict(cal, ell_c=3.0)) and _refused(G.sample, lv, K.transform([np.full((S, L, L), 500, dtype=np.int64)]))


# ======================= streams =======================
def test_stream_keys_have_one_length_and_every_stream_of_a_case_is_its_own(arrays):
    assert G.stream_key(M, 6, 0, 3, 0, 0, G.PURPOSE_CASE, 0) == [G.QUALIFICATION_STREAM_ROLE, M, 6, 0, 3, 0, 0, 0, 0]
    assert G.stream_key(M, 21, 0, 3, 6, 25, G.PURPOSE_NOISE, 39) == [G.QUALIFICATION_STREAM_ROLE, M, 21, 0, 3, 6, 25, 1, 39]
    for bad in ((0, 6, 0, 3, 0, 0, 0, 0), (R.RETIRED_MASTERS[0], 6, 0, 3, 0, 0, 0, 0), (2 ** 64, 6, 0, 3, 0, 0, 0, 0), (True, 6, 0, 3, 0, 0, 0, 0), (M, 0, 0, 3, 0, 0, 0, 0), (M, 26, 0, 3, 0, 0, 0, 0),
                (M, 6, 4, 3, 0, 0, 0, 0), (M, 6, 0, -1, 0, 0, 0, 0), (M, 6, 0, 2 ** 32, 0, 0, 0, 0), (M, 6, 0, 3, 7, 0, 1, 0), (M, 6, 0, 3, 0, 26, 1, 0), (M, 6, 0, 3, 0, 0, 2, 0),
                (M, 6, 0, 3, 0, 0, 1, 40), (M, 6, 0, 3, 1, 0, 0, 0), (M, 6, 0, 3, 0, 1, 0, 0), (M, 6, 0, 3, 0, 0, 0, 1), (M, 6.0, 0, 3, 0, 0, 0, 0), (M, 6, 0, np.int64(3), 0, 0, 0, 0)):
        assert _refused(G.stream_key, *bad), bad
    cand = G.candidate(M, 21, 0, 5, arrays)                                  # a B flight: 7 arms of 25 levels
    keys = [tuple(G.stream_key(M, 21, 0, 5, 0, 0, G.PURPOSE_CASE, 0))]
    for arm in cand.arms:
        for lv in arm.levels:
            assert lv.noise_key == (G.QUALIFICATION_STREAM_ROLE, M, 21, 0, 5, arm.slot, lv.level, G.PURPOSE_NOISE) and lv.evaluator_key == (M, 21, 0, 5, arm.slot, lv.level)
            assert E.stream_key(lv.evaluator_key) == lv.evaluator_key          # a key the evaluator takes
            keys += [lv.noise_key + (s,) for s in range(S)]
    assert len(keys) == 1 + 7 * 25 * 40 == len(set(keys)) and {len(k) for k in keys} == {G.KEY_LENGTH}
    assert len({lv.evaluator_key for arm in cand.arms for lv in arm.levels}) == 175
    # streams that differ in one element of the key differ in what they draw (first normal of each)
    base = [G.QUALIFICATION_STREAM_ROLE, M, 6, 0, 3, 0, 0, 1, 0]
    firsts = {float(_own_stream(base).standard_normal())}
    for pos, val in ((1, M + 1), (2, 7), (3, 1), (4, 4), (5, 1), (6, 1), (7, 0), (8, 1), (8, 39)):
        k = list(base); k[pos] = val; firsts.add(float(_own_stream(k).standard_normal()))
    assert len(firsts) == 10
    assert float(G.generator_from_key(base).standard_normal()) == float(_own_stream(base).standard_normal())   # the declared rule: PCG64(SeedSequence(key))
    # the levels of an arm, the arms of a flight and the seeds of a level have independent noise: no two samples are equal
    cal = NOISY()
    a0, a1 = cand.arms[0], cand.arms[1]
    h = lambda lv: hashlib.sha256(G.sample(lv, cal).tobytes()).hexdigest()
    assert len({h(a0.levels[0]), h(a0.levels[1]), h(a1.levels[0]), h(a1.levels[1])}) == 4
    za = G.sample(a0.levels[0], cal) - a0.levels[0].mu0; zb = G.sample(a0.levels[1], cal) - a0.levels[1].mu0
    assert abs(float(np.corrcoef(za.ravel(), zb.ravel())[0, 1])) < 0.02       # sampling tolerance over 400,000 cells


def test_a_candidate_depends_on_its_own_index_and_on_nothing_generated_before_it(arrays):
    cal = NOISY()
    alone = G.candidate(M, 3, 0, 7, arrays)
    for i in range(7): G.sample(G.candidate(M, 3, 0, i, arrays).arms[0].levels[0], cal)           # generate, and sample, the seven before it
    after = G.candidate(M, 3, 0, 7, arrays)
    assert alone.draws == after.draws and np.array_equal(alone.arms[0].levels[0].mu0, after.arms[0].levels[0].mu0)
    assert np.array_equal(G.sample(alone.arms[0].levels[0], cal), G.sample(after.arms[0].levels[0], cal))
    seen = {G.candidate(M, 3, 0, i, arrays).draws for i in range(40)}
    assert len(seen) == 40                                                   # different candidates, different draws
    assert G.candidate(M, 3, 0, 7, arrays).draws != G.candidate(M, 4, 0, 7, arrays).draws != G.candidate(M + 1, 4, 0, 7, arrays).draws    # rows and masters have their own streams
    assert len({G.candidate(M, 15, q, 7, arrays).draws[:2] for q in range(4)}) > 1                # and so do row 15's quotas
    before = {k: hashlib.sha256(v.tobytes()).hexdigest() for k, v in arrays.items()}
    c = G.candidate(M, 20, 0, 1, arrays)
    assert before == {k: hashlib.sha256(v.tobytes()).hexdigest() for k, v in arrays.items()}      # the canonical arrays are left alone
    lv = c.arms[0].levels[0]
    assert not lv.mu0.flags.writeable and not any(np.shares_memory(lv.mu0, v) for v in arrays.values())
    mine = np.full((L, L), 0.25)                                             # a map handed in is copied before its write flag is turned off
    held = G._read_only(mine)
    assert held is not mine and not np.shares_memory(held, mine) and mine.flags.writeable and not held.flags.writeable and np.array_equal(held, mine)
    with pytest.raises(ValueError): lv.mu0[0, 0] = 0.5


# ======================= constructions: the draws =======================
def _redraw(cand):
    """The case's draws, made again here from its key by the declared rules."""
    g = _own_stream([G.QUALIFICATION_STREAM_ROLE, cand.master, cand.row, cand.quota, cand.index, 0, 0, G.PURPOSE_CASE, 0])
    real = lambda lo, hi: lo + (hi - lo) * float(g.random())
    out = []
    for name in dict(G.DRAW_ORDER)[cand.construction]:
        if name == "composition": out.append((name, ("P", "H")[int(g.integers(0, 2))]))
        elif name == "terrain": out.append((name, ("TA", "TB", "TC", "TD-1-2", "TD-1-4", "TD-4-2", "TD-4-4")[int(g.integers(0, 7))]))
        elif name in ("a", "b"): out.append((name, int(g.integers(0, 5))))
        elif name == "c0": out.append((name, real(0.03, 0.10)))
        elif name == "c1": out.append((name, real(0.2, 0.6)))
        elif name == "c": out.append((name, real(0.03, 0.40) if cand.construction == "constant map" else real(0.60, 1.00)))
        elif name == "g": out.append((name, int(g.integers(0, 5))))
        elif name == "y0": out.append((name, int(g.integers(0, 100))))
        elif name == "j": out.append((name, int(g.integers(1, 25))))
        elif name == "slot": out.append((name, int(g.integers(0, 7))))
        elif name in ("G", "arm"): out.append((name, int(g.integers(0, 2))))
        elif name == "level": out.append((name, int(g.integers(1, 26))))
        else: raise AssertionError(name)
    return tuple(out)


def test_every_construction_makes_its_declared_draws_in_order_within_their_ranges(arrays):
    order = dict(G.DRAW_ORDER); values = {}
    for row, unit, construction, _ in G.ROWS:
        for quota in (range(4) if row == 15 else (0,)):
            for index in range(12 if unit == "level" else 3):
                c = G.candidate(M, row, quota, index, arrays)
                name = G.STATES[quota] if row == 15 else construction
                assert (c.master, c.row, c.quota, c.index, c.unit, c.construction) == (M, row, quota, index, unit, name)
                assert tuple(n for n, _ in c.draws) == order[name] and c.draws == _redraw(c), (row, quota, index)
                for n, v in c.draws: values.setdefault((name, n), []).append(v)
    assert order["translated"] == ("composition", "terrain", "a", "b", "c0", "c1") and order["untranslated"] == ("composition", "terrain", "c0", "c1")
    assert order["rival-generated"] == ("composition", "c0", "c1") and order["neither-family"] == ("c0", "c1") and order["D own-generated"] == ()
    rng = {"a": (0, 4), "b": (0, 4), "c0": (0.03, 0.10), "c1": (0.2, 0.6), "g": (0, 4), "y0": (0, 99), "j": (1, 24), "slot": (0, 6), "G": (0, 1), "arm": (0, 1), "level": (1, 25)}
    for (name, n), vs in values.items():
        if n == "composition": assert set(vs) <= {"P", "H"}
        elif n == "terrain": assert set(vs) <= set(C.F9_REQUIRED_TERRAINS)
        elif n == "c": assert all((0.03 if name == "constant map" else 0.60) <= v < (0.40 if name == "constant map" else 1.00) for v in vs)
        else: assert all(rng[n][0] <= v <= rng[n][1] for v in vs), (name, n)
    assert set(values[("translated", "a")]) == {0, 1, 2, 3, 4} and set(values[("translated", "composition")]) == {"P", "H"} and len(set(values[("translated", "terrain")])) == 7
    for bad in ((M, 0, 0, 0), (M, 26, 0, 0), (M, 6, 1, 0), (M, 15, 4, 0), (M, 15, -1, 0), (M, 6, 0, -1), (M, 6.0, 0, 0), (M, True, 0, 0), (R.RETIRED_MASTERS[3], 6, 0, 0), (M, 6, 0, 1.0)):
        assert _refused(G.candidate, *bad, arrays), bad
    assert _refused(G.candidate, M, 6, 0, 0, {}) and _refused(G.candidate, M, 6, 0, 0, {k: v.astype(np.float32) for k, v in arrays.items()})


# ======================= constructions: level cases on canonical arrays =======================
def _z(om): return (om - om.min()) / (om.max() - om.min())


def test_translated_untranslated_rival_and_neither_family_maps_are_their_recipes(arrays):
    seen_shift = set()
    for row in (1, 2, 3, 4, 5, 7):
        for index in range(6):
            c = G.candidate(M, row, 0, index, arrays); d = dict(c.draws); arm = c.arms[0]; lv = arm.levels[0]
            om = G.canonical_array(arrays, d["terrain"], d["composition"])
            assert dict(arm.comparison) == {"kind": "canonical", "terrain": d["terrain"], "composition": d["composition"]} and lv.level == 0 and lv.c_sigma == 1.0 and len(c.arms) == len(arm.levels) == 1
            moved = np.roll(np.roll(om, d["a"], axis=0), d["b"], axis=1)
            assert np.array_equal(lv.mu0, d["c0"] + d["c1"] * _z(moved))
            assert np.array_equal(moved[(X + d["a"]) % L, (Y + d["b"]) % L], om[X, Y])       # the array has moved toward higher index along each axis
            assert dict(lv.recipe)["translation"] == (d["a"], d["b"]); seen_shift.add((d["a"], d["b"]))
    assert len(seen_shift) > 10
    c = G.candidate(M, 6, 0, 0, arrays); d = dict(c.draws); lv = c.arms[0].levels[0]
    assert "a" not in d and np.array_equal(lv.mu0, d["c0"] + d["c1"] * _z(G.canonical_array(arrays, d["terrain"], d["composition"])))
    for index in range(4):                                                   # row 13: the other composition's TB array, scored as the drawn arm
        c = G.candidate(M, 13, 0, index, arrays); d = dict(c.draws); other = "H" if d["composition"] == "P" else "P"
        assert dict(c.arms[0].comparison) == {"kind": "canonical", "terrain": "TB", "composition": d["composition"]}
        assert np.array_equal(c.arms[0].levels[0].mu0, d["c0"] + d["c1"] * _z(G.canonical_array(arrays, "TB", other)))
    c = G.candidate(M, 14, 0, 0, arrays); d = dict(c.draws)                   # row 14: class 4's map
    p = G.canonical_array(arrays, "TB", "P"); four = np.empty((L, L))
    for i in range(L):
        for j in range(L): four[i, j] = p[(i + j) % L, (j - i) % L]
    assert np.array_equal(G.class_4_map(p), four) and np.array_equal(c.arms[0].levels[0].mu0, d["c0"] + d["c1"] * _z(four))
    assert dict(c.arms[0].comparison) == {"kind": "canonical", "terrain": "TB", "composition": None}
    assert set(G.comparison_arrays(c.arms[0], arrays)) == {"P", "H"}
    assert _refused(G.scaled, np.full((L, L), 0.8))


def test_at_zero_noise_the_canonical_level_constructions_have_their_certified_truths(arrays):
    Z0 = ZERO()
    c = G.candidate(M, 6, 0, 0, arrays); d = dict(c.draws)                    # untranslated: Δ* = 0 for the generating array's family
    assert _delta(G.population(c.arms[0].levels[0], Z0), _families(arrays, d["terrain"]))[d["composition"]] == 0.0
    c = G.candidate(M, 13, 0, 0, arrays); own = dict(c.draws)["composition"]; rival = "H" if own == "P" else "P"
    dl = _delta(G.population(c.arms[0].levels[0], Z0), _families(arrays, "TB"))
    assert dl[own] >= 2.9 and dl[rival] <= 1.1                                # rival-generated: own adverse, rival compatible
    dl = _delta(G.population(G.candidate(M, 14, 0, 0, arrays).arms[0].levels[0], Z0), _families(arrays, "TB"))
    assert dl["P"] > 2.0 and dl["H"] > 2.0                                    # neither family: both truths above ε
    # integer translations of the TA array attain 1.0, 2.0 and 3.0 (the map built here by the module's own functions)
    om = G.canonical_array(arrays, "TA", "P")
    for shift, want in (((1, 0), 1.0), ((2, 0), 2.0), ((3, 0), 3.0), ((0, 3), 3.0)):
        mu0 = 0.065 + 0.4 * G.scaled(G.translate(om, *shift))
        assert _delta(mu0, _families(arrays, "TA"))["P"] == pytest.approx(want, abs=1e-9), shift


# ======================= constructions: the strip fixture =======================
def test_the_strip_fixture_is_the_declared_index_and_its_maps(arrays):
    assert int(G.strip_mask().sum()) == 5 * 5 * L and all(np.array_equal(G.strip_mask()[:, j], G.strip_mask()[:, 0]) for j in range(L))
    assert [i for i in range(L) if G.strip_mask()[i, 0]] == [20 * j + k for j in range(5) for k in range(5)]
    for b, bonds in ((10, 38), (11, 40), (12, 42)):
        for g, y0 in ((0, 20), (4, 95), (2, 0)):
            isl = G.island_mask(g, y0, b)
            assert int(isl.sum()) == 9 * b and Q.count_bonds(isl) == bonds
            assert sorted(set(np.nonzero(isl)[0].tolist())) == list(range(20 * g + 8, 20 * g + 17))
            assert sorted(set(np.nonzero(isl)[1].tolist())) == sorted((y0 + k) % L for k in range(b))       # y taken modulo 100
            om = G.strip_index(g, y0, b)
            assert set(np.unique(om).tolist()) == {0.0, 1.0} and np.array_equal(om == 1.0, G.strip_mask() | isl) and Q.count_bonds(om == 1.0) == 1000 + bonds
            assert len(Q.CertifiedFamily(om)) == 1                           # the family of ω_F has one contour
            xs = np.nonzero(isl)[0]                                          # the island is 3 cells from the nearest strip side on both sides
            assert xs.min() - (20 * g + 4) - 1 == 3 and (20 * (g + 1)) % L - xs.max() - 1 in (3, 3 - L)
    for bad in ((5, 0, 10), (-1, 0, 10), (0, 100, 10), (0, 0, 9), (0, 0, 13), (0.0, 0, 10)): assert _refused(G.strip_index, *bad)
    for row, (b, present) in ((8, (11, False)), (9, (12, False)), (10, (10, False)), (11, (11, True)), (12, (12, True))):
        c = G.candidate(M, row, 0, 1, arrays); d = dict(c.draws); arm = c.arms[0]; lv = arm.levels[0]
        assert dict(arm.comparison) == {"kind": "strip", "g": d["g"], "y0": d["y0"], "b": b}
        occupied = G.strip_mask() | G.island_mask(d["g"], d["y0"], b) if present else G.strip_mask()
        assert np.array_equal(lv.mu0, np.where(occupied, 0.10 + 0.20, 0.10)) and set(np.unique(lv.mu0).tolist()) == {0.10, 0.10 + 0.20}
        cmp = G.comparison_arrays(arm, arrays)
        assert list(cmp) == ["strip"] and np.array_equal(cmp["strip"], G.strip_index(d["g"], d["y0"], b))      # the island is always in the contour
        # both of the fixture's values sit on bin edges of the sigma_seed table, and take the bins above (Mike's decision 4)
        assert sorted(set(K.bins_of(lv.mu0).ravel().tolist())) == [5, 15]
        assert set(np.unique(G.sigma(lv, NOISY())).tolist()) == {TABLE[5], TABLE[15]}


def test_at_zero_noise_the_strip_fixture_has_the_certified_values_of_appendix_a10(arrays):
    want = {8: 6.569, 9: 6.519, 10: 0.0, 11: 0.707, 12: 0.707}
    for row, s in want.items():
        for index in (0, 1, 2):                                              # whatever g and y₀ are drawn
            c = G.candidate(M, row, 0, index, arrays); arm = c.arms[0]
            cert = Q.certify_level(G.population(arm.levels[0], ZERO()), {"strip": Q.CertifiedFamily(G.comparison_arrays(arm, arrays)["strip"])})
            i = cert["indices"]["strip"]
            assert cert["informative"] and round(i["delta"], 3) == s, (row, index)
            if row in (8, 9):                                                # adverse through the component term alone: both global terms 0
                assert i["global_map"] == 0.0 and i["global_contour"] == 0.0 and i["delta"] > 2.0
                assert sorted(n for n, _ in i["components_contour"])[0] == (40 if row == 8 else 42)
            if row == 10: assert all(n == 100 for n, _ in i["components_contour"])      # the 38-bond island is not checked as a component


# ======================= constructions: the unavailable states and row 25 =======================
def test_the_four_unavailable_states_and_the_constant_map_near_theta_are_their_recipes(arrays):
    for row, quota, lo, hi in ((15, 0, 0.03, 0.40), (15, 1, 0.60, 1.00), (25, 0, 0.03, 0.40)):
        for index in range(5):
            c = G.candidate(M, row, quota, index, arrays); d = dict(c.draws); lv = c.arms[0].levels[0]
            assert lo <= d["c"] < hi and np.array_equal(lv.mu0, np.full((L, L), d["c"])) and dict(c.arms[0].comparison)["kind"] == "canonical"
            pop = G.population(lv, NOISY())                                  # a constant pre-noise map has a constant population map: a(c), not c
            assert float(pop.min()) == float(pop.max()) == float(Q.clipped_normal_mean(np.array([d["c"]]), np.array([TABLE[int(K.bins_of(np.array([d["c"]]))[0])]]))[0])
    assert G.candidate(M, 15, 0, 3, arrays).construction == "constant map" == G.candidate(M, 25, 0, 3, arrays).construction
    assert G.candidate(M, 15, 0, 3, arrays).draws != G.candidate(M, 25, 0, 3, arrays).draws         # rows 15 and 25 draw independently
    c = G.candidate(M, 15, 2, 0, arrays); d = dict(c.draws); lv = c.arms[0].levels[0]                 # empty region
    assert np.array_equal(lv.mu0, 0.03 + 0.05 * _z(G.canonical_array(arrays, d["terrain"], d["composition"]))) and float(lv.mu0.max()) == pytest.approx(0.08) and float(lv.mu0.max()) < 0.2
    cert = Q.certify_level(G.population(lv, ZERO()), _families(arrays, "TA"))
    assert not cert["informative"] and cert["cause"] == Q.CAUSE_NO_EDGE
    c = G.candidate(M, 15, 3, 0, arrays); d = dict(c.draws); arm = c.arms[0]; lv = arm.levels[0]      # constant index
    assert dict(arm.comparison) == {"kind": "constant index", "value": 0.8}
    cmp = G.comparison_arrays(arm, arrays)["constant index"]
    assert np.array_equal(cmp, np.full((L, L), 0.8)) and len(Q.CertifiedFamily(cmp)) == 0             # its family is empty
    assert np.array_equal(lv.mu0, d["c0"] + d["c1"] * _z(G.canonical_array(arrays, d["terrain"], d["composition"])))    # the map does not use the constant array
    cert = Q.certify_level(G.population(lv, ZERO()), {"constant index": Q.CertifiedFamily(cmp)})
    assert cert["indices"]["constant index"]["cause"] == Q.CAUSE_NO_CONTOUR and cert["informative"]   # the index is the only reason no record is available


# ======================= constructions: arms and flights =======================
def test_the_generic_sweep_and_the_three_arm_constructions(arrays):
    assert G.sweep_coefficients(1) == (0.03, 0.2) and G.sweep_coefficients(25) == pytest.approx((0.10, 0.6)) and G.sweep_coefficients(13) == pytest.approx((0.065, 0.4))
    steps = [G.sweep_coefficients(k + 1)[0] - G.sweep_coefficients(k)[0] for k in range(1, 25)]
    assert steps == pytest.approx([0.07 / 24] * 24) and [G.sweep_coefficients(k + 1)[1] - G.sweep_coefficients(k)[1] for k in range(1, 25)] == pytest.approx([0.4 / 24] * 24)
    for bad in (0, 26, 1.0, True): assert _refused(G.sweep_coefficients, bad)
    for row, shift, cs in ((16, (0, 0), 1.0), (17, (0, 0), 1.5), (18, (3, 0), 1.0)):
        c = G.candidate(M, row, 0, 1, arrays); d = dict(c.draws); arm = c.arms[0]
        z = _z(np.roll(G.canonical_array(arrays, d["terrain"], d["composition"]), shift[0], axis=0))
        assert len(c.arms) == 1 and [lv.level for lv in arm.levels] == list(range(1, 26)) and {lv.c_sigma for lv in arm.levels} == {cs}
        for lv in arm.levels:
            c0, c1 = G.sweep_coefficients(lv.level)
            assert np.array_equal(lv.mu0, c0 + c1 * z) and dict(lv.recipe)["translation"] == shift          # one transformation for the whole sweep
    c = G.candidate(M, 19, 0, 1, arrays); d = dict(c.draws); arm = c.arms[0]; j = d["j"]                    # low-information
    z = _z(G.canonical_array(arrays, d["terrain"], d["composition"]))
    for lv in arm.levels:
        if lv.level in (j, j + 1):
            c0, c1 = G.sweep_coefficients(lv.level); assert np.array_equal(lv.mu0, c0 + c1 * z)
        else:
            assert np.array_equal(lv.mu0, 0.03 + 0.05 * z) and float(lv.mu0.max()) < 0.2
    assert 1 <= j <= 24 and len(arm.levels) == 25
    assert {dict(G.candidate(M, 19, 0, i, arrays).draws)["j"] for i in range(60)} >= {1, 24}                # both ends of {1, …, 24} are reached


def test_at_zero_noise_the_arm_constructions_have_the_level_truths_of_appendix_a10(arrays):
    Z0 = ZERO()
    c = G.candidate(M, 16, 0, 1, arrays); d = dict(c.draws)
    for k in (1, 25): assert _delta(G.population(c.arms[0].levels[k - 1], Z0), _families(arrays, d["terrain"]))[d["composition"]] == 0.0
    c = G.candidate(M, 18, 0, 1, arrays); d = dict(c.draws)
    for k in (1, 25): assert _delta(G.population(c.arms[0].levels[k - 1], Z0), _families(arrays, d["terrain"]))[d["composition"]] == pytest.approx(3.0, abs=1e-9)
    c = G.candidate(M, 19, 0, 1, arrays); d = dict(c.draws); informative = []
    for lv in c.arms[0].levels:
        if lv.level in (d["j"], d["j"] + 1):
            cert = Q.certify_level(G.population(lv, Z0), _families(arrays, d["terrain"]))
            assert cert["informative"] and cert["indices"][d["composition"]]["delta"] == 0.0; informative.append(lv.level)
        else:
            assert not bool((Q.population_region(G.population(lv, Z0))[0]).any())                           # no cell reaches θ: no edge
    assert informative == [d["j"], d["j"] + 1]                               # exactly two informative levels


def test_the_flight_constructions_b_and_d(arrays):
    for row in (20, 21):
        c = G.candidate(M, row, 0, 2, arrays); d = dict(c.draws)
        assert [dict(a.comparison)["terrain"] for a in c.arms] == ["TA", "TB", "TC", "TD-1-2", "TD-1-4", "TD-4-2", "TD-4-4"] and [a.slot for a in c.arms] == list(range(7))
        assert {dict(a.comparison)["composition"] for a in c.arms} == {d["composition"]}                    # one composition for the whole flight
        for a in c.arms:
            shift = (3, 0) if row == 21 and a.slot == d["slot"] else (0, 0)
            om = G.canonical_array(arrays, dict(a.comparison)["terrain"], d["composition"])
            assert len(a.levels) == 25 and all(dict(lv.recipe)["translation"] == shift for lv in a.levels)
            assert np.array_equal(a.levels[12].mu0, G.sweep_coefficients(13)[0] + G.sweep_coefficients(13)[1] * _z(np.roll(om, shift[0], axis=0)))
        assert ("slot" in d) == (row == 21)
    assert {dict(G.candidate(M, 21, 0, i, arrays).draws)["slot"] for i in range(80)} == set(range(7))       # the adverse slot is drawn from all seven
    zp, zh = _z(G.canonical_array(arrays, "TB", "P")), _z(G.canonical_array(arrays, "TB", "H"))
    own = {"P": zp, "H": zh}
    c = G.candidate(M, 24, 0, 0, arrays)                                     # own-generated: each arm its own TB array
    assert c.draws == () and [(dict(a.comparison)["terrain"], dict(a.comparison)["composition"], a.slot) for a in c.arms] == [("TB", "P", 0), ("TB", "H", 1)]
    for a in c.arms:
        for lv in a.levels:
            c0, c1 = G.sweep_coefficients(lv.level); assert np.array_equal(lv.mu0, c0 + c1 * own[dict(a.comparison)["composition"]])
    gs = set()
    for index in range(6):                                                   # one index: both arms are sweeps of G's TB array
        c = G.candidate(M, 22, 0, index, arrays); g = ("P", "H")[dict(c.draws)["G"]]; gs.add(g)
        assert [dict(a.comparison)["composition"] for a in c.arms] == ["P", "H"]
        for a in c.arms:
            for lv in a.levels:
                c0, c1 = G.sweep_coefficients(lv.level); assert np.array_equal(lv.mu0, c0 + c1 * own[g])
    assert gs == {"P", "H"}
    arms_seen = set()
    for index in range(8):                                                   # one rival level: one level of one arm takes the other composition's array
        c = G.candidate(M, 23, 0, index, arrays); d = dict(c.draws); arms_seen.add(d["arm"])
        for a in c.arms:
            comp = dict(a.comparison)["composition"]; other = "H" if comp == "P" else "P"
            for lv in a.levels:
                c0, c1 = G.sweep_coefficients(lv.level)
                src = own[other] if (a.slot == d["arm"] and lv.level == d["level"]) else own[comp]
                assert np.array_equal(lv.mu0, c0 + c1 * src), (index, a.slot, lv.level)
    assert arms_seen == {0, 1}


# ======================= the handoff, the near-θ report and provenance =======================
def test_one_sample_object_goes_to_the_certifier_and_to_the_evaluator_unchanged(arrays):
    cal = NOISY()
    c = G.candidate(M, 6, 0, 0, arrays); arm = c.arms[0]; lv = arm.levels[0]
    maps = G.sample(lv, cal)
    before = hashlib.sha256(maps.tobytes()).hexdigest()
    with pytest.raises(ValueError): maps[0, 0, 0] = 0.5                      # the write flag is off: nothing can change it in place
    with pytest.raises(ValueError): maps += 0.0
    geo = Q.continuous_sample_geometry(maps)                                 # the certifier's region of this sample
    rec = E.evaluate_level_continuous(maps, E.index_families(arrays, dict(arm.comparison)["terrain"]), lv.evaluator_key)     # the evaluator, on the same object
    assert hashlib.sha256(maps.tobytes()).hexdigest() == before and not maps.flags.writeable
    assert rec["representation"] == "continuous occupancies" and rec["stream_key"] == list(lv.evaluator_key) and rec["declared_stream"] is True
    # the two separately written regions of the observed map agree on this generated sample: cells and bonds
    mask, _ = E.occupied_region_continuous(maps, np.ones(S, dtype=np.int64))
    assert int(mask.sum()) == geo["region_cells"] and Q.count_bonds(mask) == geo["bonds"]
    assert rec["point"]["region_cells"] == geo["region_cells"] and rec["point"]["bonds"] == geo["bonds"]
    with pytest.raises(E.F9EvaluatorError): E.evaluate_level(maps, E.index_families(arrays, "TA"), lv.evaluator_key)     # the integer entry does not take it
    nt = G.near_theta(lv, cal, maps)
    assert nt == {"population": int(Q.population_region(G.population(lv, cal))[1]), "sample": geo["cells_within_1e-9_of_theta"]}


def test_the_near_theta_report_counts_cells_on_the_population_map_and_on_the_sample(arrays):
    lv = G.candidate(M, 25, 0, 0, arrays).arms[0].levels[0]
    at_theta = G.Level(0, np.full((L, L), 0.2), 1.0, (), lv.noise_key, lv.evaluator_key)
    assert G.near_theta(at_theta, ZERO(), G.sample(at_theta, ZERO())) == {"population": N, "sample": N}      # a flat map at θ: every cell is within 1e-9
    off = G.Level(0, np.full((L, L), 0.2 + 1e-6), 1.0, (), lv.noise_key, lv.evaluator_key)
    assert G.near_theta(off, ZERO(), G.sample(off, ZERO())) == {"population": 0, "sample": 0}
    noisy = G.near_theta(at_theta, NOISY(), G.sample(at_theta, NOISY()))     # with noise the population map is still flat (a(c) at every cell); the sample is not
    assert noisy["population"] == N and 0 <= noisy["sample"] < N // 2       # the two counts are taken on different arrays
    assert set(noisy) == {"population", "sample"} and all(type(v) is int for v in noisy.values())           # a count; nothing here accepts or removes a case


def test_a_case_carries_the_identities_of_what_made_it(arrays):
    cal = NOISY()
    c = G.candidate(M, 21, 0, 4, arrays)
    p = G.provenance(c, cal, arrays)
    assert (p["master"], p["row"], p["quota"], p["candidate"], p["unit"], p["construction"]) == (M, 21, 0, 4, "flight", "B one adverse") and p["draws"] == [list(x) for x in c.draws]
    assert p["evaluator_declaration_sha256"] == "79e93ccade624ec473c7c60225183458e0ed168e13c4e23fb7dbaa6ed2d2fef7"
    assert p["evaluator_continuous_declaration_sha256"] == "6fa7438003bc571898e231bef707fc8e452d2be91e847625efc94ef1f0a35bc1"
    assert p["certifier_declaration_sha256"] == "a46333aa7e08e2f226a01c128892c55100992fd6e15348af6fb4825955e77825"
    assert p["generator_declaration_sha256"] == G.GENERATOR_DECLARATION_SHA256_LITERAL and p["calibration_declaration_sha256"] == K.CALIBRATION_DECLARATION_SHA256_LITERAL
    assert p["calibration_record_sha256"] == cal["record_sha256"] and p["calibration_origin"] == "synthetic"
    # the evaluator's SOURCE identity is carried beside its declaration digests: the source as placed with the continuous entry
    assert p["source_sha256"]["evaluator"] == PLACED["f9/evaluator.py"] == _sha_lf(os.path.join(PKG, "f9", "evaluator.py"))
    assert p["source_sha256"]["certification"] == PLACED["f9/certification.py"]
    assert p["source_sha256"]["generators"] == _sha_lf(os.path.join(PKG, "f9", "generators.py")) and p["source_sha256"]["calibration"] == _sha_lf(os.path.join(PKG, "f9", "calibration.py"))
    assert _refused(G.source_identity, "config") and _refused(G.source_identity, "../config")
    assert len(p["comparison_arrays"]) == 7 and p["comparison_arrays"][1] == [1, {comp: hashlib.sha256(G.canonical_array(arrays, "TB", comp).astype("<f8").tobytes()).hexdigest() for comp in ("P", "H")}]
    assert p["comparison_arrays"][0][1]["P"] == p["comparison_arrays"][0][1]["H"]                           # a same-family terrain: one array under both names
    assert p["comparison_arrays"][1][1]["P"] != p["comparison_arrays"][1][1]["H"]
    s = G.provenance(G.candidate(M, 9, 0, 0, arrays), cal, arrays)
    assert list(s["comparison_arrays"][0][1]) == ["strip"] and _refused(G.provenance, c, dict(cal, ell_c=9.0), arrays)


# ======================= nothing placed is touched =======================
PLACED = {  # LF identities at 3c43281 (main after the M3C placement)
    "f9/__init__.py": "7bc7272e9c9226abced656ecda88f05f843565ffce52f2ad0730d227c5ed914e",
    "f9/certification.py": "6a09ccb4cf80391740198dc371537186f3d0289c90bd35338099164c552843a4",
    "f9/closure.py": "7c20206595b7a518a149fa170a9c9f8b1e28bbfd395582b7859c72b2bfc9aef9",
    "f9/config.py": "5295fef5e21e8350a41d5a57d11f8589272714dc75a179a282043f989f6bf6bb",
    "f9/dynamics.py": "34bc6843c9a354746a2cccd4f32c7422456aff9acc17b1cb6df1b48a21d1f82e",
    "f9/evaluator.py": "b85bc135ec2455a0b3620b240832cfe7488403584e36d6266bbdba4ef62d1720",
    "f9/evaluator_reports.py": "9c60717553a8419fd248f587845499792e79c73b97f5728f662ab1ca58521606",
    "f9/family.py": "ca24373856eab9079055ed15878a14bf229657b19ae087e25ee9fca374684bd1",
    "f9/fidelity_reports.py": "0de2f2d00e2e481b395ce0d94d4127ba1f20cbbb0187e7aeeca93bc1516e183a",
    "f9/geometry.py": "122a0f74b52f6714438f02904a136b8e4802fdddce84bb2c69215d6d2d3a7971",
    "f9/identities.py": "0da42ae7baf70084cb072b1d28a0415816588a1f357a9b13ef9f5bca7153d577",
    "f9/outcomes.py": "fac54ebd8de0953ce3c87d362b5a2263919af43d44eea85599f22ae73c1898d1",
    "f9/reports.py": "f42f93c586288ee14ee11dfe8e2430e544e81529a2eaba17e73b0bf4345a92de",
    "f9/spectral.py": "b49d04345f3634435bcd670a227357ef7c014740d913b7337fdacf1e61203df3",
    "f9/streams.py": "5e6bb8afad20530d06a91f2cf6d0c937ac22aa004b207c0c14ce4f00d0981b06",
    "f9/t0.py": "a2ce76e8b3e8c5b9319414f5fdfdcf7d3341a69b05f38240ef5bc3320f63a472",
    "f9/terrain.py": "b8328f8acf51e7da67ae5674796c003914ecc6d07ed00c9dc3ad90607af381f9",
}
UNTOUCHED = "c80d494aea4e5e452b4a96536f0bc68515918e4ac8c7f37e84d66bad7c7a3289"   # root, e1, f8, gates: the digest test_f9_m1.py holds


def _sha_lf(path):
    with open(path, "rb") as fh: return hashlib.sha256(fh.read().replace(b"\r\n", b"\n")).hexdigest()


def test_everything_placed_before_q2_is_byte_unchanged_and_reaches_neither_new_module():
    for rel, want in PLACED.items():
        path = os.path.join(PKG, *rel.split("/"))
        assert _sha_lf(path) == want, rel
        src = open(path, encoding="utf-8").read()
        assert "generators" not in src and "import calibration" not in src and "from .calibration" not in src, rel    # no placed module, the evaluator and the certifier least of all, reaches the generators
    # Subset form: the folder holds these and the two new modules, and is not required to hold nothing else.
    assert {r.split("/")[1] for r in PLACED} | {"calibration.py", "generators.py"} <= {fn for fn in os.listdir(os.path.join(PKG, "f9")) if fn.endswith(".py")}
    h = hashlib.sha256()
    for sub in ("", "e1", "f8", "gates"):
        d = os.path.join(PKG, sub)
        for fn in sorted(os.listdir(d)):
            if fn.endswith(".py"): h.update((sub + "/" + fn if sub else fn).encode()); h.update(bytes.fromhex(_sha_lf(os.path.join(d, fn))))
    assert h.hexdigest() == UNTOUCHED
