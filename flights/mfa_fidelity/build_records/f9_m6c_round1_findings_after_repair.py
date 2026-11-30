"""f9_m6c_round1_findings_after_repair.py — L2's M6C round-1 findings D1, D2, D3 on the round-2 bytes, with the real TA
family. The same constructions as L1's round-1 reproduction (l1_reproduce_m6c_round1.py), turned into assertions.
Constructed maps only; test master 777. Run with flights/mfa_fidelity/instrument on PYTHONPATH. Not part of the instrument."""
import hashlib, inspect, tempfile, numpy as np
from mfa_instrument.f9 import config as C, dynamics as D, identities as I, evaluator as E, fidelity_reports as F, closure as CL
print("fidelity_reports.py", hashlib.sha256(open(F.__file__, "rb").read()).hexdigest())
d = tempfile.mkdtemp(); I.write_bundle(d); rec, arr = I.load_bundle(d)
arm = D.arm_context(rec, arr, "TA", "P"); fam = E.index_families(arr, "TA")
G = C.F9_LEVELS_MICRO; T0 = {k: (40 if k >= 1_100_000 else 0) for k in G}
lvl = 1_500_000; key = F.level_key(777, "TA", "P", lvl, "realization")
# D1: no evaluation record can be supplied; the record's draw results are the placed evaluator's for the maps given
assert "evaluation" not in inspect.signature(F.fidelity_level).parameters and not hasattr(F, "_check_evaluation")
counts = np.zeros((40, 100, 100), dtype=np.int64); counts[:20, 20:60, :] = 1000; counts[20:, 20:62, :] = 1000
ev = E.evaluate_level(counts, fam, key)
out = F.fidelity_level(counts, arm, lvl, "realization", key, families=fam, t0_survivors=T0)
for y in ("P", "H"):
    dr = out["fitted_levels"][y]["lattice"]["draws"]; i = ev["indices"][y]
    assert (dr["n_C"], dr["n_A"], dr["n_I"], dr["lambda_star_range"]) == (i["n_C"], i["n_A"], i["n_I"], i["lambda_star_range"])
    print("D1:", y, "typed counts", (dr["n_C"], dr["n_A"], dr["n_I"]), "range", dr["lambda_star_range"], "= the placed evaluator's; difference range", out["fitted_levels"][y]["difference"]["range"])
try: F.fidelity_level(counts, arm, lvl, "realization", key, families=fam, evaluation=ev, t0_survivors=T0); raise SystemExit("a record was accepted")
except TypeError as e: print("D1: supplying a record:", type(e).__name__)
# D2: the three states of the T0 reference
small = np.zeros((40, 100, 100), dtype=np.int64); small[:, 10:16, 10:16] = 1000
for name, t0, want in (("none", None, "apparatus failure"), ("one level only", {G[0]: 40}, "apparatus failure"), ("a level None", {**T0, G[3]: None}, "apparatus failure"),
                       ("no crossing", {k: 0 for k in G}, "scientific unavailable"), ("non-monotone", {**T0, G[0]: 40}, "scientific unavailable"),
                       ("crossing", T0, "available"), ("all met", {k: 40 for k in G}, "available")):
    o = F.fidelity_level(small, arm, lvl, "realization", key, families=fam, t0_survivors=t0); r = o["edge_cells"]["reference_t0"]
    c = o["edge_cells"]["inside"]["median_minus_kappa_c_t0"]
    assert r["state"] == want and o["complete"] == (want != "apparatus failure") and (("apparatus_failure" in c) == (want == "apparatus failure"))
    assert (want != "apparatus failure") or ("reference unavailable" not in c["observed_causes"] and len(r["missing_levels"]) > 0)
    print(f"D2: {name:15s} state={r['state']!r} cause={r['cause']!r} missing={len(r['missing_levels'])} complete={o['complete']} contrast causes={c['observed_causes']} apparatus={c.get('apparatus_failure')}")
# D3: every applicable cause
real = CL.site_closure
def unavailable(a, l, o):
    g = real(a, l, o); rr = dict(g["record"]); rr.update(available=False, cause=CL.CAUSE_UNAVAILABLE, map_sha256=None); return {"record": rr, "map": None}
CL.site_closure = unavailable
empty_fam = {"P": E.IndexFamily(np.zeros((100, 100)), "TA", "P"), "H": fam["H"]}
o = F.fidelity_level(small, arm, lvl, "realization", key, families=empty_fam, t0_survivors=T0)
CL.site_closure = real
assert o["closure"]["fit"]["P"]["causes"] == ["no eligible contour", "comparator unavailable"] and o["fitted_levels"]["P"]["difference"]["range"]["causes"] == ["no eligible contour", "comparator unavailable", "not resampled"]
print("D3: closure unavailable, empty family: fit causes", o["closure"]["fit"]["P"]["causes"], "| range causes", o["fitted_levels"]["P"]["difference"]["range"]["causes"])
o = F.fidelity_level(counts, arm, G[0], "realization", F.level_key(777, "TA", "P", G[0], "realization"), families=fam, t0_survivors=T0)
r = o["fitted_levels"]["P"]["difference"]["range"]["causes"]
assert r == ["closure map: no edge at theta", "no compatible resample"]
print("D3: no closure label and no compatible draw: range causes", r)
print("All assertions hold.")
