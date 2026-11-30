"""L1's reproduction of L2's M6C round-1 findings D1, D2, D3 on the round-1 bytes, with the real TA family (not a stub).
Constructed maps only; test master 777. Run with flights/mfa_fidelity/instrument on PYTHONPATH. Not part of the instrument."""
import copy, hashlib, tempfile, numpy as np
from mfa_instrument.f9 import config as C, dynamics as D, identities as I, evaluator as E, fidelity_reports as F, closure as CL
print("fidelity_reports.py", hashlib.sha256(open(F.__file__, "rb").read()).hexdigest())
d = tempfile.mkdtemp(); I.write_bundle(d); rec, arr = I.load_bundle(d)
arm = D.arm_context(rec, arr, "TA", "P"); fam = E.index_families(arr, "TA")
T0 = {k: (40 if k >= 1_100_000 else 0) for k in C.F9_LEVELS_MICRO}
lvl = 1_500_000; key = F.level_key(777, "TA", "P", lvl, "realization")
counts = np.zeros((40, 100, 100), dtype=np.int64); counts[:20, 20:60, :] = 1000; counts[20:, 20:62, :] = 1000   # two kinds of seed: the draws differ
ev = E.evaluate_level(counts, fam, key)
print("true record:", {n: (e["result"], e["n_C"], e["lambda_star_range"]) for n, e in ev["indices"].items()})
run = lambda e, c=counts, t0=T0: F.fidelity_level(c, arm, lvl, "realization", key, families=fam, evaluation=e, t0_survivors=t0)
# D1 (a): a coherent substitution: every draw compatible at one contour of the real family
for k in (0, len(fam["P"]) - 1):
    fake = copy.deepcopy(ev); ent = fake["indices"]["P"]
    ent["types"] = np.array(["C"] * 1000); ent["level_index"] = np.full(1000, k, dtype=ent["level_index"].dtype)
    ent["n_C"], ent["n_A"], ent["n_I"] = 1000, 0, 0; ent["result"], ent["cause"] = E.result_from_counts(1000, 0, 0)
    lab = fam["P"].label(k); ent["lambda_star_range"] = [lab, lab]
    out = run(fake); r = out["fitted_levels"]["P"]["difference"]["range"]
    print(f"D1(a) accepted: all draws at contour {k}: reported range", (r["low"], r["high"]), "compatible", r["compatible"])
# D1 (b): the same seed maps in another order: the same sum and point, other draws
perm = counts[::-1].copy(); ev2 = E.evaluate_level(perm, fam, key)
print("D1(b) point equal:", F._same(ev["point"], ev2["point"]), "| ranges differ:", ev["indices"]["P"]["lambda_star_range"], ev2["indices"]["P"]["lambda_star_range"])
out = run(ev, perm); print("D1(b) the record of the first panel accepted for the reordered panel:", out["fitted_levels"]["P"]["lattice"]["draws"]["lambda_star_range"])
# D1 (c): a record without its delta array
nod = copy.deepcopy(ev); nod["indices"]["P"].pop("delta", None); run(nod); print("D1(c) accepted without delta")
# D2: no T0 counts, and a partial T0 panel, both come out as 'reference unavailable'
small = np.zeros((40, 100, 100), dtype=np.int64); small[:, 10:16, 10:16] = 1000
evs = E.evaluate_level(small, fam, key)
for t0 in (None, {C.F9_LEVELS_MICRO[0]: 40}):
    r = F.fidelity_level(small, arm, lvl, "realization", key, families=fam, evaluation=evs, t0_survivors=t0)["edge_cells"]["reference_t0"]
    print("D2:", "None" if t0 is None else "one level only", "->", r["cause"], "|", r["reference_cause"][:70], "| keys", sorted(r))
# D3: closure unavailable with an empty family; closure label absent with the index not resampled
real = CL.site_closure
def unavailable(a, l, o):
    g = real(a, l, o); rr = dict(g["record"]); rr.update(available=False, cause=CL.CAUSE_UNAVAILABLE, map_sha256=None); return {"record": rr, "map": None}
CL.site_closure = unavailable
empty_fam = {"P": E.IndexFamily(np.zeros((100, 100)), "TA", "P"), "H": fam["H"]}
eve = E.evaluate_level(small, empty_fam, key)
o = F.fidelity_level(small, arm, lvl, "realization", key, families=empty_fam, evaluation=eve, t0_survivors=T0)
print("D3: closure unavailable, empty family: fit causes", o["closure"]["fit"]["P"]["causes"], "| range causes", o["fitted_levels"]["P"]["difference"]["range"]["causes"],
      "| lattice draws status", o["fitted_levels"]["P"]["lattice"]["draws"]["status"])
CL.site_closure = real
