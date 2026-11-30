"""f9_m6c_mutation_check.py — L1's mutation check of tests/test_f9_m6c.py against mfa_instrument/f9/fidelity_reports.py.

Usage: python f9_m6c_mutation_check.py <path to a COPY of flights/mfa_fidelity/instrument>
Each mutation replaces one source fragment in the copy, runs the tests named for it (pytest -k; the whole file takes
minutes, so a mutation is run against the tests that bear on it), and restores the source. CAUGHT = at least one of
those tests failed. Nothing here is part of the instrument."""
import hashlib, os, subprocess, sys

root = os.path.abspath(sys.argv[1])
path = os.path.join(root, "mfa_instrument", "f9", "fidelity_reports.py")
src = open(path, encoding="utf-8").read()
U, W, A = "under_resolved", "without_an_edge", "second_implementation"
MUTATIONS = [
    ("edge cells: one neighbour direction dropped", "edge_cells_are", "differs = (m != np.roll(m, 1, axis=0)) | (m != np.roll(m, -1, axis=0))", "differs = (m != np.roll(m, -1, axis=0))"),
    ("edge cells: inside and outside exchanged", "edge_cells_are", "return m & differs, ~m & differs", "return ~m & differs, m & differs"),
    ("percentiles at 5 and 95", "percentiles", "PERCENTILES = (1, 39)", "PERCENTILES = (2, 38)"),
    ("percentile interpolation weight", "percentiles", "(float(x[k + 1]) - lo) * (r / 40))", "(float(x[k + 1]) - lo) * (r / 39))"),
    ("quartile interpolation weight", "quartiles", "(float(sorted_values[k + 1]) - lo) * (r / 4))", "(float(sorted_values[k + 1]) - lo) * (r / 3))"),
    ("skeleton key without its object code", "declaration", "level_micro, SKELETON_OBJECT_CODE)", "level_micro)"),
    ("contrast against 1 from the lower quartile", U, '"median_minus_1": q[1] - 1.0', '"median_minus_1": q[0] - 1.0'),
    ("contrast against T0 with the wrong sign", U, "else q[1] - kappa_t0}", "else q[1] + kappa_t0}"),
    ("minimum of m is the second smallest", U + " or " + A, '"min": float(x[0])', '"min": float(x[1])'),
    ("RMSE is the mean absolute error", U, "float(math.sqrt(float(np.mean(x * x))))", "float(np.mean(np.abs(x)))"),
    ("bias is the median", U, '"bias": float(np.mean(x))', '"bias": float(np.median(x))'),
    ("draws compare the SMOOTHED occupancy with the closure", U, "tot / float(OCC_DENOMINATOR) - p_star", "E.box_sum(tot) / 9.0 / float(OCC_DENOMINATOR) - p_star"),
    ("observed residual with the wrong sign", U, "e_obs = None if p_star is None else p_bar - p_star", "e_obs = None if p_star is None else p_star - p_bar"),
    ("the region is held at the observed one on every draw", W, "mk, _B = E.occupied_region(counts, w)", "mk, _B = E.occupied_region(counts, ones)"),
    ("draws from another stream", W, "mult = E.resample_multiplicities(key)", "mult = E.resample_multiplicities(key + (7,))"),
    ("under-resolved draws lose their edge cells", U, "            if not has_edge:\n                for side in SIDES:", "            if not has_edge or reason is not None:\n                for side in SIDES:"),
    ("S computed on under-resolved draws", U, "cause = E.CAUSE_NO_EDGE if not has_edge else _map_cause(reason)", "cause = E.CAUSE_NO_EDGE if not has_edge else None"),
    ("S's global terms exchanged on the draws", A, 'draws.put("S.global_lattice", r, s["global_E"]); draws.put("S.global_closure", r, s["global_C"])',
     'draws.put("S.global_lattice", r, s["global_C"]); draws.put("S.global_closure", r, s["global_E"])'),
    ("S's global terms exchanged on the observed map", A, 'zip(S_FIELDS, ("S", "global_E", "global_C"))', 'zip(S_FIELDS, ("S", "global_C", "global_E"))'),
    ("T0 reference is the bracket's lower level", U, 'kappa_t0 = ref["kappa_c_micro"] / C.MICRO_UNITS', 'kappa_t0 = ref["bracket_micro"][0] / C.MICRO_UNITS'),
    ("closure region excludes a tie at theta", "closure_geometry", "mask = smooth >= THETA", "mask = smooth > THETA"),
    ("closure region decided on the unsmoothed map", "closure_geometry", "smooth = E.box_sum(p) / 9.0", "smooth = p"),
    ("closure fitted although its map fails step 4", "closure_map_without", '+ ([cg["cause"]] if not cg["informative"] else [])\n                if causes:', "\n                if causes:"),
    ("fitted-level difference with the wrong sign", "fitted_levels_and", '"observed": None if d_causes else lam_lat - lam_clo', '"observed": None if d_causes else lam_clo - lam_lat'),
    ("fitted-level range not shifted by the closure label", "fitted_levels_and", '"low": rng[0] - lam_clo', '"low": rng[0]'),
    ("the evaluation made on another panel's key", "evaluation_is_the_placed", "evaluation = E.evaluate_level(counts, families, key)",
     "evaluation = E.evaluate_level(counts, families, (key[0] + 1,) + key[1:])"),
    ("the evaluation made on the maps in another order", "evaluation_is_the_placed", "evaluation = E.evaluate_level(counts, families, key)",
     "evaluation = E.evaluate_level(counts[::-1].copy(), families, key)"),
    ("D2: a missing T0 input coded as 'reference unavailable'", "t0_reference", "fixed = [] if t0_failure is not None else [CL.CAUSE_REFERENCE]", "fixed = [CL.CAUSE_REFERENCE]"),
    ("D2: a missing T0 input leaves the record 'complete'", "t0_reference", "incomplete.append(t0_failure)", "pass"),
    ("D2: the missing levels not listed", "t0_reference", "missing = list(C.F9_LEVELS_MICRO) if ref is None else list(ref[\"missing_levels\"])", "missing = list(C.F9_LEVELS_MICRO)"),
    ("D2: a scientific no-threshold panel marked as an apparatus failure", "t0_reference", 'if ref is None or ref["kind"] is not None:', 'if ref is None or ref["kappa_c_micro"] is None:'),
    ("D3: an empty family's cause dropped when the closure is unavailable", "comparator_unavailable",
     '([E.CAUSE_NO_CONTOUR] if len(fam) == 0 else []) + [CL.CAUSE_UNAVAILABLE], "lambda_star": None}', '[CL.CAUSE_UNAVAILABLE], "lambda_star": None}'),
    ("D3: the draw state dropped when the closure label is missing", "closure_map_without or comparator_unavailable",
     'r_causes = list(fits[name]["causes"]) + [c for c in draw_causes if c not in fits[name]["causes"]]', 'r_causes = list(fits[name]["causes"]) or draw_causes'),
    ("a draw may be attempted twice", "attempted_exactly_once", "if self.attempted[name][r]: raise", "if False: raise"),
    ("a record is made with a draw unattempted", "attempted_exactly_once", "if not bool(self.attempted[name].all()) or n + sum(c.values()) != E.N_RESAMPLES: raise", "if n + sum(c.values()) != E.N_RESAMPLES: raise"),
    ("the skeleton given edge-cell summaries", "skeleton_has", 'edge_m = (not is_t0) and obj == "realization"', "edge_m = not is_t0"),
    ("the key not checked against arm, object and level", "skeleton_has or malformed", "if key != level_key(key[0], arm.terrain, arm.composition, level_micro, obj): raise", "if False: raise"),
    ("largest |e| at the last tied cell", "t0_has", "int(np.argmax(a))", "int(a.size - 1 - np.argmax(a.ravel()[::-1]))"),
    ("complement statistics taken on the region", U, '("complement", ~mk, C.F9_N_CELLS - n_in, CAUSE_EMPTY_COMPLEMENT)', '("complement", mk, C.F9_N_CELLS - n_in, CAUSE_EMPTY_COMPLEMENT)'),
    ("complement count is the region count on the draws", U, 'draws.put("n.complement", r, C.F9_N_CELLS - n_in)', 'draws.put("n.complement", r, n_in)'),
    ("under-resolved draws not counted", U, "under_resolved_draws += reason is not None", "under_resolved_draws += 0"),
    ("threshold report: reference is the second arm", "threshold_fidelity", "t0 = names[0]", "t0 = names[1]"),
    ("item (iv): 'no compatible resample' and the range status exchanged", "fitted_level_item", '"no compatible resample" if rng is None else "range over the resamples with delta <= epsilon"',
     '"range over the resamples with delta <= epsilon" if rng is None else "no compatible resample"'),
    ("reading 3 reversed: the edge-cell count is zero on a draw with no edge", "empty_and_full", 'draws.miss(f"m.{side}.{f}", r, E.CAUSE_NO_EDGE)',
     '(draws.put(f"m.{side}.{f}", r, 0) if f == "cells" else draws.miss(f"m.{side}.{f}", r, E.CAUSE_NO_EDGE))'),
    ("T0 given families is accepted", "t0_has", "if families is not None: raise", "if False: raise"),
    ("T0 survivor counts accepted for a skeleton level", "skeleton_has", "if t0_survivors is not None and not edge_m: raise", "if False: raise"),
    ("a blocked contrast reported as assessed", "t0_reference", 'block[f] = _scalar(None, fixed + causes, _blocked(fixed, t0_failure), t0_failure)',
     'block[f] = _scalar(None, fixed + causes, {"assessed": True, "attempts": 1000, "defined": 0, "undefined_causes": {CL.CAUSE_REFERENCE: 1000}, "p2_5": None, "p97_5": None}, t0_failure)'),
    ("regional counts dropped with the closure", "comparator_unavailable", '        draws.start("n.region"); draws.start("n.complement")', '        draws.start("n.region" if p_star is not None else "n.x"); draws.start("n.complement")'),
]
print("fidelity_reports.py", hashlib.sha256(src.encode("utf-8")).hexdigest())
caught = 0
try:
    for name, tests, a, b in MUTATIONS:
        assert src.count(a) == 1, name
        open(path, "w", encoding="utf-8", newline="\n").write(src.replace(a, b))
        r = subprocess.run([sys.executable, "-B", "-m", "pytest", "tests/test_f9_m6c.py", "-q", "-x", "-p", "no:cacheprovider", "-k", tests], cwd=root, capture_output=True, text=True)
        tail = [ln for ln in r.stdout.splitlines() if ln.strip()][-1] if r.stdout.strip() else "(no output)"
        caught += bool(r.returncode)
        print(("CAUGHT  " if r.returncode else "MISSED  ") + name + "   [-k " + tests + "]   " + tail.strip("= ")); sys.stdout.flush()
finally:
    open(path, "w", encoding="utf-8", newline="\n").write(src)
print(f"{caught} of {len(MUTATIONS)} caught")
print("fidelity_reports.py restored", hashlib.sha256(open(path, "rb").read()).hexdigest())
