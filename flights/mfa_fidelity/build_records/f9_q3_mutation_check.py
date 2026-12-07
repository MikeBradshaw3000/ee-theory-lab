"""f9_q3_mutation_check.py — L1's mutation check of tests/test_f9_q3.py against mfa_instrument/f9/corpus.py.

Usage: python f9_q3_mutation_check.py <path to a COPY of flights/mfa_fidelity/instrument>
Each mutation replaces one source fragment (which must occur exactly once) in the copy, runs the tests named for
it (pytest -k), and restores the source. CAUGHT = at least one of those tests failed or could not build its cases
(a case builder that refuses is a test error, and counts). Mutations of the declared tuple are not listed: the
declaration digest catches every one of them, which shows nothing about the tests. Not listed either: the 3x3-sum
check inside `exact_counts`, which no region at L = 100 trips (the construction's inverse is exact in integers; the
test asserts the sums itself); the array check in `SyntheticFamily.__init__`, which the placed constructor repeats
with the same refusal; and class 24 cut on the raw P index, which is the same region (on TD-1-2 the two raw indices'
second-smallest cuts are equal cell for cell). The mutations under "round 2" were added with the repairs of L2's
round-1 findings D1 to D3 and L2's optional additions. Nothing here is part of the instrument."""
import hashlib, os, platform, subprocess, sys
import numpy, pytest

root = os.path.abspath(sys.argv[1])
PATH = os.path.join(root, "mfa_instrument", "f9", "corpus.py")
SRC = open(PATH, encoding="utf-8").read()
SYN, EX, EST, TRUTH, NAMED, OBS, LIFE, C18 = "synthetic_family", "exact_counts", "estimator_erases", "certified_truth_and", "named_result", "observed_map", "whole_level_lifecycle", "class_18"
CHK, CR, C19, C20, NOISY = "check_applies", "passes_exactly", "class_19", "class_20", "noisy_classes"
TERMS, COV, ENDS = "terms_a_class_names", "covers_every_distinct", "pruning_endpoints"
MUTATIONS = [
    # ---- a synthetic index
    ("a level's label is its position, not its value", SYN, "        return float(self.levels[k])", "        return float(k)"),
    ("a synthetic index may take a composition's or a terrain's name", SYN, " or name in C.F9_COMPOSITIONS or name in C.F9_TERRAINS", ""),
    ("the family keeps the terrain the placed constructor was given", SYN, "        self.terrain, self.composition = None, name ", "        self.composition = name "),
    ("a synthetic index can be shared between compositions", SYN, "        raise F9CorpusError(\"a synthetic index is not shared between compositions\")", "        return self"),
    ("the certifier's family is given a terrain", SYN, "Q.CertifiedFamily(f.family.omega, f.terrain, f.composition if f.terrain is not None else None)", "Q.CertifiedFamily(f.family.omega, \"TB\", \"P\")"),
    # ---- count maps
    ("exact counts two units either side of the base", EX, "signed = np.where(_mask(mask), 1, -1).astype(np.int64)", "signed = np.where(_mask(mask), 2, -2).astype(np.int64)"),
    ("exact counts outside [0, 1000] are returned", EX, " or int(a.min()) < 0 or int(a.max()) > C.F9_TAIL_TICKS:\n        raise F9CorpusError(\"no exact", " or False:\n        raise F9CorpusError(\"no exact"),
    ("exact counts above 1000 are returned", EX, " or int(a.min()) < 0 or int(a.max()) > C.F9_TAIL_TICKS:\n        raise F9CorpusError(\"no exact", " or int(a.min()) < -10000:\n        raise F9CorpusError(\"no exact"),
    ("a two-valued map with its values exchanged", TRUTH + " or " + EST, "    return np.where(_mask(mask), inside, outside).astype(np.int64)", "    return np.where(_mask(mask), outside, inside).astype(np.int64)"),
    ("a count above the tail is accepted as a seed map", EX, " or int(c.min()) < 0 or int(c.max()) > C.F9_TAIL_TICKS: raise F9CorpusError(\"a count map", " or int(c.min()) < 0: raise F9CorpusError(\"a count map"),
    ("a negative count is accepted as a seed map", EX, " or int(c.min()) < 0 or int(c.max()) > C.F9_TAIL_TICKS: raise F9CorpusError(\"a count map", " or int(c.max()) > C.F9_TAIL_TICKS: raise F9CorpusError(\"a count map"),
    ("seed maps are writeable", EX, "    out = np.ascontiguousarray(np.broadcast_to(c, (S, L, L)))\n    out.setflags(write=False)\n", "    out = np.ascontiguousarray(np.broadcast_to(c, (S, L, L)))\n"),
    ("occupancies are counts / 1024", EX, "    out = seeds / float(C.F9_TAIL_TICKS)", "    out = seeds / 1024.0"),
    ("a band does not wrap", EX, "    return ((_X - lo) % L) < ((hi - lo) % L)", "    return (_X >= lo) & (_X < hi)"),
    ("the inner step is three cells from the outer", EX, "band(34, 66).astype(np.float64)", "band(33, 67).astype(np.float64)"),
    ("the nested bands are about row 49", EX, "    return (50 - np.abs(_X - 50)).astype(np.float64)", "    return (50 - np.abs(_X - 49)).astype(np.float64)"),
    ("a centred band one row short each side", C19, "    return np.abs(_X - 50) <= half", "    return np.abs(_X - 50) < half"),
    ("components are 8-connected", EX, "(i, (j + 1) % L), (i, (j - 1) % L)]", "(i, (j + 1) % L), (i, (j - 1) % L), ((i + 1) % L, (j + 1) % L), ((i - 1) % L, (j - 1) % L)]"),
    ("components do not wrap", EX, "stack += [((i + 1) % L, j), ((i - 1) % L, j),", "stack += [(min(i + 1, L - 1), j), (max(i - 1, 0), j),"),
    # ---- a case and its truth
    ("the certified result read backwards", TRUTH, "(E.RESULT_COMPATIBLE if cert_index[\"within_epsilon\"] else E.RESULT_ADVERSE), None", "(E.RESULT_ADVERSE if cert_index[\"within_epsilon\"] else E.RESULT_COMPATIBLE), None"),
    ("a named result that is not certified is built", NAMED, "if multiplicities is None and named != certified: raise", "if False: raise"),
    ("a named cause that is not certified is built", NAMED, "if multiplicities is None and named != certified: raise", "if multiplicities is None and {n: v[0] for n, v in named.items()} != {n: v[0] for n, v in certified.items()}: raise"),
    ("the rival's result is the arm's own", NOISY, "own, rival = results[composition], results[\"H\" if composition == \"P\" else \"P\"]", "own, rival = results[composition], results[composition]"),
    ("every terrain is scored as one family", NOISY, "    same = O.is_same_family(terrain)\n    if own[0]", "    same = True\n    if own[0]"),
    ("the truth is certified on the first seed map", TRUTH, "Q.IntegerMap(np.asarray(sd.sum(axis=0), dtype=np.int64), S * C.F9_TAIL_TICKS)", "Q.IntegerMap(np.asarray(sd[0], dtype=np.int64), C.F9_TAIL_TICKS)"),
    ("every sub-case has sub-case 0's key", TRUTH, "(CORPUS_KEY, cls, sub) if key is None else key", "(CORPUS_KEY, cls, 0) if key is None else key"),
    ("classes 22 and 24 go through both entries", TRUTH + " or " + LIFE, "entries = (ENTRY_INTEGER,) if cls in INTEGER_ONLY else (ENTRY_INTEGER, ENTRY_CONTINUOUS)", "entries = (ENTRY_INTEGER, ENTRY_CONTINUOUS)"),
    # ---- the deterministic constructions
    ("class 7's region is 100 cells", TRUTH, "exact_counts(block(40, 45, 40, 50))", "exact_counts(block(40, 50, 40, 50))"),
    ("class 9 removes no disc", TRUTH, "    return region & ~components(region)[0], level", "    return region, level"),
    ("class 9 takes the lowest four-disc level", TRUTH + " or " + OBS, "level = float(fam.levels[four[len(four) // 2]])", "level = float(fam.levels[four[0]])"),
    ("class 10's island is 38 bonds", TRUTH, "synthetic(index_of(st | block(8, 18, 20, 30)))", "synthetic(index_of(st | block(8, 18, 20, 29)))"),
    ("class 11's patch has lost a fifth", TRUTH, "exact_counts(st | block(8, 18, 20, 35))", "exact_counts(st | block(8, 18, 20, 36))"),
    ("class 12's stripe is two cells", TRUTH + " or " + EST, "m = np.where(st | (_X == 10), HI, LOW_BACKGROUND).astype(np.int64)", "m = np.where(st | (_X == 10) | (_X == 11), HI, LOW_BACKGROUND).astype(np.int64)"),
    ("class 12 has no stripe", EST, "m = np.where(st | (_X == 10), HI, LOW_BACKGROUND).astype(np.int64)", "m = np.where(st, HI, LOW_BACKGROUND).astype(np.int64)"),
    ("class 13 has no gap", EST, "m = np.where(st & (_X != 2), HI, LOW_BACKGROUND).astype(np.int64)", "m = np.where(st, HI, LOW_BACKGROUND).astype(np.int64)"),
    ("class 14's channel is two cells", TRUTH, "on(blk & ~block(49, 52, 0, L))", "on(blk & ~block(49, 51, 0, L))"),
    ("class 14's hole is 2x2", TRUTH, "on(blk & ~block(49, 52, 49, 52))", "on(blk & ~block(49, 51, 49, 51))"),
    ("class 14's profile is symmetric", TRUTH, "for i, v in ((69, 250), (70, 200), (71, 150), (72, 100)): graded[i, 30:70] = v", "for i, v in ((70, 200),): graded[i, 30:70] = v"),
    ("class 14's upper plateau is at 0.205", TRUTH, "plateau(204), idx()", "plateau(205), idx()"),
    ("class 14's lower plateau is at 0.195", TRUTH, "plateau(196), idx()", "plateau(195), idx()"),
    ("class 15's hole is not a hole", TRUTH + " or " + OBS, "block(30, 60, 30, 60) & ~block(40, 50, 40, 50), [40, 120]", "block(30, 60, 30, 60) & ~block(40, 50, 40, 60), [40, 120]"),
    ("class 15's strip does not cross the seam", TRUTH + " or " + OBS, "(\"a strip wrapping the torus\", band(95, 5), [100, 100])", "(\"a strip wrapping the torus\", band(45, 55), [100, 100])"),
    ("class 16's third island is 44 bonds", TRUTH, "(12, False, ADVERSE, 6.519)", "(13, False, ADVERSE, 6.519)"),
    ("class 16's absent maps carry the island", TRUTH, "occupied = st | G.island_mask(0, 20, b) if present else st", "occupied = st | G.island_mask(0, 20, b)"),
    ("class 16's contour lacks the island", TRUTH, "synthetic(G.strip_index(0, 20, b), \"strip\")", "synthetic(index_of(st), \"strip\")"),
    ("class 17's constant index is the five strips", TRUTH, "const = SyntheticFamily(G.constant_index(), \"constant index\")", "const = SyntheticFamily(index_of(st), \"constant index\")"),
    ("class 18's adverse and invalid rows exchanged", C18, "rows = np.stack([ones] * n_c + [on0] * n_a + [on1] * n_i)", "rows = np.stack([ones] * n_c + [on1] * n_a + [on0] * n_i)"),
    ("class 18's adverse seed map is one cell off", C18, "sd[0] = two_valued(np.roll(st, 3, axis=0)); sd[1] = np.full", "sd[0] = two_valued(np.roll(st, 1, axis=0)); sd[1] = np.full"),
    ("class 18's typed counts need not sum to 1,000", C18, " or n_c + n_a + n_i != E.N_RESAMPLES", ""),
    ("class 18's boundary is 951", C18, "((950, 0, 50, COMPATIBLE), (949, 1, 50, UNRESOLVED)", "((951, 0, 49, COMPATIBLE), (949, 1, 50, UNRESOLVED)"),
    ("class 21's loop is displaced five cells", TRUTH, "pred, obs = (_X >= a) & (_X < 60), (_X >= a) & (_X < 70)", "pred, obs = (_X >= a) & (_X < 60), (_X >= a) & (_X < 65)"),
    ("class 22's contour is moved one cell", TRUTH, "mask = np.roll(tc >= float(np.unique(tc)[-1]), 2, axis=0)", "mask = np.roll(tc >= float(np.unique(tc)[-1]), 1, axis=0)"),
    ("class 22 cuts at TC's second-highest level", TRUTH, "mask = np.roll(tc >= float(np.unique(tc)[-1]), 2, axis=0)", "mask = np.roll(tc >= float(np.unique(tc)[-2]), 2, axis=0)"),
    ("class 23's equality case is one cell inside", TRUTH, "b(28), two(), named={\"index\": COMPATIBLE}", "b(29), two(), named={\"index\": COMPATIBLE}"),
    ("class 23's strict-endpoint case is at the inner contour", TRUTH + " or " + OBS, "b(36), two(), named={\"index\": COMPATIBLE}", "b(34), two(), named={\"index\": COMPATIBLE}"),
    ("class 23's wrapped band is moved two cells", TRUTH, "two_valued(np.roll(wrap, 1, axis=0))", "two_valued(np.roll(wrap, 2, axis=0))"),
    ("class 23's tie is not a tie", TRUTH + " or " + OBS, "b(32), two(), named={\"index\": COMPATIBLE}", "b(31), two(), named={\"index\": COMPATIBLE}"),
    ("class 24 cuts at the third raw level", TRUTH, "mask = raw >= float(np.unique(raw)[1])", "mask = raw >= float(np.unique(raw)[2])"),
    # ---- the noisy classes
    ("the noisy map is not translated", NOISY, "mu0 = H_MAP[0] + H_MAP[1] * G.scaled(G.translate(om, *shift))", "mu0 = H_MAP[0] + H_MAP[1] * G.scaled(om)"),
    ("the noisy map is 0.06 + 0.40 times the raw array", NOISY, "mu0 = H_MAP[0] + H_MAP[1] * G.scaled(G.translate(om, *shift))", "mu0 = H_MAP[0] + H_MAP[1] * G.translate(om, *shift)"),
    ("class 2 draws its own samples", NOISY, "    kcls = 1 if cls == 2 else cls ", "    kcls = cls "),
    ("class 3 is the P array's map", NOISY, "3: (\"TB\", ((\"h of the H array\", (\"TB\", \"H\"), (0, 0),", "3: (\"TB\", ((\"h of the H array\", (\"TB\", \"P\"), (0, 0),"),
    ("class 4 is the P array's map", NOISY, "om = G.class_4_map(G.canonical_array(arrays, \"TB\", \"P\")) if source == \"class 4\" else", "om = G.canonical_array(arrays, \"TB\", \"P\") if source == \"class 4\" else"),
    ("class 8's second map is moved two cells", NOISY, "(\"moved three cells\", (\"TD-4-2\", \"P\"), (3, 0),", "(\"moved three cells\", (\"TD-4-2\", \"P\"), (2, 0),"),
    ("class 3 is scored as P first", NOISY, "3: ((\"TB\", \"H\"), (\"TB\", \"P\")), 4: BOTH(\"TB\")", "3: ((\"TB\", \"P\"),), 4: BOTH(\"TB\")"),
    ("the noise is scaled by zero", NOISY, "return G.Level(0, mu0, 1.0, ", "return G.Level(0, mu0, 0.0, "),
    ("the noise is drawn under the generators' role", NOISY, "noise = (CORPUS_STREAM_ROLE, master, kcls, sub, case, 0, 0, G.PURPOSE_NOISE)", "noise = (G.QUALIFICATION_STREAM_ROLE, master, kcls, sub, case, 0, 0, G.PURPOSE_NOISE)"),
    ("every case draws case 0's noise", NOISY, "noise = (CORPUS_STREAM_ROLE, master, kcls, sub, case, 0, 0, G.PURPOSE_NOISE)", "noise = (CORPUS_STREAM_ROLE, master, kcls, sub, 0, 0, 0, G.PURPOSE_NOISE)"),
    ("the noise does not depend on the master", NOISY, "noise = (CORPUS_STREAM_ROLE, master, kcls, sub, case, 0, 0, G.PURPOSE_NOISE)", "noise = (CORPUS_STREAM_ROLE, 1, kcls, sub, case, 0, 0, G.PURPOSE_NOISE)"),
    ("the evaluator's key does not carry the case", NOISY, "noise, (master, CORPUS_KEY, kcls, sub, case))", "noise, (master, CORPUS_KEY, kcls, sub, 0))"),
    ("a retired master is accepted", NOISY, "    R.check_master(master)\n    _, source, shift, _ = subs[sub]", "    _, source, shift, _ = subs[sub]"),
    ("case 100 is accepted", NOISY, "not 0 <= case < N_NOISY_CASES", "not 0 <= case <= N_NOISY_CASES"),
    ("a noisy class whose truth is not the named one is built", NOISY, "        if certified != named: raise F9CorpusError(f\"class {cls} ({name}): under", "        if False: raise F9CorpusError(f\"class {cls} ({name}): under"),
    ("a noisy case's truth is certified on the pre-noise map", NOISY, "truth = Q.certify_level(G.population(first, rec), certified_families(fams))", "truth = Q.certify_level(first.mu0, certified_families(fams))"),
    ("a noisy case goes through the integer entry too", NOISY, "G.sample(lv, rec), (ENTRY_CONTINUOUS,), fams", "G.sample(lv, rec), (ENTRY_INTEGER, ENTRY_CONTINUOUS), fams"),
    # ---- running and checking
    ("a case goes through an entry it does not have", LIFE, "        if e not in case.entries: raise F9CorpusError(f\"class {case.cls} does not go through the {e} entry\")\n        if e == ENTRY_INTEGER: out[e]", "        if e == ENTRY_INTEGER: out[e]"),
    ("the integer entry ignores constructed resamples", C18, "out[e] = E.evaluate_level(case.seeds, case.families, case.key, multiplicities=case.multiplicities)", "out[e] = E.evaluate_level(case.seeds, case.families, case.key)"),
    ("the continuous entry ignores constructed resamples", C18, "else: out[e] = E.evaluate_level_continuous(occupancies(case.seeds), case.families, case.key, multiplicities=case.multiplicities)", "else: out[e] = E.evaluate_level_continuous(occupancies(case.seeds), case.families, case.key)"),
    ("every case runs under one key", LIFE, "out[e] = E.evaluate_level(case.seeds, case.families, case.key, multiplicities=case.multiplicities)", "out[e] = E.evaluate_level(case.seeds, case.families, (CORPUS_KEY, 0, 0), multiplicities=case.multiplicities)"),
    ("the cause is not compared (no cross-trigger rule)", CHK, "        elif got[name].get(\"cause\") != cause: bad.append", "        elif False: bad.append"),
    ("the result is not compared", CHK, "        if got[name].get(\"result\") != result: bad.append", "        if False: bad.append"),
    ("a record with an index missing is passed", CHK, "    if set(got) != set(exp[\"indices\"]): return [f\"indices", "    if not set(got) <= set(exp[\"indices\"]): return [f\"indices"),
    ("the level record on the arm is not compared", CHK, "        if have != want: bad.append(f\"{arm}: level record", "        if False: bad.append(f\"{arm}: level record"),
    ("the region's cell count is not compared", CHK, "point[\"region_cells\"] != p[\"region_cells\"]: bad.append", "False: bad.append"),
    ("the component sizes are not compared", CHK, "sorted(point[\"component_sizes\"]) != sorted(p[\"component_sizes\"]): bad.append", "False: bad.append"),
    ("the fitted discrepancy is not compared", CHK, "        if not _close(point[\"indices\"][name].get(\"delta\"), value, places): bad.append", "        if False: bad.append"),
    ("the fitted level is not compared", CHK, "        if point[\"indices\"][name].get(\"level\") != level: bad.append", "        if False: bad.append"),
    ("the number of contours examined is not compared", CHK, "        if point[\"indices\"][name].get(\"examined\") != n: bad.append", "        if False: bad.append"),
    ("the typed counts are not compared", CHK, "        if have != list(counts): bad.append", "        if False: bad.append"),
    ("the certified discrepancy is not compared", CHK, "        if not _close(ti[name].get(\"delta\"), value, places): bad.append", "        if False: bad.append"),
    ("the certified level is not compared", CHK, "        if ti[name].get(\"level\") != level: bad.append", "        if False: bad.append"),
    ("the contour's component sizes are not compared", CHK, "            if sorted(ti[name][\"contour_component_sizes\"]) != sorted(p[\"contour_component_sizes\"]): bad.append", "            if False: bad.append"),
    ("the 100-bond component term is not compared", CHK, "        if not terms or any(not _close(v, value, 9) for v in terms): bad.append", "        if False: bad.append"),
    ("a discrepancy within 1.5 is close", CHK, "round(float(got), places) == round(float(want), places)", "abs(float(got) - float(want)) < 1.5"),
    ("a noisy class passes on 96", CR, "        ok = passed >= PASS_MIN\n", "        ok = passed > PASS_MIN\n"),
    ("a noisy class passes on 94", CR, "        ok = passed >= PASS_MIN\n", "        ok = passed >= PASS_MIN - 1\n"),
    ("a deterministic class passes with one failure", CR, "        ok = passed == len(failures)\n", "        ok = passed >= len(failures) - 1\n"),
    ("a deterministic class passes on 95 in 100", CR, "        ok = passed == len(failures)\n", "        ok = passed * 100 >= PASS_MIN * len(failures)\n"),
    ("a noisy class is scored on any number of cases", CR, "        if len(failures) != N_NOISY_CASES: raise", "        if False: raise"),
    ("classes 19 and 20 are scored as classes with cases", CR, "    if cls not in NOISY_CLASSES + DETERMINISTIC_CLASSES: raise F9CorpusError(f\"not a class with cases", "    if cls not in range(1, 25): raise F9CorpusError(f\"not a class with cases"),
    # ---- class 19
    ("a sweep's on-contour band is one row wider", C19, "    on = centred_band(10 + k)", "    on = centred_band(11 + k)"),
    ("a sweep's adverse level is moved two cells", C19, "two_valued(np.roll(on, 3, axis=0)), fam, named={\"bands\": ADVERSE}", "two_valued(np.roll(on, 2, axis=0)), fam, named={\"bands\": ADVERSE}"),
    ("the unresolved level is 950/50", C19, "np.stack([ones] * 900 + [on0] * 100)", "np.stack([ones] * 950 + [on0] * 50)"),
    ("a missing level is an uninformative one", C19, "    if kind == SWEEP_MISSING: return None\n", "    if kind == SWEEP_MISSING: kind = SWEEP_FLAT\n"),
    ("a synthetic level is scored against a rival family", C19, "    return O.level_tier(r[\"result\"], r[\"result\"], True)", "    return O.level_tier(r[\"result\"], r[\"result\"], False)"),
    ("an uninformative synthetic level is scored compatible", C19, "    if r[\"result\"] == E.RESULT_NOT_INFORMATIVE: return O.level_tier(None, None, True, not_informative_cause=dict(O.EVALUATOR_CAUSES)[r[\"cause\"]])\n    return O.level_tier(r[\"result\"]", "    if r[\"result\"] == E.RESULT_NOT_INFORMATIVE: return O.level_tier(\"compatible\", \"compatible\", True)\n    return O.level_tier(r[\"result\"]"),
    ("the arm's determination is not compared", C19, "    if arm[\"determination\"] != determination: bad.append", "    if False: bad.append"),
    ("the arm's rule is not compared", C19, "    if arm[\"rule\"] != rule: bad.append", "    if False: bad.append"),
    ("the arm's causes are not compared (no cross-trigger rule)", C19, "    if list(arm[\"causes\"]) != list(causes): bad.append", "    if False: bad.append"),
    ("the arm's informative levels are not compared", C19, "    if arm[\"informative_levels\"] != informative: bad.append", "    if False: bad.append"),
    ("the sweep's levels are put on the grid one step up", C19, "arm = O.arm_tier({grid[k - 1]: level_records.get(k)", "arm = O.arm_tier({grid[k % 25]: level_records.get(k)"),
    ("sweep 0's adverse levels are not adjacent", C19, "\"-\" * 11 + \"AA\" + \"-\" * 12, O.ARM_ADVERSE", "\"-\" * 10 + \"A-A\" + \"-\" * 12, O.ARM_ADVERSE"),
    # ---- class 20
    ("the unpruned search is the pruned one", C20, "one(seeds, w, case.families), one(seeds, w, case.families, brute=True)", "one(seeds, w, case.families), one(seeds, w, case.families)"),
    ("a different decision is not reported", C20, "            if fa[\"within\"] != fb[\"within\"]: bad.append", "            if False: bad.append"),
    ("a different discrepancy within epsilon is not reported", C20, "(fa[\"level_index\"], fa[\"delta\"]) != (fb[\"level_index\"], fb[\"delta\"])", "fa[\"level_index\"] != fb[\"level_index\"]"),
    ("the listed resamples are not compared", C20, "([] if rows is None else [E.check_weights(r) for r in np.asarray(rows)])", "[]"),
    ("only the first listed resample is compared", C20, "([] if rows is None else [E.check_weights(r) for r in np.asarray(rows)])", "([] if rows is None else [E.check_weights(r) for r in np.asarray(rows)][:1])"),
    ("class 20 compares an entry the case does not have", C20, "    if e not in case.entries: raise F9CorpusError(f\"class {case.cls} does not go through the {e} entry\")\n    if e == ENTRY_INTEGER: seeds, one", "    if e == ENTRY_INTEGER: seeds, one"),
    # ---- round 2: class 8's certified values (L2 round 1, D1)
    ("class 8's certified discrepancy is not enforced", NOISY, "            if wrong: raise F9CorpusError(f\"class {cls} ({name}): under this calibration record the certified discrepancy", "            if False: raise F9CorpusError(f\"class {cls} ({name}): under this calibration record the certified discrepancy"),
    ("class 8's certified discrepancy is compared to one decimal", NOISY, "for n, v in exact.items() if truth[\"indices\"][n][\"delta\"] != v}", "for n, v in exact.items() if round(truth[\"indices\"][n][\"delta\"], 1) != v}"),
    ("class 8's certified discrepancy is compared by its band", NOISY, "for n, v in exact.items() if truth[\"indices\"][n][\"delta\"] != v}", "for n, v in exact.items() if truth[\"indices\"][n][\"band\"] != str(v)}"),
    ("class 8's certified discrepancy is enforced on the P index only", NOISY, "for n, v in exact.items() if truth[\"indices\"][n][\"delta\"] != v}", "for n, v in exact.items() if n == \"P\" and truth[\"indices\"][n][\"delta\"] != v}"),
    ("class 8's exact values are not carried into what the case must have", NOISY, "            expected[\"point\"] = {\"certified_delta_exact\": dict(exact)}", "            pass"),
    ("check does not compare class 8's exact value", NOISY, "        if ti[name].get(\"delta\") != value: bad.append(f\"{name}: certified discrepancy {ti[name].get('delta')!r}, not exactly", "        if False: bad.append(f\"{name}: certified discrepancy {ti[name].get('delta')!r}, not exactly"),
    ("check compares class 8's value to nine places", NOISY, "        if ti[name].get(\"delta\") != value: bad.append(f\"{name}: certified discrepancy {ti[name].get('delta')!r}, not exactly", "        if not _close(ti[name].get(\"delta\"), value, 8): bad.append(f\"{name}: certified discrepancy {ti[name].get('delta')!r}, not exactly"),
    ("class 8's three-cell value is named 3.5", NOISY, "NOISY_CERTIFIED = {8: ({\"P\": 1.0, \"H\": 1.0}, {\"P\": 3.0, \"H\": 3.0})}", "NOISY_CERTIFIED = {8: ({\"P\": 1.0, \"H\": 1.0}, {\"P\": 3.5, \"H\": 3.5})}"),
    # ---- round 2: the named terms on the evaluator's record (L2 round 1, D2)
    ("the named terms are not checked on the evaluator's record", TERMS, "        bad += _terms_bad(\"evaluator\", name, _evaluator_terms(point.get(\"indices\", {}).get(name)), spec)\n", ""),
    ("the named terms are not checked on the certifier's record", TERMS, "        bad += _terms_bad(\"certified\", name, _certified_terms(ti[name]), spec)\n", ""),
    ("a case whose truth lacks a named term is built", TERMS, "        if wrong: raise F9CorpusError(f\"class {cls} ({name}): the certified truth does not have the named terms", "        if False: raise F9CorpusError(f\"class {cls} ({name}): the certified truth does not have the named terms"),
    ("terms may be named over several contours", TERMS, "        if len(families[n]) != 1: raise", "        if False: raise"),
    ("a record with no terms passes", TERMS, "    if view is None: return [f\"{name}: the {who} record carries no terms\"]", "    if view is None: return []"),
    ("the named S is not compared", TERMS, "    if \"S\" in spec and not _close(view[\"S\"], *spec[\"S\"]): bad.append", "    if False: bad.append"),
    ("the global terms are not compared", TERMS, "    if spec.get(\"global_zero\") and (view[\"global_E\"] != 0.0 or view[\"global_C\"] != 0.0):", "    if False:"),
    ("only the contour's global term is compared", TERMS, "(view[\"global_E\"] != 0.0 or view[\"global_C\"] != 0.0):", "(view[\"global_C\"] != 0.0):"),
    ("only the map's global term is compared", TERMS, "(view[\"global_E\"] != 0.0 or view[\"global_C\"] != 0.0):", "(view[\"global_E\"] != 0.0):"),
    ("a global term within 1e-6 is 0", TERMS, "(view[\"global_E\"] != 0.0 or view[\"global_C\"] != 0.0):", "(abs(view[\"global_E\"]) > 1e-6 or abs(view[\"global_C\"]) > 1e-6):"),
    ("two component terms of the named size pass", TERMS, "        if len(terms) != 1 or not _close(terms[0], value, places): bad.append", "        if not terms or not _close(terms[0], value, places): bad.append"),
    ("the named component term's value is not compared", TERMS, "        if len(terms) != 1 or not _close(terms[0], value, places): bad.append", "        if len(terms) != 1: bad.append"),
    ("a missing named component term passes", TERMS, "        if len(terms) != 1 or not _close(terms[0], value, places): bad.append", "        if terms and (len(terms) != 1 or not _close(terms[0], value, places)): bad.append"),
    ("the named component term is looked for on the other side", TERMS, "        terms = [v for m, v in view[\"components_\" + side] if m == size]", "        terms = [v for m, v in view[\"components_\" + (\"E\" if side == \"C\" else \"C\")] if m == size]"),
    ("an unchecked size is looked for on the contour's side only", TERMS, "for m, _ in list(view[\"components_E\"]) + list(view[\"components_C\"])): bad.append", "for m, _ in list(view[\"components_C\"])): bad.append"),
    ("an unchecked size is looked for on the map's side only", TERMS, "for m, _ in list(view[\"components_E\"]) + list(view[\"components_C\"])): bad.append", "for m, _ in list(view[\"components_E\"])): bad.append"),
    ("the component sizes of a side are not compared", TERMS, "        if have != sorted(sizes): bad.append", "        if False: bad.append"),
    ("class 16 does not name the zero global terms", TERMS, "terms.update({\"global_zero\": True, \"component\": [[\"C\", bonds, s, 3]]})", "terms.update({\"component\": [[\"C\", bonds, s, 3]]})"),
    ("class 16 does not name the component term", TERMS, "terms.update({\"global_zero\": True, \"component\": [[\"C\", bonds, s, 3]]})", "terms.update({\"global_zero\": True})"),
    ("class 16 does not name the unchecked island", TERMS, "terms[\"no_component_of\"] = [bonds]", "pass"),
    ("class 16 names the unchecked island at 40 bonds too", TERMS, "            if not present and bonds < C.F9_COMPONENT_MIN_BONDS: terms", "            if not present and bonds <= C.F9_COMPONENT_MIN_BONDS: terms"),
    ("class 10 does not name S on the evaluator's record", TERMS, "\"terms\": {\"index\": {\"S\": [6.57, 2]}}", "\"terms\": {\"index\": {}}"),
    ("class 11 does not name S on the evaluator's record", TERMS, "\"terms\": {\"index\": {\"S\": [5.0, 6]}}", "\"terms\": {\"index\": {}}"),
    ("class 21 names the 100-bond term on the map's side only", TERMS, "\"component\": [[\"E\", 100, 10.0, 9], [\"C\", 100, 10.0, 9]]", "\"component\": [[\"E\", 100, 10.0, 9]]"),
    ("class 21 does not name the component sizes", TERMS, "\"terms\": {\"index\": {\"component_sizes\": {\"E\": [100, 3900], \"C\": [100, 3900]}, \"component\"", "\"terms\": {\"index\": {\"component\""),
    ("the certifier's contour terms are read as the map's", TERMS, "\"components_E\": cert_index[\"components_map\"], \"components_C\": cert_index[\"components_contour\"]}", "\"components_E\": cert_index[\"components_contour\"], \"components_C\": cert_index[\"components_map\"]}"),
    # ---- round 2: class 20's coverage (L2 round 1, D3)
    ("the observed map alone is the coverage", COV, "    first = [g[0] for g in groups]\n", "    first = []\n"),
    ("only the first region's row is compared", COV, "    first = [g[0] for g in groups]\n", "    first = [g[0] for g in groups][:1]\n"),
    ("rows are grouped by the number of cells", COV, "groups.setdefault(np.packbits(mask).tobytes(), []).append(k)", "groups.setdefault(int(mask.sum()), []).append(k)"),
    ("rows are grouped by the weights' sum", COV, "groups.setdefault(np.packbits(mask).tobytes(), []).append(k)", "groups.setdefault(int(rows[k].sum()), []).append(k)"),
    ("the continuous entry's rows are grouped by the integer estimator", COV, "    else: seeds, region = (case.seeds if case.seeds.dtype == np.float64 else occupancies(case.seeds)), E.occupied_region_continuous\n    groups", "    else: seeds, region = case.seeds, E.occupied_region\n    groups"),
    ("the first 100 declared rows are the rows", COV, "    rows = E.resample_multiplicities(case.key) if case.multiplicities is None", "    rows = E.resample_multiplicities(case.key)[:100] if case.multiplicities is None"),
    ("constructed rows are replaced by the declared stream's", COV, "    rows = E.resample_multiplicities(case.key) if case.multiplicities is None else np.asarray(case.multiplicities)", "    rows = E.resample_multiplicities(case.key)"),
    ("the declared rows are drawn under another key", COV, "    rows = E.resample_multiplicities(case.key) if case.multiplicities is None", "    rows = E.resample_multiplicities((CORPUS_KEY, 0, 0)) if case.multiplicities is None"),
    ("regions are grouped for an entry the case does not have", COV, "    if e not in case.entries: raise F9CorpusError(f\"class {case.cls} does not go through the {e} entry\")\n    rows = E.resample_multiplicities", "    rows = E.resample_multiplicities"),
    ("the coverage record drops the differences", C20 + " or " + COV, "\"maps_compared\": 1 + len(first), \"differences\": bad,", "\"maps_compared\": 1 + len(first), \"differences\": [],"),
    ("the minimizer is not compared where the discrepancy is equal", C20, "(fa[\"level_index\"], fa[\"delta\"]) != (fb[\"level_index\"], fb[\"delta\"])", "fa[\"delta\"] != fb[\"delta\"]"),
    ("class 23's lower-endpoint case does not name the contours examined", ENDS, "b(36), two(), named={\"index\": COMPATIBLE}, point={\"delta\": {\"index\": [2.0, 12]}, \"level\": {\"index\": 2.0}, \"examined\": {\"index\": 1}}", "b(36), two(), named={\"index\": COMPATIBLE}, point={\"delta\": {\"index\": [2.0, 12]}, \"level\": {\"index\": 2.0}}"),
]

print(f"python {platform.python_version()} numpy {numpy.__version__} pytest {pytest.__version__}")
print(f"corpus.py {hashlib.sha256(SRC.encode()).hexdigest()}")
print("test_f9_q3.py " + hashlib.sha256(open(os.path.join(root, "tests", "test_f9_q3.py"), "rb").read()).hexdigest())
only = sys.argv[2:]                                                          # optional: substrings of mutation names to run
caught = ran = 0
for name, sel, old, new in MUTATIONS:
    if only and not any(o in name for o in only): continue
    ran += 1
    if SRC.count(old) != 1: print(f"ERROR   {name}: fragment occurs {SRC.count(old)} times", flush=True); continue
    try:
        open(PATH, "w", encoding="utf-8", newline="\n").write(SRC.replace(old, new))
        r = subprocess.run([sys.executable, "-B", "-m", "pytest", "tests/test_f9_q3.py", "-x", "-q", "-p", "no:cacheprovider", "-k", sel], cwd=root, capture_output=True, text=True)
    finally:
        open(PATH, "w", encoding="utf-8", newline="\n").write(SRC)
    tail = [l for l in r.stdout.splitlines() if l.strip()][-1] if r.stdout.strip() else "(no output)"
    failed = [("error in " if l.startswith("ERROR ") else "") + l.split("::")[1].split(" ")[0] for l in r.stdout.splitlines() if l.startswith(("FAILED ", "ERROR "))]
    ok = r.returncode == 1 and bool(failed)
    caught += ok
    print(f"{'CAUGHT ' if ok else 'MISSED '} {name} | {', '.join(failed) if failed else tail}", flush=True)
print(f"{caught} of {ran} caught")
print(f"corpus.py restored {hashlib.sha256(open(PATH, 'rb').read()).hexdigest()}")
