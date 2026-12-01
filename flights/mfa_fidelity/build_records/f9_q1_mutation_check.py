"""f9_q1_mutation_check.py — L1's mutation check of tests/test_f9_q1.py against mfa_instrument/f9/certification.py.

Usage: python f9_q1_mutation_check.py <path to a COPY of flights/mfa_fidelity/instrument>
Each mutation replaces one source fragment in the copy, runs the tests named for it (pytest -k), and restores the
source. CAUGHT = at least one of those tests failed. Nothing here is part of the instrument."""
import hashlib, os, platform, subprocess, sys
import numpy, pytest

root = os.path.abspath(sys.argv[1])
path = os.path.join(root, "mfa_instrument", "f9", "certification.py")
src = open(path, encoding="utf-8").read()
MUTATIONS = [
    ("clipped mean: the density term with the wrong sign", "clipped_normal", "- s * (_phi(b) - _phi(a))", "+ s * (_phi(b) - _phi(a))"),
    ("clipped mean: the mass above 1 dropped", "clipped_normal", "+ 1.0 - _Phi(b)", ""),
    ("clipped mean: a and b exchanged", "clipped_normal", "a, b = -mu / s, (1.0 - mu) / s", "b, a = -mu / s, (1.0 - mu) / s"),
    ("3x3 sum over two rows only", "box_sum", "    for di in (-1, 0, 1):\n        for dj in (-1, 0, 1): out +=", "    for di in (-1, 0):\n        for dj in (-1, 0, 1): out +="),
    ("float region excludes a tie", "region_of", "return smooth >= THETA,", "return smooth > THETA,"),
    ("integer region excludes a tie", "region_of", "* C.MICRO_UNITS >= C.F9_THETA_MICRO * 9 * population.units, 0", "* C.MICRO_UNITS > C.F9_THETA_MICRO * 9 * population.units, 0"),
    ("near-theta count always zero", "region_of", "int((np.abs(smooth - THETA) <= NEAR_THETA).sum())", "0"),
    ("bonds counted along one axis", "bond_count", "int((m != np.roll(m, -1, axis=0)).sum()) + int((m != np.roll(m, -1, axis=1)).sum())", "int((m != np.roll(m, -1, axis=0)).sum())"),
    ("step 4: 100 cells is not enough", "bond_count", "if cells_in < C.F9_INFORMATIVE_MIN_CELLS or", "if cells_in <= C.F9_INFORMATIVE_MIN_CELLS or"),
    ("step 4: 40 bonds is not enough", "bond_count", "or bonds < C.F9_INFORMATIVE_MIN_BONDS: return", "or bonds <= C.F9_INFORMATIVE_MIN_BONDS: return"),
    ("step 4: the complement is not checked", "bond_count or states_by", " or n - cells_in < C.F9_INFORMATIVE_MIN_CELLS or", " or"),
    ("the 0.90 quantile", "quantile", "QUANTILE = (19, 20)", "QUANTILE = (9, 10)"),
    ("quantile interpolation weight", "quantile", "(float(x[k + 1]) - lo) * (r / QUANTILE[1])", "(float(x[k + 1]) - lo) * (r / QUANTILE[0])"),
    ("distances not wrapped on the torus", "nearest_distances", "d = np.minimum(d, period - d)", "d = d + 0"),
    ("the reverse distances not halved", "nearest_distances", "np.sqrt(best_b.astype(np.float64)) / 2.0", "np.sqrt(best_b.astype(np.float64))"),
    ("a 40-bond component is not resolved", "strip_fixture", "if n >= M_BONDS]", "if n > M_BONDS]"),
    ("a component's term is the global term", "strip_fixture or displaced_loop", "quantile_95(dist[side.component == k])", "quantile_95(dist)"),
    ("S without the second side's component terms", "strip_fixture", " + [v for _, v in cb]),", "),"),
    ("S without the first side's component terms", "displaced_loop or S_and", "max([ga, gb] + [v for _, v in ca] +", "max([ga, gb] +"),
    ("S without the second global term", "S_and", '{"S": max([ga, gb] +', '{"S": max([ga] +'),
    ("a tie keeps the highest level", "tie_keeps", 'if best is None or s["S"] < best["S"]:', 'if best is None or s["S"] <= best["S"]:'),
    ("only the first contour is examined", "tie_keeps", "for k in range(len(fam)):                                              # every", "for k in range(1):                                              # every"),
    ("the minimum stops at the first contour within epsilon", "translations", 'if best is None or s["S"] < best["S"]: best, best_k = s, k', 'if best is None or (s["S"] < best["S"] and best["S"] > EPSILON): best, best_k = s, k'),
    ("delta = epsilon is not within", "tie_keeps", '"within_epsilon": bool(delta <= EPSILON)', '"within_epsilon": bool(delta < EPSILON)'),
    ("the map's state before the empty family", "states_by", "        if len(fam) == 0:                                                      # §7", "        if len(fam) == 0 and state is None:                                    # §7"),
    ("band endpoints never included", "bands_at", "if (delta > lo or (lo_in and delta == lo)) and", "if (delta > lo) and"),
    ("band upper endpoints always included", "bands_at", "(delta < hi or (hi_in and delta == hi))", "(delta <= hi)"),
    ("reference: 50 invalid draws is unstable", "reference_state_by", "if n_invalid > INVALID_MAX:", "if n_invalid >= INVALID_MAX:"),
    ("reference: 950 compatible is not enough", "reference_state_by", "if n_compatible >= SUPPORT_MIN:", "if n_compatible > SUPPORT_MIN:"),
    ("reference: 950 adverse is not enough", "reference_state_by", "if n_adverse >= SUPPORT_MIN:", "if n_adverse > SUPPORT_MIN:"),
    ("reference: the unstable-edge state dropped", "reference_state_by", '    if n_invalid > INVALID_MAX: return {"level": "L5", "result": "not informative", "cause": CAUSE_UNSTABLE}\n', ""),
    ("reference: the sample's state before the empty family", "reference_state_by", '    if family_size == 0: return {"level": "L2"', '    if family_size == 0 and geometry is None: return {"level": "L2"'),
    ("reference: L3 and L4 exchanged", "reference_state_by", '"L3" if geometry == CAUSE_NO_EDGE else "L4"', '"L4" if geometry == CAUSE_NO_EDGE else "L3"'),
    ("sample geometry from the first seed map only", "sample_geometry", "IntegerMap(c.astype(np.int64).sum(axis=0), C.F9_N_SEEDS * C.F9_TAIL_TICKS)", "IntegerMap(c.astype(np.int64)[0], C.F9_TAIL_TICKS)"),
    ("the label of the level above", "translations", "float(T.level_label(self.terrain, self.composition, float(self.levels[k])))", "float(T.level_label(self.terrain, self.composition, float(self.levels[min(k + 1, len(self.levels) - 1)])))"),
    # ---- round 2 (L2 D1; the repair charge, section 2.5): the continuous sample path
    ("(a) continuous: an internal round-to-counts adapter through the integer entry", "continuous", "    total = np.zeros((C.F9_GRID, C.F9_GRID), dtype=np.float64)\n",
     "    if True: return dict(sample_geometry(np.rint(1000.0 * maps).astype(np.int64)), **{\"cells_within_1e-9_of_theta\": 0})\n    total = np.zeros((C.F9_GRID, C.F9_GRID), dtype=np.float64)\n"),
    ("(a) continuous: each seed map rounded to thousandths, kept in floats", "continuous", "total += maps[s]", "total += np.rint(1000.0 * maps[s]) / 1000.0"),
    ("(a) continuous: the seed mean rounded to the count grid (1/40,000)", "continuous", "population_region(total / float(C.F9_N_SEEDS))", "population_region(np.rint(1000.0 * total) / (1000.0 * C.F9_N_SEEDS))"),
    ("(b) continuous: the first seed map dropped", "continuous", "for s in range(C.F9_N_SEEDS): total += maps[s]", "for s in range(1, C.F9_N_SEEDS): total += maps[s]"),
    ("(b) continuous: the last seed map dropped", "continuous", "for s in range(C.F9_N_SEEDS): total += maps[s]", "for s in range(C.F9_N_SEEDS - 1): total += maps[s]"),
    ("(b) continuous: a middle seed map dropped", "continuous", "for s in range(C.F9_N_SEEDS): total += maps[s]", "for s in [k for k in range(C.F9_N_SEEDS) if k != 17]: total += maps[s]"),
    ("(b) continuous: the last seed map dropped and the mean taken over 39", "continuous",
     "for s in range(C.F9_N_SEEDS): total += maps[s]                             # every seed map, in index order\n    mask, near = population_region(total / float(C.F9_N_SEEDS))",
     "for s in range(C.F9_N_SEEDS - 1): total += maps[s]\n    mask, near = population_region(total / float(C.F9_N_SEEDS - 1))"),
    ("(b) continuous: the seed sum divided by 39", "continuous", "population_region(total / float(C.F9_N_SEEDS))", "population_region(total / float(C.F9_N_SEEDS - 1))"),
    ("(c) continuous: the 3x3 average does not wrap (zeros beyond the border)", "continuous", "out += np.roll(np.roll(a, di, axis=0), dj, axis=1)", "out += np.pad(a, 1)[1 - di:1 - di + a.shape[0], 1 - dj:1 - dj + a.shape[1]]"),
    ("(c) continuous: the 3x3 average does not wrap (the border line repeated)", "continuous", "out += np.roll(np.roll(a, di, axis=0), dj, axis=1)", "out += np.pad(a, 1, mode=\"edge\")[1 - di:1 - di + a.shape[0], 1 - dj:1 - dj + a.shape[1]]"),
    ("(c) continuous: the 3x3 average wraps along one axis only", "continuous", "out += np.roll(np.roll(a, di, axis=0), dj, axis=1)", "out += np.pad(np.roll(a, di, axis=0), ((0, 0), (1, 1)))[:, 1 - dj:1 - dj + a.shape[1]]"),
    ("(d) continuous: a computed mean equal to theta is out (>= made >)", "continuous", "return smooth >= THETA,", "return smooth > THETA,"),
    ("(e) continuous: values outside [0, 1] accepted", "continuous", "    if float(maps.min()) < 0.0 or float(maps.max()) > 1.0: raise F9CertificationError(\"a continuous sample is occupancies in [0, 1]\")\n", ""),
    ("(e) continuous: values above 1 accepted", "continuous", "if float(maps.min()) < 0.0 or float(maps.max()) > 1.0: raise", "if float(maps.min()) < 0.0: raise"),
    ("(e) continuous: values below 0 accepted", "continuous", "if float(maps.min()) < 0.0 or float(maps.max()) > 1.0: raise", "if float(maps.max()) > 1.0: raise"),
    ("continuous: any dtype accepted", "continuous", "if type(maps) is not np.ndarray or maps.dtype != np.float64:", "if type(maps) is not np.ndarray:"),
    # ---- round 3 (L2 round 2: R2-D1 and the two converters of its section 5)
    ("continuous: array subclasses accepted (a masked array among them)", "continuous", "if type(maps) is not np.ndarray or maps.dtype != np.float64:", "if not isinstance(maps, np.ndarray) or maps.dtype != np.float64:"),
    ("continuous: only masked arrays refused, other subclasses accepted", "continuous", "if type(maps) is not np.ndarray or maps.dtype != np.float64:", "if not isinstance(maps, np.ndarray) or isinstance(maps, np.ma.MaskedArray) or maps.dtype != np.float64:"),
    ("(a) continuous: each seed map converted to integers at 1e16 and back (L2 round 2, 5.1)", "continuous", "total += maps[s]", "total += np.rint(1e16 * maps[s]).astype(np.int64) / 1e16"),
    ("(a) continuous: each seed map floored to thousandths (L2 round 2, 5.2)", "continuous", "total += maps[s]", "total += np.floor(1000.0 * maps[s]).astype(np.int64) / 1000.0"),
    ("continuous: the shape is not checked", "continuous", "    if maps.ndim != 3 or maps.shape != (C.F9_N_SEEDS, C.F9_GRID, C.F9_GRID):\n        raise F9CertificationError(\"a continuous sample is (n_seeds, L, L)\")\n", ""),
    ("continuous: bonds counted along one axis", "continuous", "int((m != np.roll(m, -1, axis=0)).sum()) + int((m != np.roll(m, -1, axis=1)).sum())", "int((m != np.roll(m, -1, axis=0)).sum())"),
    ("continuous: the near-theta count always zero", "continuous", "int((np.abs(smooth - THETA) <= NEAR_THETA).sum())", "0"),
    ("the integer sample entry accepts floats", "sample_geometry", "if c.dtype.kind not in \"iu\" or c.shape != (C.F9_N_SEEDS, C.F9_GRID, C.F9_GRID) or int(c.min()) < 0", "if c.shape != (C.F9_N_SEEDS, C.F9_GRID, C.F9_GRID) or int(c.min()) < 0"),
    ("reference: 50 invalid draws is unstable (every triple)", "every_triple", "if n_invalid > INVALID_MAX:", "if n_invalid >= INVALID_MAX:"),
    ("reference: 950 adverse is not enough (every triple)", "every_triple", "if n_adverse >= SUPPORT_MIN:", "if n_adverse > SUPPORT_MIN:"),
]
# A mutation that changes no behaviour: with the finiteness line removed a NaN is still refused, by `population_region`
# on the seed mean, and an infinity by the range line. It is run and reported apart; SURVIVED is the expected result.
EQUIVALENT = [
    ("continuous: the finiteness line removed (NaN and infinity are refused further on)", "continuous",
     "    if not bool(np.all(np.isfinite(maps))): raise F9CertificationError(\"a continuous sample is finite\")\n", ""),
]
print("python", platform.python_version(), "numpy", numpy.__version__, "pytest", pytest.__version__)
print("certification.py", hashlib.sha256(src.encode("utf-8")).hexdigest())
caught = 0
try:
    for name, tests, a, b in MUTATIONS:
        assert src.count(a) == 1, name
        open(path, "w", encoding="utf-8", newline="\n").write(src.replace(a, b))
        r = subprocess.run([sys.executable, "-B", "-m", "pytest", "tests/test_f9_q1.py", "-q", "-x", "-p", "no:cacheprovider", "-k", tests], cwd=root, capture_output=True, text=True)
        tail = [ln for ln in r.stdout.splitlines() if ln.strip()][-1] if r.stdout.strip() else "(no output)"
        caught += bool(r.returncode)
        print(("CAUGHT  " if r.returncode else "MISSED  ") + name + "   [-k " + tests + "]   " + tail.strip("= ")); sys.stdout.flush()
finally:
    open(path, "w", encoding="utf-8", newline="\n").write(src)
print(f"{caught} of {len(MUTATIONS)} caught")
try:
    for name, tests, a, b in EQUIVALENT:
        assert src.count(a) == 1, name
        open(path, "w", encoding="utf-8", newline="\n").write(src.replace(a, b))
        r = subprocess.run([sys.executable, "-B", "-m", "pytest", "tests/test_f9_q1.py", "-q", "-x", "-p", "no:cacheprovider", "-k", tests], cwd=root, capture_output=True, text=True)
        tail = [ln for ln in r.stdout.splitlines() if ln.strip()][-1] if r.stdout.strip() else "(no output)"
        print(("CAUGHT (not expected)  " if r.returncode else "SURVIVED (declared equivalent)  ") + name + "   [-k " + tests + "]   " + tail.strip("= ")); sys.stdout.flush()
finally:
    open(path, "w", encoding="utf-8", newline="\n").write(src)
print("certification.py restored", hashlib.sha256(open(path, "rb").read()).hexdigest())
