"""tests/test_f9_m6c.py — Flight 9 module M6, part 3: the fidelity summaries of contract §1.2′ (ii) and (iii) with
their uncertainty (§5.7 row 4) as F9 Interpretation 002 fixes them, and the assembly of items (i) and (iv)
(`f9/fidelity_reports.py`).

No lattice run is made, no run record is read, and no summary is computed on output of the rule. Every seed map is
constructed here from a fixed generator or by hand; the contract objects used are index geometry (the identity
bundle's arrays) and the site closure of those indices. The summaries are checked against a second implementation
written in this file from the interpretation's sentences: the region from an integer inequality, the edge cells from
the edge's bond midpoints, the distances by brute force over bond pairs, the quantiles and percentiles by numpy."""
import hashlib
import json
import math
import os

import numpy as np
import pytest

from mfa_instrument.f9 import closure as CL
from mfa_instrument.f9 import config as C
from mfa_instrument.f9 import dynamics as D
from mfa_instrument.f9 import evaluator as E
from mfa_instrument.f9 import evaluator_reports as X
from mfa_instrument.f9 import fidelity_reports as F
from mfa_instrument.f9 import geometry as G
from mfa_instrument.f9 import identities as I
from mfa_instrument.f9 import outcomes as O
from mfa_instrument.f9 import reports as REP
from mfa_instrument.f9 import spectral as SP
from mfa_instrument.f9 import terrain as T

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.join(HERE, "..", "mfa_instrument")
L, N, S, TAIL = C.F9_GRID, C.F9_N_CELLS, C.F9_N_SEEDS, C.F9_TAIL_TICKS
M = 777                                                                      # a test master
ONES = np.ones(S, dtype=np.int64)
GRID = C.F9_LEVELS_MICRO
RNG = lambda *k: np.random.Generator(np.random.PCG64(np.random.SeedSequence([6, 6, 3] + list(k))))
T0_OK = {k: (40 if k >= 1_100_000 else 0) for k in GRID}                      # a constructed T0 sweep with κ̂_c = 1.10
NO_EDGE, BELOW = "no edge at theta", "below the informative minimum"


def _refused(fn, *a, **k):
    try: fn(*a, **k)
    except (C.F9ConfigError, E.F9EvaluatorError, O.F9OutcomeError): return True
    return False


@pytest.fixture(scope="module")
def world(tmp_path_factory):
    d = str(tmp_path_factory.mktemp("f9_identities_m6c"))
    I.write_bundle(d)
    rec, arr = I.load_bundle(d)
    return {"arms": {a: D.arm_context(rec, arr, *a) for a in (("T0", "P"), ("TA", "P"), ("TB", "H"))},
            "families": {t: E.index_families(arr, t) for t in ("TA", "TB")}}


def _profile(arm, rng, top):
    """Integer seed maps whose mean rises with the arm's index from 0 to about top·1000 (constructed; no rule)."""
    lam = arm.lam
    return rng.binomial(TAIL, top * (lam - lam.min()) / (lam.max() - lam.min()), size=(S, L, L)).astype(np.int64)


def _block(k):
    """k seeds fully active on rows 20..59, the rest empty: p̃ = k/40 inside the block (exactly θ at k = 8)."""
    c = np.zeros((S, L, L), dtype=np.int64); c[:k, 20:60, :] = TAIL
    return c


@pytest.fixture(scope="module")
def ta(world):
    arm, fam = world["arms"][("TA", "P")], world["families"]["TA"]
    counts = _profile(arm, RNG(1), 0.9)
    level = 1_500_000
    key = F.level_key(M, "TA", "P", level, "realization")
    ev = E.evaluate_level(counts, fam, key)
    return {"arm": arm, "fam": fam, "counts": counts, "level": level, "key": key, "ev": ev,
            "out": F.fidelity_level(counts, arm, level, "realization", key, families=fam, t0_survivors=T0_OK)}


# ======================= a second implementation, from the interpretation's sentences =======================
def _region(total):
    box = sum(np.roll(np.roll(total, a, 0), b, 1) for a in (-1, 0, 1) for b in (-1, 0, 1))
    return box * 10 >= 2 * 9 * S * TAIL                                       # p̃ ≥ 0.20 on integers, ties included


def _cells_from_bonds(mask):
    """Inside and outside edge cells from the edge's bond midpoints: a bond at (i + ½, j) joins (i, j) and (i + 1, j)."""
    inside = np.zeros((L, L), dtype=bool); outside = np.zeros((L, L), dtype=bool)
    for x, y in G.edge(mask).points:
        if x != int(x): a, b = (int(x - 0.5) % L, int(y) % L), (int(x + 0.5) % L, int(y) % L)
        else: a, b = (int(x) % L, int(y - 0.5) % L), (int(x) % L, int(y + 0.5) % L)
        assert mask[a] != mask[b]
        for cell in (a, b): (inside if mask[cell] else outside)[cell] = True
    return inside, outside


def _why_not(mask):
    n = int(mask.sum())
    if n in (0, N): return NO_EDGE
    if n < 100 or N - n < 100 or G.edge(mask).n_bonds < 40: return BELOW
    return None


def _torus(a, b):
    d = np.abs(a[:, None, :] - b[None, :, :]); d = np.minimum(d, L - d)
    return np.sqrt((d ** 2).sum(axis=2)).min(axis=1)                          # each bond of a: distance to the nearest bond of b


def _S(mask_a, mask_b):
    ea, eb = G.edge(mask_a), G.edge(mask_b)
    da, db = _torus(ea.points, eb.points), _torus(eb.points, ea.points)
    terms = [float(np.quantile(da, 0.95)), float(np.quantile(db, 0.95))]
    comps = {"a": [], "b": []}
    for side, e, d in (("a", ea, da), ("b", eb, db)):
        for k, n in enumerate(e.component_sizes()):
            if n >= 40: comps[side].append((n, float(np.quantile(d[e.component == k], 0.95))))
    return max(terms + [v for _, v in comps["a"] + comps["b"]]), terms[0], terms[1], comps


def _m_ref(m, sel, kappa):
    x = m[sel]; q = np.quantile(x, [0.25, 0.5, 0.75])
    return {"cells": int(sel.sum()), "min": float(x.min()), "q25": float(q[0]), "median": float(q[1]), "q75": float(q[2]), "max": float(x.max()),
            "median_minus_1": float(q[1]) - 1.0, "median_minus_kappa_c_t0": float(q[1]) - kappa}


def _e_ref(e, sel):
    x = e[sel]
    return {"bias": float(x.sum() / x.size), "rmse": float(np.linalg.norm(x) / math.sqrt(x.size)), "max_abs": float(max(x.max(), -x.min()))}


def _reference(counts, arm, level, key, kappa, p_star, closure_mask, edge_m=True):
    """Every scalar on the observed map (index 0) and on the 1,000 draws (1..1000): name -> list of value or cause."""
    m = SP.gain(level, arm.g_spec) * arm.lam * C.F9_DT / C.q_deact()
    rows = {}
    mult = E.resample_multiplicities(key)
    closure_ok = closure_mask is not None and _why_not(closure_mask) is None
    for w in [ONES] + list(mult):
        total = np.tensordot(w, counts, axes=(0, 0)); mask = _region(total); why = _why_not(mask)
        e = total / 40000.0 - p_star if p_star is not None else None
        row = {"n.region": int(mask.sum()), "n.complement": int(N - mask.sum()), "under": why == BELOW}
        if e is not None:
            for f, v in _e_ref(e, np.ones((L, L), dtype=bool)).items(): row[f"e.whole.{f}"] = v
            for u, sel, cause in (("region", mask, "the region is empty"), ("complement", ~mask, "the complement is empty")):
                ref = _e_ref(e, sel) if sel.any() else None
                for f in F.E_FIELDS: row[f"e.{u}.{f}"] = cause if ref is None else ref[f]
        if edge_m:
            sides = _cells_from_bonds(mask) if why != NO_EDGE else (None, None)
            for side, sel in zip(F.SIDES, sides):
                ref = None if sel is None else _m_ref(m, sel, kappa)
                for f in F.M_FIELDS: row[f"m.{side}.{f}"] = NO_EDGE if ref is None else ref[f]
        if closure_ok:
            s = None if why is not None else _S(mask, closure_mask)
            for f, k in zip(F.S_FIELDS, range(3)): row[f"S.{f}"] = why if s is None else s[k]
            if s is not None: row["S.components"] = s[3]
        for k, v in row.items(): rows.setdefault(k, []).append(v)
    return rows


def _check_scalar(rec, series, tol=1e-9):
    """One scalar record against its reference series (observed first, then the 1,000 draws)."""
    obs, draws = series[0], series[1:]
    if isinstance(obs, str): assert rec["observed"] is None and obs in rec["observed_causes"], (rec, obs)
    else: assert rec["observed_causes"] == [] and abs(rec["observed"] - obs) <= tol * max(1.0, abs(obs)), (rec["observed"], obs)
    d = rec["draws"]
    vals = [v for v in draws if not isinstance(v, str)]
    causes = {}
    for v in draws:
        if isinstance(v, str): causes[v] = causes.get(v, 0) + 1
    assert d["assessed"] is True and d["attempts"] == 1000 and d["defined"] == len(vals) and d["undefined_causes"] == dict(sorted(causes.items())), (d, causes)
    if vals:
        lo, hi = np.quantile(np.array(vals, dtype=np.float64), [0.025, 0.975])
        assert abs(d["p2_5"] - lo) <= tol * max(1.0, abs(lo)) and abs(d["p97_5"] - hi) <= tol * max(1.0, abs(hi)), (d, lo, hi)
    else:
        assert d["p2_5"] is None and d["p97_5"] is None


def _closure_mask(arm, level, obj):
    p = CL.site_closure(arm, level, obj)["map"]
    if p is None: return None, None
    sm = sum(np.roll(np.roll(p, a, 0), b, 1) for a in (-1, 0, 1) for b in (-1, 0, 1)) / 9.0
    return p, sm >= 0.2


def _check_level(out, counts, arm, level, key, obj, kappa=1.1):
    """A whole non-T0 record against the second implementation."""
    p_star, cmask = _closure_mask(arm, level, obj)
    edge_m = obj == "realization"
    ref = _reference(counts, arm, level, key, kappa, p_star, cmask, edge_m)
    if edge_m:
        for side in F.SIDES:
            for f in F.M_FIELDS: _check_scalar(out["edge_cells"][side][f], ref[f"m.{side}.{f}"])
        assert out["edge_cells"]["draws_under_resolved"] == sum(ref["under"][1:]) and out["edge_cells"]["under_resolved"] == ref["under"][0]
    else:
        assert out["edge_cells"]["status"] == "not applicable"
    for u in F.SETS:
        for f in F.E_FIELDS: _check_scalar(out["occupancy"][u][f], ref[f"e.{u}.{f}"])
    _check_scalar(out["occupancy"]["region_cells"], ref["n.region"]); _check_scalar(out["occupancy"]["complement_cells"], ref["n.complement"])
    if "S.S" in ref:
        for f in F.S_FIELDS: _check_scalar(out["edges"][f], ref[f"S.{f}"])
    return ref


# ======================= declaration and small pieces =======================
def test_declaration_and_registered_values():
    assert F.verify_fidelity_reports_declaration() == F.FIDELITY_REPORTS_DECLARATION_SHA256_LITERAL == C.frozen_digest(F.FIDELITY_REPORTS_DECLARATION)
    d = dict(F.FIDELITY_REPORTS_DECLARATION)
    assert d["interpretation_sha256"] == "be9fae842c04e9088e47a0c398db78c88ab93bd208e4b7a5c13149cfb5f7636e" == F.INTERPRETATION_SHA256
    assert d["evaluator_declaration"] == E.EVALUATOR_DECLARATION_SHA256_LITERAL and d["closure_declaration"] == CL.CLOSURE_DECLARATION_SHA256_LITERAL
    # the two other report modules are not imported (see the module docstring): their digests are literals, equal to the placed ones
    assert d["m6_part1_declaration"] == F.PART1_DECLARATION_SHA256 == REP.REPORTS_DECLARATION_SHA256_LITERAL == REP.verify_reports_declaration()
    assert d["m6_part2_declaration"] == F.PART2_DECLARATION_SHA256 == X.EVALUATOR_REPORTS_DECLARATION_SHA256_LITERAL == X.verify_evaluator_reports_declaration()
    assert F.SKELETON_OBJECT_CODE == X.SKELETON_OBJECT_CODE == 1 and F.QUARTILES == REP.QUARTILES
    for t, c in C.F9_ARMS:                                                    # the skeleton key written here is part 2's, on every arm and level
        for lv in GRID: assert F.level_key(M, t, c, lv, "skeleton") == X.skeleton_level_key(M, t, c, lv) and F.level_key(M, t, c, lv, "realization") == E.arm_level_key(M, t, c, lv)
    assert _refused(F.level_key, M, "T0", "H", 1_000_000, "skeleton") and _refused(F.level_key, 2 ** 64, "TA", "P", 1_000_000, "skeleton")
    assert (F.THETA, F.NEAR_THETA, F.PERCENTILES, F.OCC_DENOMINATOR, F.OBJECTS) == (0.2, 1e-9, (1, 39), 40_000, ("skeleton", "realization"))
    assert F.KIND == "fidelity; never scored" and issubclass(F.F9FidelityReportError, C.F9ConfigError)
    assert (E.CAUSE_NO_EDGE, E.CAUSE_BELOW_MINIMUM, E.CAUSE_NO_CONTOUR, CL.CAUSE_UNAVAILABLE, CL.CAUSE_REFERENCE) == \
        (NO_EDGE, BELOW, "no eligible contour", "comparator unavailable", "reference unavailable")        # the contract's causes, unchanged
    assert F.level_key(M, "TA", "P", 1_000_000, "realization") == E.arm_level_key(M, "TA", "P", 1_000_000)
    assert F.level_key(M, "TA", "P", 1_000_000, "skeleton") == X.skeleton_level_key(M, "TA", "P", 1_000_000) == E.arm_level_key(M, "TA", "P", 1_000_000) + (1,)
    assert _refused(F.level_key, M, "TA", "P", 1_000_000, "skeleton_low") and _refused(F.level_key, M, "TA", "P", 1_025_000, "realization")


def test_edge_cells_are_the_distinct_endpoints_of_the_edges_bonds():
    rng = RNG(2)
    masks = [rng.random((L, L)) < p for p in (0.02, 0.5, 0.97)]
    disc = np.hypot(*np.meshgrid(np.arange(L) - 30, np.arange(L) - 70, indexing="ij")) < 12
    one = np.zeros((L, L), dtype=bool); one[0, 0] = True                      # a single cell across the periodic seam
    plus = np.zeros((L, L), dtype=bool); plus[50, 49:52] = True; plus[49:52, 50] = True
    for mask in masks + [disc, one, ~one, plus]:
        inside, outside = F.edge_cells(mask)
        ri, ro = _cells_from_bonds(mask)
        assert np.array_equal(inside, ri) and np.array_equal(outside, ro)
        assert not (inside & ~mask).any() and not (outside & mask).any()
    inside, outside = F.edge_cells(plus)
    assert (int(inside.sum()), int(outside.sum())) == (4, 8)                  # the centre of the plus has no bond; each outside cell counts once
    assert G.edge(plus).n_bonds == 12                                         # twelve bonds, eight distinct outside cells: a corner cell is on two
    for empty in (np.zeros((L, L), dtype=bool), np.ones((L, L), dtype=bool)):
        a, b = F.edge_cells(empty); assert not a.any() and not b.any()
    assert _refused(F.edge_cells, np.zeros((L, L))) and _refused(F.edge_cells, np.zeros((L, L - 1), dtype=bool))


def test_quartiles_are_part_ones():
    rng = RNG(7)
    for n in (1, 2, 3, 4, 5, 8, 24, 28, 101, 1000):
        x = np.sort(rng.normal(size=n))
        assert F.quartiles(x) == REP.quartiles(x)
        want = np.quantile(x, [0.25, 0.5, 0.75])
        assert all(abs(a - b) < 1e-12 for a, b in zip(F.quartiles(x), want))
    assert F.quartiles(np.array([1.0, 2.0, 4.0, 8.0])) == [1.75, 3.0, 5.0] and _refused(F.quartiles, np.array([]))


def test_percentiles_by_the_declared_rule():
    assert F.percentiles(np.array([])) is None
    assert F.percentiles(np.array([3.5])) == [3.5, 3.5]
    assert F.percentiles(np.arange(41.0)) == [1.0, 39.0]                      # n − 1 = 40: the fortieths fall on order statistics
    assert F.percentiles(np.array([0.0, 10.0])) == [0.25, 9.75]
    rng = RNG(3)
    for n in (2, 3, 7, 40, 41, 999, 1000):
        x = rng.normal(size=n)
        got = F.percentiles(x)
        want = np.quantile(x, [0.025, 0.975])
        assert abs(got[0] - want[0]) < 1e-12 and abs(got[1] - want[1]) < 1e-12
        xs = np.sort(x)
        for j, g in zip((1, 39), got):                                       # the written rule, in exact index arithmetic
            k, r = divmod(j * (n - 1), 40)
            assert g == (xs[k] if r == 0 else xs[k] + (xs[k + 1] - xs[k]) * (r / 40))
    assert F.percentiles(np.array([5.0, 1.0, 3.0])) == F.percentiles(np.array([1.0, 3.0, 5.0]))      # the order given does not matter


def test_closure_geometry_is_steps_one_to_four_on_the_float_map():
    ii, jj = np.meshgrid(np.arange(L), np.arange(L), indexing="ij")
    p = 1.0 / (1.0 + np.exp((np.hypot(ii - 50, jj - 50) - 25) / 3.0))
    g = F.closure_geometry(p)
    sm = np.zeros((L, L))
    for i in range(L):
        for j in range(L):
            sm[i, j] = sum(p[(i + a) % L, (j + b) % L] for a in (-1, 0, 1) for b in (-1, 0, 1))
    assert np.max(np.abs(sm / 9.0 - E.box_sum(p) / 9.0)) < 1e-15
    mask = E.box_sum(p) / 9.0 >= 0.2
    e = G.edge(mask)
    assert np.array_equal(g["_mask"], mask) and (g["region_cells"], g["bonds"], g["component_sizes"]) == (int(mask.sum()), e.n_bonds, list(e.component_sizes()))
    assert g["informative"] and g["reason"] is None and g["cause"] is None and g["cells_within_1e-9_of_theta"] == 0 and "does not apply" in g["step9"]
    flat = F.closure_geometry(np.full((L, L), 0.25))                          # 9 × 0.25 and the division are exact
    assert (flat["region_cells"], flat["bonds"], flat["informative"], flat["cause"]) == (N, 0, False, "closure map: no edge at theta")
    low = F.closure_geometry(np.full((L, L), 0.125))
    assert (low["region_cells"], low["cause"], low["cells_within_1e-9_of_theta"]) == (0, "closure map: no edge at theta", 0)
    patch = np.full((L, L), 0.125); patch[10:16, 10:16] = 0.875               # a small patch: an edge, under step 4's minimums
    t = F.closure_geometry(patch)
    assert t["cause"] == "closure map: below the informative minimum" and 0 < t["region_cells"] < 100 and 0 < t["bonds"] < 40
    rows = np.full((L, L), 0.0); rows[20:60, :] = 0.25; rows[20, :] = 0.5; rows[59, :] = 0.5
    sm = E.box_sum(rows) / 9.0                                                # every summand is a multiple of 1/4: the sums are exact
    assert sm[19, 0] == 0.5 / 3 and sm[20, 0] == 0.25 and F.closure_geometry(rows)["region_cells"] == int((sm >= 0.2).sum()) == 40 * L
    # A map at θ itself is decided by the rounding of the declared accumulation, with no tolerance (Point 6; declaration 6):
    # nine additions of 0.2 divided by 9.0 give 0.19999999999999998, so the region is empty. The near-θ count shows it.
    at = F.closure_geometry(np.full((L, L), 0.2))
    assert float((E.box_sum(np.full((L, L), 0.2)) / 9.0)[0, 0]) == 0.19999999999999998
    assert (at["region_cells"], at["cells_within_1e-9_of_theta"], at["cause"]) == (0, N, "closure map: no edge at theta")
    up = float(np.nextafter(0.2, 1.0))                                        # the next float above 0.2: its 3×3 mean is θ exactly, and a tie is in the region
    assert float((E.box_sum(np.full((L, L), up)) / 9.0)[0, 0]) == 0.2 == F.THETA and F.closure_geometry(np.full((L, L), up))["region_cells"] == N
    near = np.full((L, L), 0.2 + 5e-10)
    assert F.closure_geometry(near)["cells_within_1e-9_of_theta"] == N and F.closure_geometry(np.full((L, L), 0.2 + 5e-9))["cells_within_1e-9_of_theta"] == 0
    for bad in (p.astype(np.float32), p[:50], np.where(ii == 0, np.nan, p), p + 1.0, -p):
        assert _refused(F.closure_geometry, bad)


# ======================= a whole realization level against the second implementation =======================
def test_a_realization_level_against_the_second_implementation(ta):
    out, arm, counts, level, key = ta["out"], ta["arm"], ta["counts"], ta["level"], ta["key"]
    ref = _check_level(out, counts, arm, level, key, "realization")
    assert out["lattice"]["informative"] and out["closure"]["geometry"]["informative"] and "S.S" in ref
    assert min(ref["m.inside.cells"]) > 100 and len(set(ref["m.inside.cells"])) > 1          # the draws differ: a range is being measured
    assert out["edge_cells"]["inside"]["cells"]["draws"]["defined"] == 1000 == out["edges"]["S"]["draws"]["defined"]
    # Point 3: the two contrasts are the median shifted by constants, on the observed map and in the ranges
    for side in F.SIDES:
        b = out["edge_cells"][side]
        assert b["median_minus_1"]["observed"] == b["median"]["observed"] - 1.0 and b["median_minus_kappa_c_t0"]["observed"] == b["median"]["observed"] - 1.1
        assert abs(b["median_minus_kappa_c_t0"]["draws"]["p2_5"] - (b["median"]["draws"]["p2_5"] - 1.1)) < 1e-12
    r = out["edge_cells"]["reference_t0"]
    assert (r["available"], r["kappa_c_micro"], r["kappa_c"], r["bracket_micro"], r["lower_unbracketed"]) == (True, 1_100_000, 1.1, [1_050_000, 1_100_000], False)
    m = SP.local_m(arm.lam, SP.gain(level, arm.g_spec))
    assert out["edge_cells"]["local_m_sha256"] == hashlib.sha256(T.serialize(m)).hexdigest()
    assert (out["edge_cells"]["local_m_min"], out["edge_cells"]["local_m_max"]) == (float(m.min()), float(m.max()))
    # Point 5: the regional counts partition the lattice; the cell of the largest |e| by the tie rule
    occ = out["occupancy"]
    assert occ["region_cells"]["observed"] + occ["complement_cells"]["observed"] == N == out["lattice"]["region_cells"] + occ["complement_cells"]["observed"]
    p_star, cmask = _closure_mask(arm, level, "realization")
    e = counts.sum(axis=0) / 40000.0 - p_star
    mask = _region(counts.sum(axis=0))
    for u, sel in (("whole", np.ones((L, L), dtype=bool)), ("region", mask), ("complement", ~mask)):
        best = max(((abs(e[i, j]), -i, -j) for i in range(L) for j in range(L) if sel[i, j]))
        assert occ[u]["max_abs_cell"] == [-best[1], -best[2]] and abs(occ[u]["max_abs"]["observed"] - best[0]) < 1e-15
    assert occ["whole"]["rmse"]["observed"] >= abs(occ["whole"]["bias"]["observed"]) and occ["whole"]["max_abs"]["observed"] >= occ["whole"]["rmse"]["observed"]
    # Point 7: the observed S with its component terms; the indicator
    ed = out["edges"]
    comps = ref["S.components"][0]
    assert [c["bonds"] for c in ed["components_lattice"]] == [n for n, _ in comps["a"]] and [c["bonds"] for c in ed["components_closure"]] == [n for n, _ in comps["b"]]
    for got, (_, v) in zip(ed["components_lattice"] + ed["components_closure"], comps["a"] + comps["b"]): assert abs(got["q95_distance"] - v) < 1e-9
    assert ed["within_epsilon"] == (ed["S"]["observed"] <= 2.0) and ed["S"]["observed"] == max(ed["global_lattice"]["observed"], ed["global_closure"]["observed"],
                                                                                              *[c["q95_distance"] for c in ed["components_lattice"] + ed["components_closure"]])
    assert json.loads(json.dumps(out)) == out and out["kind"] == "fidelity; never scored"
    assert out["closure"]["record"] == CL.site_closure(arm, level, "realization")["record"]


def test_the_fitted_levels_and_the_closures_own_fit(ta):
    out, arm, fam, counts, ev = ta["out"], ta["arm"], ta["fam"], ta["counts"], ta["ev"]
    p_star, cmask = _closure_mask(arm, ta["level"], "realization")
    CT = E._Traced(G.edge(cmask))
    point = E.evaluate_map(counts, ONES, fam)
    for name in ("P", "H"):
        f = E.fit(CT, fam[name], brute=True)                                 # the closure's fit, with every contour examined
        got = out["closure"]["fit"][name]
        assert f["within"] and got["available"] and got["lambda_star"] == fam[name].label(f["level_index"]) and got["delta"] == f["delta"] and got["level_index"] == f["level_index"]
        lv = out["fitted_levels"][name]
        assert lv["lattice_lambda_star"] == point["indices"][name]["lambda_star"] and lv["closure_lambda_star"] == got["lambda_star"]
        assert lv["difference"]["observed"] == lv["lattice_lambda_star"] - lv["closure_lambda_star"] and lv["difference"]["observed_causes"] == []
        lo, hi = ev["indices"][name]["lambda_star_range"]
        r = lv["difference"]["range"]
        assert (r["low"], r["high"], r["compatible"]) == (lo - got["lambda_star"], hi - got["lambda_star"], ev["indices"][name]["n_C"]) and r["available"]
        assert lv["lattice"]["draws"]["lambda_star_range"] == [lo, hi] and lv["lattice"]["result"] == ev["indices"][name]["result"]
    # on a shared family the two indices have their own labels and P's is never subtracted from H's
    assert out["fitted_levels"]["P"]["closure_lambda_star"] != out["fitted_levels"]["H"]["closure_lambda_star"]
    assert out["closure"]["fit"]["P"]["level_index"] == out["closure"]["fit"]["H"]["level_index"]


def test_two_distinct_families(world):
    arm, fam = world["arms"][("TB", "H")], world["families"]["TB"]
    counts = _profile(arm, RNG(4), 0.9)
    level = 1_500_000
    key = F.level_key(M, "TB", "H", level, "realization")
    out = F.fidelity_level(counts, arm, level, "realization", key, families=fam, t0_survivors=T0_OK)
    _check_level(out, counts, arm, level, key, "realization")
    assert len(fam["P"]) != len(fam["H"])
    p_star, cmask = _closure_mask(arm, level, "realization")
    cg = out["closure"]["geometry"]
    for name in ("P", "H"):
        got = out["closure"]["fit"][name]
        if cg["informative"]:
            f = E.fit(E._Traced(G.edge(cmask)), fam[name], brute=True)
            assert got["available"] == bool(f["within"]) and (got["lambda_star"] == fam[name].label(f["level_index"]) if f["within"] else got["lambda_star"] is None)
        else:
            assert got == {"available": False, "causes": [cg["cause"]], "lambda_star": None}
        lv = out["fitted_levels"][name]
        assert (lv["difference"]["observed"] is None) == bool(lv["difference"]["observed_causes"])


# ======================= unavailable states, per field (Point 9) =======================
def _run(world, counts, *, terrain="TA", comp="P", level=1_500_000, obj="realization", t0=T0_OK, key=None):
    arm, fam = world["arms"][(terrain, comp)], world["families"][terrain]
    key = key or F.level_key(M, terrain, comp, level, obj)
    return F.fidelity_level(counts, arm, level, obj, key, families=fam, t0_survivors=t0 if obj == "realization" else None), arm, key


def test_empty_and_full_regions(world):
    for name, counts, n_in, empty_set, other in (("empty", np.zeros((S, L, L), dtype=np.int64), 0, "region", "complement"),
                                                 ("full", np.full((S, L, L), TAIL, dtype=np.int64), N, "complement", "region")):
        out, arm, key = _run(world, counts)
        assert out["lattice"]["cause"] == NO_EDGE and not out["lattice"]["under_resolved"]
        for side in F.SIDES:
            for f in F.M_FIELDS:
                rec = out["edge_cells"][side][f]                              # reading 3: the count too is unavailable, not zero
                assert rec["observed"] is None and rec["observed_causes"] == [NO_EDGE]
                assert rec["draws"] == {"assessed": True, "attempts": 1000, "defined": 0, "undefined_causes": {NO_EDGE: 1000}, "p2_5": None, "p97_5": None}
        occ = out["occupancy"]
        assert occ["region_cells"]["observed"] == n_in and occ["complement_cells"]["observed"] == N - n_in
        assert occ["region_cells"]["draws"]["defined"] == 1000 and occ["region_cells"]["draws"]["p2_5"] == float(n_in)      # a count of zero is a defined count
        cause = f"the {empty_set} is empty"
        for f in F.E_FIELDS:
            assert occ[empty_set][f]["observed"] is None and occ[empty_set][f]["observed_causes"] == [cause]
            assert occ[empty_set][f]["draws"]["defined"] == 0 and occ[empty_set][f]["draws"]["undefined_causes"] == {cause: 1000}
            assert occ[other][f]["observed"] == occ["whole"][f]["observed"] and occ[other][f]["draws"]["defined"] == 1000
        assert occ[empty_set]["max_abs_cell"] is None and occ[other]["max_abs_cell"] == occ["whole"]["max_abs_cell"]
        for f in F.S_FIELDS:
            assert out["edges"][f]["observed"] is None and out["edges"][f]["observed_causes"] == [NO_EDGE] and out["edges"][f]["draws"]["undefined_causes"] == {NO_EDGE: 1000}
        assert out["edges"]["within_epsilon"] is None and out["edges"]["components_lattice"] is None
        for y in ("P", "H"):
            lv = out["fitted_levels"][y]
            assert lv["lattice_lambda_star"] is None and lv["lattice_causes"] == [NO_EDGE] and lv["difference"]["observed"] is None
            assert lv["closure_lambda_star"] is not None and lv["lattice"]["draws"]["status"] == "not resampled"
            assert lv["difference"]["range"] == {"available": False, "causes": ["not resampled", NO_EDGE]}


def test_an_under_resolved_edge_keeps_its_cells(world):
    counts = np.zeros((S, L, L), dtype=np.int64); counts[:, 10:16, 10:16] = TAIL      # 60 region cells and 32 bonds at θ = 0.20
    out, arm, key = _run(world, counts)
    assert (out["lattice"]["region_cells"], out["lattice"]["bonds"], out["lattice"]["cause"], out["lattice"]["under_resolved"]) == (60, 32, BELOW, True)
    ref = _check_level(out, counts, arm, 1_500_000, key, "realization")
    ec = out["edge_cells"]
    assert ec["under_resolved"] and ec["draws_under_resolved"] == 1000 and ec["inside"]["cells"]["observed"] == 24 and ec["outside"]["cells"]["observed"] == 28      # 32 bonds, 28 distinct outside cells: four are on two bonds each
    assert ec["inside"]["median"]["draws"]["defined"] == 1000                 # Point 4: the cells and their m stay
    for f in F.S_FIELDS: assert out["edges"][f]["observed_causes"] == [BELOW] and out["edges"][f]["draws"]["undefined_causes"] == {BELOW: 1000}
    assert out["occupancy"]["region"]["bias"]["observed"] is not None         # step 4's minimums do not apply to a subset


def test_an_observed_map_without_an_edge_beside_draws_that_have_one(world):
    counts = _block(7)                                                        # p̃ = 7/40 < θ on the block: the observed region is empty
    out, arm, key = _run(world, counts)
    mult = E.resample_multiplicities(key)
    with_edge = int((mult[:, :7].sum(axis=1) >= 8).sum())                     # a draw has the block once the seven seeds are drawn eight times
    assert 0 < with_edge < 1000 and out["lattice"]["cause"] == NO_EDGE
    ref = _check_level(out, counts, arm, 1_500_000, key, "realization")
    c = out["edge_cells"]["inside"]["cells"]
    assert c["observed"] is None and c["observed_causes"] == [NO_EDGE]
    assert c["draws"]["defined"] == with_edge and c["draws"]["undefined_causes"] == {NO_EDGE: 1000 - with_edge} and c["draws"]["p2_5"] is not None
    assert out["occupancy"]["region"]["bias"]["observed"] is None and out["occupancy"]["region"]["bias"]["draws"]["defined"] == with_edge
    assert out["edges"]["S"]["observed"] is None and out["edges"]["S"]["draws"]["defined"] == with_edge      # the range is no substitute for the observed value
    # the skeleton of the same maps uses its own stream: the count follows the skeleton key's draws
    sk = F.level_key(M, "TA", "P", 1_500_000, "skeleton")
    out_s, _, _ = _run(world, counts, obj="skeleton")
    with_edge_s = int((E.resample_multiplicities(sk)[:, :7].sum(axis=1) >= 8).sum())
    assert with_edge_s != with_edge and out_s["occupancy"]["region"]["bias"]["draws"]["defined"] == with_edge_s and out_s["stream_key"] == list(sk)


def test_the_tie_at_theta_is_in_the_region(world):
    out, arm, key = _run(world, _block(8))                                    # p̃ = 8/40 = θ exactly on the block's interior
    assert out["lattice"]["region_cells"] > 0 and out["lattice"]["informative"]
    assert out["lattice"]["region_cells"] == int(_region(_block(8).sum(axis=0)).sum())


def test_the_t0_reference_has_three_states_and_blocks_only_its_contrast(world):
    """L2 round 1, D2 (Point 9): a threshold; a complete panel without one (scientific); a missing input (apparatus)."""
    counts = np.zeros((S, L, L), dtype=np.int64); counts[:, 10:16, 10:16] = TAIL
    non_monotone = dict(T0_OK); non_monotone[GRID[0]] = 40
    keys = {"available", "state", "cause", "reference_cause", "apparatus_failure", "missing_levels", "kappa_c_micro", "kappa_c", "profile", "bracket_micro", "lower_unbracketed"}

    def others_kept(out):
        for side in F.SIDES:
            b = out["edge_cells"][side]
            assert b["median_minus_1"]["observed"] == b["median"]["observed"] - 1.0 and b["median_minus_1"]["draws"]["defined"] == 1000
            assert "apparatus_failure" not in b["median_minus_1"] and "apparatus_failure" not in b["cells"]
        assert out["occupancy"]["whole"]["bias"]["draws"]["defined"] == 1000
    # (b) complete panels without a threshold: the scientific state, with the profile
    for t0, profile, why in ((non_monotone, "non-monotone criterion profile", "non-monotone criterion profile: no crossing is claimed"),
                             ({k: 0 for k in GRID}, "criterion met at no tested level", "criterion met at no tested level")):
        out, arm, key = _run(world, counts, t0=t0)
        r = out["edge_cells"]["reference_t0"]
        assert keys <= set(r) and (r["available"], r["state"], r["cause"], r["reference_cause"], r["profile"]) == (False, "scientific unavailable", "reference unavailable", why, profile)
        assert (r["apparatus_failure"], r["missing_levels"], r["kappa_c_micro"], r["bracket_micro"], r["lower_unbracketed"]) == (None, [], None, None, None)
        for side in F.SIDES:
            assert out["edge_cells"][side]["median_minus_kappa_c_t0"] == {"observed": None, "observed_causes": ["reference unavailable"],
                                                                         "draws": {"assessed": False, "status": "not assessed on the draws", "causes": ["reference unavailable"]}}
        others_kept(out)
        assert out["complete"] is True and out["incomplete_reasons"] == []      # a scientific state does not make the record incomplete
    # (c) a missing required input: an apparatus failure, never the scientific cause; the record is incomplete
    one_missing = dict(T0_OK); one_missing[GRID[3]] = None
    absent = {k: v for k, v in T0_OK.items() if k not in (GRID[3], GRID[7])}
    for t0, missing, text in ((None, list(GRID), "missing required input: T0 skeleton-high survivor counts (not supplied)"),
                              (one_missing, [GRID[3]], "missing required input: T0 skeleton-high survivor counts (1 of 25 levels missing)"),
                              (absent, [GRID[3], GRID[7]], "missing required input: T0 skeleton-high survivor counts (2 of 25 levels missing)"),
                              ({GRID[0]: 40}, list(GRID[1:]), "missing required input: T0 skeleton-high survivor counts (24 of 25 levels missing)")):
        out, arm, key = _run(world, counts, t0=t0)
        r = out["edge_cells"]["reference_t0"]
        assert keys <= set(r) and (r["available"], r["state"], r["cause"], r["apparatus_failure"], r["missing_levels"]) == (False, "apparatus failure", None, text, missing)
        assert (r["kappa_c_micro"], r["profile"], r["bracket_micro"], r["lower_unbracketed"]) == (None, None, None, None)
        for side in F.SIDES:
            c = out["edge_cells"][side]["median_minus_kappa_c_t0"]
            assert c == {"observed": None, "observed_causes": [], "apparatus_failure": text,
                         "draws": {"assessed": False, "status": "not assessed on the draws", "causes": [], "apparatus_failure": text}}
            assert "reference unavailable" not in json.dumps(out["edge_cells"])  # nowhere coded as the scientific state
        others_kept(out)
        assert out["complete"] is False and out["incomplete_reasons"] == [text]
    empty, _, _ = _run(world, np.zeros((S, L, L), dtype=np.int64), t0={k: 0 for k in GRID})      # two scientific causes at once: both are kept
    assert empty["edge_cells"]["inside"]["median_minus_kappa_c_t0"]["observed_causes"] == ["reference unavailable", NO_EDGE]
    empty2, _, _ = _run(world, np.zeros((S, L, L), dtype=np.int64), t0=None)   # an apparatus failure beside a scientific cause: each in its own field
    c = empty2["edge_cells"]["inside"]["median_minus_kappa_c_t0"]
    assert c["observed_causes"] == [NO_EDGE] and c["apparatus_failure"].startswith("missing required input") and empty2["complete"] is False
    # (a) the reference, bracketed and lower-unbracketed
    ok, _, _ = _run(world, counts)
    r = ok["edge_cells"]["reference_t0"]
    assert (r["available"], r["state"], r["kappa_c_micro"], r["bracket_micro"], r["lower_unbracketed"], r["profile"], r["missing_levels"]) == \
        (True, "available", 1_100_000, [1_050_000, 1_100_000], False, "both criterion phases observed", [])
    all_met, _, _ = _run(world, counts, t0={k: 40 for k in GRID})             # every level meets the criterion: κ̂_c is the lowest level, unbracketed below
    r = all_met["edge_cells"]["reference_t0"]
    assert (r["available"], r["kappa_c_micro"], r["bracket_micro"], r["lower_unbracketed"], r["profile"]) == (True, GRID[0], None, True, "criterion met at all tested levels")
    assert ok["complete"] and all_met["complete"]
    for bad in ({1_525_000: 3}, {GRID[0]: 41}, {GRID[0]: -1}, [40] * 25, {GRID[0]: 40.0}):       # malformed counts raise: not a state of the record
        assert _refused(_run, world, counts, t0=bad), bad


def test_the_comparator_unavailable(world, monkeypatch):
    real = CL.site_closure

    def not_converged(arm, level_micro, obj):
        got = real(arm, level_micro, obj)
        rec = dict(got["record"]); rec.update(available=False, cause=CL.CAUSE_UNAVAILABLE, iterations=CL.SOLVER_MAX_ITER, map_sha256=None, map_min=None, map_max=None, map_mean=None)
        return {"record": rec, "map": None}
    monkeypatch.setattr(CL, "site_closure", not_converged)
    counts = _block(7)
    out, arm, key = _run(world, counts)
    cu = "comparator unavailable"
    blocked = {"assessed": False, "status": "not assessed on the draws", "causes": [cu]}
    assert out["closure"]["record"]["available"] is False and out["closure"]["geometry"] is None and out["closure"]["causes"] == [cu]
    for u in F.SETS:
        for f in F.E_FIELDS: assert out["occupancy"][u][f]["draws"] == blocked and cu in out["occupancy"][u][f]["observed_causes"]
    assert out["occupancy"]["region"]["bias"]["observed_causes"] == [cu, "the region is empty"]
    assert out["occupancy"]["comparator_available"] is False
    # the regional counts are lattice fields: they stay, with their ranges
    rc = out["occupancy"]["region_cells"]
    assert rc["observed"] == 0 and rc["draws"]["assessed"] and rc["draws"]["defined"] == 1000 and rc["draws"]["p97_5"] > 0
    for f in F.S_FIELDS: assert out["edges"][f]["draws"] == blocked and out["edges"][f]["observed_causes"] == [cu, NO_EDGE]
    for y in ("P", "H"):
        assert out["closure"]["fit"][y] == {"available": False, "causes": [cu], "lambda_star": None}
        # L2 round 1, D3: the missing closure label does not remove the evaluation's own draw state
        assert out["fitted_levels"][y]["difference"]["range"] == {"available": False, "causes": [cu, "not resampled", NO_EDGE]}
        assert out["fitted_levels"][y]["difference"]["observed_causes"] == [NO_EDGE, cu]
    # an empty family is known without the map: its cause is kept beside the comparator's (constructed: no declared non-T0 family is empty)
    arm_ta = world["arms"][("TA", "P")]
    mixed = {"P": E.IndexFamily(np.zeros((L, L)), "TA", "P"), "H": world["families"]["TA"]["H"]}
    om = F.fidelity_level(counts, arm_ta, 1_500_000, "realization", key, families=mixed, t0_survivors=T0_OK)
    assert om["closure"]["fit"]["P"] == {"available": False, "causes": ["no eligible contour", cu], "lambda_star": None}
    assert om["closure"]["fit"]["H"]["causes"] == [cu]
    assert om["fitted_levels"]["P"]["difference"]["range"]["causes"] == ["no eligible contour", cu, "not resampled"]
    assert om["fitted_levels"]["P"]["difference"]["observed_causes"] == ["no eligible contour", NO_EDGE, cu]
    # Points 1 to 4 do not need the closure: assessed on every draw, defined where a draw has an edge
    c = out["edge_cells"]["inside"]["cells"]["draws"]
    assert c["assessed"] and 0 < c["defined"] < 1000
    monkeypatch.undo()
    assert F.fidelity_level(counts, arm, 1_500_000, "realization", key, families=world["families"]["TA"], t0_survivors=T0_OK)["closure"]["record"]["available"] is True


def test_a_closure_map_without_an_edge_blocks_the_edge_comparison_and_its_fit(world):
    counts = np.zeros((S, L, L), dtype=np.int64); counts[:, 20:60, :] = TAIL   # an informative lattice map
    out, arm, key = _run(world, counts, level=GRID[0])                         # at the lowest level the realization closure is near its floor everywhere
    cg = out["closure"]["geometry"]
    assert out["lattice"]["informative"] and (cg["region_cells"], cg["cause"]) == (0, "closure map: no edge at theta")
    for f in F.S_FIELDS:
        assert out["edges"][f] == {"observed": None, "observed_causes": [cg["cause"]], "draws": {"assessed": False, "status": "not assessed on the draws", "causes": [cg["cause"]]}}
    for y in ("P", "H"):
        assert out["closure"]["fit"][y] == {"available": False, "causes": [cg["cause"]], "lambda_star": None}
        d = out["fitted_levels"][y]["difference"]
        dr = out["fitted_levels"][y]["lattice"]["draws"]                      # the range keeps the closure's cause and the evaluation's own draw state
        own = [] if dr["lambda_star_range"] is not None else [dr["status"]] + ([dr["cause"]] if dr.get("cause") else [])
        assert d["observed"] is None and cg["cause"] in d["observed_causes"] and d["range"] == {"available": False, "causes": [cg["cause"]] + own}
    assert out["occupancy"]["whole"]["bias"]["draws"]["defined"] == 1000 and out["edge_cells"]["inside"]["cells"]["draws"]["defined"] == 1000      # Point 5 and Points 1 to 4 remain
    # L2 round 1, D3: no closure label AND a resampled index with no compatible draw: both states are kept in the range's causes
    two = np.zeros((S, L, L), dtype=np.int64); two[:20, 20:60, :] = TAIL; two[20:, 20:62, :] = TAIL      # two kinds of seed: the draws' edges differ
    out2, arm, key = _run(world, two, level=GRID[0])
    ev = E.evaluate_level(two, world["families"]["TA"], key)
    assert ev["indices"]["P"]["resampled"] and ev["indices"]["P"]["n_C"] == 0 and ev["indices"]["P"]["lambda_star_range"] is None
    for y in ("P", "H"):
        lv = out2["fitted_levels"][y]
        assert lv["lattice"]["draws"]["status"] == "no compatible resample" and lv["lattice"]["draws"]["resampled"] and lv["lattice"]["draws"]["compatible"] == 0
        assert lv["difference"]["range"] == {"available": False, "causes": [out2["closure"]["geometry"]["cause"], "no compatible resample"]}


# ======================= coverage: skeleton and T0 (Point 8) =======================
def test_the_skeleton_has_no_edge_cell_summaries(world):
    counts = np.zeros((S, L, L), dtype=np.int64); counts[:, 20:60, :] = TAIL
    out, arm, key = _run(world, counts, obj="skeleton")
    assert key == X.skeleton_level_key(M, "TA", "P", 1_500_000) and out["object"] == "skeleton" and out["closure"]["record"]["object"] == "skeleton"
    assert out["closure"]["record"]["eta_floor"] == 0.0 and out["closure"]["record"]["start"] == 1.0
    assert out["edge_cells"]["status"] == "not applicable" and "realization" in out["edge_cells"]["why"]
    _check_level(out, counts, arm, 1_500_000, key, "skeleton")
    fam = world["families"]["TA"]
    assert out["complete"] is True                                            # the skeleton needs no T0 counts
    assert _refused(F.fidelity_level, counts, arm, 1_500_000, "skeleton", key, families=fam, t0_survivors=T0_OK)
    rkey = F.level_key(M, "TA", "P", 1_500_000, "realization")
    assert _refused(F.fidelity_level, counts, arm, 1_500_000, "skeleton", rkey, families=fam)                                      # a realization key
    assert _refused(F.fidelity_level, counts, arm, 1_500_000, "realization", key, families=fam, t0_survivors=T0_OK)                # a skeleton key
    # the skeleton's evaluation is the placed evaluator's on the skeleton key: what part 2's skeleton_boundary reports
    sb = X.skeleton_boundary(counts, fam, key)["evaluation"]
    for y in ("P", "H"):
        d = out["fitted_levels"][y]["lattice"]["draws"]
        assert d["resampled"] == sb["indices"][y]["resampled"] and (not d["resampled"] or (d["n_C"], d["n_A"], d["n_I"], d["lambda_star_range"]) ==
                                                                    (sb["indices"][y]["n_C"], sb["indices"][y]["n_A"], sb["indices"][y]["n_I"], sb["indices"][y]["lambda_star_range"]))


def test_t0_has_the_whole_lattice_only(world):
    arm = world["arms"][("T0", "P")]
    counts = RNG(5).binomial(TAIL, 0.3, size=(S, L, L)).astype(np.int64)
    for obj in ("realization", "skeleton"):
        key = F.level_key(M, "T0", "P", 1_500_000, obj)
        out = F.fidelity_level(counts, arm, 1_500_000, obj, key)
        for k in ("lattice", "edge_cells", "edges", "fitted_levels"): assert out[k]["status"] == "not applicable" and "§4.3" in out[k]["why"]
        assert out["closure"]["fit"]["status"] == "not applicable" and out["occupancy"]["regional"]["status"] == "not applicable"
        assert "region" not in out["occupancy"] and "region_cells" not in out["occupancy"]
        p_star = CL.site_closure(arm, 1_500_000, obj)["map"]
        mult = E.resample_multiplicities(key)
        series = {f: [] for f in F.E_FIELDS}
        for w in [ONES] + list(mult):
            ref = _e_ref(np.tensordot(w, counts, axes=(0, 0)) / 40000.0 - p_star, np.ones((L, L), dtype=bool))
            for f in F.E_FIELDS: series[f].append(ref[f])
        for f in F.E_FIELDS: _check_scalar(out["occupancy"]["whole"][f], series[f])
        assert json.loads(json.dumps(out)) == out
    key = F.level_key(M, "T0", "P", 1_500_000, "realization")
    flat = F.fidelity_level(np.full((S, L, L), TAIL, dtype=np.int64), arm, 1_500_000, "realization", key)
    p_flat = CL.site_closure(arm, 1_500_000, "realization")["map"]
    e_flat = np.abs(1.0 - p_flat)
    first = [int(k) for k in np.argwhere(e_flat == e_flat.max())[0]]          # the first cell of the largest |e| in row-major order
    assert int((e_flat == e_flat.max()).sum()) > 1 and flat["occupancy"]["whole"]["max_abs_cell"] == first      # a tie: the declared rule decides
    ta_fam = world["families"]["TA"]
    assert _refused(F.fidelity_level, counts, arm, 1_500_000, "realization", key, families=ta_fam)
    assert F.fidelity_level(counts, arm, 1_500_000, "realization", key)["complete"] is True      # T0 needs no reference of itself
    assert _refused(F.fidelity_level, counts, arm, 1_500_000, "realization", key, t0_survivors=T0_OK)


# ======================= the evaluation is recomputed, never accepted (reading 2; L2 round 1, D1) =======================
def test_the_evaluation_is_the_placed_evaluators_on_these_maps_and_this_key(ta):
    arm, fam, counts, level, key, ev, out = ta["arm"], ta["fam"], ta["counts"], ta["level"], ta["key"], ta["ev"], ta["out"]

    def draws(o, y): d = o["fitted_levels"][y]["lattice"]["draws"]; return (d["resampled"], d["n_C"], d["n_A"], d["n_I"], d["lambda_star_range"])

    def placed(e, y): i = e["indices"][y]; return (i["resampled"], i["n_C"], i["n_A"], i["n_I"], i["lambda_star_range"])
    for y in ("P", "H"):
        assert draws(out, y) == placed(ev, y) and out["fitted_levels"][y]["lattice"]["result"] == ev["indices"][y]["result"]
    # no evaluation record can be supplied at all: there is no such argument
    with pytest.raises(TypeError): F.fidelity_level(counts, arm, level, "realization", key, families=fam, evaluation=ev, t0_survivors=T0_OK)
    # L2's equal-point different-panel case: the same seed maps in another order have the same sum and the same point, and
    # other draws. The seeds are made unlike (half of them thinned) so that the compatible ranges differ with the order.
    mixed = counts.copy(); mixed[:20] = (mixed[:20] * 0.6).astype(np.int64)
    perm = mixed[::-1].copy()
    key3 = F.level_key(M + 1, "TA", "P", level, "realization")                 # another panel's stream on the same maps
    ev_a, ev_b, ev_c = E.evaluate_level(mixed, fam, key), E.evaluate_level(perm, fam, key), E.evaluate_level(mixed, fam, key3)
    assert F._same(ev_b["point"], ev_a["point"]) and F._same(ev_c["point"], ev_a["point"])
    for y in ("P", "H"): assert placed(ev_b, y) != placed(ev_a, y) and placed(ev_c, y) != placed(ev_a, y) and placed(ev_b, y) != placed(ev_c, y)
    out_b = F.fidelity_level(perm, arm, level, "realization", key, families=fam, t0_survivors=T0_OK)
    out_c = F.fidelity_level(mixed, arm, level, "realization", key3, families=fam, t0_survivors=T0_OK)
    for y in ("P", "H"):                                                      # the record follows the panel and the key it is given
        assert draws(out_b, y) == placed(ev_b, y) and draws(out_c, y) == placed(ev_c, y)
        clo = out_b["fitted_levels"][y]["closure_lambda_star"]
        assert (out_b["fitted_levels"][y]["difference"]["range"]["low"], out_b["fitted_levels"][y]["difference"]["range"]["high"]) == \
            (ev_b["indices"][y]["lambda_star_range"][0] - clo, ev_b["indices"][y]["lambda_star_range"][1] - clo)
    assert out_b["counts_sha256"] != out_c["counts_sha256"] and out_c["stream_key"] == list(key3)
    assert out_b["edge_cells"]["inside"]["cells"]["observed"] == out_c["edge_cells"]["inside"]["cells"]["observed"]       # the observed map is the same
    assert out_b["edge_cells"]["inside"]["cells"]["draws"] != out_c["edge_cells"]["inside"]["cells"]["draws"]             # its draws are not


def test_every_scalar_is_attempted_exactly_once_on_every_draw():
    d = F._Draws(); d.start("a")
    for r in range(1000): (d.put if r % 3 else d.miss)("a", r, 1.5 if r % 3 else "why")
    rec = d.record("a")
    assert (rec["attempts"], rec["defined"], rec["undefined_causes"]) == (1000, 666, {"why": 334}) and _refused(d.start, "a")
    for again in (lambda: d.put("a", 5, 2.0), lambda: d.miss("a", 5, "why"), lambda: d.put("a", 0, 2.0), lambda: d.miss("a", 0, "x")): assert _refused(again)
    e = F._Draws(); e.start("b")
    for r in range(999): e.put("b", r, 0.0)
    assert _refused(e.record, "b")                                            # one draw unattempted: no record
    assert _refused(e.put, "b", 1000, 0.0) and _refused(e.put, "b", -1, 0.0) and _refused(e.put, "b", 999, float("nan")) and _refused(e.put, "b", np.int64(999), 0.0)
    e.put("b", 999, 0.0); assert e.record("b")["defined"] == 1000
    f = F._Draws(); f.start("c")
    for r in range(1000): f.miss("c", r, "why")
    f.attempted["c"][7] = False                                               # the counts still add to 1,000: the per-draw flags are what refuse
    assert sum(f.causes["c"].values()) == 1000 and _refused(f.record, "c")


def test_fitted_level_item_keeps_point_draws_and_status_apart():
    not_resampled = {"result": "not informative", "cause": NO_EDGE, "resampled": False}
    a = F.fitted_level_item(None, not_resampled)
    assert a["point"] == {"lambda_star": None, "status": "the observed map is not informative"}
    assert a["draws"] == {"resampled": False, "status": "not resampled", "cause": NO_EDGE, "lambda_star_range": None, "compatible": None}
    types = np.array(["A"] * 960 + ["I"] * 40)
    none_compatible = {"result": "adverse", "cause": None, "resampled": True, "n_C": 0, "n_A": 960, "n_I": 40, "types": types, "lambda_star_range": None}
    outside = {"status": "no registered contour within epsilon", "within": False, "delta": None, "least_S_examined": 3.25, "level_index": 4, "family_size": 50}
    b = F.fitted_level_item(outside, none_compatible)
    assert b["point"]["lambda_star"] is None and b["point"]["least_S_examined"] == 3.25 and "not lambda*" in b["point"]["least_S_note"]
    assert b["draws"]["status"] == "no compatible resample" and b["draws"]["compatible"] == 0 and b["draws"]["lambda_star_range"] is None and b["draws"]["resampled"]
    assert a["draws"]["status"] != b["draws"]["status"]                       # not resampled is not the same as resampled with none compatible
    some = {"result": "unresolved", "cause": None, "resampled": True, "n_C": 500, "n_A": 480, "n_I": 20, "lambda_star_range": [0.25, 0.5]}
    c = F.fitted_level_item(outside, some)                                    # a point without λ* beside draws that have one
    assert c["point"]["lambda_star"] is None and c["draws"]["lambda_star_range"] == [0.25, 0.5] and c["draws"]["compatible"] == 500 and c["result"] == "unresolved"
    within = {"status": "within epsilon", "within": True, "delta": 0.5, "lambda_star": 0.375, "level_index": 7}
    unstable = {"result": "not informative", "cause": "unstable edge", "resampled": True, "n_C": 600, "n_A": 0, "n_I": 400, "lambda_star_range": [0.25, 0.5]}
    d = F.fitted_level_item(within, unstable)                                 # an unstable final label beside compatible draws and a point λ*
    assert (d["point"]["lambda_star"], d["point"]["delta"], d["cause"], d["draws"]["compatible"]) == (0.375, 0.5, "unstable edge", 600)
    assert "not a percentile range" in d["draws"]["range_note"] and "least_S_examined" not in d["point"]
    assert _refused(F.fitted_level_item, None, {"result": "adverse", "resampled": True, "n_C": 0, "n_A": 960}) and _refused(F.fitted_level_item, None, {"result": "x", "resampled": 1})
    assert _refused(F.fitted_level_item, None, {}) and _refused(F.fitted_level_item, {}, not_resampled) and _refused(F.fitted_level_item, None, None)


# ======================= item (i), assembled =======================
def test_threshold_fidelity_report_is_the_placed_record_per_arm(world):
    names = [f"{t}.{c}" for t, c in C.F9_ARMS]
    rng = RNG(6)
    surv = {}
    for n in names:
        cut = GRID[int(rng.integers(3, 20))]                                  # one crossing per arm: below it under 36 survivors, from it on all 40
        surv[n] = {k: (40 if k >= cut else int(rng.integers(0, 36))) for k in GRID}
    surv["TC.H"][GRID[0]] = 40                                                # one arm with a non-monotone profile: no κ̂_c, its cause kept
    gs = {n: float(0.2 + 0.01 * i) for i, n in enumerate(names)}
    rep = F.threshold_fidelity_report(surv, gs)
    assert list(rep["arms"]) == names and len(names) == 15 and rep["complete"] and rep["missing_arms"] == [] and rep["reference_arm"] == "T0.P" and rep["reference_supplied"]
    for (t, c), n in zip(C.F9_ARMS, names):
        assert F._same(rep["arms"][n], CL.threshold_fidelity(t, c, surv[n], gs[n], surv["T0.P"], gs["T0.P"]))
    assert rep["arms"]["T0.P"]["against_t0"]["difference_micro"] == 0 and rep["arms"]["TA.P"]["against_t0"]["available"]
    assert rep["arms"]["TC.H"]["against_t0"]["available"] is False and rep["arms"]["TC.H"]["against_crossing"]["cause"].startswith("non-monotone")
    part = {n: surv[n] for n in names if n != "TB.H"}; part["TA.H"] = dict(surv["TA.H"]); part["TA.H"][GRID[5]] = None
    rep2 = F.threshold_fidelity_report(part, gs)
    assert rep2["missing_arms"] == ["TB.H"] and rep2["arms"]["TB.H"] is None and rep2["arms_with_missing_levels"] == ["TA.H"] and not rep2["complete"]
    no_ref = {n: surv[n] for n in names if n != "T0.P"}
    rep3 = F.threshold_fidelity_report(no_ref, gs)
    assert not rep3["reference_supplied"] and rep3["missing_arms"] == ["T0.P"]
    assert all(rep3["arms"][n]["against_t0"]["cause"] == "reference unavailable" for n in names[1:])
    assert _refused(F.threshold_fidelity_report, {"TZ.P": surv["TA.P"]}, gs) and _refused(F.threshold_fidelity_report, surv, {"TZ.P": 0.3}) and _refused(F.threshold_fidelity_report, [], gs)
    json.dumps(rep)                                                           # plain data; the placed persistence records keep their integer level keys
    assert all(type(k) is int for k in rep["arms"]["TA.P"]["persistence"]["levels"])


# ======================= inputs, repeatability, and the scored path =======================
def test_malformed_inputs_raise_and_are_not_unavailable_states(world):
    arm, fam = world["arms"][("TA", "P")], world["families"]["TA"]
    counts = np.zeros((S, L, L), dtype=np.int64); counts[:, 10:16, 10:16] = TAIL
    key = F.level_key(M, "TA", "P", 1_500_000, "realization")
    ok = dict(families=fam, t0_survivors=T0_OK)
    call = lambda c=counts, a=arm, lv=1_500_000, o="realization", k=key, **kw: F.fidelity_level(c, a, lv, o, k, **{**ok, **kw})
    assert call()["record"] == "F9FidelityLevel"
    for bad in (counts.astype(np.float64), counts[:39], counts - 1, counts + TAIL, counts.astype(np.uint64) + np.uint64(2 ** 63)): assert _refused(call, bad)
    assert _refused(call, a=None) and _refused(call, a="TA.P") and _refused(call, lv=1_525_000) and _refused(call, lv=1.5) and _refused(call, o="skeleton_low")
    assert _refused(call, k=list(key)) and _refused(call, k=key + (1,)) and _refused(call, k=F.level_key(M, "TA", "H", 1_500_000, "realization"))
    assert _refused(call, k=F.level_key(M, "TA", "P", 1_450_000, "realization"))
    assert _refused(call, families=None) and _refused(call, families={"P": fam["P"]}) and _refused(call, families={"H": fam["H"], "P": fam["P"]})
    assert _refused(call, families=world["families"]["TB"]) and _refused(call, families={"P": fam["P"], "H": fam["P"]})
    assert _refused(call, t0_survivors={1_525_000: 3}) and _refused(call, t0_survivors={GRID[0]: 41}) and _refused(call, t0_survivors=[40] * 25)
    assert call(t0_survivors={GRID[0]: 40})["complete"] is False              # a missing T0 level is not malformed: the record is made and marked incomplete


def test_the_record_is_repeatable_and_leaves_its_inputs_and_the_scored_path_alone(world):
    arm, fam = world["arms"][("TA", "P")], world["families"]["TA"]
    counts = _block(9)
    key = F.level_key(M, "TA", "P", 1_500_000, "realization")
    before = (counts.tobytes(), arm.lam.tobytes(), C.F9_THETA_MICRO, C.F9_EPSILON_MICRO, E.resample_multiplicities(key).tobytes())
    scored = E.evaluate_level(counts, fam, key)
    a = F.fidelity_level(counts, arm, 1_500_000, "realization", key, families=fam, t0_survivors=dict(T0_OK))
    b = F.fidelity_level(counts, arm, 1_500_000, "realization", key, families=fam, t0_survivors=dict(T0_OK))
    assert F._same(a, b)
    assert before == (counts.tobytes(), arm.lam.tobytes(), C.F9_THETA_MICRO, C.F9_EPSILON_MICRO, E.resample_multiplicities(key).tobytes())
    assert F._same(E.evaluate_level(counts, fam, key), scored)                # the scored record is the same after the reports were made
    assert a["complete"] is True and a["incomplete_reasons"] == [] and "§5.9" in a["complete_note"]
    for k in ("kind", "interpretation_sha256", "declaration_sha256", "caution", "range_note", "index_sha256", "identity_record_sha256", "stream_key"): assert k in a
    assert a["counts_sha256"] == hashlib.sha256(counts.tobytes()).hexdigest() and a["bindings"]["contract"] == C.F9_CONTRACT_SHA256
    assert a["bindings"]["evaluator_declaration"] == E.EVALUATOR_DECLARATION_SHA256_LITERAL and a["bindings"]["fields"]["m"] == list(F.M_FIELDS)
    assert a["declaration_sha256"] == F.FIDELITY_REPORTS_DECLARATION_SHA256_LITERAL and "not an isolated stationary closure error" in a["caution"]
    assert "not confidence intervals" in a["range_note"]


def test_the_module_imports_what_it_declares_and_no_placed_module_names_it():
    src = open(os.path.join(PKG, "f9", "fidelity_reports.py"), encoding="utf-8").read()
    imports = [ln.strip() for ln in src.splitlines() if ln.startswith(("from ", "import "))]
    assert imports == ["from __future__ import annotations", "import hashlib", "import math", "from typing import Dict, List, Optional, Tuple", "import numpy as np",
                       "from . import closure as CL", "from . import config as C", "from . import dynamics as D", "from . import evaluator as E",
                       "from . import geometry as G", "from . import outcomes as O", "from . import spectral as SP", "from . import streams as R",
                       "from . import terrain as T", "from .config import F9ConfigError"]
    # What the placed tests of parts 1 and 2 require of every other file of the package: this one meets it.
    assert "import reports" not in src and "from .reports" not in src and "evaluator_reports" not in src
    # No module placed before this one names it. The check is over those files by name, so that a later module may import
    # this one without a placed test failing (the two placed tests above bind every file; that is carried to their next touch).
    for rel in PLACED:
        assert "fidelity_reports" not in open(os.path.join(PKG, *rel.split("/")), encoding="utf-8").read(), rel
    for word in ("D.run", "D.step", "open(", "F9_THETA_MICRO =", "F9_EPSILON_MICRO ="): assert word not in src, word      # no dynamics, no file, no registered constant assigned


PLACED = {  # LF identities at de8d445 (the M6 part 2 placement)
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
}
UNTOUCHED = "c80d494aea4e5e452b4a96536f0bc68515918e4ac8c7f37e84d66bad7c7a3289"   # root, e1, f8, gates: the digest test_f9_m1.py holds


def _sha_lf(path):
    with open(path, "rb") as fh: return hashlib.sha256(fh.read().replace(b"\r\n", b"\n")).hexdigest()


def test_everything_placed_before_m6c_is_byte_unchanged():
    for rel, want in PLACED.items(): assert _sha_lf(os.path.join(PKG, *rel.split("/"))) == want, rel
    # Subset form: the folder holds these and fidelity_reports.py, and is not required to hold nothing else.
    assert {r.split("/")[1] for r in PLACED} | {"fidelity_reports.py"} <= {fn for fn in os.listdir(os.path.join(PKG, "f9")) if fn.endswith(".py")}
    h = hashlib.sha256()
    for sub in ("", "e1", "f8", "gates"):
        d = os.path.join(PKG, sub)
        for fn in sorted(os.listdir(d)):
            if fn.endswith(".py"): h.update((sub + "/" + fn if sub else fn).encode()); h.update(bytes.fromhex(_sha_lf(os.path.join(d, fn))))
    assert h.hexdigest() == UNTOUCHED
