"""tests/test_f9_m3c.py — Flight 9 module M3, the continuous entry of the evaluator (added 2026-12-01).

Contract §6.2 qualifies the evaluator on seed maps that are occupancies already. `evaluate_level_continuous` takes
them unrounded. These tests establish: that the integer entry is what it was (records pinned from the bytes placed
before this edit); that the two entries run ONE lifecycle; that the continuous region is the declared float
arithmetic, for the observed map and for weighted resamples; that on the observed map it is the region the
qualification's reference (module Q1) computes separately; that where exact arithmetic leaves a margin from θ the
continuous record is the integer record; the refusals; the states; and that nothing else placed is touched.

Every map here is SYNTHETIC. No run of the rule is made, no master is used, no run record or probe output is read.
No test depends on a platform's `long double`, on a random distribution's stream across numpy versions (the pinned
records are built by integer arithmetic alone), or on bit-equality of `exp` or `erf`."""
import ast
import hashlib
import json
import os

import numpy as np
import pytest

from mfa_instrument.f9 import certification as K
from mfa_instrument.f9 import config as C
from mfa_instrument.f9 import evaluator as E
from mfa_instrument.f9 import evaluator_reports as ER
from mfa_instrument.f9 import fidelity_reports as FR
from mfa_instrument.f9 import identities as I

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.join(HERE, "..", "mfa_instrument")
L, N, S, TAIL = C.F9_GRID, C.F9_N_CELLS, C.F9_N_SEEDS, C.F9_TAIL_TICKS
ONES = np.ones(S, dtype=np.int64)
RNG = lambda *k: np.random.Generator(np.random.PCG64(np.random.SeedSequence([4, 4, 33] + list(k))))


def _refused(fn, *a, **k):
    try: fn(*a, **k)
    except (C.F9ConfigError, E.F9EvaluatorError): return True
    return False


def grow(mask, k):
    m = mask.copy()
    for _ in range(abs(k)):
        n = np.roll(m, 1, 0) | np.roll(m, -1, 0) | np.roll(m, 1, 1) | np.roll(m, -1, 1) if k > 0 else \
            np.roll(m, 1, 0) & np.roll(m, -1, 0) & np.roll(m, 1, 1) & np.roll(m, -1, 1)
        m = (m | n) if k > 0 else (m & n)
    return m


def arith_noise(amp):
    """A fixed pattern in [-amp, amp] over (seed, i, j), by integer arithmetic alone: the same on every platform and
    under every numpy version. It stands in for sampling noise where a record is pinned."""
    s = np.arange(S, dtype=np.int64)[:, None, None]; i = np.arange(L, dtype=np.int64)[None, :, None]; j = np.arange(L, dtype=np.int64)[None, None, :]   # 64-bit on every platform
    return ((s * 7919 + i * 104729 + j * 1299709 + s * i * 31 + s * j * 17 + i * j * 13) % (2 * amp + 1)) - amp


def arith_counts(mask, inside=350, outside=60, amp=100):
    return np.clip(np.where(mask, inside, outside)[None, :, :] + arith_noise(amp), 0, TAIL).astype(np.int64)


def constructed_rows():
    """1,000 resamples as multiplicities, from a 64-bit linear congruential sequence in Python integers: the same rows
    on every platform and under every numpy version. The pinned records use them in place of the declared stream, whose
    values numpy does not promise to keep across versions; a record made with them says `declared_stream: False`."""
    x = 905; rows = np.zeros((1000, S), dtype=np.int64)
    for r in range(1000):
        for _ in range(S):
            x = (x * 6364136223846793005 + 1442695040888963407) % (1 << 64)
            rows[r, (x >> 33) % S] += 1
    return rows


def mod7_counts(mask, amp=14):
    """Tail counts all congruent to 1 mod 7. A weighted 3×3 box sum of them is 360 ≡ 3 (mod 7) whatever the weights
    (360 terms: nine cells, multiplicities summing to 40), and the threshold θ·9·40·1,000 = 72,000 is ≡ 5 (mod 7). So no
    observed map and no resample of these counts has an exact 3×3 mean at θ; the nearest is 2/360,000 away."""
    c = 7 * np.clip(np.where(mask, 50, 9)[None, :, :] + arith_noise(amp), 0, 142).astype(np.int64) + 1
    assert int(c.min()) >= 1 and int(c.max()) <= 995 and bool(np.all(c % 7 == 1))
    return c


def slow_region(x, w):
    """The declared continuous arithmetic cell by cell in Python floats: total from zero, += float(w_s)·x_s in seed
    order; / 40.0; the nine wrapped neighbours from zero in (di, dj) order; / 9.0; >= 0.2."""
    pbar = np.zeros((L, L))
    for i in range(L):
        for j in range(L):
            acc = 0.0
            for s in range(S): acc += float(w[s]) * float(x[s, i, j])
            pbar[i, j] = acc / 40.0
    smooth = np.zeros((L, L))
    for i in range(L):
        for j in range(L):
            acc = 0.0
            for di in (-1, 0, 1):
                for dj in (-1, 0, 1): acc += float(pbar[(i - di) % L, (j - dj) % L])
            smooth[i, j] = acc / 9.0
    return smooth >= 0.2, smooth


def clipped_gaussian(gen, mu, sigma=0.08):
    return np.clip(mu[None, :, :] + sigma * gen.standard_normal((S, L, L)), 0.0, 1.0)


@pytest.fixture(scope="module")
def arrays(tmp_path_factory):
    d = str(tmp_path_factory.mktemp("f9_identities_m3c"))
    I.write_bundle(d)
    return I.load_bundle(d)[1]


@pytest.fixture(scope="module")
def fams(arrays):
    return {t: E.index_families(arrays, t) for t in ("T0", "TA", "TB")}


def _ta_region(fams, shift=0):
    fam = fams["TA"]["P"]
    return grow(fam.family.omega >= float(fam.levels[len(fam) // 2]), shift)


# ======================= declarations =======================
INTEGER_DECLARATION = "79e93ccade624ec473c7c60225183458e0ed168e13c4e23fb7dbaa6ed2d2fef7"     # as placed at M3; this edit does not change it
CONTINUOUS_DECLARATION = "6fa7438003bc571898e231bef707fc8e452d2be91e847625efc94ef1f0a35bc1"


def test_the_two_declarations(fams, monkeypatch):
    assert E.verify_evaluator_declaration() == E.EVALUATOR_DECLARATION_SHA256_LITERAL == INTEGER_DECLARATION == C.frozen_digest(E.EVALUATOR_DECLARATION)
    assert E.verify_continuous_declaration() == E.EVALUATOR_CONTINUOUS_DECLARATION_SHA256_LITERAL == CONTINUOUS_DECLARATION == C.frozen_digest(E.EVALUATOR_CONTINUOUS_DECLARATION)
    assert E.THETA_FLOAT == 0.2 == C.F9_THETA_MICRO / C.MICRO_UNITS == K.THETA and E.REPRESENTATION_CONTINUOUS == "continuous occupancies"
    assert [k for k, _ in E.EVALUATOR_CONTINUOUS_DECLARATION] == ["input", "weighted_sum", "smoothing", "criterion", "lifecycle", "record"]
    # the modules that carry the integer declaration's digest are what they were
    assert ER.verify_evaluator_reports_declaration() == "a9227f81c1b088dfdcd86d625747b3b2c26323cf25c3092cbc4d4e6fe071e979"
    assert FR.verify_fidelity_reports_declaration() == "8fde44b9c8520abba078ce9e426ec8c89e28b3aaecd48cbd04ff4a9661847170"
    monkeypatch.setattr(E, "EVALUATOR_CONTINUOUS_DECLARATION", E.EVALUATOR_CONTINUOUS_DECLARATION[:-1]); assert _refused(E.verify_continuous_declaration); monkeypatch.undo()
    monkeypatch.setattr(E, "EVALUATOR_CONTINUOUS_DECLARATION_SHA256_LITERAL", "PLACEHOLDER"); assert _refused(E.verify_continuous_declaration); monkeypatch.undo()
    monkeypatch.setattr(E, "THETA_FLOAT", 0.25); assert _refused(E.verify_continuous_declaration); monkeypatch.undo()
    # the continuous entry stands on the integer declaration too: a changed integer rule stops it
    zeros = np.zeros((S, L, L))
    assert E.evaluate_level_continuous(zeros, fams["TA"], (1,))["resampled"] is False            # a valid call, before anything is changed
    monkeypatch.setattr(E, "SUPPORT_MIN", 900)
    assert _refused(E.verify_continuous_declaration) and _refused(E.evaluate_level_continuous, zeros, fams["TA"], (1,)); monkeypatch.undo()
    # each entry verifies before it computes: with the continuous literal changed the continuous entry stops and the integer entry does not
    monkeypatch.setattr(E, "EVALUATOR_CONTINUOUS_DECLARATION_SHA256_LITERAL", "0" * 64)
    assert _refused(E.evaluate_level_continuous, zeros, fams["TA"], (1,))
    assert E.evaluate_level(np.zeros((S, L, L), dtype=np.int64), fams["TA"], (1,))["resampled"] is False; monkeypatch.undo()
    monkeypatch.setattr(E, "EVALUATOR_DECLARATION_SHA256_LITERAL", "0" * 64)
    assert _refused(E.evaluate_level, np.zeros((S, L, L), dtype=np.int64), fams["TA"], (1,)) and _refused(E.evaluate_level_continuous, zeros, fams["TA"], (1,))


# ======================= the integer entry is what it was =======================
def _integer_digest(rec):
    """Every integer and string of a level record, in a fixed order (no float: floats are compared where both records
    are made in one process)."""
    out = {"stream_key": rec["stream_key"], "stream_role": rec["stream_role"], "n_resamples": rec["n_resamples"], "declared_stream": rec["declared_stream"],
           "resampled": rec["resampled"], "keys": sorted(rec.keys()), "invalid_reasons": rec.get("invalid_reasons"),
           "point": {k: rec["point"][k] for k in ("region_cells", "bonds", "component_sizes", "informative", "reason")},
           "point_indices": {n: {k: v for k, v in sorted(e.items()) if isinstance(v, (bool, int, str)) or v is None} for n, e in sorted(rec["point"]["indices"].items())},
           "indices": {}}
    for name, x in sorted(rec["indices"].items()):
        e = {"result": x["result"], "cause": x["cause"], "resampled": x["resampled"], "keys": sorted(x.keys())}
        if x["resampled"]:
            e.update(n_C=x["n_C"], n_A=x["n_A"], n_I=x["n_I"], types="".join(x["types"].tolist()), level_index=[int(v) for v in x["level_index"]],
                     delta_is_nan="".join("1" if v else "0" for v in np.isnan(x["delta"]).tolist()))
        out["indices"][name] = e
    return hashlib.sha256(json.dumps(out, sort_keys=True, separators=(",", ":")).encode("ascii")).hexdigest()


def _pinned_cases(fams):
    """Six levels chosen so that the pinned records cover every kind of draw and every result: all compatible; compatible
    and adverse draws mixed; all adverse; invalid draws above and below the fifty that make an edge unstable; and a
    constant index. Built by integer arithmetic (`arith_counts`) and resampled on `constructed_rows`."""
    base = _ta_region(fams)
    half = np.where(np.arange(L)[None, :] < 50, grow(base, 3), base)         # three cells larger on one half: no contour fits both halves well
    sq = np.zeros((L, L), dtype=bool); sq[13:47, 31:72] = True               # no level set of any terrain
    small = np.zeros((L, L), dtype=bool); small[40:52, 40:52] = True         # 144 cells; about 100 survive the 3×3 mean, and resamples fall on both sides
    return (("on its contour", arith_counts(base), fams["TA"], (7, 1, 1, 1500000)),
            ("half of it three cells off its contour", arith_counts(half, amp=300), fams["TA"], (7, 1, 1, 1600000)),
            ("off the family", arith_counts(sq), fams["TB"], (7, 2, 1, 1500000)),
            ("at the informative minimum, more invalid draws", arith_counts(small, inside=230, outside=60, amp=250), fams["TA"], (7, 1, 2, 1500000)),
            ("at the informative minimum, fewer invalid draws", arith_counts(small, inside=224, outside=60, amp=300), fams["TA"], (7, 1, 2, 1600000)),
            ("a constant index", arith_counts(base), fams["T0"], (7, 0, 1, 1500000)))


def _pinned_record(case, rows):
    name, counts, fam, key = case
    return E.evaluate_level(counts, fam, key, multiplicities=rows)


# The digests of `_integer_digest(_pinned_record(...))` on the evaluator as placed BEFORE this edit (main at 2d3f9eb,
# evaluator.py ddfa49b1...), made by build_records/f9_m3c_pin_integer_records.py and recorded beside it.
PINNED = {
    "on its contour": "277f6f808c834a70e226322d54af59e7f1d35794b9527155e6db181edf0a2366",
    "half of it three cells off its contour": "9c28839a89765e59086c787d4835e886eb47da94dbbc5b540d9cd2d3eb472627",
    "off the family": "9a6466616fcb10cada2bfb384f47541d44eed528fa4a1d370db98210d024e75c",
    "at the informative minimum, more invalid draws": "7b50d40291dbb29d8972fb3e312a4cbd1b4abf52c02c042383b0cb668f571f9e",
    "at the informative minimum, fewer invalid draws": "31ca9331b6ac4a5dbdb89458c4aad11b304a45b6b0312368ff4efcf23ad89237",
    "a constant index": "dee27a1172bc70910f62809771a109bd165d505d648a525c5187aac03507cb52",
}


def test_the_integer_entry_gives_the_records_it_gave_before_this_edit(fams):
    seen = {}
    rows = constructed_rows()
    assert rows.shape == (1000, S) and bool(np.all(rows.sum(axis=1) == S)) and int(rows.max()) >= 5 and int(rows[0].sum()) == S
    assert hashlib.sha256(rows.astype("<i8").tobytes()).hexdigest() == "8a0517d177f3df3594271351561b4059fe1e4c4d07391d37a20d6ff62015c5dc"
    for case in _pinned_cases(fams):
        name, counts, fam, key = case
        rec = _pinned_record(case, rows)
        assert rec["declared_stream"] is False and "representation" not in rec and sorted(rec.keys()) == sorted(["stream_key", "stream_role", "n_resamples", "declared_stream", "point", "indices", "resampled"]
                                                                              + (["invalid_reasons"] if rec["resampled"] else []))
        seen[name] = _integer_digest(rec)
        again = E.evaluate_map(counts, ONES, fam)                               # the public one-map function: the same point record
        assert json.dumps(again, sort_keys=True, default=str) == json.dumps(rec["point"], sort_keys=True, default=str)
    assert seen == PINNED


# ======================= one lifecycle =======================
def _functions():
    tree = ast.parse(open(os.path.join(PKG, "f9", "evaluator.py"), encoding="utf-8").read())
    return {n.name: n for n in tree.body if isinstance(n, ast.FunctionDef)}


def _calls(node):
    return sorted({(c.func.id if isinstance(c.func, ast.Name) else c.func.attr) for c in ast.walk(node) if isinstance(c, ast.Call) and isinstance(c.func, (ast.Name, ast.Attribute))})


def test_both_entries_run_one_lifecycle_and_nothing_of_it_is_copied(monkeypatch):
    fn = _functions()
    for entry, check, region in (("evaluate_level", "check_counts", "occupied_region"), ("evaluate_level_continuous", "check_occupancies", "occupied_region_continuous")):
        node = fn[entry]
        assert not [n for n in ast.walk(node) if isinstance(n, (ast.For, ast.While, ast.If, ast.comprehension))], entry      # an entry holds no logic of its own
        assert "_evaluate_level" in _calls(node) and check in _calls(node) and region in [n.id for n in ast.walk(node) if isinstance(n, ast.Name)]
    for one_map, region in (("evaluate_map", "occupied_region"), ("evaluate_map_continuous", "occupied_region_continuous")):
        assert _calls(fn[one_map]) == sorted(["_evaluate_region", region])
    # each piece of the lifecycle is called from exactly one function in the module
    for piece, home in (("resample_multiplicities", "_evaluate_level"), ("result_from_counts", "_evaluate_level"), ("stream_key", None),
                        ("step4", "_evaluate_region"), ("fit", "_evaluate_region"), ("_Traced", None)):
        callers = sorted(name for name, node in fn.items() if piece in _calls(node))
        if home is not None: assert callers == [home], (piece, callers)
    assert sorted(name for name, node in fn.items() if "_evaluate_level" in _calls(node)) == ["evaluate_level", "evaluate_level_continuous"]
    assert sorted(name for name, node in fn.items() if "_evaluate_region" in _calls(node)) == ["_evaluate_level", "evaluate_map", "evaluate_map_continuous"]
    assert not [n for n in ast.walk(fn["_evaluate_level"]) if isinstance(n, ast.Name) and n.id in ("occupied_region", "occupied_region_continuous", "check_counts", "check_occupancies")]
    # and in execution: both entries hand over to the same function object, with their own region function
    got = []
    monkeypatch.setattr(E, "_evaluate_level", lambda maps, region, representation, families, key, brute, multiplicities: got.append((region, representation)) or "handed over")
    assert E.evaluate_level(np.zeros((S, L, L), dtype=np.int64), {"x": None}, (1,)) == "handed over"
    assert E.evaluate_level_continuous(np.zeros((S, L, L)), {"x": None}, (1,)) == "handed over"
    assert got == [(E.occupied_region, None), (E.occupied_region_continuous, "continuous occupancies")]


def test_the_region_function_is_the_only_difference_in_execution(fams, monkeypatch):
    """Both entries on an empty map and on a full one: `_evaluate_region` is called once per level (no resample), with
    the region of the entry's own kind, and the two records differ in the one key."""
    seen = []
    real = E._evaluate_region
    monkeypatch.setattr(E, "_evaluate_region", lambda mask, families, brute: seen.append(int(mask.sum())) or real(mask, families, brute))
    for value_int, value_float, cells in ((0, 0.0, 0), (TAIL, 1.0, N)):
        a = E.evaluate_level(np.full((S, L, L), value_int, dtype=np.int64), fams["TA"], (3,))
        b = E.evaluate_level_continuous(np.full((S, L, L), value_float), fams["TA"], (3,))
        assert b.pop("representation") == "continuous occupancies" and a == b and a["indices"]["P"] == {"result": "not informative", "cause": "no edge at theta", "resampled": False}
        assert seen[-2:] == [cells, cells]
    assert len(seen) == 4


# ======================= steps 1 and 2 on continuous maps =======================
def test_the_continuous_region_is_the_declared_arithmetic_for_the_observed_map_and_for_resamples():
    g = RNG(1)
    x = clipped_gaussian(g, np.clip(0.2 + 0.2 * np.sin(2 * np.pi * (np.arange(L)[:, None] + 2 * np.arange(L)[None, :]) / L), 0, 1))
    assert int((x == 0.0).sum()) > 0
    rows = E.resample_multiplicities((11, 5))
    assert int(rows.max()) >= 4 and int((rows == 0).sum()) > 0
    drop = ONES.copy(); drop[:3] = 0; drop[39] = 4
    for w in (ONES, rows[0], rows[417], drop):
        mask, smooth = E.occupied_region_continuous(x, w)
        want_mask, want_smooth = slow_region(x, w)
        assert smooth.dtype == np.float64 and np.array_equal(smooth, want_smooth) and np.array_equal(mask, want_mask)      # bit for bit
        assert 0 < int(mask.sum()) < N
    before = x.tobytes(); E.occupied_region_continuous(x, rows[3]); assert x.tobytes() == before


def test_weights_enter_as_multiplicities():
    """One seed map carries a stripe of occupancy 1.0 on lines 20 to 59; map 0 is empty and takes the rest of the
    multiplicity. With weight k the seed mean on the stripe is k/40, so the 3×3 means are k/40 inside, k/60 on the
    stripe's two edge lines and k/120 on the lines outside. None of the cases is within 0.008 of θ."""
    x = np.zeros((S, L, L)); x[5, 20:60, :] = 1.0
    for k, cells in ((0, 0), (1, 0), (7, 0),            # 0.175 inside at most: no region
                     (9, 3800),                          # 0.225, 0.15: the stripe without its edge lines
                     (13, 4000),                         # 0.325, 0.2167, 0.1083: the stripe
                     (25, 4200), (40, 4200)):            # 0.2083 or more on the lines outside: the stripe and one line each side
        w = np.zeros(S, dtype=np.int64); w[5] = k; w[0] = S - k
        assert int(E.occupied_region_continuous(x, w)[0].sum()) == cells, k
    # every seed map is read: one high map among forty, at each position, with all weights one
    for high in range(S):
        y = np.zeros((S, L, L)); y[:, 20:60, :] = 0.19; y[high, 20:60, :] = 0.9   # 0.20775 with it, 0.18525 without
        assert int(E.occupied_region_continuous(y, ONES)[0].sum()) == 3800, high
    # the average wraps: a stripe across the seam, and one ending at it
    for axis in (0, 1):
        z = np.full((S, L, L), 0.1)
        if axis == 0: z[:, 80:, :] = 0.26; z[:, :20, :] = 0.26
        else: z[:, :, 80:] = 0.26; z[:, :, :20] = 0.26
        assert int(E.occupied_region_continuous(z, ONES)[0].sum()) == 4000
        z = np.full((S, L, L), 0.1)
        if axis == 0: z[:, :40, :] = 0.24
        else: z[:, :, :40] = 0.24
        assert int(E.occupied_region_continuous(z, ONES)[0].sum()) == 3800


def test_a_tie_in_the_computed_array_is_in_and_the_arithmetic_is_not_exact():
    """The declared comparison at θ. Eight maps of 1.0 and one of 2e-15 sum to the float above 8; the computed 3×3 mean is
    the float 0.2 and the cell is in. With 8.7e-16 the sum is 8.0 and the computed mean is the float below 0.2: out."""
    x = np.zeros((S, L, L)); x[:8, 20:60, :] = 1.0; x[8, 20:60, :] = 2e-15
    mask, smooth = E.occupied_region_continuous(x, ONES)
    assert float(smooth[30, 30]) == 0.2 and int(mask.sum()) == 3800
    y = np.zeros((S, L, L)); y[:8, 20:60, :] = 1.0; y[8, 20:60, :] = 8.7e-16
    mask, smooth = E.occupied_region_continuous(y, ONES)
    assert float(smooth[30, 30]) == 0.19999999999999998 and int(mask.sum()) == 0
    assert int(E.occupied_region_continuous(np.full((S, L, L), 0.2), ONES)[0].sum()) == N    # forty maps of 0.2 sum to more than 8
    counts = np.full((S, L, L), 200, dtype=np.int64)
    assert int(E.occupied_region(counts, ONES)[0].sum()) == N                 # the integer entry: an exact tie, in


def test_the_observed_region_is_the_one_the_reference_computes_separately():
    """Module Q1 declares the same arithmetic for the observed map (Q1-13) and implements it in its own code. On one
    machine two implementations of one declared order agree bit for bit, near θ included: cells and bonds are equal on
    clipped-Gaussian samples and on the samples built to sit at θ."""
    g = RNG(2)
    samples = [clipped_gaussian(g, np.clip(0.2 + a * np.sin(2 * np.pi * (np.arange(L)[:, None] + t * np.arange(L)[None, :]) / L), 0, 1), s)
               for a, t, s in ((0.2, 1, 0.08), (0.05, 3, 0.02), (0.01, 2, 0.005), (0.0, 0, 0.001))]
    tie = np.zeros((S, L, L)); tie[:8, 20:60, :] = 1.0; tie[8, 20:60, :] = 2e-15
    under = np.zeros((S, L, L)); under[:8, 20:60, :] = 1.0; under[8, 20:60, :] = 8.7e-16
    witness = np.full((S, L, L), 0.1); witness[:, 20:60, :] = 0.1996; witness += ((np.arange(S, dtype=np.float64) - 19.5) * 1e-6)[:, None, None]
    near = 0
    for x in samples + [tie, under, witness, np.full((S, L, L), 0.2), np.zeros((S, L, L)), np.ones((S, L, L))]:
        ref = K.continuous_sample_geometry(x)
        mask, smooth = E.occupied_region_continuous(x, ONES)
        point = E.evaluate_map_continuous(x, ONES, {})
        assert (point["region_cells"], point["bonds"]) == (ref["region_cells"], ref["bonds"]) == (int(mask.sum()), E.G.edge(mask).n_bonds)
        assert int((np.abs(smooth - 0.2) <= 1e-9).sum()) == ref["cells_within_1e-9_of_theta"]
        near += ref["cells_within_1e-9_of_theta"]
    assert near >= 3 * 3800                                                    # the comparison does include cells at θ


# ======================= where exact arithmetic leaves a margin, the continuous record is the integer record =======================
def _same_record(a, b):
    assert a["point"] == b["point"] and a.get("invalid_reasons") == b.get("invalid_reasons")
    for k in ("stream_key", "stream_role", "n_resamples", "declared_stream", "resampled"): assert a[k] == b[k], k
    assert sorted(a["indices"]) == sorted(b["indices"])
    for name in a["indices"]:
        x, y = a["indices"][name], b["indices"][name]
        assert sorted(x) == sorted(y)
        for k in x:
            if isinstance(x[k], np.ndarray): assert np.array_equal(x[k], y[k], equal_nan=(x[k].dtype.kind == "f")), (name, k)
            else: assert x[k] == y[k], (name, k)


def test_on_counts_with_a_margin_from_theta_the_continuous_record_is_the_integer_record(fams):
    """Counts all ≡ 1 (mod 7): no weighted 3×3 mean of them is at θ, for the observed map or any resample (see
    `mod7_counts`), and the nearest is 2/360,000 ≈ 5.6e-6 away, against a rounding error below 1e-12. The same sample
    as occupancies counts/1000.0 must then give the same region on every one of the 1,001 maps, hence the same record."""
    base = _ta_region(fams)
    half = np.where(np.arange(L)[None, :] < 50, grow(base, 3), base)         # compatible and adverse draws both occur on this one
    kinds = set()
    for region, amp, key in ((base, 14, (9, 1)), (half, 43, (9, 2))):
        counts = mod7_counts(region, amp)
        rows = E.resample_multiplicities(key)
        B = np.stack([E.occupied_region(counts, w)[1] for w in (ONES, rows[0], rows[1], rows[999])])
        assert int(np.abs(B - 72_000).min()) >= 2 and bool(np.all(B % 7 == 3))
        x = counts / 1000.0
        for w in (ONES, rows[0], rows[999]): assert np.array_equal(E.occupied_region_continuous(x, w)[0], E.occupied_region(counts, w)[0])
        a = E.evaluate_level(counts, fams["TA"], key)
        b = E.evaluate_level_continuous(x, fams["TA"], key)
        assert b.pop("representation") == "continuous occupancies" and "representation" not in a
        _same_record(a, b)
        assert a["resampled"] and a["indices"]["P"]["n_C"] + a["indices"]["P"]["n_A"] + a["indices"]["P"]["n_I"] == 1000
        kinds |= set(a["indices"]["P"]["types"].tolist())
    assert {"C", "A"} <= kinds


# ======================= states and constructed resamples on continuous maps =======================
def test_states_of_a_continuous_level(fams):
    below = np.full((S, L, L), 0.1); below[:, 20:60, :] = 0.1996              # every value under θ: no region
    rec = E.evaluate_level_continuous(below, fams["TA"], (5,))
    assert rec["representation"] == "continuous occupancies" and rec["resampled"] is False and rec["point"]["reason"] == "no edge at theta: the region is empty"
    assert rec["indices"]["P"] == rec["indices"]["H"] == {"result": "not informative", "cause": "no edge at theta", "resampled": False}
    small = np.full((S, L, L), 0.05); small[:, 40:47, 40:47] = 0.9           # a 7 × 7 patch: the 3×3 mean spreads it to 9 × 9 less its corners
    rec = E.evaluate_level_continuous(small, fams["TA"], (5,))
    assert rec["point"]["informative"] is False and rec["point"]["region_cells"] == 77 and rec["point"]["reason"] == "the region has under 100 cells"
    assert rec["indices"]["P"] == {"result": "not informative", "cause": "below the informative minimum", "resampled": False}
    for x in (below, small, np.full((S, L, L), 0.6)):                          # a constant index outranks the map's state (§7)
        rec = E.evaluate_level_continuous(x, fams["T0"], (5,))
        assert all(v == {"result": "not informative", "cause": "no eligible contour", "resampled": False} for v in rec["indices"].values()) and rec["resampled"] is False
    mixed = {"P": fams["TA"]["P"], "Z": fams["T0"]["P"]}
    rec = E.evaluate_level_continuous(below, mixed, (5,))
    assert rec["indices"]["Z"]["cause"] == "no eligible contour" and rec["indices"]["P"]["cause"] == "no edge at theta"


def test_constructed_resamples_at_the_boundary_of_fifty_on_continuous_maps(fams):
    """Ten seed maps carry a strip at occupancy 1.0: p̄ = 0.25 with all forty, 0.175 when three of the ten are dropped.
    Exactly 50 such rows keep the result; 51 make the edge unstable. Means are 0.025 or more from θ."""
    fam = fams["TB"]
    region = grow(fam["H"].family.omega >= float(fam["H"].levels[25]), 1)     # one cell larger: the 3×3 mean (0.1667 on the rim) takes the rim back
    x = np.zeros((S, L, L)); x[:10, region] = 1.0
    point = E.evaluate_map_continuous(x, ONES, {"H": fam["H"]})
    assert point["informative"] and point["indices"]["H"]["within"] and point["indices"]["H"]["delta"] == 0.0
    drop = ONES.copy(); drop[:3] = 0; drop[39] = 4
    assert E.evaluate_map_continuous(x, drop, {"H": fam["H"]})["reason"].startswith("no edge at theta")
    for n_invalid, result, cause in ((50, "compatible", None), (51, "not informative", "unstable edge")):
        mult = np.tile(ONES, (1000, 1)); mult[:n_invalid] = drop
        rec = E.evaluate_level_continuous(x, {"H": fam["H"]}, (1,), multiplicities=mult)
        h = rec["indices"]["H"]
        assert (h["n_C"], h["n_A"], h["n_I"]) == (1000 - n_invalid, 0, n_invalid) and (h["result"], h["cause"]) == (result, cause)
        assert rec["declared_stream"] is False and rec["representation"] == "continuous occupancies" and sum(rec["invalid_reasons"].values()) == n_invalid
        assert np.isnan(h["delta"][:n_invalid]).all() and (h["level_index"][:n_invalid] == -1).all()
    bad = np.tile(ONES, (1000, 1)); bad[3, 0] = 2
    assert _refused(E.evaluate_level_continuous, x, {"H": fam["H"]}, (1,), multiplicities=bad)
    assert _refused(E.evaluate_level_continuous, x, {"H": fam["H"]}, (1,), multiplicities=bad[:999])


def test_a_clipped_gaussian_level_on_the_declared_stream(fams):
    """A sample of the §6.2 kind (a population map with a level set of the family as its region, clipped Gaussian
    noise): the level is resampled on the declared stream for its key, repeatably, and the sample is left alone."""
    region = _ta_region(fams)
    x = clipped_gaussian(RNG(3), np.where(region, 0.35, 0.06), 0.1)
    before = x.tobytes()
    rec = E.evaluate_level_continuous(x, fams["TA"], (21, 4))
    p = rec["indices"]["P"]
    assert rec["declared_stream"] and rec["stream_key"] == [21, 4] and rec["stream_role"] == 2 ** 64 + 905 and rec["resampled"]
    assert p["n_C"] + p["n_A"] + p["n_I"] == 1000 and p["result"] == "compatible" and np.array_equal(p["types"], rec["indices"]["H"]["types"])
    again = E.evaluate_level_continuous(x.copy(), fams["TA"], (21, 4))
    assert again.pop("representation") == rec["representation"]
    _same_record(dict((k, v) for k, v in rec.items() if k != "representation"), again)
    assert x.tobytes() == before
    rows = E.resample_multiplicities((21, 4))                                  # the draws are the declared stream's: three of them, one by one
    for r in (0, 500, 999):
        one = E.evaluate_map_continuous(x, rows[r], fams["TA"])
        assert one["informative"] and one["indices"]["P"]["within"] == (p["types"][r] == "C")
        if p["types"][r] == "C": assert one["indices"]["P"]["delta"] == p["delta"][r] and one["indices"]["P"]["level_index"] == p["level_index"][r]


def test_the_declared_stream_for_the_key_decides_each_draw():
    """A small region at the informative minimum, where some resamples keep 100 cells and some do not. Which draws are
    invalid is fixed by the declared stream for the level's key: each of the 1,000 rows of `resample_multiplicities(key)`
    is put through steps 1 to 4 here, one by one, and compared with the record. The same is done for the integer
    entry on the counts. Another key's rows give other draws."""
    small = np.zeros((L, L), dtype=bool); small[40:52, 40:52] = True
    counts = arith_counts(small, inside=224, outside=60, amp=300)
    x = counts / 1000.0
    key = (31, 7)
    for entry, maps, region in ((E.evaluate_level_continuous, x, E.occupied_region_continuous), (E.evaluate_level, counts, E.occupied_region)):
        rec = entry(maps, {"P": fams_small()}, key)
        types = rec["indices"]["P"]["types"]
        assert rec["declared_stream"] and rec["resampled"]

        def invalid(rows):
            out = []
            for w in rows:
                mask = region(maps, w)[0]
                out.append(E.step4(mask, E.G.edge(mask)) is not None)
            return np.array(out)
        mine = invalid(E.resample_multiplicities(key))
        assert np.array_equal(types == "I", mine) and 1 <= int(mine.sum()) <= 999      # both kinds of draw occur
        assert rec["indices"]["P"]["n_I"] == int(mine.sum()) == sum(rec["invalid_reasons"].values())
        assert not np.array_equal(mine, invalid(E.resample_multiplicities(key + (1,))))       # another key: other draws


_SMALL = {}


def fams_small():
    """One index over a comparison array made here (a plane along one axis): the test above needs a family, not the bundle."""
    if not _SMALL: _SMALL["P"] = E.IndexFamily(np.broadcast_to(np.arange(L, dtype=np.float64)[:, None] / L, (L, L)).copy(), "TA", "P")
    return _SMALL["P"]


def continuous_arith(mask, amp=300):
    """A continuous sample built by arithmetic alone (no random stream): the count pattern over 1,000, moved off the
    multiples of 1/1,000 by a second fixed pattern below 1e-5, and clipped to [0, 1]."""
    s = np.arange(S, dtype=np.int64)[:, None, None]; i = np.arange(L, dtype=np.int64)[None, :, None]; j = np.arange(L, dtype=np.int64)[None, None, :]
    fine = ((s * 31 + i * 17 + j * 13 + s * i * j) % 97).astype(np.float64) * 1e-7
    x = np.clip(arith_counts(mask, amp=amp) / 1000.0 + fine, 0.0, 1.0)
    assert x.dtype == np.float64 and type(x) is np.ndarray and int((np.rint(x * 1000.0) / 1000.0 != x).sum()) > 0.9 * x.size
    return x


def test_a_sample_in_another_memory_layout_is_read_as_it_is(fams):
    """L2, M3C round 1, Q6: the arithmetic tests used contiguous arrays, so a fault that touched only other layouts would
    pass them. Here the samples are views: transposed, reversed, and strided out of a larger array. The values are read
    as they are: the region is the cell-by-cell calculation's bit for bit, and the level record is the contiguous copy's."""
    flat = np.full((S, L, L), 0.1); flat[:, :, 20:60] = 0.1996                # L2's sample, built so that its transpose is the stripe on lines 20 to 59
    t = flat.transpose(0, 2, 1)
    assert type(t) is np.ndarray and not t.flags["C_CONTIGUOUS"] and float(t.max()) < 0.2
    assert int(E.occupied_region_continuous(t, ONES)[0].sum()) == 0 == int(E.occupied_region_continuous(np.ascontiguousarray(t), ONES)[0].sum())
    assert int(E.occupied_region_continuous(np.rint(1000.0 * t) / 1000.0, ONES)[0].sum()) == 3800       # what rounding this layout to thousandths would give
    rec = E.evaluate_level_continuous(t, fams["TA"], (41,))
    assert rec["indices"]["P"] == {"result": "not informative", "cause": "no edge at theta", "resampled": False} and rec["point"]["region_cells"] == 0
    # the declared arithmetic on views of a sample with a region
    x = continuous_arith(_ta_region(fams))
    big = np.zeros((2 * S, 2 * L, L)); big[::2, ::2, :] = x
    views = {"transposed": np.ascontiguousarray(x.transpose(0, 2, 1)).transpose(0, 2, 1),
             "reversed on every axis": np.ascontiguousarray(x[::-1, ::-1, ::-1])[::-1, ::-1, ::-1],
             "strided out of a larger array": big[::2, ::2, :],
             "Fortran order": np.asfortranarray(x)}
    rows = constructed_rows()
    for name, v in views.items():
        assert type(v) is np.ndarray and not v.flags["C_CONTIGUOUS"] and np.array_equal(v, x), name
        for w in (ONES, rows[0], rows[1]):
            mask, smooth = E.occupied_region_continuous(v, w)
            want_mask, want_smooth = E.occupied_region_continuous(x, w)
            assert np.array_equal(smooth, want_smooth) and np.array_equal(mask, want_mask), name
    want_mask, want_smooth = slow_region(views["transposed"], rows[0])       # and against the cell-by-cell calculation, read through the view
    got_mask, got_smooth = E.occupied_region_continuous(views["transposed"], rows[0])
    assert np.array_equal(got_smooth, want_smooth) and np.array_equal(got_mask, want_mask) and 0 < int(got_mask.sum()) < N
    a = E.evaluate_level_continuous(x, fams["TA"], (41,), multiplicities=rows)
    b = E.evaluate_level_continuous(views["strided out of a larger array"], fams["TA"], (41,), multiplicities=rows)
    assert a["resampled"] and a.pop("representation") == b.pop("representation")
    _same_record(a, b)


def test_every_draw_of_a_mixed_continuous_level_is_the_one_map_result(fams):
    """L2, M3C round 1, Q6. A continuous level whose draws are both compatible and adverse (half of the region three cells
    off its contour): each of the 1,000 draws is recomputed here as one map and compared with the record in full: its
    type, its discrepancy, its fitted level, and from those the counts, the result and the range of compatible labels."""
    base = _ta_region(fams)
    x = continuous_arith(np.where(np.arange(L)[None, :] < 50, grow(base, 3), base))
    rows = constructed_rows()
    rec = E.evaluate_level_continuous(x, fams["TA"], (43,), multiplicities=rows)
    assert rec["resampled"] and rec["representation"] == "continuous occupancies" and rec["declared_stream"] is False
    want = {name: {"types": [], "delta": [], "level_index": []} for name in ("P", "H")}
    reasons = {}
    for r in range(1000):
        one = E.evaluate_map_continuous(x, rows[r], fams["TA"])
        if not one["informative"]: reasons[one["reason"]] = reasons.get(one["reason"], 0) + 1
        for name in want:
            f = one["indices"].get(name) if one["informative"] else None
            kind = "I" if f is None else ("C" if f["within"] else "A")
            want[name]["types"].append(kind)
            want[name]["delta"].append(f["delta"] if kind == "C" else float("nan"))
            want[name]["level_index"].append(f["level_index"] if kind == "C" else -1)
    assert rec["invalid_reasons"] == dict(sorted(reasons.items()))
    for name in want:
        got = rec["indices"][name]
        types = np.array(want[name]["types"])
        assert np.array_equal(got["types"], types) and np.array_equal(got["level_index"], np.array(want[name]["level_index"], dtype=np.int64))
        assert np.array_equal(got["delta"], np.array(want[name]["delta"]), equal_nan=True)
        n_C, n_A, n_I = int((types == "C").sum()), int((types == "A").sum()), int((types == "I").sum())
        assert (got["n_C"], got["n_A"], got["n_I"]) == (n_C, n_A, n_I) and (got["result"], got["cause"]) == E.result_from_counts(n_C, n_A, n_I)
        labels = [fams["TA"][name].label(int(k)) for k in got["level_index"][types == "C"]]
        assert got["lambda_star_range"] == ([min(labels), max(labels)] if labels else None)
    p = rec["indices"]["P"]
    assert p["n_C"] >= 50 and p["n_A"] >= 50 and p["result"] == "unresolved"       # both kinds of scored draw, in numbers


# ======================= refusals =======================
def test_the_continuous_entry_refuses_what_is_not_a_plain_float64_sample(fams):
    ok = np.full((S, L, L), 0.3)
    assert E.check_occupancies(ok) is ok
    call = lambda bad: _refused(E.evaluate_level_continuous, bad, fams["TA"], (1,))
    counts = np.zeros((S, L, L), dtype=np.int64); counts[:, 20:60, :] = TAIL
    # not float64 (a platform's long double is not used here: it is float64 on some platforms)
    for bad in (counts, counts.astype(np.int32), counts.astype(np.uint16), counts > 0, np.zeros((S, L, L), dtype=np.int64), np.ones((S, L, L), dtype=np.int64),
                ok.astype(np.float32), ok.astype(np.float16), ok.astype(np.complex128), ok.astype(object), ok.tolist(), None, "sample"): assert call(bad)
    # a subclass, masked arrays first (the stored value under the mask is out of range, and would be summed)
    for bad_value in (-2.0, 1.5):
        raw = ok.copy(); raw[0, 0, 0] = bad_value
        masked = np.ma.array(raw, mask=False); masked.mask[0, 0, 0] = True
        assert call(masked) and call(raw) and call(np.asarray(masked))

    class Derived(np.ndarray):
        pass
    assert call(np.ma.array(ok, mask=False)) and call(ok.view(Derived)) and call(ok.view(np.recarray))
    # shape
    for bad in (ok[0], ok.reshape(S, L, L, 1), ok.ravel(), ok[:39], np.concatenate([ok, ok[:1]]), np.full((S, L - 1, L), 0.3), np.full((S, L, L + 1), 0.3), np.full((L, L, S), 0.3)): assert call(bad)
    # values
    for value in (float("nan"), float("inf"), float("-inf"), 1.5, float(np.nextafter(1.0, 2.0)), -0.5, float(np.nextafter(0.0, -1.0)), 1000.0):
        bad = ok.copy(); bad[17, 4, 91] = value
        assert call(bad), value
    assert call(counts.astype(np.float64)) and call(np.full((S, L, L), 200.0))    # tail counts written as floats
    edge = ok.copy(); edge[0, 0, 0] = 0.0; edge[1, 1, 1] = 1.0
    assert E.check_occupancies(edge) is edge
    # the rest of the entry's checks are the integer entry's, in its order
    assert _refused(E.evaluate_level_continuous, ok, {}, (1,)) and _refused(E.evaluate_level_continuous, ok, {"H": "x"}, (1,))
    assert _refused(E.evaluate_level_continuous, ok, fams["TA"], ()) and _refused(E.evaluate_level_continuous, ok, fams["TA"], (-1,)) and _refused(E.evaluate_level_continuous, ok, fams["TA"], [1])
    # and each entry refuses the other's representation
    assert _refused(E.evaluate_level, ok, fams["TA"], (1,)) and _refused(E.evaluate_level, counts.astype(np.float64), fams["TA"], (1,)) and call(counts)


# ======================= nothing else placed is touched =======================
PLACED = {  # LF identities at 2d3f9eb (the Q1 placement); evaluator.py is the file this edit changes and is not listed
    "f9/__init__.py": "7bc7272e9c9226abced656ecda88f05f843565ffce52f2ad0730d227c5ed914e",
    "f9/config.py": "5295fef5e21e8350a41d5a57d11f8589272714dc75a179a282043f989f6bf6bb",
    "f9/terrain.py": "b8328f8acf51e7da67ae5674796c003914ecc6d07ed00c9dc3ad90607af381f9",
    "f9/geometry.py": "122a0f74b52f6714438f02904a136b8e4802fdddce84bb2c69215d6d2d3a7971",
    "f9/family.py": "ca24373856eab9079055ed15878a14bf229657b19ae087e25ee9fca374684bd1",
    "f9/spectral.py": "b49d04345f3634435bcd670a227357ef7c014740d913b7337fdacf1e61203df3",
    "f9/identities.py": "0da42ae7baf70084cb072b1d28a0415816588a1f357a9b13ef9f5bca7153d577",
    "f9/streams.py": "5e6bb8afad20530d06a91f2cf6d0c937ac22aa004b207c0c14ce4f00d0981b06",
    "f9/dynamics.py": "34bc6843c9a354746a2cccd4f32c7422456aff9acc17b1cb6df1b48a21d1f82e",
    "f9/outcomes.py": "fac54ebd8de0953ce3c87d362b5a2263919af43d44eea85599f22ae73c1898d1",
    "f9/closure.py": "7c20206595b7a518a149fa170a9c9f8b1e28bbfd395582b7859c72b2bfc9aef9",
    "f9/t0.py": "a2ce76e8b3e8c5b9319414f5fdfdcf7d3341a69b05f38240ef5bc3320f63a472",
    "f9/reports.py": "f42f93c586288ee14ee11dfe8e2430e544e81529a2eaba17e73b0bf4345a92de",
    "f9/evaluator_reports.py": "9c60717553a8419fd248f587845499792e79c73b97f5728f662ab1ca58521606",
    "f9/fidelity_reports.py": "0de2f2d00e2e481b395ce0d94d4127ba1f20cbbb0187e7aeeca93bc1516e183a",
    "f9/certification.py": "6a09ccb4cf80391740198dc371537186f3d0289c90bd35338099164c552843a4",
}
UNTOUCHED = "c80d494aea4e5e452b4a96536f0bc68515918e4ac8c7f37e84d66bad7c7a3289"   # root, e1, f8, gates: the digest test_f9_m1.py holds


def _sha_lf(path):
    return hashlib.sha256(open(path, "rb").read().replace(b"\r\n", b"\n")).hexdigest()


def test_everything_else_placed_is_byte_unchanged_and_the_evaluator_reaches_no_reference():
    for rel, want in PLACED.items(): assert _sha_lf(os.path.join(PKG, *rel.split("/"))) == want, rel
    # Subset form: the folder holds these and evaluator.py, and is not required to hold nothing else.
    assert {r.split("/")[1] for r in PLACED} | {"evaluator.py"} <= {fn for fn in os.listdir(os.path.join(PKG, "f9")) if fn.endswith(".py")}
    src = open(os.path.join(PKG, "f9", "evaluator.py"), encoding="utf-8").read()
    imports = sorted(ln.strip() for ln in src.splitlines() if ln.startswith("import ") or ln.startswith("from "))
    assert imports == sorted(["from __future__ import annotations", "import math", "from collections import OrderedDict", "from typing import Dict, List, Optional, Sequence, Tuple",
                              "import numpy as np", "from . import config as C", "from . import family as F", "from . import geometry as G", "from . import terrain as T",
                              "from .config import F9ConfigError"])
    assert "certification" not in src                                           # the scored evaluator does not reach the qualification's reference
    h = hashlib.sha256()
    for sub in ("", "e1", "f8", "gates"):
        d = os.path.join(PKG, sub)
        for fn in sorted(os.listdir(d)):
            if fn.endswith(".py"): h.update((sub + "/" + fn if sub else fn).encode()); h.update(bytes.fromhex(_sha_lf(os.path.join(d, fn))))
    assert h.hexdigest() == UNTOUCHED
