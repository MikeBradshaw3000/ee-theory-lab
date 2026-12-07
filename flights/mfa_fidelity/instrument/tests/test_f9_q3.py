"""tests/test_f9_q3.py — Flight 9 qualification, module Q3: the known-answer corpus of contract §6.1
(`f9/corpus.py`).

These tests establish: that a synthetic index's family is the evaluator's own family but for its label; that the
count maps are what they are declared to be (an exact region; a map the estimator acts on); that every deterministic
case is built with a certified truth and the contract's numbers; that the observed map of every deterministic case
gives its named result and cause through both evaluator entries; the whole level lifecycle on a selection of cases
and on class 18's constructed resamples; class 19's sweeps through the placed arm rule; class 20's comparison; the
noisy classes under a synthetic calibration record; the cross-trigger rule; and that nothing placed is touched.

WHAT THESE TESTS DO NOT RUN. The level lifecycle is 1,000 draws and takes about 13 s a case here. The tests check
every deterministic case at its OBSERVED MAP, and the whole lifecycle on a selection. A deterministic case has forty
equal seed maps. Through the integer entry every draw is then the observed map exactly (integer sums). Through the
continuous entry it need not be: the weighted float sum rounds differently from row to row, and a cell at θ can fall
either side (L2 round 1, D3: nine rows of class 14's graded edge, where L2 and L1 ran it). So an observed-map check
is a check of the observed map and no more. The whole deterministic corpus through the whole lifecycle, and class 20
on every distinct computed region of every case's rows, are L1's dry-run record
(`build_records/f9_q3_run_deterministic_corpus.py`), not tests. The noisy classes' 100 cases are not run at all:
they need the calibration record, which does not exist.

Every map here is SYNTHETIC and every calibration record is SYNTHETIC. No run of the rule is made and no run record
or probe output is read."""
import hashlib
import os

import numpy as np
import pytest

from mfa_instrument.f9 import calibration as K
from mfa_instrument.f9 import certification as Q
from mfa_instrument.f9 import config as C
from mfa_instrument.f9 import corpus as K3
from mfa_instrument.f9 import evaluator as E
from mfa_instrument.f9 import generators as G
from mfa_instrument.f9 import identities as I
from mfa_instrument.f9 import outcomes as O
from mfa_instrument.f9 import streams as R

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.join(HERE, "..", "mfa_instrument")
L, S = C.F9_GRID, C.F9_N_SEEDS
M = 4242                                                                    # a test master
X, Y = np.meshgrid(np.arange(L), np.arange(L), indexing="ij")
ONES = np.ones(S, dtype=np.int64)
TABLE = [0.02 + 0.001 * k for k in range(50)]                               # a synthetic sigma_seed table, declared here
CAL = lambda: K.synthetic_record(TABLE, 1.5)


def _refused(fn, *a, **k):
    try: fn(*a, **k)
    except C.F9ConfigError: return True
    return False


@pytest.fixture(scope="module")
def arrays(tmp_path_factory):
    d = str(tmp_path_factory.mktemp("f9_identities_q3"))
    I.write_bundle(d)
    return I.load_bundle(d)[1]


@pytest.fixture(scope="module")
def cases(arrays):
    """Every deterministic class's cases, built once."""
    return {cls: K3.deterministic_cases(cls, arrays) for cls in K3.DETERMINISTIC_CLASSES}


def _point_record(case, entry):
    """For a case of forty equal seed maps and no constructed resamples: the evaluator's record of the OBSERVED MAP,
    with the index result that map alone gives, so that `check` can be put to every case without 1,000 draws. It is
    not the lifecycle's record (see the head of this file)."""
    assert case.multiplicities is None and all(np.array_equal(case.seeds[s], case.seeds[0]) for s in range(S))
    point = E.evaluate_map(case.seeds, ONES, case.families) if entry == "integer" else E.evaluate_map_continuous(K3.occupancies(case.seeds), ONES, case.families)
    indices = {}
    for name, fam in case.families.items():
        if len(fam) == 0: indices[name] = {"result": "not informative", "cause": "no eligible contour"}
        elif not point["informative"]: indices[name] = {"result": "not informative", "cause": "no edge at theta" if point["reason"].startswith("no edge") else "below the informative minimum"}
        else: indices[name] = {"result": "compatible" if point["indices"][name]["within"] else "adverse", "cause": None}
    return {"point": point, "indices": indices}


# ======================= declaration =======================
def test_declaration_classes_and_imports():
    assert K3.verify_corpus_declaration() == K3.CORPUS_DECLARATION_SHA256_LITERAL == C.frozen_digest(K3.CORPUS_DECLARATION)
    assert K3.NOISY_CLASSES == (1, 2, 3, 4, 5, 8) and K3.DETERMINISTIC_CLASSES == (6, 7, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 21, 22, 23, 24)
    assert sorted(K3.NOISY_CLASSES + K3.DETERMINISTIC_CLASSES + (K3.SWEEP_CLASS, K3.SEARCH_CLASS)) == list(range(1, 25)) and (K3.SWEEP_CLASS, K3.SEARCH_CLASS) == (19, 20)
    assert (K3.N_NOISY_CASES, K3.PASS_MIN, K3.H_MAP, K3.INTEGER_ONLY) == (100, 95, (0.06, 0.40), (22, 24)) and (K3.HI, K3.LO, K3.LOW_BACKGROUND, K3.EXACT_BASE) == (300, 100, 50, 200)
    assert len({K3.CORPUS_STREAM_ROLE, E.EVALUATOR_STREAM_ROLE, G.QUALIFICATION_STREAM_ROLE}) == 3 and K3.CORPUS_STREAM_ROLE >= 2 ** 64
    assert ("generators", G.GENERATOR_DECLARATION_SHA256_LITERAL) in K3.CORPUS_DECLARATION
    assert len(K3.SWEEPS) == 9 and all(len(kinds) == 25 and set(kinds) <= set("CA-Ux") for _, kinds, _, _, _ in K3.SWEEPS)
    src = open(os.path.join(PKG, "f9", "corpus.py"), encoding="utf-8").read()
    assert [ln.strip() for ln in src.splitlines() if ln.startswith(("from ", "import "))] == [
        "from __future__ import annotations", "from typing import Dict, Iterator, List, NamedTuple, Optional, Tuple", "import numpy as np",
        "from . import calibration as K", "from . import certification as Q", "from . import config as C", "from . import evaluator as E", "from . import generators as G",
        "from . import outcomes as O", "from . import streams as R", "from . import terrain as T", "from .config import F9ConfigError"]
    code = src.split('"""', 2)[2]
    assert "probe" not in src.lower() and "fit(" not in code and "joint_discrepancy" not in code and "admissible(" not in code     # it searches nothing itself: the evaluator and the certifier do


# ======================= a synthetic index =======================
def test_a_synthetic_family_is_the_evaluators_family_but_for_its_terrain_and_label():
    om = K3.steps_index()
    syn = K3.SyntheticFamily(om, "index")
    placed = E.IndexFamily(om, "TB", "H")                                    # the placed class on the same array (TB labels a level by itself)
    assert isinstance(syn, E.IndexFamily) and type(syn) is K3.SyntheticFamily and syn.terrain is None and syn.composition == "index"
    assert set(vars(K3.SyntheticFamily)) - {"__module__", "__doc__", "__qualname__", "__firstlineno__", "__static_attributes__"} == {"__init__", "label", "shared_with"}   # nothing else is replaced
    for name in ("contour", "admissible", "_intervals", "__len__"): assert getattr(K3.SyntheticFamily, name) is getattr(E.IndexFamily, name)
    assert set(vars(syn)) == set(vars(placed)) and len(syn) == len(placed) == 2 and np.array_equal(syn.levels, placed.levels)
    assert np.array_equal(syn._lo, placed._lo) and np.array_equal(syn._hi, placed._hi) and np.array_equal(syn.family.omega, placed.family.omega)
    assert [syn.label(k) for k in range(2)] == [1.0, 2.0] == [float(v) for v in syn.levels]                 # a level's label is the comparison value
    for lo in (27, 28, 30, 32, 36, 40):                                      # and it fits as the placed family fits, pruned and unpruned
        counts = K3.seeds_of(K3.two_valued(K3.band(lo, L - lo)))
        for brute in (False, True):
            a = E.evaluate_map(counts, ONES, {"x": syn}, brute)["indices"]["x"]; b = E.evaluate_map(counts, ONES, {"x": placed}, brute)["indices"]["x"]
            assert {k: v for k, v in a.items() if k != "terms"} == {k: v for k, v in b.items() if k != "terms"} and a["within"] in (True, False)
    assert _refused(syn.shared_with, "P")
    for bad in ("P", "H", "TB", "T0", "", None, 3): assert _refused(K3.SyntheticFamily, om, bad)                # no composition's or terrain's name
    for bad in (om.astype(np.float32), om[:50], np.where(X == 0, np.nan, om)): assert _refused(K3.SyntheticFamily, bad, "index")
    fams = K3.synthetic(om)
    assert list(fams) == ["index"] and isinstance(fams["index"], K3.SyntheticFamily)
    cert = K3.certified_families(fams)["index"]
    assert cert.terrain is None and cert.label(0) is None and np.array_equal(cert.levels, syn.levels)        # the certifier's family carries no terrain either
    assert len(K3.SyntheticFamily(G.constant_index(), "constant index")) == 0


# ======================= count maps =======================
def test_exact_counts_give_exactly_the_region_drawn_through_both_estimators():
    a = np.where(Y % 2 == 0, 2, 40)
    masks = {"strips": K3.strips(), "block of 50": K3.block(40, 45, 40, 50), "corner": K3.block(10, 20, 10, 20) | K3.block(20, 30, 20, 30),
             "hole": K3.block(30, 60, 30, 60) & ~K3.block(40, 50, 40, 50), "seam": K3.band(95, 5), "loop": (X >= a) & (X < 70), "one cell": (X == 5) & (Y == 5)}
    for name, m in masks.items():
        c = K3.exact_counts(m)
        assert c.dtype == np.int64 and 0 <= int(c.min()) and int(c.max()) <= 1000, name
        nine = sum(np.roll(np.roll(c, i, axis=0), j, axis=1) for i in (-1, 0, 1) for j in (-1, 0, 1))
        assert np.array_equal(nine, np.where(m, 9 * 201, 9 * 199)), name     # mean occupancy 0.201 inside and 0.199 outside, in integers
        sd = K3.seeds_of(c)
        assert np.array_equal(E.occupied_region(sd, ONES)[0], m) and np.array_equal(E.occupied_region_continuous(K3.occupancies(sd), ONES)[0], m), name
        assert np.array_equal(Q.population_region(Q.IntegerMap(sd.sum(axis=0), S * 1000))[0], m), name      # and through the certifier's
    assert _refused(K3.exact_counts, ((X * 37 + Y * 11 + (X * Y) % 7 * 53) % 5) < 2) and _refused(K3.exact_counts, (X + Y) % 3 == 0)   # regions whose counts would leave [0, 1000]: below 0; below 0 and above 1000
    assert _refused(K3.exact_counts, K3.strips().astype(np.int64)) and _refused(K3.exact_counts, K3.strips()[:50])
    sd = K3.seeds_of(K3.two_valued(K3.strips()))
    assert sd.shape == (S, L, L) and sd.dtype == np.int64 and sd.flags["C_CONTIGUOUS"] and not sd.flags.writeable and set(np.unique(sd).tolist()) == {100, 300}
    occ = K3.occupancies(sd)
    assert occ.dtype == np.float64 and type(occ) is np.ndarray and not occ.flags.writeable and set(np.unique(occ).tolist()) == {0.1, 0.3}
    for bad in (np.full((L, L), 1001, dtype=np.int64), np.full((L, L), -1, dtype=np.int64), np.full((L, L), 0.3), np.zeros((L, 99), dtype=np.int64)): assert _refused(K3.seeds_of, bad)
    assert np.array_equal(K3.band(95, 5), (X >= 95) | (X < 5)) and np.array_equal(K3.band(30, 70), (X >= 30) & (X < 70)) and np.array_equal(K3.block(1, 3, 2, 5), (X >= 1) & (X < 3) & (Y >= 2) & (Y < 5))
    assert np.array_equal(K3.steps_index(), ((X >= 30) & (X < 70)).astype(float) + ((X >= 34) & (X < 66)).astype(float)) and np.array_equal(K3.bands_index(), 50.0 - np.abs(X - 50))
    comps = K3.components(K3.block(10, 20, 10, 20) | K3.block(20, 30, 20, 30) | K3.band(98, 2))
    assert [int(c.sum()) for c in comps] == [400, 100, 100]                  # 4-connected on the torus: the seam band is one component; corner-touching blocks are two


def test_the_estimator_erases_a_stripe_fills_a_gap_and_takes_the_corners_off_an_island(cases):
    st = K3.strips()
    for cls in (12, 13):
        sd = cases[cls][0].seeds
        assert set(np.unique(sd).tolist()) == {50, 300} and not np.array_equal(sd[0] == 300, st)             # the map is not the strips ...
        assert np.array_equal(E.occupied_region(sd, ONES)[0], st)                                             # ... and its region after the estimator is
    assert int((cases[12][0].seeds[0] == 300).sum()) == 2500 + 100 and int((cases[13][0].seeds[0] == 300).sum()) == 2500 - 100
    for sub, b in ((3, 10), (4, 11), (5, 12)):
        isl = G.island_mask(0, 20, b); region = E.occupied_region(cases[16][sub].seeds, ONES)[0]
        corners = isl & ~region
        assert int(corners.sum()) == 4 and np.array_equal(region | corners, st | isl)                         # "the estimator removes the island's four corner cells"
    for sub in (0, 1, 2): assert np.array_equal(E.occupied_region(cases[16][sub].seeds, ONES)[0], st)


# ======================= the deterministic classes =======================
def test_every_deterministic_case_carries_its_certified_truth_and_the_contracts_numbers(cases, arrays):
    n = {cls: len(cs) for cls, cs in cases.items()}
    assert n == {6: 2, 7: 1, 9: 1, 10: 1, 11: 1, 12: 1, 13: 1, 14: 5, 15: 3, 16: 6, 17: 3, 18: 5, 21: 1, 22: 1, 23: 6, 24: 1}
    for cls, cs in cases.items():
        for sub, c in enumerate(cs):
            assert (c.cls, c.sub) == (cls, sub) and c.key == (K3.CORPUS_KEY, cls, sub) and c.seeds.dtype == np.int64 and not c.seeds.flags.writeable
            assert c.entries == (("integer",) if cls in (22, 24) else ("integer", "continuous"))
            total = c.seeds.sum(axis=0)
            again = Q.certify_level(Q.IntegerMap(total, S * 1000), K3.certified_families(c.families)) if cls not in (9, 22, 24) else c.truth
            assert c.truth["exact_map"] is True and {k: v["delta"] for k, v in c.truth["indices"].items()} == {k: v["delta"] for k, v in again["indices"].items()}
            if c.multiplicities is None:                                     # what the case must return is its certified truth
                assert {k: tuple(v) for k, v in c.expected["indices"].items()} == {k: K3._result_of(t) for k, t in c.truth["indices"].items()}
    d = lambda cls, sub, name: cases[cls][sub].truth["indices"][name]
    assert round(d(10, 0, "index")["delta"], 2) == 6.57 and d(11, 0, "index")["delta"] == 5.0                # L2's island and patch
    assert [round(d(16, s, "strip")["delta"], 3) for s in range(6)] == [0.0, 6.569, 6.519, 0.0, 0.707, 0.707]  # §6.1 class 16; A.10
    for s in (1, 2):                                                         # "adverse through the component term alone; both global terms 0"
        assert d(16, s, "strip")["global_map"] == 0.0 and d(16, s, "strip")["global_contour"] == 0.0
    assert all(m == 100 for m, _ in d(16, 0, "strip")["components_contour"])  # the 38-bond island is "not checked as a component"
    t = d(21, 0, "index")
    assert t["delta"] == 10.0 and sorted(t["contour_component_sizes"]) == [100, 3900] and sorted(cases[21][0].truth["component_sizes"]) == [100, 3900]
    assert [v for m, v in t["components_map"] + t["components_contour"] if m == 100] == [10.0, 10.0]        # "the 100-bond term is 10"
    assert d(22, 0, "P")["delta"] == d(22, 0, "H")["delta"] == 2.0 and d(22, 0, "P")["within_epsilon"] is True   # "S = 2.0 for both"
    tc = G.canonical_array(arrays, "TC", "P")
    assert np.array_equal(E.occupied_region(cases[22][0].seeds, ONES)[0], np.roll(tc >= tc.max(), 2, axis=0)) and int((tc >= tc.max()).sum()) < int((tc >= np.unique(tc)[-2]).sum())   # "the highest contour of TC"
    t = d(24, 0, "H")
    assert round(t["delta"], 3) == 19.506 and t["level"] == 0.300000000001 and t["family_size"] == 681 and d(24, 0, "P")["delta"] == t["delta"]
    assert cases[24][0].truth["region_cells"] == 9772 and cases[24][0].truth["component_sizes"] == [88]
    assert cases[7][0].truth["region_cells"] == 50 and cases[7][0].truth["cause"] == "under-resolved" and cases[6][0].truth["cause"] == cases[6][1].truth["cause"] == "no edge at θ"
    assert (cases[6][0].truth["region_cells"], cases[6][1].truth["region_cells"]) == (0, 10000)
    assert [sorted(cases[15][s].truth["component_sizes"]) for s in range(3)] == [[40, 40], [40, 120], [100, 100]] and all(d(15, s, "index")["delta"] == 0.0 for s in range(3))
    for s, m in enumerate((K3.block(10, 20, 10, 20) | K3.block(20, 30, 20, 30), K3.block(30, 60, 30, 60) & ~K3.block(40, 50, 40, 50), (X >= 95) | (X < 5))):
        assert np.array_equal(E.occupied_region(cases[15][s].seeds, ONES)[0], m)                              # the strip is the one across the seam
    assert sorted(cases[9][0].truth["component_sizes"]) == [136, 136, 136] and d(9, 0, "P")["delta"] > 2.0 and sorted(d(9, 0, "P")["contour_component_sizes"])[0] >= 40
    assert all(v["cause"] == "no eligible contour" for s in range(3) for v in cases[17][s].truth["indices"].values())
    assert [d(23, s, "index")["delta"] for s in range(6)] == [0.0, 2.0, 2.0, 1.0, 3.0, 2.0] and [d(23, s, "index")["level"] for s in (1, 2, 5)] == [1.0, 2.0, 1.0]
    # class 14 is "as certified": what each case must return is what the certifier found, whatever that is
    assert [(cases[14][s].expected["indices"]["index"][0], round(d(14, s, "index")["delta"], 3)) for s in range(5)] == [("adverse", 16.857), ("adverse", 18.0), ("compatible", 1.0), ("adverse", 9.0), ("compatible", 1.0)]
    m14 = [cases[14][s].seeds[0] for s in range(5)]                          # and the maps are the ones named
    assert all(set(np.unique(m).tolist()) == {50, 300} for m in m14[:2]) and int((m14[0] == 300).sum()) == 1600 - 3 * 40 and int((m14[1] == 300).sum()) == 1600 - 9
    assert [int(m14[2][i, 50]) for i in range(68, 74)] == [300, 250, 200, 150, 100, 50] and bool(np.all(m14[2][69:73, 30:70] == np.array([250, 200, 150, 100])[:, None]))
    assert bool(np.all(m14[3][70:80, 30:70] == 204)) and bool(np.all(m14[4][70:80, 30:70] == 196)) and int((m14[3] == 204).sum()) == int((m14[4] == 196).sum()) == 400
    # the level records on declared arms
    lv = cases[22][0].expected["levels"]
    assert set(lv) == {"TC.P", "TC.H"} and lv["TC.P"] == O.level_tier("compatible", "compatible", True) and lv["TC.P"]["discrimination"] == "not adjudicable here"
    assert cases[24][0].expected["levels"]["TD-1-2.H"] == O.level_tier("adverse", "adverse", True) and cases[24][0].expected["levels"]["TD-1-2.H"]["b_status"] == "own adverse"
    assert cases[6][0].expected["levels"]["TA.P"] == O.level_tier(None, None, True, not_informative_cause="no edge at θ")
    assert cases[7][0].expected["levels"]["TA.H"] == O.level_tier(None, None, True, not_informative_cause="under-resolved")
    assert cases[17][0].expected["levels"]["T0.P"]["state"] == "not scored" and cases[17][2].expected["levels"]["T0.P"]["cause"] == "no eligible contour" and all(set(cases[17][s].expected["levels"]) == {"T0.P"} for s in (0, 2))   # T0 has one declared arm
    assert "levels" not in cases[10][0].expected and cases[10][0].arms == ()   # a synthetic index has no arm
    assert _refused(K3.deterministic_cases, 1, {}) and _refused(K3.deterministic_cases, 19, {}) and _refused(K3.deterministic_cases, 25, {})


def test_a_named_result_that_is_not_the_certified_truth_is_refused():
    st = K3.strips()
    ok = K3._case(10, 0, "x", K3.two_valued(st), K3.synthetic(K3.index_of(st)), named={"index": K3.COMPATIBLE})
    assert ok.expected["indices"] == {"index": ["compatible", None]}
    assert _refused(K3._case, 10, 0, "x", K3.two_valued(st), K3.synthetic(K3.index_of(st)), named={"index": K3.ADVERSE})               # the truth is compatible
    assert _refused(K3._case, 10, 0, "x", K3.two_valued(st), K3.synthetic(K3.index_of(st)), named={"index": K3.NO_EDGE})
    assert _refused(K3._case, 6, 0, "x", np.full((L, L), 100, dtype=np.int64), K3.synthetic(K3.index_of(st)), named={"index": K3.UNDER})   # right record, wrong cause
    free = K3._case(14, 0, "x", K3.two_valued(np.roll(st, 3, axis=0)), K3.synthetic(K3.index_of(st)))                                    # no named result: the certified one
    assert free.expected["indices"] == {"index": ["adverse", None]} and free.truth["indices"]["index"]["delta"] == 3.0


def test_the_observed_map_of_every_deterministic_case_gives_its_result_and_cause_through_both_entries(cases):
    seen = 0
    for cls, cs in cases.items():
        if cls == 18: continue                                               # constructed resamples: the lifecycle test below
        for c in cs:
            records = {e: _point_record(c, e) for e in c.entries}
            for e, rec in records.items():
                assert K3.check(c, rec) == [], (cls, c.sub, e, K3.check(c, rec)); seen += 1
            if len(records) == 2:                                            # the two entries see one region and reach one fit
                a, b = records["integer"]["point"], records["continuous"]["point"]
                assert (a["region_cells"], a["bonds"], a["component_sizes"], a["reason"]) == (b["region_cells"], b["bonds"], b["component_sizes"], b["reason"])
                assert {n: (v.get("within"), v.get("delta"), v.get("level_index")) for n, v in a["indices"].items()} == {n: (v.get("within"), v.get("delta"), v.get("level_index")) for n, v in b["indices"].items()}
    assert seen == 2 * (2 + 1 + 1 + 1 + 1 + 1 + 1 + 5 + 3 + 6 + 3 + 1 + 6) + 2
    p = lambda cls, sub: _point_record(cases[cls][sub], "integer")["point"]
    assert p(23, 4)["indices"]["index"]["status"] == "no contour examined" and p(23, 4)["indices"]["index"]["examined"] == 0     # no admissible contour
    assert p(23, 5)["indices"]["index"]["examined"] == 2 and p(23, 5)["indices"]["index"]["level_index"] == 0                    # a tie: both examined, the lower kept
    assert p(23, 1)["indices"]["index"]["delta"] == 2.0 == E.EPSILON and p(23, 1)["indices"]["index"]["within"] is True          # equality at ε is compatible
    assert p(22, 0)["indices"]["P"]["delta"] == 2.0 and p(22, 0)["indices"]["P"]["lambda_star"] != p(22, 0)["indices"]["H"]["lambda_star"]   # one contour, each index's own label
    assert p(16, 4)["indices"]["strip"]["lambda_star"] == 1.0                # a synthetic index's label is its comparison value


def test_the_whole_level_lifecycle_on_a_selection_of_cases(cases):
    for cls, sub in ((6, 0), (6, 1), (7, 0), (17, 0), (17, 1), (17, 2)):     # not resampled: the observed map or the index settles it
        c = cases[cls][sub]; recs = K3.evaluate(c)
        assert list(recs) == list(c.entries) and all(K3.check(c, r) == [] and r["resampled"] is False and r["stream_key"] == [907, cls, sub] for r in recs.values())
        assert recs["continuous"]["representation"] == "continuous occupancies" and "representation" not in recs["integer"]
    c = cases[23][1]                                                         # resampled, through both entries: 1,000 draws of the declared stream
    recs = K3.evaluate(c)
    for e, r in recs.items():
        assert K3.check(c, r) == [] and r["resampled"] is True and r["declared_stream"] is True and (r["indices"]["index"]["n_C"], r["indices"]["index"]["n_A"], r["indices"]["index"]["n_I"]) == (1000, 0, 0)
        assert r["indices"]["index"] is not None and K3.check(c, r) == K3.check(c, _point_record(c, e))
    c = cases[16][1]                                                         # an adverse case, integer entry
    r = K3.evaluate(c, "integer")["integer"]
    assert K3.check(c, r) == [] and r["indices"]["strip"]["n_A"] == 1000
    assert _refused(K3.evaluate, cases[22][0], "continuous") and _refused(K3.evaluate, cases[24][0], "continuous") and _refused(K3.evaluate, c, "exact")


def test_class_18_typed_counts_through_constructed_resamples(cases):
    want = {0: ((950, 0, 50), "compatible", None), 1: ((949, 1, 50), "unresolved", None), 2: ((0, 950, 50), "adverse", None),
            3: ((949, 0, 51), "not informative", "unstable edge"), 4: ((0, 949, 51), "not informative", "unstable edge")}
    for sub, c in enumerate(cases[18]):
        counts, result, cause = want[sub]
        assert c.multiplicities.shape == (1000, S) and bool(np.all(c.multiplicities.sum(axis=1) == S))
        kinds = [tuple(r) for r in np.unique(c.multiplicities, axis=0).tolist()]
        assert all(k in (tuple([1] * S), tuple([S] + [0] * (S - 1)), tuple([0, S] + [0] * (S - 2))) for k in kinds)        # ones; all on seed 0; all on seed 1
        assert not np.array_equal(c.seeds[0], c.seeds[2]) and not np.array_equal(c.seeds[1], c.seeds[2]) and all(np.array_equal(c.seeds[s], c.seeds[2]) for s in range(3, S))
        r = K3.evaluate(c, "integer")["integer"]
        i = r["indices"]["index"]
        assert (i["n_C"], i["n_A"], i["n_I"]) == counts and (i["result"], i["cause"]) == (result, cause) and r["declared_stream"] is False and K3.check(c, r) == []
        assert r["point"]["informative"] and r["point"]["indices"]["index"]["within"] is True                  # the observed map is compatible in every one of them
    r = K3.evaluate(cases[18][3], "continuous")["continuous"]                # and the continuous entry counts the same draws
    assert (r["indices"]["index"]["n_C"], r["indices"]["index"]["n_A"], r["indices"]["index"]["n_I"]) == (949, 0, 51) and K3.check(cases[18][3], r) == []
    assert _refused(K3.constructed_level, 950, 0, 49) and _refused(K3.constructed_level, 1000, 0, 0.0) and _refused(K3.constructed_level, -1, 1001, 0)


# ======================= checking =======================
def test_check_applies_the_cross_trigger_rule_and_every_named_number(cases):
    import copy
    c = cases[7][0]; good = _point_record(c, "integer")
    assert K3.check(c, good) == []
    wrong_cause = copy.deepcopy(good); wrong_cause["indices"]["P"]["cause"] = "no edge at theta"               # the right record with the wrong cause
    bad = K3.check(c, wrong_cause)
    assert bad and "cross-trigger" in bad[0] and "'no edge at theta'" in bad[0]
    wrong_result = copy.deepcopy(good); wrong_result["indices"]["H"]["result"] = "compatible"; wrong_result["indices"]["H"]["cause"] = None
    assert any("H: result" in b for b in K3.check(c, wrong_result))
    assert K3.check(c, {"point": good["point"], "indices": {"P": good["indices"]["P"]}})                       # an index missing
    both_wrong = copy.deepcopy(good)
    for n in ("P", "H"): both_wrong["indices"][n]["cause"] = "no edge at theta"
    assert any("TA.P: level record" in b for b in K3.check(c, both_wrong))                                     # and the level record on the arm differs
    c = cases[23][1]; good = _point_record(c, "integer")
    for path, value, word in ((("point", "indices", "index", "delta"), 1.0, "fitted discrepancy"), (("point", "indices", "index", "level"), 2.0, "fitted level"),
                              (("point", "indices", "index", "examined"), 2, "contours examined")):
        r = copy.deepcopy(good); node = r
        for k in path[:-1]: node = node[k]
        node[path[-1]] = value
        assert any(word in b for b in K3.check(c, r)), word
    c = cases[15][1]; good = _point_record(c, "integer")
    r = copy.deepcopy(good); r["point"]["component_sizes"] = [160]
    assert any("component sizes" in b for b in K3.check(c, r))
    r = copy.deepcopy(good); r["point"]["region_cells"] = 801
    assert any("region of 801 cells" in b for b in K3.check(c, r))
    c = cases[18][0]; r = {"point": {}, "indices": {"index": {"result": "compatible", "cause": None, "n_C": 951, "n_A": 0, "n_I": 49}}}
    assert any("typed counts [951, 0, 49]" in b for b in K3.check(c, r))
    # what a class states about the certified truth is checked on the certifier's record, not the evaluator's
    c = cases[10][0]; good = _point_record(c, "integer")
    for field, value, word in (("delta", 6.0, "certified discrepancy"),):
        t = copy.deepcopy(c.truth); t["indices"]["index"][field] = value
        assert any(word in b for b in K3.check(c._replace(truth=t), good))
    c = cases[24][0]; good = _point_record(c, "integer")
    t = copy.deepcopy(c.truth); t["indices"]["H"]["level"] = 0.3
    assert any("certified level" in b for b in K3.check(c._replace(truth=t), good))
    c = cases[21][0]; good = _point_record(c, "integer")
    t = copy.deepcopy(c.truth); t["indices"]["index"]["components_map"] = [[100, 9.0], [3900, 0.0]]
    assert "index: the 100-bond component terms are [9.0, 10.0], not 10.0" in K3.check(c._replace(truth=t), good)
    t = copy.deepcopy(c.truth); t["indices"]["index"]["contour_component_sizes"] = [4000]
    assert any("contour component sizes" in b for b in K3.check(c._replace(truth=t), good))


def _altered(record, name, **terms):
    import copy
    r = copy.deepcopy(record); r["point"]["indices"][name]["terms"].update(terms); return r


def test_the_terms_a_class_names_are_checked_on_the_evaluators_record(cases, monkeypatch):
    """L2 round 1, D2: a record with the right category and a wrong named term does not pass."""
    import copy
    for cls, subs in ((10, (0,)), (11, (0,)), (16, range(6)), (21, (0,))):   # the named terms, and the unaltered records pass
        for sub in subs:
            assert "terms" in cases[cls][sub].expected["point"] and all(len(f) == 1 for f in cases[cls][sub].families.values())
    spec = lambda sub: cases[16][sub].expected["point"]["terms"]["strip"]
    assert spec(0) == {"S": [0.0, 3], "no_component_of": [38]} and spec(1) == {"S": [6.569, 3], "global_zero": True, "component": [["C", 40, 6.569, 3]]}
    assert spec(2) == {"S": [6.519, 3], "global_zero": True, "component": [["C", 42, 6.519, 3]]} and [spec(k) for k in (3, 4, 5)] == [{"S": [0.0, 3]}, {"S": [0.707, 3]}, {"S": [0.707, 3]}]
    assert cases[10][0].expected["point"]["terms"] == {"index": {"S": [6.57, 2]}} and cases[11][0].expected["point"]["terms"] == {"index": {"S": [5.0, 6]}}
    assert cases[21][0].expected["point"]["terms"] == {"index": {"component_sizes": {"E": [100, 3900], "C": [100, 3900]}, "component": [["E", 100, 10.0, 9], ["C", 100, 10.0, 9]]}}
    for entry in ("integer", "continuous"):
        c = cases[16][1]; good = _point_record(c, entry); t = good["point"]["indices"]["strip"]["terms"]
        assert K3.check(c, good) == [] and (t["global_E"], t["global_C"]) == (0.0, 0.0) and (40, t["S"]) in [tuple(x) for x in t["components_C"]]
        assert K3.check(c, _altered(good, "strip", global_C=t["S"])) == ["strip: evaluator global terms (0.0, 6.56907469440184), not both 0"]      # "both global terms 0"
        assert any("evaluator global terms" in b for b in K3.check(c, _altered(good, "strip", global_E=1e-9)))
        assert any("evaluator 40-bond component terms on C are []" in b for b in K3.check(c, _altered(good, "strip", components_C=[x for x in t["components_C"] if x[0] != 40])))   # "through the component term"
        assert any("evaluator 40-bond component terms on C" in b for b in K3.check(c, _altered(good, "strip", components_C=[(m, v if m != 40 else 6.0) for m, v in t["components_C"]])))
        assert any("evaluator 40-bond component terms on C" in b for b in K3.check(c, _altered(good, "strip", components_C=list(t["components_C"]) + [(40, t["S"])])))            # one such term, not two
        assert any("evaluator S" in b for b in K3.check(c, _altered(good, "strip", S=6.56)))
        c = cases[16][0]; good = _point_record(c, entry); t = good["point"]["indices"]["strip"]["terms"]
        assert K3.check(c, good) == [] and all(m != 38 for m, _ in t["components_E"] + t["components_C"])
        r = _altered(good, "strip", components_C=list(t["components_C"]) + [(38, 0.0)], resolved_C=t["resolved_C"] + 1)                                # "not checked as a component"
        assert K3.check(c, r) == ["strip: evaluator record checks a 38-bond component"]
        assert K3.check(c, _altered(good, "strip", components_E=list(t["components_E"]) + [(38, 0.0)])) == ["strip: evaluator record checks a 38-bond component"]
        for cls, wrong in ((10, 6.5), (11, 5.000002)):                       # a wrong S with the right category
            c = cases[cls][0]; good = _point_record(c, entry)
            assert K3.check(c, good) == [] and any("evaluator S" in b for b in K3.check(c, _altered(good, "index", S=wrong)))
        c = cases[16][4]; good = _point_record(c, entry)
        assert any("evaluator S" in b for b in K3.check(c, _altered(good, "strip", S=0.5)))
        c = cases[21][0]; good = _point_record(c, entry); t = good["point"]["indices"]["index"]["terms"]
        for side in ("E", "C"):                                              # "the 100-bond term is 10", on each side
            r = _altered(good, "index", **{"components_" + side: [(m, v if m != 100 else 9.0) for m, v in t["components_" + side]]})
            assert K3.check(c, r) == [f"index: evaluator 100-bond component terms on {side} are [9.0], not one of 10.0"]
            r = _altered(good, "index", **{"components_" + side: [(4000, 0.0)]})
            assert any(f"evaluator component sizes on {side} are [4000]" in b for b in K3.check(c, r))
        r = copy.deepcopy(good); del r["point"]["indices"]["index"]["terms"]
        assert any("the evaluator record carries no terms" in b for b in K3.check(c, r))
    # the same terms on the certifier's record
    c = cases[16][1]; good = _point_record(c, "integer")
    t = copy.deepcopy(c.truth); t["indices"]["strip"]["global_contour"] = 6.569
    assert any("certified global terms" in b for b in K3.check(c._replace(truth=t), good))
    c = cases[16][0]; good = _point_record(c, "integer")
    t = copy.deepcopy(c.truth); t["indices"]["strip"]["components_contour"] = t["indices"]["strip"]["components_contour"] + [[38, 0.0]]
    assert any("certified record checks a 38-bond component" in b for b in K3.check(c._replace(truth=t), good))
    # and a case whose certified truth does not have a named term is not built; nor is one that names terms over several contours
    st = K3.strips(); isl = K3.synthetic(K3.index_of(st | K3.block(8, 18, 20, 30)))
    assert K3._case(10, 0, "x", K3.two_valued(st), isl, named={"index": K3.ADVERSE}, point={"terms": {"index": {"S": [6.57, 2]}}}).expected["point"]["terms"]
    for bad in ({"S": [6.5, 2]}, {"global_zero": True, "component": [["C", 42, 6.57, 2]]}, {"no_component_of": [40]}, {"component_sizes": {"C": [100] * 10}}):
        assert _refused(K3._case, 10, 0, "x", K3.two_valued(st), isl, named={"index": K3.ADVERSE}, point={"terms": {"index": bad}})
    two = K3.synthetic(K3.steps_index())
    assert _refused(K3._case, 23, 0, "x", K3.two_valued(K3.band(30, 70)), two, named={"index": K3.COMPATIBLE}, point={"terms": {"index": {"S": [0.0, 3]}}})
    # L2's evaluator, wrong in the mechanism and right in the category, through the whole lifecycle
    real = E._side
    def wrong_side(mine, other, bound):
        answer = real(mine, other, bound)
        if answer is None: return None
        g, comps = answer
        return max([g] + [v for _, v in comps]), comps                       # the largest component term reported as the global term
    monkeypatch.setattr(E, "_side", wrong_side)
    c = cases[16][1]; r = K3.evaluate(c, "integer")["integer"]
    assert (r["indices"]["strip"]["result"], r["indices"]["strip"]["n_A"]) == ("adverse", 1000) and r["point"]["indices"]["strip"]["terms"]["S"] == c.truth["indices"]["strip"]["delta"]
    assert K3.check(c, r) == ["strip: evaluator global terms (0.0, 6.56907469440184), not both 0"]


def test_a_class_passes_exactly_or_on_95_of_100():
    ok, bad = [], ["x"]
    assert K3.class_result(16, [ok] * 12)["result"] == "pass" and K3.class_result(16, [ok] * 11 + [bad])["result"] == "fail"       # deterministic: exact
    assert K3.class_result(16, [ok] * 99 + [bad])["result"] == "fail"       # not 95 in 100: every one
    r = K3.class_result(16, [ok, bad, ok])
    assert (r["cases"], r["passed"], r["failures"], r["noisy"]) == (3, 2, [[1, ["x"]]], False)
    assert K3.class_result(1, [ok] * 95 + [bad] * 5)["result"] == "pass" and K3.class_result(1, [ok] * 94 + [bad] * 6)["result"] == "fail"   # noisy: 95 of 100
    assert K3.class_result(8, [ok] * 100)["passed"] == 100 and K3.class_result(8, [bad] * 100)["result"] == "fail"
    for args in ((1, [ok] * 99), (1, [ok] * 101), (19, [ok]), (20, [ok]), (16, []), (16, [ok, "x"]), (16, [[1]])): assert _refused(K3.class_result, *args)


# ======================= class 19: the arm rule =======================
def test_class_19_sweeps_through_the_placed_arm_rule(cases):
    levels = {}
    def level(sweep, k, kind):                                               # a level of one kind is the same map in every sweep
        if (kind, k) not in levels:
            c = K3.sweep_level(sweep, k)
            if kind == "U": rec = K3.evaluate(c, "integer")["integer"]       # constructed draws: the lifecycle
            else: rec = _point_record(c, "integer")
            assert K3.check(c, rec) == [] and c.cls == 19
            levels[(kind, k)] = K3.synthetic_level_record(rec, "bands")
        return levels[(kind, k)]
    arms = []
    for s, (name, kinds, determination, rule, causes) in enumerate(K3.SWEEPS):
        recs = {k: level(s, k, kinds[k - 1]) for k in range(1, 26) if kinds[k - 1] != "x"}
        assert all(K3.sweep_level(s, k) is None for k in range(1, 26) if kinds[k - 1] == "x")
        arm, bad = K3.arm_of_sweep(s, recs)
        assert bad == [] and (arm["determination"], arm["rule"], list(arm["causes"])) == (determination, rule, list(causes)), name
        arms.append(arm)
    assert [a["determination"] for a in arms] == ["ADVERSE", "NOT DISTINGUISHED", "COMPATIBLE", "COMPATIBLE", "NOT DISTINGUISHED", "NOT DISTINGUISHED", "NOT DISTINGUISHED", "NOT DISTINGUISHED", "no qualified determination"]
    assert [a["rule"] for a in arms] == ["A2", "A4", "A3", "A3", "A4", "A4", "A4", "A4", "A1"]                # each arm rule is exercised
    assert arms[1]["causes"] == ["insufficient informative levels"] and arms[4]["causes"] == arms[5]["causes"] == arms[6]["causes"] == ["isolated adverse level"] and arms[7]["causes"] == ["finite resolution"]
    assert len(arms[0]["informative_levels"]) == 2 and arms[0]["adjacent_adverse_pairs"] == [[C.F9_LEVELS_MICRO[11], C.F9_LEVELS_MICRO[12]]]     # "exactly two informative adjacent adverse levels"
    assert len(arms[3]["rests_on_levels"]) == 3 and len(arms[2]["rests_on_levels"]) == 25 and arms[5]["adjacent_adverse_pairs"] == [] and arms[6]["adjacent_adverse_pairs"] == []
    assert levels[("C", 5)] == O.level_tier("compatible", "compatible", True) and levels[("A", 12)] == O.level_tier("adverse", "adverse", True)
    assert levels[("-", 1)] == O.level_tier(None, None, True, not_informative_cause="no edge at θ") and levels[("U", 12)] == O.level_tier("unresolved", "unresolved", True)
    assert levels[("C", 5)]["discrimination"] == "not adjudicable here"      # one family: no rival
    # the wrong arm for a sweep is reported, with the cross-trigger on its causes
    recs = {k: level(1, k, K3.SWEEPS[1][1][k - 1]) for k in range(1, 26)}
    arm, bad = K3.arm_of_sweep(0, recs)                                      # sweep 1's levels put to sweep 0's expectation
    assert any("determination" in b for b in bad) and any("rule" in b for b in bad)
    arm, bad = K3.arm_of_sweep(6, {k: level(4, k, K3.SWEEPS[4][1][k - 1]) for k in range(1, 26)})
    assert bad == ["the informative levels are not the sweep's"]             # the same determination, rule and cause, from other levels
    arm, bad = K3.arm_of_sweep(7, {k: level(4, k, K3.SWEEPS[4][1][k - 1]) for k in range(1, 26)})
    assert any("cross-trigger" in b for b in bad)                            # NOT DISTINGUISHED for another cause fails
    for args in ((9, 1), (-1, 1), (0, 0), (0, 26), (0, 1.0)): assert _refused(K3.sweep_level, *args)
    c = K3.sweep_level(7, 12)
    assert c.multiplicities.shape == (1000, S) and int((c.multiplicities[:, 0] == S).sum()) == 100 and c.expected["point"]["counts"] == {"bands": [900, 100, 0]}
    on = K3.sweep_level(2, 7).seeds[0] == 300
    assert np.array_equal(on, np.abs(X - 50) <= 17) and np.array_equal(K3.sweep_level(0, 12).seeds[0] == 300, np.roll(np.abs(X - 50) <= 22, 3, axis=0))


# ======================= class 20: pruned against unpruned =======================
def test_class_20_compares_the_pruned_search_with_the_unpruned_one(cases, monkeypatch):
    compared = 0
    for cls in (9, 10, 11, 12, 13, 14, 15, 16, 21, 23, 24):                  # every such case's observed map, through each of its entries
        for c in cases[cls]:
            for e in c.entries:
                assert K3.pruned_against_unpruned(c, None, e) == [], (cls, c.sub, e); compared += 1
    assert compared == 2 * (1 + 1 + 1 + 1 + 1 + 5 + 3 + 6 + 1 + 6) + 1
    c = cases[18][1]
    assert K3.pruned_against_unpruned(c, np.unique(c.multiplicities, axis=0), "integer") == []                # and listed resamples: an invalid, an adverse and a compatible draw
    assert _refused(K3.pruned_against_unpruned, cases[24][0], None, "continuous")
    # a difference between the two searches is reported: a search made to answer wrongly when unpruned
    real = E.evaluate_map
    def lying(counts, weights, families, brute=False):
        out = real(counts, weights, families, brute)
        if brute:
            for v in out["indices"].values():
                if v.get("within"): v["delta"] = v["delta"] + 0.5
        return out
    monkeypatch.setattr(E, "evaluate_map", lying)
    bad = K3.pruned_against_unpruned(cases[23][1], None, "integer")
    assert len(bad) == 1 and "pruned (0, 2.0), unpruned (0, 2.5)" in bad[0]
    def flipping(counts, weights, families, brute=False):
        out = real(counts, weights, families, brute)
        if brute:
            for v in out["indices"].values(): v["within"] = not v["within"]
        return out
    monkeypatch.setattr(E, "evaluate_map", flipping)
    bad = K3.pruned_against_unpruned(cases[23][4], None, "integer")
    assert len(bad) == 1 and "pruned within=False, unpruned within=True" in bad[0]
    def flipping_resamples(counts, weights, families, brute=False):          # and a difference on a listed resample, not the observed map
        out = real(counts, weights, families, brute)
        if brute and not bool(np.all(np.asarray(weights) == 1)):
            for v in out["indices"].values(): v["within"] = not v["within"]
        return out
    monkeypatch.setattr(E, "evaluate_map", flipping_resamples)
    rows = np.unique(c.multiplicities, axis=0)                               # in order: all on seed 1 (flat), ones, all on seed 0 (adverse)
    assert [int(r[0]) for r in rows] == [0, 1, S]
    bad = K3.pruned_against_unpruned(c, rows, "integer")
    assert len(bad) == 1 and bad[0].startswith("map 3, index: pruned within=False, unpruned within=True")
    assert K3.search_coverage(c, "integer")["differences"] == ["map 2, index: pruned within=False, unpruned within=True"]   # the coverage record carries it (regions in order of first row)
    def other_minimizer(counts, weights, families, brute=False):             # the same Δ at another level: the minimizer alone differs
        out = real(counts, weights, families, brute)
        if brute:
            for v in out["indices"].values():
                if v.get("within"): v["level_index"] = v["level_index"] + 1
        return out
    monkeypatch.setattr(E, "evaluate_map", other_minimizer)
    bad = K3.pruned_against_unpruned(cases[23][5], None, "integer")
    assert bad == ["map 0, index: pruned (0, 2.0), unpruned (1, 2.0)"]


def _regions_are_what_they_say(case, entry):
    rows, groups = K3.resample_regions(case, entry)
    seeds = case.seeds if entry == "integer" else K3.occupancies(case.seeds)
    region = E.occupied_region if entry == "integer" else E.occupied_region_continuous
    assert sorted(k for g in groups for k in g) == list(range(rows.shape[0])) and [g[0] for g in groups] == sorted(g[0] for g in groups) and all(g == sorted(g) for g in groups)
    firsts = [region(seeds, rows[g[0]])[0] for g in groups]
    for g, m in zip(groups, firsts):
        for k in (g[0], g[len(g) // 2], g[-1]): assert np.array_equal(region(seeds, rows[k])[0], m)           # rows of a group: one region
    assert all(not np.array_equal(a, b) for i, a in enumerate(firsts) for b in firsts[i + 1:])                # groups: different regions
    return rows, groups


def test_class_20_covers_every_distinct_computed_region_of_a_cases_resamples(cases, monkeypatch):
    """L2 round 1, D3: forty equal seed maps do not make every continuous resample the observed map."""
    c = cases[14][2]                                                         # the graded edge: a cell at θ
    rows, groups = _regions_are_what_they_say(c, "integer")
    assert rows.shape == (1000, S) and np.array_equal(rows, E.resample_multiplicities(c.key)) and groups == [list(range(1000))]   # integers: one region, exactly
    rows, groups = _regions_are_what_they_say(c, "continuous")
    cov = K3.search_coverage(c, "continuous")
    assert cov["regions"] == [[g[0], len(g)] for g in groups] and sum(n for _, n in cov["regions"]) == cov["rows"] == 1000 and cov["maps_compared"] == 1 + len(groups)
    assert cov["differences"] == [] and (cov["class"], cov["sub"], cov["entry"], cov["constructed_rows"]) == (14, 2, "continuous", False)
    if len(groups) > 1:                                                      # where the float sums do tip a cell (they did where L1 and L2 ran this; no platform is pinned)
        point = E.occupied_region_continuous(K3.occupancies(c.seeds), ONES)[0]; other = E.occupied_region_continuous(K3.occupancies(c.seeds), rows[groups[1][0]])[0]
        assert not np.array_equal(point, other) and all(np.array_equal(c.seeds[s], c.seeds[0]) for s in range(S))
    # on any platform: an estimator made to tip one cell on some rows. The observed map alone is then not the coverage.
    real = E.occupied_region_continuous
    def tipping(maps, weights):
        mask, smooth = real(maps, weights)
        if int(weights[0]) >= 3: mask = mask.copy(); mask[50, 50] = not mask[50, 50]
        return mask, smooth
    monkeypatch.setattr(E, "occupied_region_continuous", tipping)
    rows, groups = K3.resample_regions(c, "continuous")
    tipped = [k for k in range(1000) if int(rows[k, 0]) >= 3]
    assert 0 < len(tipped) < 1000 and len(groups) >= 2 and any(g[0] == tipped[0] for g in groups) and all((k in tipped) == (g[0] in tipped) for g in groups for k in g)
    monkeypatch.setattr(E, "occupied_region_continuous", real)
    # constructed rows: the three maps of class 18, through both entries
    for entry in ("integer", "continuous"):
        c = cases[18][1]; rows, groups = _regions_are_what_they_say(c, entry)
        assert np.array_equal(rows, c.multiplicities) and [[g[0], len(g)] for g in groups] == [[0, 949], [949, 1], [950, 50]]
        cov = K3.search_coverage(c, entry)
        assert (cov["maps_compared"], cov["rows"], cov["constructed_rows"], cov["differences"]) == (4, 1000, True, [])
    c = K3.sweep_level(7, 12)                                                # class 19's unresolved level: two maps
    assert [[g[0], len(g)] for g in K3.resample_regions(c, "integer")[1]] == [[0, 900], [900, 100]] and K3.search_coverage(c, "continuous")["maps_compared"] == 3
    for cls, sub in ((22, 0), (10, 0)):                                      # integer rows of equal seed maps are one region; a continuous entry a case does not have is refused
        assert len(K3.resample_regions(cases[cls][sub], "integer")[1]) == 1
    assert _refused(K3.resample_regions, cases[22][0], "continuous") and _refused(K3.search_coverage, cases[24][0], "continuous")
    # a difference on a row that is not the observed map reaches the coverage record
    real_map = E.evaluate_map_continuous
    def flipping_resamples(maps, weights, families, brute=False):
        out = real_map(maps, weights, families, brute)
        if brute and not bool(np.all(np.asarray(weights) == 1)):
            for v in out["indices"].values(): v["within"] = not v["within"]
        return out
    monkeypatch.setattr(E, "evaluate_map_continuous", flipping_resamples)
    cov = K3.search_coverage(cases[18][1], "continuous")
    assert cov["differences"] == ["map 2, index: pruned within=False, unpruned within=True"]                 # map 1 is all ones; map 2 the adverse row; map 3 is not informative


def test_the_pruning_endpoints_are_what_class_23_says_they_are(cases, monkeypatch):
    """L2 round 1, Q5: each endpoint's ownership changed in the evaluator is seen by class 23's own sub-case."""
    def admissible(lo_side, hi_side):
        def fn(self, edge):
            t = (edge.a % 2 == 0).astype(np.int64)
            i = np.where(t == 0, (edge.a - 1) // 2, edge.a // 2); j = np.where(t == 0, edge.b // 2, (edge.b - 1) // 2)
            lo = np.sort(self._lo[t, i, j]); hi = np.sort(self._hi[t, i, j])
            need = (E.QUANTILE[0] * (edge.a.size - 1)) // E.QUANTILE[1] + 1
            return np.flatnonzero(np.searchsorted(lo, self.levels, side=lo_side) - np.searchsorted(hi, self.levels, side=hi_side) >= need)
        return fn
    monkeypatch.setattr(E.IndexFamily, "admissible", admissible("left", "left"))          # the placed rule, written out: lo < l <= hi
    for sub in range(6): assert K3.check(cases[23][sub], _point_record(cases[23][sub], "integer")) == []
    monkeypatch.setattr(E.IndexFamily, "admissible", admissible("right", "left"))         # the lower endpoint made inclusive
    bad = K3.check(cases[23][2], _point_record(cases[23][2], "integer"))
    assert bad == ["index: 2 contours examined, not 1"]                                    # the decision is the same; the count is not
    monkeypatch.setattr(E.IndexFamily, "admissible", admissible("left", "right"))         # the upper endpoint made exclusive
    bad = K3.check(cases[23][1], _point_record(cases[23][1], "integer"))
    assert any("result 'adverse', not 'compatible'" in b for b in bad)


# ======================= the noisy classes =======================
def test_the_noisy_classes_under_a_synthetic_calibration_record(arrays):
    cal = CAL()
    first = {cls: list(K3.noisy_cases(cls, arrays, cal, M, range(1))) for cls in K3.NOISY_CLASSES}
    assert {cls: len(v) for cls, v in first.items()} == {1: 1, 2: 1, 3: 1, 4: 1, 5: 1, 8: 2}
    for cls, cs in first.items():
        for c in cs:
            assert c.entries == ("continuous",) and c.multiplicities is None and type(c.seeds) is np.ndarray and c.seeds.dtype == np.float64 and c.seeds.shape == (S, L, L) and not c.seeds.flags.writeable
            lv = K3.noisy_level(cls, c.sub, 0, M, arrays)
            assert np.array_equal(c.seeds, G.sample(lv, cal)) and c.key == lv.evaluator_key == (M, 907, 1 if cls == 2 else cls, c.sub, 0)
            assert lv.noise_key == (K3.CORPUS_STREAM_ROLE, M, 1 if cls == 2 else cls, c.sub, 0, 0, 0, 1) and lv.c_sigma == 1.0
            assert c.truth["exact_map"] is False and {n: tuple(v) for n, v in c.expected["indices"].items()} == {n: K3._result_of(t) for n, t in c.truth["indices"].items()}
    z = lambda om: (om - om.min()) / (om.max() - om.min())
    tb_p, tb_h = G.canonical_array(arrays, "TB", "P"), G.canonical_array(arrays, "TB", "H")
    assert np.array_equal(K3.noisy_level(1, 0, 0, M, arrays).mu0, 0.06 + 0.40 * z(tb_p)) and np.array_equal(K3.noisy_level(3, 0, 0, M, arrays).mu0, 0.06 + 0.40 * z(tb_h))
    assert np.array_equal(K3.noisy_level(4, 0, 0, M, arrays).mu0, 0.06 + 0.40 * z(G.class_4_map(tb_p))) and np.array_equal(K3.noisy_level(5, 0, 0, M, arrays).mu0, 0.06 + 0.40 * z(G.canonical_array(arrays, "TA", "P")))
    td = G.canonical_array(arrays, "TD-4-2", "P")
    assert np.array_equal(K3.noisy_level(8, 0, 0, M, arrays).mu0, 0.06 + 0.40 * z(np.roll(td, 1, axis=0))) and np.array_equal(K3.noisy_level(8, 1, 0, M, arrays).mu0, 0.06 + 0.40 * z(np.roll(td, 3, axis=0)))
    # classes 1 and 2 are "the same maps", scored as the two arms
    assert np.array_equal(first[1][0].seeds, first[2][0].seeds) and first[1][0].key == first[2][0].key and first[1][0].arms == (("TB", "P"),) and first[2][0].arms == (("TB", "H"),)
    assert first[1][0].expected["levels"] == {"TB.P": O.level_tier("compatible", "adverse", False)} and first[1][0].expected["levels"]["TB.P"]["discrimination"] == "rival excluded"
    assert first[2][0].expected["levels"] == {"TB.H": O.level_tier("adverse", "compatible", False)} and first[2][0].expected["levels"]["TB.H"]["discrimination"] == "follows rival"
    assert first[3][0].expected["levels"] == {"TB.H": O.level_tier("compatible", "adverse", False), "TB.P": O.level_tier("adverse", "compatible", False)}     # "with indices exchanged"
    assert first[4][0].expected["levels"]["TB.P"]["discrimination"] == first[4][0].expected["levels"]["TB.H"]["discrimination"] == "follows neither"
    assert first[5][0].expected["levels"]["TA.P"] == O.level_tier("compatible", "compatible", True) and first[5][0].expected["levels"]["TA.P"]["discrimination"] == "not adjudicable here"
    assert first[8][0].expected["indices"]["P"] == ["compatible", None] and first[8][1].expected["indices"]["P"] == ["adverse", None]
    t = lambda cls, sub, n: first[cls][sub].truth["indices"][n]["delta"]
    assert t(1, 0, "P") <= 2.0 < t(1, 0, "H") and t(3, 0, "H") <= 2.0 < t(3, 0, "P") and min(t(4, 0, "P"), t(4, 0, "H")) > 2.0 and t(5, 0, "P") <= 2.0       # "each truth certified"
    assert first[8][0].truth["indices"]["P"]["band"] == "1.0" and first[8][1].truth["indices"]["P"]["band"] == "3.0"            # "certified Δ* = 1.0 ... 3.0"
    # a case has its own noise: case 1 is another sample; another master, another again
    a = list(K3.noisy_cases(5, arrays, cal, M, range(1, 2)))[0]; b = list(K3.noisy_cases(5, arrays, cal, M + 1, range(1)))[0]
    assert not np.array_equal(a.seeds, first[5][0].seeds) and not np.array_equal(b.seeds, first[5][0].seeds) and a.key == (M, 907, 5, 0, 1)
    # one noisy case through the continuous entry
    c = first[8][0]; r = K3.evaluate(c)["continuous"]
    assert K3.check(c, r) == [] and r["representation"] == "continuous occupancies" and r["declared_stream"] is True and r["stream_key"] == [M, 907, 8, 0, 0]
    # class 8's certified discrepancies are exactly 1.0 and 3.0, and are part of what the case must have (L2 round 1, D1)
    assert K3.NOISY_CERTIFIED == {8: ({"P": 1.0, "H": 1.0}, {"P": 3.0, "H": 3.0})}
    assert [first[8][k].expected["point"] for k in (0, 1)] == [{"certified_delta_exact": {"P": 1.0, "H": 1.0}}, {"certified_delta_exact": {"P": 3.0, "H": 3.0}}]
    assert [first[8][k].truth["indices"][n]["delta"] for k in (0, 1) for n in ("P", "H")] == [1.0, 1.0, 3.0, 3.0] and all("point" not in first[cls][0].expected for cls in (1, 2, 3, 4, 5))
    import copy
    assert Q.band(1.04) == "1.0" and round(1.04, 1) == 1.0 and round(3.04, 1) == 3.0
    for k, off in ((0, 1.04), (1, 3.000000001)):                             # inside the "1.0" band, inside the printed place: not exactly the value
        t = copy.deepcopy(first[8][k].truth); t["indices"]["H"]["delta"] = off
        assert K3.check(first[8][k]._replace(truth=t), r if k == 0 else {"point": {}, "indices": {n: {"result": "adverse", "cause": None} for n in ("P", "H")}, "resampled": True})[-1] == f"H: certified discrepancy {off!r}, not exactly {float(1 + 2 * k)}"
    sparse = [0.02] * 50; sparse[4] = 0.42; sparse[5] = 0.32                  # L2's table: the one-cell case certifies at sqrt(2), still compatible
    try: list(K3.noisy_cases(8, arrays, K.synthetic_record(sparse, 0.0), M, range(1))); refused = None
    except K3.F9CorpusError as err: refused = str(err)
    assert refused is not None and "1.4142135623730951" in refused and "is not the named {'P': 1.0, 'H': 1.0}" in refused
    real_certify = Q.certify_level
    for which, off in ((0, 1.04), (1, 3.04)):                                # either sub-case, by a certifier made to answer otherwise: the same category, the same printed place, the same band
        calls = []
        def certify(population, families):
            out = real_certify(population, families); calls.append(1)
            if len(calls) == which + 1: out["indices"]["PH"[len(calls) % 2]]["delta"] = off   # one index only: H in the first sub-case, P in the second
            return out
        K3.Q.certify_level = certify
        try: assert _refused(lambda: list(K3.noisy_cases(8, arrays, cal, M, range(1))))
        finally: K3.Q.certify_level = real_certify
    assert len(list(K3.noisy_cases(8, arrays, cal, M, range(1)))) == 2
    def other_category(population, families):                               # a class that names no number: the category alone refuses it
        out = real_certify(population, families); out["indices"]["H"]["within_epsilon"] = not out["indices"]["H"]["within_epsilon"]
        return out
    K3.Q.certify_level = other_category
    try: assert _refused(lambda: list(K3.noisy_cases(5, arrays, cal, M, range(1)))) and _refused(lambda: list(K3.noisy_cases(1, arrays, cal, M, range(1))))
    finally: K3.Q.certify_level = real_certify
    assert len(list(K3.noisy_cases(5, arrays, cal, M, range(1)))) == 1
    # a class whose truth is not the named one under a calibration record is not built
    loud = K.synthetic_record([0.6] * 50, 0.0)
    assert _refused(lambda: list(K3.noisy_cases(8, arrays, loud, M, range(1))))
    for bad in ((6, 0, 0), (1, 1, 0), (8, 2, 0), (1, 0, 100), (1, 0, -1), (1, 0, 1.0)): assert _refused(K3.noisy_level, *bad, M, arrays)
    assert _refused(K3.noisy_level, 1, 0, 0, R.RETIRED_MASTERS[0], arrays) and _refused(lambda: list(K3.noisy_cases(6, arrays, cal, M)))
    assert _refused(lambda: list(K3.noisy_cases(1, arrays, dict(cal, ell_c=9.0), M, range(1))))


# ======================= nothing placed is touched =======================
PLACED = {  # LF identities at 803ab4f (main after the Q2 placement)
    "f9/__init__.py": "7bc7272e9c9226abced656ecda88f05f843565ffce52f2ad0730d227c5ed914e",
    "f9/calibration.py": "c3a1d169bb2b1333c083699cf331dbd2a4fad5d033b96a359b54c75999fbaaff",
    "f9/certification.py": "6a09ccb4cf80391740198dc371537186f3d0289c90bd35338099164c552843a4",
    "f9/closure.py": "7c20206595b7a518a149fa170a9c9f8b1e28bbfd395582b7859c72b2bfc9aef9",
    "f9/config.py": "5295fef5e21e8350a41d5a57d11f8589272714dc75a179a282043f989f6bf6bb",
    "f9/dynamics.py": "34bc6843c9a354746a2cccd4f32c7422456aff9acc17b1cb6df1b48a21d1f82e",
    "f9/evaluator.py": "b85bc135ec2455a0b3620b240832cfe7488403584e36d6266bbdba4ef62d1720",
    "f9/evaluator_reports.py": "9c60717553a8419fd248f587845499792e79c73b97f5728f662ab1ca58521606",
    "f9/family.py": "ca24373856eab9079055ed15878a14bf229657b19ae087e25ee9fca374684bd1",
    "f9/fidelity_reports.py": "0de2f2d00e2e481b395ce0d94d4127ba1f20cbbb0187e7aeeca93bc1516e183a",
    "f9/generators.py": "da99edab9dafc66df8d8e68a28433333a4bd84004f738b55dbc4c93030e949ca",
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


def test_everything_placed_before_q3_is_byte_unchanged_and_does_not_reach_the_corpus():
    for rel, want in PLACED.items():
        path = os.path.join(PKG, *rel.split("/"))
        assert _sha_lf(path) == want, rel
        text = open(path, encoding="utf-8").read()
        assert "import corpus" not in text and ".corpus" not in text and "K3" not in text, rel   # no placed module, the evaluator least of all, reaches the corpus module
    # Subset form: the folder holds these and the new module, and is not required to hold nothing else.
    assert {r.split("/")[1] for r in PLACED} | {"corpus.py"} <= {fn for fn in os.listdir(os.path.join(PKG, "f9")) if fn.endswith(".py")}
    h = hashlib.sha256()
    for sub in ("", "e1", "f8", "gates"):
        d = os.path.join(PKG, sub)
        for fn in sorted(os.listdir(d)):
            if fn.endswith(".py"): h.update((sub + "/" + fn if sub else fn).encode()); h.update(bytes.fromhex(_sha_lf(os.path.join(d, fn))))
    assert h.hexdigest() == UNTOUCHED
