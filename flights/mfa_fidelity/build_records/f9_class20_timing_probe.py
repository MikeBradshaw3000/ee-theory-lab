"""f9_class20_timing_probe.py -- timing of class 20 (pruned against unpruned search) on SYNTHETIC noisy corpus cases.

Not a job of record and not part of the instrument. It uses a synthetic calibration record declared here and a test
master; it runs nothing of the rule and reads no run record. It answers two questions for a costed proposal on the
extent of class 20 for the noisy classes: how long one unpruned search of one map takes on this machine, and how many
of a case's 1,000 resample rows compute distinct regions (rows of one region are one search input).
Usage, from flights/mfa_fidelity/instrument:  python -B <this file> [rows timed per set, default 3]"""
import os, platform, sys, tempfile, time
sys.path.insert(0, os.getcwd())                                               # run from flights/mfa_fidelity/instrument
import numpy as np
from mfa_instrument.f9 import calibration as K, corpus as K3, evaluator as E, identities as I

n_timed = int(sys.argv[1]) if len(sys.argv) > 1 else 3
TABLE = [0.02 + 0.001 * k for k in range(50)]; MASTER = 4242
print(f"python {platform.python_version()} numpy {np.__version__} {platform.system()} {platform.machine()}")
print(f"corpus declaration {K3.verify_corpus_declaration()}")
print("SYNTHETIC calibration record (sigma_seed 0.02 + 0.001k, ell_c 1.5), test master 4242. Not a job of record.")
d = tempfile.mkdtemp(); I.write_bundle(d); arrays = I.load_bundle(d)[1]; cal = K.synthetic_record(TABLE, 1.5)
ones = np.ones(K3.S, dtype=np.int64); total = {}
for cls in (1, 3, 4, 5, 8):
    for case in K3.noisy_cases(cls, arrays, cal, MASTER, range(1)):
        t = time.perf_counter(); rows, groups = K3.resample_regions(case, "continuous"); t_regions = time.perf_counter() - t
        informative = 0; tp = []; tb = []
        for k in [None] + [g[0] for g in groups[:n_timed]]:
            w = ones if k is None else E.check_weights(rows[k])
            t = time.perf_counter(); a = E.evaluate_map_continuous(case.seeds, w, case.families); tp.append(time.perf_counter() - t)
            t = time.perf_counter(); b = E.evaluate_map_continuous(case.seeds, w, case.families, True); tb.append(time.perf_counter() - t)
            informative += bool(a["informative"])
            assert a["informative"] == b["informative"]
        fam = {n: len(f) for n, f in case.families.items()}
        print(f"class {cls}.{case.sub} {case.name:22s} contours {fam} | 1000 rows -> {len(groups)} distinct regions (largest group {max(len(g) for g in groups)}), grouped in {t_regions:.1f} s"
              f" | per map: pruned {np.mean(tp):.2f} s, unpruned {np.mean(tb):.2f} s (mean of {len(tp)}; {informative} informative)", flush=True)
        total[(cls, case.sub)] = (len(groups), float(np.mean(tp)), float(np.mean(tb)), t_regions)
sets = sum(1 + g for g, _, _, _ in total.values())
secs = sum((1 + g) * (p + b) + r for g, p, b, r in total.values())
print(f"one case of each of the {len(total)} noisy sets: {sets} maps to compare, about {secs:.0f} s; 100 cases of each: about {100 * secs:.0f} s = {100 * secs / 3600:.0f} core-hours = {100 * secs / 86400:.1f} core-days")
print("Classes 1 and 2 share one set of samples. Not a job of record.")
