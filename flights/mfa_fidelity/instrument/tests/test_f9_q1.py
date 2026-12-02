"""tests/test_f9_q1.py — Flight 9 qualification, module Q1: the certified truth of contract §6.0 and the reference
state of §6.2 row 15 (`f9/certification.py`).

No lattice run is made and no run record is read. Every map is constructed here. The certifier is checked three ways:
against values the frozen contract states for its fixtures (Appendix A.10; §6.1 classes 16 and 21); against slow
code written in this file from the contract's sentences (distances by a double loop over bond midpoints as floats,
numpy's quantile); and for agreement with the placed evaluator's unpruned path, which the certifier does not import."""
import hashlib
import json
import math
import os

import numpy as np
import pytest

from mfa_instrument.f9 import certification as K
from mfa_instrument.f9 import config as C
from mfa_instrument.f9 import evaluator as E
from mfa_instrument.f9 import geometry as G
from mfa_instrument.f9 import identities as I
from mfa_instrument.f9 import outcomes as O

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.join(HERE, "..", "mfa_instrument")
L, N, S, TAIL = C.F9_GRID, C.F9_N_CELLS, C.F9_N_SEEDS, C.F9_TAIL_TICKS
RNG = lambda *k: np.random.Generator(np.random.PCG64(np.random.SeedSequence([9, 1, 1] + list(k))))
X, Y = np.meshgrid(np.arange(L), np.arange(L), indexing="ij")              # cell (i, j): x = i, y = j


def _refused(fn, *a, **k):
    try: fn(*a, **k)
    except C.F9ConfigError: return True
    return False


@pytest.fixture(scope="module")
def arrays(tmp_path_factory):
    d = str(tmp_path_factory.mktemp("f9_identities_q1"))
    I.write_bundle(d)
    rec, arr = I.load_bundle(d)
    return {t: E.index_families(arr, t) for t in ("TA", "TB", "TC", "TD-1-2")}


def _blobs(rng, n=6):
    """A random region of a few discs and a hole (constructed)."""
    m = np.zeros((L, L), dtype=bool)
    for _ in range(n):
        cx, cy, r = rng.integers(0, L), rng.integers(0, L), rng.integers(3, 14)
        dx = np.minimum(np.abs(X - cx), L - np.abs(X - cx)); dy = np.minimum(np.abs(Y - cy), L - np.abs(Y - cy))
        m |= dx * dx + dy * dy <= r * r
    cx, cy = rng.integers(0, L), rng.integers(0, L)
    m[((X - cx) % L < 3) & ((Y - cy) % L < 3)] = False                         # a 3 × 3 hole, somewhere
    return m


def _full(mask):
    """An exact population map whose region at θ is `mask` grown by one cell in the 8-neighbourhood (occupancy 1 on mask)."""
    return K.IntegerMap(mask.astype(np.int64) * 1000, 1000)


# ======================= declaration and vocabulary =======================
def test_declaration_registered_values_and_independence():
    assert K.verify_certification_declaration() == K.CERTIFICATION_DECLARATION_SHA256_LITERAL == C.frozen_digest(K.CERTIFICATION_DECLARATION)
    assert (K.THETA, K.EPSILON, K.M_BONDS, K.QUANTILE, K.N_RESAMPLES, K.INVALID_MAX, K.SUPPORT_MIN) == (0.2, 2.0, 40, (19, 20), 1000, 50, 950)
    assert (K.EPSILON, K.QUANTILE, K.N_RESAMPLES) == (E.EPSILON, E.QUANTILE, E.N_RESAMPLES)       # the evaluator's, held here as this module's own
    assert K.BANDS == (("0", 0.0, True, 0.5, True), ("1.0", 0.9, True, 1.1, True), ("between 1 and 2", 1.1, False, 1.9, False),
                       ("2.0", 1.9, True, 2.0, True), ("between 2 and 3", 2.0, False, 2.9, False), ("3.0", 2.9, True, 3.5, True))
    # the contract's labels (§7), equal to the placed outcome module's
    assert (K.CAUSE_NO_CONTOUR, K.CAUSE_NO_EDGE, K.CAUSE_UNDER_RESOLVED, K.CAUSE_UNSTABLE, K.CAUSE_FINITE_RESOLUTION) == \
        (O.CAUSE_NO_CONTOUR, O.CAUSE_NO_EDGE, O.CAUSE_UNDER_RESOLVED, O.CAUSE_UNSTABLE, O.CAUSE_FINITE_RESOLUTION)
    assert K.KIND == "qualification apparatus; never scored" and issubclass(K.F9CertificationError, C.F9ConfigError)
    src = open(os.path.join(PKG, "f9", "certification.py"), encoding="utf-8").read()
    imports = [ln.strip() for ln in src.splitlines() if ln.startswith(("from ", "import "))]
    assert imports == ["from __future__ import annotations", "import math", "from typing import Dict, List, NamedTuple, Optional, Tuple, Union", "import numpy as np",
                       "from . import config as C", "from . import family as F", "from . import geometry as G", "from . import terrain as T",
                       "from .config import F9ConfigError"]
    assert not any("evaluator" in ln or "outcomes" in ln or "reports" in ln for ln in imports)                # option B: the evaluator is not imported
    code = src.split('"""', 2)[2]                                               # after the module docstring
    for word in ("E.", "O.", "admissible", "evaluator_reports", "open(", "default_rng", "Generator", "random"): assert word not in code, word


def test_bands_at_their_endpoints():
    up = lambda v: float(np.nextafter(v, 9.0)); dn = lambda v: float(np.nextafter(v, -9.0))
    table = {0.0: "0", 0.5: "0", up(0.5): None, 0.7: None, dn(0.9): None, 0.9: "1.0", 1.0: "1.0", 1.1: "1.0", up(1.1): "between 1 and 2", 1.5: "between 1 and 2",
             dn(1.9): "between 1 and 2", 1.9: "2.0", 2.0: "2.0", up(2.0): "between 2 and 3", dn(2.9): "between 2 and 3", 2.9: "3.0", 3.0: "3.0", 3.5: "3.0",
             up(3.5): None, 19.506: None}
    for v, want in table.items(): assert K.band(v) == want, v
    for bad in (-0.1, float("nan"), float("inf"), 1, None, np.float64(1.0)): assert _refused(K.band, bad)
    # a decision at ε and a band are different things: 2.0 is within ε and in "2.0"; the next float is neither
    assert 2.0 <= K.EPSILON < up(2.0)


# ======================= the generator's population mean =======================
def test_clipped_normal_mean():
    one = lambda m, s: float(K.clipped_normal_mean(np.array([m]), np.array([s]))[0])
    assert round(one(0.03, 0.10), 4) == 0.0567                                 # the contract's worked value (§6.2)
    assert one(0.37, 0.0) == 0.37 and one(0.0, 0.0) == 0.0 and one(1.0, 0.0) == 1.0
    x = np.linspace(-12.0, 13.0, 2_500_001)                                    # the mean by numerical integration of clip(x) against the density
    for m, s in ((0.03, 0.10), (0.2, 0.05), (0.5, 0.3), (0.9, 0.2), (0.0, 0.1), (1.0, 0.25), (0.14, 0.31), (0.6, 2.0), (0.3, 1e-3)):
        z = m + s * x
        dens = np.exp(-0.5 * x * x) / math.sqrt(2 * math.pi)
        want = float(np.sum(np.clip(z, 0.0, 1.0) * dens) * (x[1] - x[0]))
        assert abs(one(m, s) - want) < 2e-7, (m, s, one(m, s), want)
        assert abs(one(m, s) + one(1.0 - m, s) - 1.0) < 1e-12                  # the clip is symmetric about ½
    assert one(0.03, 0.10) > 0.03 and one(0.97, 0.10) < 0.97 and abs(one(0.5, 0.4) - 0.5) < 1e-15
    g = RNG(1)
    m = g.uniform(0.0, 1.0, size=(L, L)); s = g.uniform(0.0, 0.4, size=(L, L)); s[:5] = 0.0
    out = K.clipped_normal_mean(m, s)
    assert out.shape == (L, L) and out.dtype == np.float64 and np.array_equal(out[:5], m[:5]) and out[7, 9] == one(float(m[7, 9]), float(s[7, 9]))
    draws = np.clip(0.2 + 0.25 * RNG(2).standard_normal(2_000_000), 0.0, 1.0).mean()
    assert abs(one(0.2, 0.25) - draws) < 6e-4                                   # against simulated draws
    for bad in ((np.array([1.1]), np.array([0.1])), (np.array([-0.1]), np.array([0.1])), (np.array([0.5]), np.array([-0.1])),
                (np.array([np.nan]), np.array([0.1])), (np.array([0.5, 0.5]), np.array([0.1]))): assert _refused(K.clipped_normal_mean, *bad)


# ======================= steps 1 to 4 =======================
def test_box_sum_is_the_declared_accumulation():
    g = RNG(3)
    f = g.uniform(0.0, 1.0, size=(L, L)); n = g.integers(0, 1001, size=(L, L))
    assert np.array_equal(K.box_sum(f), E.box_sum(f)) and np.array_equal(K.box_sum(n), E.box_sum(n))      # the same floats, bit for bit, in this process
    slow = np.zeros((L, L))
    for i in range(L):
        for j in range(L): slow[i, j] = sum(f[(i + a) % L, (j + b) % L] for a in (-1, 0, 1) for b in (-1, 0, 1))
    assert np.max(np.abs(K.box_sum(f) - slow)) < 1e-14


def test_the_region_of_a_population_map():
    # exact maps: a tie at θ is in the region. 3×3 sum of total/units = 1.8 exactly when the nine totals sum to 1,800 of 1,000.
    tot = np.zeros((L, L), dtype=np.int64); tot[40:43, 40:43] = 200            # the centre cell's 3×3 sum is 1,800: mean exactly 0.2
    mask, near = K.population_region(K.IntegerMap(tot, 1000))
    assert mask[41, 41] and int(mask.sum()) == 1 and near == 0
    tot[41, 41] = 199
    assert int(K.population_region(K.IntegerMap(tot, 1000))[0].sum()) == 0     # one unit below the tie: out
    # float maps: no tolerance; the declared accumulation decides (declaration 2)
    at = K.population_region(np.full((L, L), 0.2))
    assert float((K.box_sum(np.full((L, L), 0.2)) / 9.0)[0, 0]) == 0.19999999999999998 and int(at[0].sum()) == 0 and at[1] == N
    up = float(np.nextafter(0.2, 1.0))
    assert float((K.box_sum(np.full((L, L), up)) / 9.0)[0, 0]) == 0.2 and int(K.population_region(np.full((L, L), up))[0].sum()) == N
    g = RNG(4)
    p = g.uniform(0.0, 0.45, size=(L, L))
    assert np.array_equal(K.population_region(p)[0], E.box_sum(p) / 9.0 >= 0.2) and K.population_region(p)[1] == 0
    # an exact map and the float map of the same occupancies agree away from ties
    c = g.integers(0, 451, size=(L, L))
    off_tie = K.box_sum(c) != 1800                                             # at an exact tie the float sum's rounding decides (declaration 2)
    assert np.array_equal(K.population_region(K.IntegerMap(c, 1000))[0][off_tie], K.population_region(c / 1000.0)[0][off_tie]) and int(off_tie.sum()) > N - 200
    for bad in (p.astype(np.float32), p[:50], p + 1.0, -p, np.where(X == 0, np.nan, p), K.IntegerMap(c, 0), K.IntegerMap(c, 400), K.IntegerMap(-c, 1000),
                K.IntegerMap(c.astype(np.float64), 1000), K.IntegerMap(c, 1000.0), K.IntegerMap(c[:50], 1000), K.IntegerMap(c, 2 ** 60), None):
        assert _refused(K.population_region, bad)


def test_bond_count_and_step_four():
    g = RNG(5)
    for mask in [_blobs(g) for _ in range(12)] + [np.zeros((L, L), dtype=bool), np.ones((L, L), dtype=bool), (X + Y) % 2 == 0, X < 1, (X == 3) & (Y == 3)]:
        assert K.count_bonds(mask) == G.edge(mask).n_bonds
        b = K.Bonds(mask)
        assert b.n == K.count_bonds(mask) and sum(b.sizes) == b.n and b.sizes == [int(k) for k in G.edge(mask).component_sizes()]
        assert np.array_equal(b.xy / 2.0, G.edge(mask).points) and (b.n == 0 or (int(b.xy.min()) >= 0 and int(b.xy.max()) < 2 * L))
    assert K.count_bonds((X == 3) & (Y == 3)) == 4 and K.count_bonds(X < 1) == 2 * L and K.count_bonds((X + Y) % 2 == 0) == 2 * N
    st = K.step4_state
    assert st(0, 0) == st(N, 0) == "no edge at θ"
    assert st(100, 40) is None and st(N - 100, 40) is None and st(5000, 4000) is None
    assert st(99, 40) == st(N - 99, 40) == st(100, 39) == st(19, 40) == st(1, 4) == "under-resolved"       # a 1×19 strip: 40 bonds and 19 cells
    for bad in ((0, 4), (N, 2), (-1, 0), (N + 1, 0), (100, -1), (100.0, 40), (100, 40.0)): assert _refused(st, *bad)
    assert _refused(K.count_bonds, np.zeros((L, L))) and _refused(K.count_bonds, np.zeros((L, L - 1), dtype=bool))


# ======================= distances, the quantile, S =======================
def test_quantile_by_the_declared_rule():
    g = RNG(6)
    for n in (1, 2, 3, 19, 20, 21, 40, 41, 100, 768, 3900):
        x = g.uniform(0.0, 30.0, size=n)
        xs = np.sort(x)
        k, r = divmod(19 * (n - 1), 20)
        assert K.quantile_95(x) == (xs[k] if r == 0 else xs[k] + (xs[k + 1] - xs[k]) * (r / 20))
        assert abs(K.quantile_95(x) - float(np.quantile(x, 0.95))) < 1e-12 and K.quantile_95(x) == E.q95(xs)
    assert K.quantile_95(np.arange(21.0)) == 19.0 and K.quantile_95(np.array([0.0, 20.0])) == 19.0 and _refused(K.quantile_95, np.array([]))


def _slow_nearest(pa, pb):
    out = []
    for x, y in pa:
        best = math.inf
        for u, v in pb:
            dx = abs(x - u); dy = abs(y - v)
            dx = min(dx, L - dx); dy = min(dy, L - dy)
            best = min(best, math.hypot(dx, dy))
        out.append(best)
    return np.array(out)


def test_nearest_distances_against_a_double_loop(monkeypatch):
    g = RNG(7)
    for trial in range(4):
        ma, mb = _blobs(g, 3), _blobs(g, 3)
        a, b = K.Bonds(ma), K.Bonds(mb)
        da, db = K.nearest_distances(a, b)
        sa, sb = _slow_nearest(G.edge(ma).points, G.edge(mb).points), _slow_nearest(G.edge(mb).points, G.edge(ma).points)
        assert np.max(np.abs(da - sa)) < 1e-12 and np.max(np.abs(db - sb)) < 1e-12
        rb, ra = K.nearest_distances(b, a)
        assert np.array_equal(ra, da) and np.array_equal(rb, db)
        monkeypatch.setattr(K, "PAIR_CHUNK", 997)                              # the chunk is memory only
        ca, cb = K.nearest_distances(a, b)
        monkeypatch.undo()
        assert np.array_equal(ca, da) and np.array_equal(cb, db)
    seam, far = K.Bonds((X == 0) & (Y < 50)), K.Bonds((X == L - 3) & (Y < 50))  # across the periodic seam: 3 cells, not 97
    assert float(K.nearest_distances(seam, far)[0].min()) == 2.0 and float(K.nearest_distances(seam, far)[0].max()) <= 3.2
    assert _refused(K.nearest_distances, K.Bonds(np.zeros((L, L), dtype=bool)), seam)


def test_S_and_its_terms_agree_with_the_placed_evaluator_and_with_slow_code():
    g = RNG(8)
    for trial in range(25):
        ma, mb = _blobs(g, int(g.integers(1, 7))), _blobs(g, int(g.integers(1, 7)))
        s = K.joint_discrepancy(K.Bonds(ma), K.Bonds(mb))
        ea, eb = G.edge(ma), G.edge(mb)
        e = E.joint_discrepancy(E._Traced(ea), E._Traced(eb))
        assert (s["S"], s["global_a"], s["global_b"]) == (e["S"], e["global_E"], e["global_C"])
        assert s["components_a"] == [(int(n), float(v)) for n, v in e["components_E"]] and s["components_b"] == [(int(n), float(v)) for n, v in e["components_C"]]
        if trial < 3:                                                          # and with slow code written from §5.5 step 6
            da, db = _slow_nearest(ea.points, eb.points), _slow_nearest(eb.points, ea.points)
            terms = [np.quantile(da, 0.95), np.quantile(db, 0.95)]
            terms += [np.quantile(da[ea.component == k], 0.95) for k, n in enumerate(ea.component_sizes()) if n >= 40]
            terms += [np.quantile(db[eb.component == k], 0.95) for k, n in enumerate(eb.component_sizes()) if n >= 40]
            assert abs(s["S"] - max(terms)) < 1e-12 and len(terms) == 2 + len(s["components_a"]) + len(s["components_b"])
        assert s["S"] == max([s["global_a"], s["global_b"]] + [v for _, v in s["components_a"] + s["components_b"]])
    same = K.joint_discrepancy(K.Bonds(ma), K.Bonds(ma))
    assert same["S"] == 0.0


def test_l2s_displaced_loop_of_class_21():
    """§6.1 class 21: predicted {a(y) ≤ x < 60}, observed {a(y) ≤ x < 70}, a(y) = 2 for even y and 40 for odd y:
    components of 3,900 and 100 bonds on each side; the 100-bond term is 10."""
    a = np.where(Y % 2 == 0, 2, 40)
    pred, obs = K.Bonds((X >= a) & (X < 60)), K.Bonds((X >= a) & (X < 70))
    assert sorted(pred.sizes) == [100, 3900] and sorted(obs.sizes) == [100, 3900]
    s = K.joint_discrepancy(obs, pred)
    assert dict((n, v) for n, v in s["components_a"])[100] == 10.0 and dict((n, v) for n, v in s["components_b"])[100] == 10.0
    assert s["S"] == 10.0 and s["global_a"] < 2.0 and s["global_b"] < 2.0     # the component term alone carries it


# ======================= the contract's strip fixture (Appendix A.10; §6.1 class 16) =======================
def _strip(b, present):
    strips = (X % 20) < 5
    island = (X >= 8) & (X < 17) & (Y >= 20) & (Y < 20 + b)                    # g = 0, y0 = 20: 9 cells wide, b tall
    omega = (strips | island).astype(np.float64)
    occupied = strips | island if present else strips
    return omega, K.IntegerMap(np.where(occupied, 300, 100).astype(np.int64), 1000)


def test_the_strip_fixture_gives_the_contracts_certified_values():
    for b, bonds, absent_S, present_S in ((10, 38, 0.0, 0.0), (11, 40, 6.569, 0.707), (12, 42, 6.519, 0.707)):
        omega, absent = _strip(b, False); _, present = _strip(b, True)
        fam = K.CertifiedFamily(omega)
        assert len(fam) == 1 and sorted(fam.bonds(0).sizes) == sorted([100] * 10 + [bonds]) and fam.label(0) is None
        assert abs(bonds / fam.bonds(0).n - {38: 0.0366, 40: 0.0385, 42: 0.0403}[bonds]) < 5e-5        # 3.66%, 3.85%, 4.03% of the perimeter
        a = K.certify_level(absent, {"F": fam})["indices"]["F"]
        p = K.certify_level(present, {"F": fam})["indices"]["F"]
        assert round(a["delta"], 3) == absent_S and round(p["delta"], 3) == present_S
        assert a["global_map"] == 0.0 and a["global_contour"] == 0.0           # both global terms 0 with the island absent
        island_terms = [v for n, v in a["components_contour"] if n == bonds]
        if bonds == 38:                                                        # under m: not checked as a component; compatible
            assert island_terms == [] and a["within_epsilon"] and a["band"] == "0" and len(a["components_contour"]) == 10
        else:                                                                  # adverse through the component term alone
            assert island_terms == [a["delta"]] and not a["within_epsilon"] and a["band"] is None
        assert p["within_epsilon"] and (p["band"] is None if present_S == 0.707 else p["band"] == "0")
    # the estimator removes the island's four corner cells (b = 11): 99 − 4 island cells are in the region
    region, _ = K.population_region(_strip(11, True)[1])
    isl = (X >= 8) & (X < 17) & (Y >= 20) & (Y < 31)
    assert int((region & isl).sum()) == 95 and int((region & ~isl & ~((X % 20) < 5)).sum()) == 0


# ======================= the minimum over the family =======================
def test_translations_and_agreement_with_the_unpruned_evaluator(arrays):
    """Certified Δ* on registered families: an untranslated map is at 0 or near it, a map translated d cells along an
    axis is at d (§6.1 class 8), and the placed evaluator's unpruned fit gives the same Δ and the same level."""
    for terrain, y, shifts in (("TA", "P", (0, 1, 3)), ("TB", "H", (0, 1, 2, 3)), ("TC", "H", (0, 2)), ("TD-1-2", "P", (0, 1))):
        ef = arrays[terrain][y]
        om = ef.family.omega
        fam = K.CertifiedFamily(om, terrain, y)
        z = (om - om.min()) / (om.max() - om.min())
        for d in shifts:
            mu = 0.06 + 0.40 * np.roll(z, d, axis=0)                           # h(z) of §6.1, translated d cells along axis 0
            c = K.certify_level(mu, {y: fam})
            i = c["indices"][y]
            f = E.fit(E._Traced(G.edge(K.population_region(mu)[0])), ef, brute=True)
            f_min = f["delta"] if f["within"] else f["least_S_examined"]       # unpruned: the least S examined is the family minimum
            assert c["informative"] and i["state"] == "certified" and (i["delta"], i["level_index"]) == (f_min, f["level_index"]), (terrain, d)
            assert i["within_epsilon"] == bool(f["within"]) and i["label"] == ef.label(i["level_index"]) and i["level"] == float(ef.levels[i["level_index"]])
            assert i["examined"] == i["family_size"] == len(ef) and i["delta"] == max([i["global_map"], i["global_contour"]] + [v for _, v in i["components_map"] + i["components_contour"]])
            if terrain == "TB": assert abs(i["delta"] - d) < 1e-12 and i["band"] == {0: "0", 1: "1.0", 2: "2.0", 3: "3.0"}[d]      # straight contours: exactly d
    json.dumps(c)


def test_a_tie_keeps_the_lowest_level_and_every_contour_is_examined():
    omega = np.zeros((L, L)); omega[8:52, :] = 1.0; omega[12:48, :] = 2.0       # contours [8, 52) and [12, 48)
    fam = K.CertifiedFamily(omega)
    block = np.zeros((L, L), dtype=bool); block[11:49, :] = True               # the estimator grows it by one row each side: [10, 50)
    c = K.certify_level(_full(block), {"Y": fam})
    i = c["indices"]["Y"]
    assert (c["region_cells"], c["bonds"]) == (40 * L, 2 * L) and (i["delta"], i["level_index"], i["level"], i["examined"]) == (2.0, 0, 1.0, 2) and i["within_epsilon"]
    assert K.joint_discrepancy(K.Bonds(K.population_region(_full(block))[0]), fam.bonds(1))["S"] == 2.0     # the other contour ties
    ef = E.IndexFamily(omega, "TA", "P")
    f = E.fit(E._Traced(G.edge(K.population_region(_full(block))[0])), ef, brute=True)
    assert (f["delta"], f["level_index"]) == (2.0, 0)
    # the minimum is not the first contour, nor the nearest in level: three contours, the map on the last
    om3 = np.zeros((L, L)); om3[5:95, :] = 1.0; om3[20:80, :] = 2.0; om3[40:60, :] = 3.0
    blk = np.zeros((L, L), dtype=bool); blk[41:59, :] = True
    j = K.certify_level(_full(blk), {"Y": K.CertifiedFamily(om3)})["indices"]["Y"]
    assert (j["delta"], j["level_index"], j["band"]) == (0.0, 2, "0")


def test_states_by_the_order_of_section_7(arrays):
    fam = K.CertifiedFamily(arrays["TA"]["P"].family.omega, "TA", "P")
    constant = K.CertifiedFamily(np.full((L, L), 0.8))                         # T0's bases: an empty family
    assert len(constant) == 0
    informative = np.zeros((L, L), dtype=bool); informative[20:60, :] = True
    small = np.zeros((L, L), dtype=bool); small[10:16, 10:16] = True          # 64 cells after the estimator
    hole = ~small
    strip = np.zeros((L, L), dtype=bool); strip[50, 10:27] = True              # 1 × 17 at occupancy 1: the estimator gives 3 × 17 = 51 cells and 40 bonds
    no_contour = {"family_size": 0, "state": "unavailable", "cause": "no eligible contour", "delta": None, "within_epsilon": None, "band": None}
    cases = {"empty": (np.zeros((L, L), dtype=bool), "no edge at θ"), "full": (np.ones((L, L), dtype=bool), "no edge at θ"),
             "small region": (small, "under-resolved"), "small complement": (hole, "under-resolved"), "thin strip": (strip, "under-resolved")}
    for name, (mask, cause) in cases.items():
        c = K.certify_level(_full(mask), {"P": fam, "K": constant})
        assert not c["informative"] and c["cause"] == cause and c["component_sizes"] is None, name
        assert c["indices"]["K"] == no_contour                                 # L2 before the map's state, whatever the map
        assert c["indices"]["P"] == {"family_size": len(fam), "state": "not informative", "cause": cause, "delta": None, "within_epsilon": None, "band": None}
    c = K.certify_level(_full(informative), {"K": constant, "P": fam})
    assert c["informative"] and c["indices"]["K"] == no_contour and c["indices"]["P"]["state"] == "certified" and list(c["indices"]) == ["K", "P"]
    assert K.certify_level(_full(strip), {"P": fam})["bonds"] == 40 and K.certify_level(_full(strip), {"P": fam})["region_cells"] == 51      # enough bonds, too few cells
    for bad in ({}, {"P": arrays["TA"]["P"]}, {1: fam}, [fam], None): assert _refused(K.certify_level, _full(informative), bad)
    assert _refused(K.CertifiedFamily, np.full((L, L), 0.8), "TA") and _refused(K.CertifiedFamily, np.full((L, L), 0.8), "TZ", "P") and _refused(K.CertifiedFamily, np.zeros((L, L - 1)))


def test_certification_is_repeatable_and_leaves_its_inputs_alone(arrays):
    ef = arrays["TC"]["P"]
    om = ef.family.omega.copy()
    fam = K.CertifiedFamily(om, "TC", "P")
    mu = 0.06 + 0.40 * (om - om.min()) / (om.max() - om.min())
    before = (om.tobytes(), mu.tobytes())
    a = K.certify_level(mu, {"P": fam}); b = K.certify_level(mu, {"P": K.CertifiedFamily(om, "TC", "P")})
    assert a == b and before == (om.tobytes(), mu.tobytes()) and json.loads(json.dumps(a)) == a
    assert a["declaration_sha256"] == K.CERTIFICATION_DECLARATION_SHA256_LITERAL and a["kind"] == K.KIND and a["exact_map"] is False


# ======================= §6.2 row 15: the reference state of a sample =======================
def test_sample_geometry_is_the_evaluators_region(arrays):
    g = RNG(9)
    ones = np.ones(S, dtype=np.int64)
    for trial in range(6):
        p = np.clip(0.2 + 0.25 * np.sin(2 * np.pi * (X + trial * Y) / L) + g.normal(0, 0.05, size=(L, L)), 0, 1)
        counts = g.binomial(TAIL, p, size=(S, L, L)).astype(np.int64)
        mask, _ = E.occupied_region(counts, ones)
        assert K.sample_geometry(counts) == {"region_cells": int(mask.sum()), "complement_cells": N - int(mask.sum()), "bonds": G.edge(mask).n_bonds}
    tie = np.zeros((S, L, L), dtype=np.int64); tie[:8, 20:60, :] = TAIL        # p̃ = 8/40 = θ exactly on the block's interior: in
    assert K.sample_geometry(tie)["region_cells"] == int(E.occupied_region(tie, ones)[0].sum()) > 0
    tie[7] = 0
    assert K.sample_geometry(tie) == {"region_cells": 0, "complement_cells": N, "bonds": 0}
    for bad in (tie.astype(np.float64), tie[:39], tie - 1, tie + TAIL + 1, tie[0]): assert _refused(K.sample_geometry, bad)


def test_reference_state_by_the_order_of_section_7():
    r = K.reference_state
    l2 = {"level": "L2", "result": "not scored", "cause": "no eligible contour"}
    for geometry in ((0, 0), (N, 0), (60, 32), (5000, 400)):                   # the constant index: whatever the sample
        assert r(0, *geometry) == l2
    assert r(0, 5000, 400, 0, 1000, 0) == l2
    assert r(7, 0, 0) == r(7, N, 0) == {"level": "L3", "result": "not informative", "cause": "no edge at θ"}
    for geometry in ((99, 40), (N - 99, 40), (100, 39), (60, 32)): assert r(7, *geometry) == {"level": "L4", "result": "not informative", "cause": "under-resolved"}
    table = {(51, 949, 0): ("L5", "not informative", "unstable edge"), (51, 0, 949): ("L5", "not informative", "unstable edge"), (1000, 0, 0): ("L5", "not informative", "unstable edge"),
             (50, 950, 0): (None, "compatible", None), (0, 1000, 0): (None, "compatible", None), (0, 950, 50): (None, "compatible", None),
             (50, 0, 950): (None, "adverse", None), (0, 0, 1000): (None, "adverse", None),
             (50, 949, 1): ("L6", "unresolved", "finite resolution"), (0, 949, 51): ("L6", "unresolved", "finite resolution"), (0, 500, 500): ("L6", "unresolved", "finite resolution"),
             (50, 1, 949): ("L6", "unresolved", "finite resolution")}
    for (ni, nc, na), (level, result, cause) in table.items():
        assert r(7, 100, 40, ni, nc, na) == {"level": level, "result": result, "cause": cause}, (ni, nc, na)
        want = E.result_from_counts(nc, na, ni)                                # the placed rule of step 9, for agreement
        assert (result, cause if result == "not informative" else None) == (want[0], want[1] if want[0] == "not informative" else None)
    for bad in ((7, 100, 40), (7, 100, 40, 0, 999, 0), (7, 100, 40, 0, 1001, 0), (7, 100, 40, -1, 1001, 0), (7, 100, 40, 0.0, 1000, 0), (7, 100, 40, None, 1000, 0),
                (7, 0, 0, 0, 1000, 0), (7, 60, 32, 0, 1000, 0), (-1, 100, 40, 0, 1000, 0), (7.0, 100, 40, 0, 1000, 0)): assert _refused(r, *bad)


def test_reference_state_against_the_placed_evaluator_on_samples(arrays):
    """Row 15's use: the evaluator's output on a sample, with its cause translated by the placed outcome module's table,
    is the reference state computed here from the sample's geometry and the persisted counts."""
    fam = arrays["TB"]
    translate = dict(O.EVALUATOR_CAUSES)
    key = E.arm_level_key(777, "TB", "P", 1_000_000)
    stripes = np.zeros((S, L, L), dtype=np.int64); stripes[:, 20:60, :] = TAIL
    two = np.zeros((S, L, L), dtype=np.int64); two[:20, 20:60, :] = TAIL; two[20:, 20:63, :] = TAIL       # the draws' edges move
    small = np.zeros((S, L, L), dtype=np.int64); small[:, 10:16, 10:16] = TAIL
    for name, counts in (("empty", np.zeros((S, L, L), dtype=np.int64)), ("full", np.full((S, L, L), TAIL, dtype=np.int64)), ("small", small), ("stripes", stripes), ("two", two)):
        ev = E.evaluate_level(counts, fam, key)
        geo = K.sample_geometry(counts)
        for y in ("P", "H"):
            ent = ev["indices"][y]
            counts3 = (ent["n_I"], ent["n_C"], ent["n_A"]) if ent["resampled"] else ()
            ref = K.reference_state(len(fam[y]), geo["region_cells"], geo["bonds"], *counts3)
            got_cause = translate.get(ent.get("cause"), ent.get("cause")) if ent["result"] == "not informative" else None
            assert ent["result"] == ref["result"] and got_cause == (ref["cause"] if ref["result"] == "not informative" else None), (name, y, ent["result"], ent.get("cause"), ref)


# ======================= §6.2 row 15 on the generator's own samples: the continuous path (round 2; L2 D1) =======================
def _slow_continuous(x):
    """Declaration 8 written out cell by cell in Python floats: seeds added in index order from zero, / 40.0; the nine
    wrapped neighbours added in (di, dj) order from zero, / 9.0; >= 0.2. Returns the region and the smoothed array."""
    pbar = np.zeros((L, L))
    for i in range(L):
        for j in range(L):
            acc = 0.0
            for s in range(S): acc += float(x[s, i, j])
            pbar[i, j] = acc / 40.0
    smooth = np.zeros((L, L))
    for i in range(L):
        for j in range(L):
            acc = 0.0
            for di in (-1, 0, 1):
                for dj in (-1, 0, 1): acc += float(pbar[(i - di) % L, (j - dj) % L])
            smooth[i, j] = acc / 9.0
    return smooth >= 0.2, smooth


def _slow_bonds(mask):
    return sum(int(mask[i, j] != mask[(i + 1) % L, j]) + int(mask[i, j] != mask[i, (j + 1) % L]) for i in range(L) for j in range(L))


def _l2_witness():
    """L2's constructed sample (round-1 review §3.2): a row-15 constant-map case, c = 0.13, σ = 0.05, every entry below θ."""
    c, sigma = 0.13, 0.05
    sample = np.full((S, L, L), 0.1, dtype=np.float64)
    sample[:, 20:60, :] = 0.1996
    sample += ((np.arange(S, dtype=np.float64) - 19.5) * 1e-6)[:, None, None]
    return c, sigma, sample


def test_continuous_l2_witness_is_accepted_and_has_no_region():
    c, sigma, sample = _l2_witness()
    a = float(K.clipped_normal_mean(np.array([c]), np.array([sigma]))[0])
    assert abs(a - K.THETA) >= 0.06                                             # row 15's constant quota (§6.2)
    z = (sample - c) / sigma
    assert np.array_equal(sample, np.clip(c + sigma * z, 0.0, 1.0)) and sample.dtype == np.float64      # a sample of the frozen law, unrounded
    assert float(sample.max()) < K.THETA and (float(sample.min()), float(sample.max())) == (0.0999805, 0.1996195)
    geo = K.continuous_sample_geometry(sample)
    assert geo == {"region_cells": 0, "complement_cells": N, "bonds": 0, "cells_within_1e-9_of_theta": 0}
    fam = K.CertifiedFamily((X < 50).astype(np.float64))                        # a non-empty family
    assert len(fam) == 1
    assert K.reference_state(len(fam), geo["region_cells"], geo["bonds"]) == {"level": "L3", "result": "not informative", "cause": "no edge at θ"}
    # the quantization detector: the same sample converted to counts is a different object with a different state
    rounded = np.rint(1000 * sample).astype(np.int64)
    assert K.sample_geometry(rounded) == {"region_cells": 3800, "complement_cells": 6200, "bonds": 200}
    assert (geo["region_cells"], geo["bonds"]) != (3800, 200) and K.reference_state(len(fam), 3800, 200, 0, 1000, 0)["result"] == "compatible"
    assert _refused(K.sample_geometry, sample)                                  # the integer entry still refuses the continuous sample
    before = sample.tobytes(); K.continuous_sample_geometry(sample); assert sample.tobytes() == before


def test_continuous_rounding_to_thousandths_is_detected_in_either_form():
    """A sample that rounding to the nearest multiple of 1/1,000 moves across θ by a margin far above rounding error,
    whether the conversion goes through integer counts or stays in floats (other conversions, a floor among them, are
    for the cell-by-cell test and the fixed-point test below): rows of the stripe hold 0.2006, 0.1996, 0.1996 in turn,
    so every 3×3 mean inside it is 0.19993 unrounded and 0.20033 once the values are 0.201, 0.200, 0.200."""
    x = np.full((S, L, L), 0.1, dtype=np.float64)
    for r in range(20, 60): x[:, r, :] = 0.2006 if r % 3 == 0 else 0.1996
    x += ((np.arange(S, dtype=np.float64) - 19.5) * 1e-6)[:, None, None]
    mask, smooth = _slow_continuous(x)
    assert int(mask.sum()) == 0 and 0.19992 < float(smooth[21:59].max()) < 0.19994 and float(smooth.max()) < K.THETA - 6e-5
    assert K.continuous_sample_geometry(x) == {"region_cells": 0, "complement_cells": N, "bonds": 0, "cells_within_1e-9_of_theta": 0}
    counts = np.rint(1000 * x).astype(np.int64)
    assert sorted(set(counts[:, 20:60, :].ravel().tolist())) == [200, 201]
    assert K.sample_geometry(counts) == {"region_cells": 3800, "complement_cells": 6200, "bonds": 200}
    as_floats = counts / 1000.0                                                 # the same conversion kept in floats: also 3,800 cells
    assert {k: v for k, v in K.continuous_sample_geometry(as_floats).items() if k != "cells_within_1e-9_of_theta"} == K.sample_geometry(counts)
    assert float(_slow_continuous(as_floats)[1][21:59].min()) > K.THETA + 3e-4
    # and a conversion of the seed MEAN to the count grid (steps of 1/40,000): rows of 0.200015, 0.199988, 0.199988 have
    # 3×3 mean 0.199997 as generated and 0.2000083 once the row means are 0.200025, 0.2, 0.2
    y = np.full((S, L, L), 0.1, dtype=np.float64)
    for r in range(20, 60): y[:, r, :] = 0.200015 if r % 3 == 0 else 0.199988
    smooth = _slow_continuous(y)[1]
    assert K.THETA - 4e-6 < float(smooth[21:59].max()) < K.THETA - 2e-6
    assert K.continuous_sample_geometry(y) == {"region_cells": 0, "complement_cells": N, "bonds": 0, "cells_within_1e-9_of_theta": 0}
    on_grid = np.rint(40_000 * y.mean(axis=0)) / 40_000.0
    assert int(K.population_region(on_grid)[0].sum()) == 3800 and float((K.box_sum(on_grid) / 9.0)[21:59].min()) > K.THETA + 8e-6


def test_continuous_region_is_the_declared_accumulation():
    g = RNG(21)
    for trial in range(3):
        mu = np.clip(0.2 + 0.2 * np.sin(2 * np.pi * (X + trial * Y) / L), 0, 1)
        x = np.clip(mu + 0.08 * g.standard_normal((S, L, L)), 0.0, 1.0)        # clipped Gaussian maps: zeros and irrational-looking values
        assert int((x == 0.0).sum()) > 0 and x.dtype == np.float64
        mask, smooth = _slow_continuous(x)
        geo = K.continuous_sample_geometry(x)
        assert geo == {"region_cells": int(mask.sum()), "complement_cells": N - int(mask.sum()), "bonds": _slow_bonds(mask),
                       "cells_within_1e-9_of_theta": int((np.abs(smooth - 0.2) <= 1e-9).sum())}
        assert 0 < geo["region_cells"] < N and geo["bonds"] == G.edge(mask).n_bonds
    assert K.continuous_sample_geometry(np.zeros((S, L, L))) == {"region_cells": 0, "complement_cells": N, "bonds": 0, "cells_within_1e-9_of_theta": 0}
    assert K.continuous_sample_geometry(np.ones((S, L, L))) == {"region_cells": N, "complement_cells": 0, "bonds": 0, "cells_within_1e-9_of_theta": 0}


def test_continuous_uses_every_seed_map():
    """39 maps at 0.19 on a stripe and one at 0.9: the seed mean is 0.20775 with all 40 and 0.18525 (over 40) or 0.19 (over
    39) without the one. Each of the 40 positions is tried."""
    for high in range(S):
        x = np.zeros((S, L, L)); x[:, 20:60, :] = 0.19; x[high, 20:60, :] = 0.9
        assert K.continuous_sample_geometry(x) == {"region_cells": 3800, "complement_cells": 6200, "bonds": 200, "cells_within_1e-9_of_theta": 0}, high
    for low in range(S):                                                        # and the reverse: one map alone keeps the stripe out
        x = np.zeros((S, L, L)); x[:, 20:60, :] = 0.204; x[low, 20:60, :] = 0.0  # 39 maps at 0.204: 0.1989 over all 40, 0.204 over the 39 alone
        assert K.continuous_sample_geometry(x)["region_cells"] == 0, low


def test_continuous_averaging_is_periodic():
    """A stripe across the seam in each direction. Occupancy 0.26 on it and 0.1 off it: the stripe's two edge lines have
    3×3 mean 0.2067, the lines outside 0.1533, so the region is the stripe: 40 lines, 4,000 cells, 200 bonds. An average
    that did not wrap would lose the lines at the seam and every cell on the lattice's border."""
    for axis in (0, 1):
        x = np.full((S, L, L), 0.1)
        if axis == 0: x[:, 80:, :] = 0.26; x[:, :20, :] = 0.26
        else: x[:, :, 80:] = 0.26; x[:, :, :20] = 0.26
        assert K.continuous_sample_geometry(x) == {"region_cells": 4000, "complement_cells": 6000, "bonds": 200, "cells_within_1e-9_of_theta": 0}
    # a stripe that ends at the seam. Occupancy 0.24 on lines 0 to 39: an edge line's mean is 0.1933, so the region is
    # lines 1 to 38. An average that repeated or mirrored the border line instead of wrapping would keep line 0.
    for axis in (0, 1):
        x = np.full((S, L, L), 0.1)
        if axis == 0: x[:, :40, :] = 0.24
        else: x[:, :, :40] = 0.24
        assert K.continuous_sample_geometry(x) == {"region_cells": 3800, "complement_cells": 6200, "bonds": 200, "cells_within_1e-9_of_theta": 0}
        assert int(_slow_continuous(x)[0].sum()) == 3800
    corner = np.full((S, L, L), 0.1); corner[:, 95:, 95:] = 0.9; corner[:, :5, 95:] = 0.9; corner[:, 95:, :5] = 0.9; corner[:, :5, :5] = 0.9
    mask, _ = _slow_continuous(corner)                                          # a 10 × 10 block on the four corners: one piece on the torus
    geo = K.continuous_sample_geometry(corner)
    assert (geo["region_cells"], geo["bonds"]) == (int(mask.sum()), _slow_bonds(mask)) == (12 * 12 - 4, 48) and len(G.edge(mask).component_sizes()) == 1


def test_continuous_tie_in_the_computed_array_is_in():
    """Declaration 2's comparison on the continuous path: a computed 3×3 mean equal to θ is in, the next float below is out.
    This is the declared arithmetic at θ and no claim about the exact value: eight maps of 1.0 and one of 2e-15 sum, in
    index order, to the float above 8, whose fortieth is the float above 0.2, whose nine-fold sum over 9.0 is 0.2."""
    x = np.zeros((S, L, L)); x[:8, 20:60, :] = 1.0; x[8, 20:60, :] = 2e-15
    mask, smooth = _slow_continuous(x)
    assert float(smooth[30, 30]) == 0.2 == K.THETA and int(mask.sum()) == 3800
    assert K.continuous_sample_geometry(x) == {"region_cells": 3800, "complement_cells": 6200, "bonds": 200, "cells_within_1e-9_of_theta": 3800}
    y = np.zeros((S, L, L)); y[:8, 20:60, :] = 1.0                              # the sum is 8.0, its fortieth 0.2, the computed 3×3 mean the float below θ
    assert float(_slow_continuous(y)[1][30, 30]) == 0.19999999999999998
    assert K.continuous_sample_geometry(y) == {"region_cells": 0, "complement_cells": N, "bonds": 0, "cells_within_1e-9_of_theta": 3800}
    # the accumulation order is part of the declaration: forty maps of 0.2 sum to more than 8, and the region is full
    assert K.continuous_sample_geometry(np.full((S, L, L), 0.2)) == {"region_cells": N, "complement_cells": 0, "bonds": 0, "cells_within_1e-9_of_theta": N}
    assert int(K.population_region(np.full((L, L), 0.2))[0].sum()) == 0         # the float population map 0.2: empty (declaration 2)
    assert K.sample_geometry(np.full((S, L, L), 200, dtype=np.int64)) == {"region_cells": N, "complement_cells": 0, "bonds": 0}      # the exact tie: in


def test_continuous_refuses_wrong_dimensions():
    ok = np.full((S, L, L), 0.3)
    assert K.continuous_sample_geometry(ok)["region_cells"] == N
    for bad in (ok[0], ok.reshape(S, L, L, 1), ok.reshape(1, S, L, L), ok.ravel(), np.float64(0.3)): assert _refused(K.continuous_sample_geometry, bad)


def test_continuous_refuses_wrong_seed_count():
    ok = np.full((S, L, L), 0.3)
    for bad in (ok[:39], np.concatenate([ok, ok[:1]]), ok[:1], ok[:0]): assert _refused(K.continuous_sample_geometry, bad)


def test_continuous_refuses_wrong_lattice_size():
    for shape in ((S, L - 1, L), (S, L, L - 1), (S, L + 1, L + 1), (S, 50, 50), (L, L, S)): assert _refused(K.continuous_sample_geometry, np.full(shape, 0.3))


def test_continuous_refuses_nan_and_infinity():
    for value in (float("nan"), float("inf"), float("-inf")):
        bad = np.full((S, L, L), 0.3); bad[17, 4, 91] = value
        assert _refused(K.continuous_sample_geometry, bad), value


def test_continuous_refuses_values_outside_the_unit_interval():
    """One value outside [0, 1] is enough, whether or not the seed mean stays inside it; a count-scaled array is refused."""
    for value in (1.5, float(np.nextafter(1.0, 2.0)), -0.5, float(np.nextafter(0.0, -1.0)), 1000.0):
        bad = np.full((S, L, L), 0.3); bad[17, 4, 91] = value
        assert _refused(K.continuous_sample_geometry, bad), value
    g = RNG(22)
    counts = g.binomial(TAIL, 0.2, size=(S, L, L))
    assert _refused(K.continuous_sample_geometry, counts.astype(np.float64))    # tail counts written as floats, up to 1,000
    assert _refused(K.continuous_sample_geometry, np.full((S, L, L), 200.0))
    edge = np.full((S, L, L), 0.3); edge[0, 0, 0] = 0.0; edge[1, 1, 1] = 1.0; edge[2, 2, 2] = -0.0    # the ends themselves are in
    assert K.continuous_sample_geometry(edge)["region_cells"] == N


def test_continuous_refuses_input_that_is_not_float64():
    ok = np.full((S, L, L), 0.3)
    counts = np.zeros((S, L, L), dtype=np.int64); counts[:, 20:60, :] = TAIL
    for bad in (counts, counts.astype(np.int32), counts.astype(np.uint16), (counts > 0), np.zeros((S, L, L), dtype=np.int64), np.ones((S, L, L), dtype=np.int64),
                ok.astype(np.float32), ok.astype(np.float16), ok.astype(np.complex128), ok.astype(object), ok.tolist(), None, "sample",
                K.IntegerMap(counts.sum(axis=0), S * TAIL)): assert _refused(K.continuous_sample_geometry, bad)
    # numpy's longdouble is the platform's C long double: a wider type on Linux, float64 itself on Windows (the first
    # canonical run, 2026-12-01, failed on a line that expected a refusal on every platform). Where it is another type it
    # is refused; where it is float64 the array is a plain float64 sample and is accepted like any other.
    wide = ok.astype(np.longdouble)
    if wide.dtype == np.float64: assert K.continuous_sample_geometry(wide) == K.continuous_sample_geometry(ok)
    else: assert _refused(K.continuous_sample_geometry, wide)
    assert K.continuous_sample_geometry(ok.astype(np.double)) == K.continuous_sample_geometry(ok)       # C double is float64 everywhere
    assert K.sample_geometry(counts)["region_cells"] == 4200                    # the same counts through their own entry: unchanged


def test_continuous_refuses_masked_arrays_and_every_other_subclass():
    """L2 round 2, R2-D1. A masked array is an ndarray whose reductions skip masked entries while arithmetic reads them:
    a stored −2.0 or 1.5 under a mask passed the range check and entered the seed sum. The entry takes `numpy.ndarray`
    itself and nothing derived from it."""
    for bad_value in (-2.0, 1.5):
        raw = np.full((S, L, L), 0.1, dtype=np.float64); raw[0, 0, 0] = bad_value
        masked = np.ma.array(raw, mask=False); masked.mask[0, 0, 0] = True
        assert isinstance(masked, np.ndarray) and masked.dtype == np.float64 and float(masked.min()) == float(masked.max()) == 0.1
        assert _refused(K.continuous_sample_geometry, masked), bad_value        # L2's two reproductions
        assert _refused(K.continuous_sample_geometry, raw), bad_value
        assert _refused(K.continuous_sample_geometry, np.asarray(masked)) and _refused(K.continuous_sample_geometry, masked.data)   # the stored values, seen plainly
    ok = np.full((S, L, L), 0.3)
    want = {"region_cells": N, "complement_cells": 0, "bonds": 0, "cells_within_1e-9_of_theta": 0}
    assert K.continuous_sample_geometry(ok) == want
    assert _refused(K.continuous_sample_geometry, np.ma.array(ok, mask=False))  # a masked array with nothing masked and every value valid: still refused
    assert _refused(K.continuous_sample_geometry, np.ma.masked_all((S, L, L), dtype=np.float64))

    class Derived(np.ndarray):                                                  # any subclass, with nothing overridden
        pass
    assert _refused(K.continuous_sample_geometry, ok.view(Derived)) and _refused(K.continuous_sample_geometry, ok.view(np.recarray))
    assert K.continuous_sample_geometry(np.asarray(ok.view(Derived))) == want   # its plain view is the plain array
    # the module's other entries read through numpy.asarray, which drops a mask and shows the stored values: they refuse
    pm = np.ma.array(np.full((L, L), 0.1), mask=False); pm[0, 0] = 5.0; pm.mask[0, 0] = True
    cm = np.ma.array(np.zeros((S, L, L), dtype=np.int64), mask=False); cm[0, 0, 0] = 5 * TAIL; cm.mask[0, 0, 0] = True
    tm = np.ma.array(np.zeros((L, L), dtype=np.int64), mask=False); tm[0, 0] = 5 * TAIL; tm.mask[0, 0] = True
    assert _refused(K.population_region, pm) and _refused(K.sample_geometry, cm) and _refused(K.population_region, K.IntegerMap(tm, TAIL))


def test_continuous_fixed_point_conversion_is_detected():
    """L2 round 2, §5.1: a conversion of every seed map to integers at 1e16 and back passed every other continuous
    test. This sample separates it. Eight maps of 1.0 and one of 8.7e-16 on a stripe: 8.7e-16 is under half the spacing of
    floats at 8, so the index-order sum is 8.0, the seed mean 0.2 and the computed 3×3 mean the float below θ: no region.
    Converted at 1e16 the small value is 9e-16, over half the spacing, and the stripe's interior comes in."""
    x = np.zeros((S, L, L)); x[:8, 20:60, :] = 1.0; x[8, 20:60, :] = 8.7e-16
    mask, smooth = _slow_continuous(x)
    assert int(mask.sum()) == 0 and float(smooth[30, 30]) == 0.19999999999999998
    assert K.continuous_sample_geometry(x) == {"region_cells": 0, "complement_cells": N, "bonds": 0, "cells_within_1e-9_of_theta": 3800}
    fixed = np.rint(1e16 * x).astype(np.int64) / 1e16
    assert float(fixed[8, 30, 30]) == 9e-16 and K.continuous_sample_geometry(fixed) == {"region_cells": 3800, "complement_cells": 6200, "bonds": 200, "cells_within_1e-9_of_theta": 3800}


def test_continuous_result_does_not_depend_on_memory_layout():
    g = RNG(24)
    x = np.clip(0.2 + 0.2 * np.sin(2 * np.pi * (X + 2 * Y) / L) + 0.08 * g.standard_normal((S, L, L)), 0.0, 1.0)
    want = K.continuous_sample_geometry(x)
    assert 0 < want["region_cells"] < N
    big = np.zeros((2 * S, L, 2 * L)); big[::2, :, ::2] = x                    # a strided view into a larger array
    back = np.ascontiguousarray(x[::-1, ::-1, ::-1])                            # negative strides on every axis
    for same in (np.asfortranarray(x), big[::2, :, ::2], back[::-1, ::-1, ::-1], np.moveaxis(np.ascontiguousarray(np.moveaxis(x, 0, 2)), 2, 0), x.copy()):
        assert type(same) is np.ndarray and np.array_equal(same, x) and K.continuous_sample_geometry(same) == want
    ro = x.copy(); ro.setflags(write=False)
    assert K.continuous_sample_geometry(ro) == want


AGREEMENT_MARGIN = 1e-6    # declared: every exact 3×3 mean of the seed mean is at least this far from θ (the exact means move in steps of 1/360,000)


def test_continuous_and_integer_samples_agree_away_from_theta():
    """Samples whose values are exact multiples of 1/1,000 and whose exact 3×3 means are all at least AGREEMENT_MARGIN from
    θ: the two entries give the same cells and bonds. A sample with an exact mean at or within the margin of θ is not
    compared: there the continuous entry is decided by rounding (declaration 6), and no agreement is claimed."""
    g = RNG(23)
    compared = 0; closest = 1.0
    for trial in range(12):
        p = np.clip(0.2 + 0.25 * np.sin(2 * np.pi * (X + trial * Y) / L) + g.normal(0, 0.05, size=(L, L)), 0, 1)
        counts = g.binomial(TAIL, p, size=(S, L, L)).astype(np.int64)
        box = np.zeros((L, L), dtype=np.int64)
        tot = counts.sum(axis=0)
        for di in (-1, 0, 1):
            for dj in (-1, 0, 1): box += np.roll(np.roll(tot, di, axis=0), dj, axis=1)
        distance = np.abs(box - 72_000) / 360_000.0                             # |exact 3×3 mean − θ|: θ·9·40·1,000 = 72,000
        if float(distance.min()) < AGREEMENT_MARGIN: continue                   # at or near θ: outside the claim
        compared += 1; closest = min(closest, float(distance.min()))
        cont = K.continuous_sample_geometry(counts / 1000.0)
        whole = K.sample_geometry(counts)
        assert {k: cont[k] for k in ("region_cells", "complement_cells", "bonds")} == whole and cont["cells_within_1e-9_of_theta"] == 0, trial
        assert 0 < whole["region_cells"] < N
    assert compared >= 6 and closest < 2e-5                                     # compared samples do come within a few steps of θ


# ======================= the reference state, every count triple (round 2; L2's round-1 check, written here) =======================
def test_reference_state_on_every_triple_summing_to_1000():
    """All 501,501 triples (n_I, n_C, n_A) of non-negative integers summing to 1,000, against the branch rule written out
    here from §5.5 step 9 and §7: more than 50 invalid → unstable edge; else 950 compatible; else 950 adverse; else unresolved."""
    r = K.reference_state
    seen = {"L5": 0, "compatible": 0, "adverse": 0, "L6": 0}
    for ni in range(1001):
        for nc in range(1001 - ni):
            na = 1000 - ni - nc
            got = r(3, 100, 40, ni, nc, na)
            if ni >= 51: want = {"level": "L5", "result": "not informative", "cause": "unstable edge"}; seen["L5"] += 1
            elif nc >= 950: want = {"level": None, "result": "compatible", "cause": None}; seen["compatible"] += 1
            elif na >= 950: want = {"level": None, "result": "adverse", "cause": None}; seen["adverse"] += 1
            else: want = {"level": "L6", "result": "unresolved", "cause": "finite resolution"}; seen["L6"] += 1
            assert got == want, (ni, nc, na)
    assert sum(seen.values()) == 501_501 and seen == {"L5": 451_725, "compatible": 1_326, "adverse": 1_326, "L6": 47_124}


# ======================= placed bytes =======================
PLACED = {  # LF identities at 85f78e0 (the M6 part 3 placement)
    "f9/__init__.py": "7bc7272e9c9226abced656ecda88f05f843565ffce52f2ad0730d227c5ed914e",
    "f9/config.py": "5295fef5e21e8350a41d5a57d11f8589272714dc75a179a282043f989f6bf6bb",
    "f9/terrain.py": "b8328f8acf51e7da67ae5674796c003914ecc6d07ed00c9dc3ad90607af381f9",
    "f9/geometry.py": "122a0f74b52f6714438f02904a136b8e4802fdddce84bb2c69215d6d2d3a7971",
    "f9/family.py": "ca24373856eab9079055ed15878a14bf229657b19ae087e25ee9fca374684bd1",
    "f9/spectral.py": "b49d04345f3634435bcd670a227357ef7c014740d913b7337fdacf1e61203df3",
    "f9/identities.py": "0da42ae7baf70084cb072b1d28a0415816588a1f357a9b13ef9f5bca7153d577",
    "f9/streams.py": "5e6bb8afad20530d06a91f2cf6d0c937ac22aa004b207c0c14ce4f00d0981b06",
    "f9/dynamics.py": "34bc6843c9a354746a2cccd4f32c7422456aff9acc17b1cb6df1b48a21d1f82e",
    "f9/evaluator.py": "b85bc135ec2455a0b3620b240832cfe7488403584e36d6266bbdba4ef62d1720",   # with the continuous entry of 2026-12-01; LF identity of that edit
    "f9/outcomes.py": "fac54ebd8de0953ce3c87d362b5a2263919af43d44eea85599f22ae73c1898d1",
    "f9/closure.py": "7c20206595b7a518a149fa170a9c9f8b1e28bbfd395582b7859c72b2bfc9aef9",
    "f9/t0.py": "a2ce76e8b3e8c5b9319414f5fdfdcf7d3341a69b05f38240ef5bc3320f63a472",
    "f9/reports.py": "f42f93c586288ee14ee11dfe8e2430e544e81529a2eaba17e73b0bf4345a92de",
    "f9/evaluator_reports.py": "9c60717553a8419fd248f587845499792e79c73b97f5728f662ab1ca58521606",
    "f9/fidelity_reports.py": "0de2f2d00e2e481b395ce0d94d4127ba1f20cbbb0187e7aeeca93bc1516e183a",
}
UNTOUCHED = "c80d494aea4e5e452b4a96536f0bc68515918e4ac8c7f37e84d66bad7c7a3289"   # root, e1, f8, gates: the digest test_f9_m1.py holds


def _sha_lf(path):
    with open(path, "rb") as fh: return hashlib.sha256(fh.read().replace(b"\r\n", b"\n")).hexdigest()


def test_everything_placed_before_q1_is_byte_unchanged_and_names_no_certifier():
    for rel, want in PLACED.items():
        path = os.path.join(PKG, *rel.split("/"))
        assert _sha_lf(path) == want, rel
        assert "certification" not in open(path, encoding="utf-8").read(), rel   # no placed module, the evaluator least of all, reaches the certifier
    # Subset form: the folder holds these and certification.py, and is not required to hold nothing else.
    assert {r.split("/")[1] for r in PLACED} | {"certification.py"} <= {fn for fn in os.listdir(os.path.join(PKG, "f9")) if fn.endswith(".py")}
    h = hashlib.sha256()
    for sub in ("", "e1", "f8", "gates"):
        d = os.path.join(PKG, sub)
        for fn in sorted(os.listdir(d)):
            if fn.endswith(".py"): h.update((sub + "/" + fn if sub else fn).encode()); h.update(bytes.fromhex(_sha_lf(os.path.join(d, fn))))
    assert h.hexdigest() == UNTOUCHED
