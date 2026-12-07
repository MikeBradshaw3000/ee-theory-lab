"""f9_q3_run_deterministic_corpus.py — L1's dry run of the deterministic part of the known-answer corpus (contract
§6.1) through the placed evaluator: every deterministic class through each of its entries, class 19's sweeps
through the placed arm rule, and class 20 (pruned against unpruned) on every deterministic case and every distinct
level of class 19's sweeps, through each entry: the observed map and one row of every DISTINCT REGION the case's
resample rows actually compute through that entry's estimator (`corpus.search_coverage`). Every row is accounted
for: a case-entry's line gives its rows and, where there is more than one region, each region's first row and size.

Usage: python f9_q3_run_deterministic_corpus.py <path to flights/mfa_fidelity/instrument> [class ...]
NOT A JOB OF RECORD. No master is drawn, no calibration record is used, and nothing here is a qualification result:
the corpus of record is a job of §8 run under authorization on the canonical machine. Nothing here is part of the
instrument."""
import hashlib, os, platform, sys, tempfile, time
import numpy

root = os.path.abspath(sys.argv[1]); sys.path.insert(0, root)
from mfa_instrument.f9 import corpus as K3, identities as I, evaluator as E

only = [int(x) for x in sys.argv[2:]]
sha = lambda p: hashlib.sha256(open(p, "rb").read().replace(b"\r\n", b"\n")).hexdigest()
print(f"python {platform.python_version()} numpy {numpy.__version__} {platform.system()}")
for m in ("corpus", "evaluator", "certification", "generators", "outcomes"): print(f"{m}.py {sha(os.path.join(root, 'mfa_instrument', 'f9', m + '.py'))}")
print("corpus declaration " + K3.verify_corpus_declaration())
d = tempfile.mkdtemp(); I.write_bundle(d); arrays = I.load_bundle(d)[1]
t_all = time.time(); results = {}; search_bad = 0; search_maps = 0; search_rows = 0; search_entries = 0; several = 0
def search(case, entry, tag):
    """Class 20 on one case through one entry; prints its line and adds to the totals."""
    global search_bad, search_maps, search_rows, search_entries, several
    cov = K3.search_coverage(case, entry); bad = cov["differences"]; regions = cov["regions"]
    assert sum(n for _, n in regions) == cov["rows"] and cov["maps_compared"] == 1 + len(regions)
    search_bad += len(bad); search_maps += cov["maps_compared"]; search_rows += cov["rows"]; search_entries += 1; several += len(regions) > 1
    print(f"class 20 on {tag} {entry:10s} {'PASS' if not bad else 'FAIL'} {cov['rows']} rows{' (constructed)' if cov['constructed_rows'] else ''}, {len(regions)} region(s), {cov['maps_compared']} maps compared"
          + ("" if len(regions) == 1 else f" | regions [first row, rows]: {regions}") + ("" if not bad else f" | {bad}"), flush=True)
for cls in K3.DETERMINISTIC_CLASSES:
    if only and cls not in only: continue
    failures = []
    for case in K3.deterministic_cases(cls, arrays):
        for entry in case.entries:
            t = time.time(); rec = K3.evaluate(case, entry)[entry]; bad = K3.check(case, rec)
            failures.append(bad)
            got = {n: [v["result"], v.get("cause")] for n, v in rec["indices"].items()}
            print(f"class {cls:2d}.{case.sub} {entry:10s} {'PASS' if not bad else 'FAIL'} {time.time() - t:5.1f}s | {case.name} | {got}" + ("" if not bad else f" | {bad}"), flush=True)
        for entry in case.entries: search(case, entry, f"{cls:2d}.{case.sub}")   # class 20 on this case
    results[cls] = K3.class_result(cls, failures)
    print(f"CLASS {cls}: {results[cls]['result']} ({results[cls]['passed']} of {results[cls]['cases']} case-entries)", flush=True)
if not only or 19 in only:
    cache = {}; sweeps_ok = 0
    for s, (name, kinds, determination, rule, causes) in enumerate(K3.SWEEPS):
        for entry in (K3.ENTRY_INTEGER, K3.ENTRY_CONTINUOUS):
            recs = {}; level_bad = 0
            for k in range(1, 26):
                kind = kinds[k - 1]
                if kind == K3.SWEEP_MISSING: continue
                if (kind, k, entry) not in cache:                           # a level of one kind is the same map in every sweep
                    case = K3.sweep_level(s, k); rec = K3.evaluate(case, entry)[entry]
                    cache[(kind, k, entry)] = (K3.check(case, rec), K3.synthetic_level_record(rec, "bands"))
                    search(case, entry, f"19 level {k:2d} kind {kind}")           # class 20 on this level
                bad, level = cache[(kind, k, entry)]; level_bad += len(bad); recs[k] = level
            arm, bad = K3.arm_of_sweep(s, recs)
            ok = not bad and not level_bad; sweeps_ok += ok
            print(f"class 19 sweep {s} {entry:10s} {'PASS' if ok else 'FAIL'} | {name} | {arm['determination']} {arm['rule']} {arm['causes']}" + ("" if ok else f" | {bad} level failures {level_bad}"), flush=True)
    print(f"CLASS 19: {'pass' if sweeps_ok == 2 * len(K3.SWEEPS) else 'fail'} ({sweeps_ok} of {2 * len(K3.SWEEPS)} sweep-entries; {len(cache)} distinct level evaluations)", flush=True)
print(f"CLASS 20 on the deterministic cases and class 19's levels: {'pass' if search_bad == 0 else 'fail'} ({search_entries} case-entries, {search_rows} resample rows accounted for, {several} case-entries with more than one region, {search_maps} maps compared, {search_bad} differences)")
print("deterministic classes passed: " + ", ".join(str(c) for c, r in results.items() if r["result"] == "pass") + " | failed: " + (", ".join(str(c) for c, r in results.items() if r["result"] != "pass") or "none"))
print(f"elapsed {time.time() - t_all:.0f} s. Not a job of record.")
