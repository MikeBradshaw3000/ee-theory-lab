"""f9_m3c_mutation_check.py — L1's mutation check of tests/test_f9_m3c.py against mfa_instrument/f9/evaluator.py.

Usage: python f9_m3c_mutation_check.py <path to a COPY of flights/mfa_fidelity/instrument>
Each mutation replaces one source fragment in the copy, runs the tests named for it (pytest -k), and restores the
source. CAUGHT = at least one of those tests failed. Nothing here is part of the instrument."""
import hashlib, os, platform, subprocess, sys
import numpy, pytest

root = os.path.abspath(sys.argv[1])
path = os.path.join(root, "mfa_instrument", "f9", "evaluator.py")
src = open(path, encoding="utf-8").read()
Q = "declared_arithmetic or multiplicities or tie_in or reference_computes"
SUM = "for s in range(C.F9_N_SEEDS): total += float(weights[s]) * maps[s]"
ROLL = "smooth += np.roll(np.roll(pbar, di, axis=0), dj, axis=1)"
RANGE = "if float(maps.min()) < 0.0 or float(maps.max()) > 1.0: raise"
MUTATIONS = [
    # ---- steps 1 and 2 on continuous maps
    ("weights ignored (every resample is the observed map)", Q, SUM, "for s in range(C.F9_N_SEEDS): total += maps[s]"),
    ("weights used as present or absent, not as multiplicities", Q, SUM, "for s in range(C.F9_N_SEEDS): total += (maps[s] if weights[s] else 0.0)"),
    ("the first seed map dropped", Q, SUM, "for s in range(1, C.F9_N_SEEDS): total += float(weights[s]) * maps[s]"),
    ("the last seed map dropped", Q, SUM, "for s in range(C.F9_N_SEEDS - 1): total += float(weights[s]) * maps[s]"),
    ("a middle seed map dropped", Q, SUM, "for s in [k for k in range(C.F9_N_SEEDS) if k != 17]: total += float(weights[s]) * maps[s]"),
    ("the seed maps added in reverse order", Q, SUM, "for s in reversed(range(C.F9_N_SEEDS)): total += float(weights[s]) * maps[s]"),
    ("the seed sum divided by 39", Q, "pbar = total / float(C.F9_N_SEEDS)", "pbar = total / float(C.F9_N_SEEDS - 1)"),
    ("each seed map rounded to thousandths, kept in floats", Q, SUM, "for s in range(C.F9_N_SEEDS): total += float(weights[s]) * (np.rint(1000.0 * maps[s]) / 1000.0)"),
    ("each seed map floored to thousandths", Q, SUM, "for s in range(C.F9_N_SEEDS): total += float(weights[s]) * (np.floor(1000.0 * maps[s]) / 1000.0)"),
    ("each seed map converted to integers at 1e16 and back", Q, SUM, "for s in range(C.F9_N_SEEDS): total += float(weights[s]) * (np.rint(1e16 * maps[s]).astype(np.int64) / 1e16)"),
    ("the continuous region through the integer rule on rounded counts", Q, "    total = np.zeros((C.F9_GRID, C.F9_GRID), dtype=np.float64)\n    for s in range(C.F9_N_SEEDS): total += float(weights[s])",
     "    if True:\n        m, B = occupied_region(np.rint(1000.0 * maps).astype(np.int64), np.asarray(weights, dtype=np.int64)); return m, B / 360000.0\n    total = np.zeros((C.F9_GRID, C.F9_GRID), dtype=np.float64)\n    for s in range(C.F9_N_SEEDS): total += float(weights[s])"),
    ("the seed mean rounded to the count grid (1/40,000)", Q, "pbar = total / float(C.F9_N_SEEDS)", "pbar = np.rint(1000.0 * total) / (1000.0 * C.F9_N_SEEDS)"),
    ("the 3x3 average does not wrap (zeros beyond the border)", Q, ROLL, "smooth += np.pad(pbar, 1)[1 - di:1 - di + C.F9_GRID, 1 - dj:1 - dj + C.F9_GRID]"),
    ("the 3x3 average does not wrap (the border line repeated)", Q, ROLL, "smooth += np.pad(pbar, 1, mode=\"edge\")[1 - di:1 - di + C.F9_GRID, 1 - dj:1 - dj + C.F9_GRID]"),
    ("the 3x3 average wraps along one axis only", Q, ROLL, "smooth += np.pad(np.roll(pbar, di, axis=0), ((0, 0), (1, 1)))[:, 1 - dj:1 - dj + C.F9_GRID]"),
    ("the nine shifts summed in the other order (dj outside di)", Q, "    for di in (-1, 0, 1):\n        for dj in (-1, 0, 1): smooth += np.roll(np.roll(pbar, di, axis=0), dj, axis=1)\n    smooth = smooth / 9.0",
     "    for dj in (-1, 0, 1):\n        for di in (-1, 0, 1): smooth += np.roll(np.roll(pbar, di, axis=0), dj, axis=1)\n    smooth = smooth / 9.0"),
    ("the divisions merged (the sum of sums over 360)", Q, "    pbar = total / float(C.F9_N_SEEDS)\n", "    pbar = total / 1.0\n    if True: return (lambda sm: (sm >= THETA_FLOAT, sm))(sum(np.roll(np.roll(pbar, di, axis=0), dj, axis=1) for di in (-1, 0, 1) for dj in (-1, 0, 1)) / 360.0)\n"),
    ("a computed mean equal to theta is out (>= made >)", Q, "return smooth >= THETA_FLOAT, smooth", "return smooth > THETA_FLOAT, smooth"),
    ("the float threshold is 0.2 less one unit in the last place", Q, "return smooth >= THETA_FLOAT, smooth", "return smooth >= 0.19999999999999998, smooth"),
    # ---- round 2 (L2 round 1, Q6)
    ("a sample that is not C-contiguous is rounded to thousandths before the sum", "memory_layout", SUM, "for s in range(C.F9_N_SEEDS): total += float(weights[s]) * (maps[s] if maps.flags[\"C_CONTIGUOUS\"] else np.rint(1000.0 * maps[s]) / 1000.0)"),
    ("a sample that is not C-contiguous is copied through float32", "memory_layout", SUM, "for s in range(C.F9_N_SEEDS): total += float(weights[s]) * (maps[s] if maps.flags[\"C_CONTIGUOUS\"] else maps[s].astype(np.float32).astype(np.float64))"),
    ("an adverse draw is recorded as compatible", "every_draw", "                types[name][r] = \"A\"\n", "                types[name][r] = \"C\"\n"),
    ("a compatible draw's fitted level is recorded one too high", "every_draw", "level_index[name][r] = f[\"level_index\"]", "level_index[name][r] = f[\"level_index\"] + 1"),
    ("a compatible draw's discrepancy is not recorded", "every_draw", "types[name][r] = \"C\"; delta[name][r] = f[\"delta\"];", "types[name][r] = \"C\";"),
    ("the label range is taken over every draw's level, not the compatible ones", "every_draw", "labels = [fam.label(int(k)) for k in level_index[name][types[name] == \"C\"]]", "labels = [fam.label(int(k)) for k in level_index[name]]"),
    # ---- the continuous input
    ("array subclasses accepted (a masked array among them)", "refuses", "if type(maps) is not np.ndarray or maps.dtype != np.float64:", "if not isinstance(maps, np.ndarray) or maps.dtype != np.float64:"),
    ("only masked arrays refused, other subclasses accepted", "refuses", "if type(maps) is not np.ndarray or maps.dtype != np.float64:", "if not isinstance(maps, np.ndarray) or isinstance(maps, np.ma.MaskedArray) or maps.dtype != np.float64:"),
    ("any dtype accepted", "refuses", "if type(maps) is not np.ndarray or maps.dtype != np.float64:", "if type(maps) is not np.ndarray:"),
    ("the shape is not checked", "refuses", "    if maps.ndim != 3 or maps.shape != (C.F9_N_SEEDS, C.F9_GRID, C.F9_GRID):\n        raise F9EvaluatorError(\"continuous seed maps are (n_seeds, L, L)\")\n", ""),
    ("NaN and infinity not checked", "refuses", "    if not bool(np.all(np.isfinite(maps))): raise F9EvaluatorError(\"a continuous seed map holds a NaN or an infinity\")\n", ""),
    ("values outside [0, 1] accepted", "refuses", "    " + RANGE + " F9EvaluatorError(\"an occupancy is outside [0, 1]\")\n", ""),
    ("values above 1 accepted", "refuses", RANGE, "if float(maps.min()) < 0.0: raise"),
    ("values below 0 accepted", "refuses", RANGE, "if float(maps.max()) > 1.0: raise"),
    ("the continuous entry converts its input to float64", "refuses", "    return _evaluate_level(check_occupancies(maps), occupied_region_continuous,", "    return _evaluate_level(check_occupancies(np.asarray(maps, dtype=np.float64)), occupied_region_continuous,"),
    ("the integer entry accepts floats", "refuses", "if a.dtype.kind not in \"iu\" or a.shape != (C.F9_N_SEEDS, C.F9_GRID, C.F9_GRID):", "if a.shape != (C.F9_N_SEEDS, C.F9_GRID, C.F9_GRID):"),
    # ---- the lifecycle
    ("every resample evaluated as the observed map", "gives_the_records or boundary_of_fifty", "draw = _evaluate_region(region(counts, mult[r])[0], applicable, brute)", "draw = _evaluate_region(region(counts, ones)[0], applicable, brute)"),
    ("the observed map evaluated with the first resample's weights", "gives_the_records", "point = _evaluate_region(region(counts, ones)[0], families, brute)", "point = _evaluate_region(region(counts, (mult if mult is not None else resample_multiplicities(key))[0])[0], families, brute)"),
    ("the declared stream is drawn for another key", "decides_each_draw", "    if mult is None: mult = resample_multiplicities(key)\n", "    if mult is None: mult = resample_multiplicities(key + (1,))\n"),
    ("the continuous entry runs the integer rule's region", "one_lifecycle or only_difference", "    return _evaluate_level(check_occupancies(maps), occupied_region_continuous,", "    return _evaluate_level(check_occupancies(maps), occupied_region,"),
    ("the integer entry runs the continuous region", "gives_the_records", "    return _evaluate_level(check_counts(counts), occupied_region, None,", "    return _evaluate_level(check_counts(counts), occupied_region_continuous, None,"),
    ("the integer record gains the representation key", "gives_the_records", "    return _evaluate_level(check_counts(counts), occupied_region, None,", "    return _evaluate_level(check_counts(counts), occupied_region, \"tail counts\","),
    ("the continuous record lacks the representation key", "only_difference or states", "    if representation is not None: record[\"representation\"] = representation\n", ""),
    ("the continuous entry does not verify its declaration", "two_declarations", "    verify_continuous_declaration()\n    return _evaluate_level(check_occupancies(maps)", "    return _evaluate_level(check_occupancies(maps)"),
    ("the integer entry does not verify its declaration", "two_declarations", "    verify_evaluator_declaration()\n    return _evaluate_level(check_counts(counts)", "    return _evaluate_level(check_counts(counts)"),
    ("the continuous declaration is verified without the integer one", "two_declarations", "    verify_evaluator_declaration()\n    if C.F9_THETA_MICRO / C.MICRO_UNITS != THETA_FLOAT", "    if C.F9_THETA_MICRO / C.MICRO_UNITS != THETA_FLOAT"),
    ("a constant index no longer outranks the map's state", "states", "        if len(fam) == 0:                                                   # §7: L2", "        if len(fam) == 0 and point[\"informative\"]:                    # §7: L2"),
    ("51 invalid draws is not yet unstable", "boundary_of_fifty", "if n_I > INVALID_MAX: return", "if n_I > INVALID_MAX + 1: return"),
    ("950 compatible draws is not enough", "boundary_of_fifty", "if n_C >= SUPPORT_MIN: return", "if n_C > SUPPORT_MIN: return"),
    ("one_map: the continuous one-map function runs the integer region", "reference_computes or boundary_of_fifty", "    mask, smooth = occupied_region_continuous(maps, weights)\n    return _evaluate_region(mask, families, brute)", "    mask, smooth = occupied_region(maps, weights)\n    return _evaluate_region(mask, families, brute)"),
    ("the evaluator names the reference module", "reaches_no_reference", "from . import terrain as T\n", "from . import terrain as T\nfrom . import certification as _K\n"),
]
print("python", platform.python_version(), "numpy", numpy.__version__, "pytest", pytest.__version__)
print("evaluator.py", hashlib.sha256(src.encode("utf-8")).hexdigest())
caught = 0
try:
    for name, tests, a, b in MUTATIONS:
        assert src.count(a) == 1, name
        open(path, "w", encoding="utf-8", newline="\n").write(src.replace(a, b))
        r = subprocess.run([sys.executable, "-B", "-m", "pytest", "tests/test_f9_m3c.py", "-q", "-x", "-p", "no:cacheprovider", "-k", tests], cwd=root, capture_output=True, text=True)
        tail = [ln for ln in r.stdout.splitlines() if ln.strip()][-1] if r.stdout.strip() else "(no output)"
        failed = bool(r.returncode) and " failed" in tail and "error" not in tail.lower()      # a test failed; not a collection or import error
        caught += failed
        print(("CAUGHT  " if failed else ("ERROR   " if r.returncode else "MISSED  ")) + name + "   [-k " + tests + "]   " + tail.strip("= ")); sys.stdout.flush()
finally:
    open(path, "w", encoding="utf-8", newline="\n").write(src)
print(f"{caught} of {len(MUTATIONS)} caught")
print("evaluator.py restored", hashlib.sha256(open(path, "rb").read()).hexdigest())
