"""f9_q2_mutation_check.py — L1's mutation check of tests/test_f9_q2.py against mfa_instrument/f9/calibration.py
and mfa_instrument/f9/generators.py.

Usage: python f9_q2_mutation_check.py <path to a COPY of flights/mfa_fidelity/instrument>
Each mutation replaces one source fragment (which must occur exactly once) in the copy, runs the tests named for
it (pytest -k), and restores the source. CAUGHT = at least one of those tests failed. Mutations of a declared
table are not listed: the declaration digest catches every one of them, which shows nothing about the tests.
Nothing here is part of the instrument."""
import hashlib, os, platform, subprocess, sys
import numpy, pytest

root = os.path.abspath(sys.argv[1])
PATH = {m: os.path.join(root, "mfa_instrument", "f9", m + ".py") for m in ("calibration", "generators")}
SRC = {m: open(p, encoding="utf-8").read() for m, p in PATH.items()}
CAL, GEN = "calibration", "generators"
B, SIG, RHO, STOP, REC = "bin_edge", "bin_median", "rho_1", "three_stops", "is_its_identity"
OP, LAW, STR, DRAW = "noise_operator", "seed_map_is or without_noise", "stream_keys or depends_on_its_own", "declared_draws"
MUTATIONS = [
    # ---- calibration: the bin of a value
    (CAL, "the bin by float division", B, "return np.searchsorted(np.array(BIN_EDGES, dtype=np.float64), a, side=\"right\").astype(np.int64)", "return np.minimum(np.floor(a / 0.02).astype(np.int64), N_BINS - 1)"),
    (CAL, "the value rounded to a micro-unit before it is binned (round 1's rule)", B, "return np.searchsorted(np.array(BIN_EDGES, dtype=np.float64), a, side=\"right\").astype(np.int64)", "return np.searchsorted(np.array(BIN_EDGES, dtype=np.float64), np.rint(a * 1e6) / 1e6, side=\"right\").astype(np.int64)"),
    (CAL, "the value rounded to 12 places before it is binned", B, "return np.searchsorted(np.array(BIN_EDGES, dtype=np.float64), a, side=\"right\").astype(np.int64)", "return np.searchsorted(np.array(BIN_EDGES, dtype=np.float64), np.round(a, 12), side=\"right\").astype(np.int64)"),
    (CAL, "an edge value takes the bin below", B, "return np.searchsorted(np.array(BIN_EDGES, dtype=np.float64), a, side=\"right\").astype(np.int64)", "return np.searchsorted(np.array(BIN_EDGES, dtype=np.float64), a, side=\"left\").astype(np.int64)"),
    (CAL, "the edges are k * 0.02, not k / 50", B, "BIN_EDGES = tuple(k / 50 for k in range(1, N_BINS))", "BIN_EDGES = tuple(k * 0.02 for k in range(1, N_BINS))"),
    (CAL, "the last bin is not closed at 1", B, "BIN_EDGES = tuple(k / 50 for k in range(1, N_BINS))", "BIN_EDGES = tuple(k / 50 for k in range(1, N_BINS + 1))"),
    (CAL, "a pool cell on an edge takes the bin below", B, "\"bins\": np.minimum(total // BIN_COUNT_UNITS, N_BINS - 1)", "\"bins\": np.minimum(np.maximum(total - 1, 0) // BIN_COUNT_UNITS, N_BINS - 1)"),
    (CAL, "occupancies above 1 accepted by the table", B, "or (a.size and (float(a.min()) < 0.0 or float(a.max()) > 1.0))", "or (a.size and float(a.min()) < 0.0)"),
    # ---- calibration: sigma_seed
    (CAL, "the standard deviation with divisor 40", SIG, "float(C.F9_N_SEEDS * SD_DIVISOR)", "float(C.F9_N_SEEDS * C.F9_N_SEEDS)"),
    (CAL, "the bin's value is the mean, not the median", SIG, "float(np.median(np.concatenate(parts)))", "float(np.mean(np.concatenate(parts)))"),
    (CAL, "the bin's value is the median of the first element only", SIG, "float(np.median(np.concatenate(parts)))", "float(np.median(parts[0]))"),
    (CAL, "sigma_seed read from the next bin", SIG, "return table[bins_of(p)]", "return table[np.minimum(bins_of(p) + 1, N_BINS - 1)]"),
    (CAL, "an empty bin takes the value below it, not the interpolation", "empty_bin", "out.append(float(values[a] + (values[b] - values[a]) * ((k - a) / (b - a))))", "out.append(float(values[a]))"),
    (CAL, "an empty bin is interpolated in the wrong proportion", "empty_bin", "((k - a) / (b - a))", "((b - k) / (b - a))"),
    (CAL, "an empty bin beyond the occupied range is zero", "empty_bin", "out.append(float(values[below[-1]] if below else values[above[0]]))", "out.append(0.0)"),
    # ---- calibration: rho_1 and ell_c
    (CAL, "rho_1 from the x neighbour alone, doubled", RHO, "(np.roll(r, -1, axis=1) + np.roll(r, -1, axis=2))", "(2 * np.roll(r, -1, axis=1))"),
    (CAL, "rho_1 with the diagonal neighbour in place of y", RHO, "(np.roll(r, -1, axis=1) + np.roll(r, -1, axis=2))", "(np.roll(r, -1, axis=1) + np.roll(np.roll(r, -1, axis=1), -1, axis=2))"),
    (CAL, "the neighbours do not wrap along x", RHO, "(np.roll(r, -1, axis=1) + np.roll(r, -1, axis=2))", "(np.concatenate([r[:, 1:], np.zeros_like(r[:, :1])], axis=1) + np.roll(r, -1, axis=2))"),
    (CAL, "a spatial mean removed from each residual map", RHO, "r = C.F9_N_SEEDS * c - total[None, :, :]", "r = C.F9_N_SEEDS * c - total[None, :, :]; r = r - (r.sum(axis=(1, 2), keepdims=True) // (C.F9_GRID * C.F9_GRID))"),
    (CAL, "the residual centred on the lattice mean, not across seeds", RHO, "r = C.F9_N_SEEDS * c - total[None, :, :]", "r = C.F9_N_SEEDS * c - (total.sum() // (C.F9_GRID * C.F9_GRID))"),
    (CAL, "the denominator without its factor 2", RHO, "rho1 = num / (2 * den)", "rho1 = num / den"),
    (CAL, "the pooled ratio is the last element's ratio", RHO, "num += st[\"numerator\"]; den += st[\"sum_squares\"]; n_elements += 1", "num = st[\"numerator\"]; den = st[\"sum_squares\"]; n_elements += 1"),
    (CAL, "ell_c with the wrong sign", RHO, "else: ell = -1.0 / math.log(rho1)", "else: ell = 1.0 / math.log(rho1)"),
    (CAL, "ell_c = -ln(rho_1)", RHO, "else: ell = -1.0 / math.log(rho1)", "else: ell = -math.log(rho1)"),
    (CAL, "a negative rho_1 gives a negative ell_c, not 0", RHO, "elif num <= 0: ell = 0.0", "elif num <= 0: ell = -1.0 if num < 0 else 0.0"),
    # ---- calibration: the stops and the record
    (CAL, "rho_1 exactly 0.99 does not stop", STOP, "if RHO1_STOP[1] * num >= RHO1_STOP[0] * 2 * den: stops.append(STOP_RHO1)", "if RHO1_STOP[1] * num > RHO1_STOP[0] * 2 * den: stops.append(STOP_RHO1)"),
    (CAL, "the 0.99 stop decided on the rounded ratio at 0.98", STOP, "if RHO1_STOP[1] * num >= RHO1_STOP[0] * 2 * den: stops.append(STOP_RHO1)", "if rho1 >= 0.98: stops.append(STOP_RHO1)"),
    (CAL, "four non-empty bins are enough", STOP, "if non_empty < MIN_NONEMPTY_BINS: stops.append(STOP_FEW_BINS)", "if non_empty < MIN_NONEMPTY_BINS - 1: stops.append(STOP_FEW_BINS)"),
    (CAL, "five non-empty bins are not enough", STOP, "if non_empty < MIN_NONEMPTY_BINS: stops.append(STOP_FEW_BINS)", "if non_empty <= MIN_NONEMPTY_BINS: stops.append(STOP_FEW_BINS)"),
    (CAL, "zero residual variance is not a stop", STOP, "        stops.append(STOP_ZERO_VARIANCE)\n", "        pass\n"),
    (CAL, "a record with a stop is usable", STOP + " or " + REC, "    if stops: raise bad(\"the calibration stopped: \" + \"; \".join(stops))\n", ""),
    (CAL, "a record's identity is not recomputed", REC, "    if rec[\"record_sha256\"] != _identity(rec): raise bad(\"a calibration record that is not its identity's\")\n", ""),
    (CAL, "the identity omits ell_c", REC, "hx(rec[\"rho1\"]), hx(rec[\"ell_c\"]), tuple(rec[\"stops\"])", "hx(rec[\"rho1\"]), tuple(rec[\"stops\"])"),
    (CAL, "the identity omits empty_bins (round 1's defect)", REC, "tup(rec[\"bin_cells\"]), tup(rec[\"empty_bins\"]), rec[\"pool_elements\"],", "tup(rec[\"bin_cells\"]), rec[\"pool_elements\"],"),
    (CAL, "the identity omits the bin counts", REC, "tup(rec[\"bin_cells\"]), tup(rec[\"empty_bins\"]), rec[\"pool_elements\"],", "tup(rec[\"empty_bins\"]), rec[\"pool_elements\"],"),
    (CAL, "the identity omits the number of pool elements", REC, "tup(rec[\"empty_bins\"]), rec[\"pool_elements\"],", "tup(rec[\"empty_bins\"]),"),
    (CAL, "the identity omits the two integers of rho_1", REC, "rec[\"rho1_numerator\"], rec[\"rho1_sum_squares\"], hx(rec[\"rho1\"])", "hx(rec[\"rho1\"])"),
    (CAL, "the identity omits rho_1", REC, "rec[\"rho1_sum_squares\"], hx(rec[\"rho1\"]), hx(rec[\"ell_c\"])", "rec[\"rho1_sum_squares\"], hx(rec[\"ell_c\"])"),
    (CAL, "the identity omits the origin", REC, "return C.frozen_digest((rec[\"origin\"], None if sig is None", "return C.frozen_digest((None if sig is None"),
    (CAL, "the empty bins are not checked against the bin counts", REC, "if empty != [k for k, c in enumerate(cells) if c == 0] or N_BINS - len(empty) < MIN_NONEMPTY_BINS:", "if N_BINS - len(empty) < MIN_NONEMPTY_BINS:"),
    (CAL, "the bin counts are not checked against the pool's size", REC, " or sum(cells) != n * C.F9_GRID * C.F9_GRID:", ":"),
    (CAL, "the filled values are not checked against the empty-bin rule", REC, "    if sig != fill_empty_bins([None if k in empty else sig[k] for k in range(N_BINS)]): raise bad(\"a pool record's empty bins do not follow the empty-bin rule\")\n", ""),
    (CAL, "rho_1 is not checked against its two integers", REC, " or rec[\"rho1\"] != num / (2 * den):", ":"),
    (CAL, "a pool record at or above 0.99 with no stop listed is accepted", REC, "or den <= 0 or RHO1_STOP[1] * num >= RHO1_STOP[0] * 2 * den or", "or den <= 0 or"),
    (CAL, "the tolerance on ell_c loosened to 1e-6 (L2 round 2, C1)", REC, "rel_tol=1e-12, abs_tol=0.0", "rel_tol=1e-6, abs_tol=0.0"),
    (CAL, "the tolerance on ell_c loosened to 1e-11", REC, "rel_tol=1e-12, abs_tol=0.0", "rel_tol=1e-11, abs_tol=0.0"),
    (CAL, "the tolerance on ell_c tightened to 1e-13", REC, "rel_tol=1e-12, abs_tol=0.0", "rel_tol=1e-13, abs_tol=0.0"),
    (CAL, "ell_c must equal -1/ln(rho_1) to the last bit", REC, "not math.isclose(ell, -1.0 / math.log(rec[\"rho1\"]), rel_tol=1e-12, abs_tol=0.0)", "ell != -1.0 / math.log(rec[\"rho1\"])"),
    (CAL, "the tolerance on ell_c is absolute, 1e-9", REC, "rel_tol=1e-12, abs_tol=0.0", "rel_tol=0.0, abs_tol=1e-9"),
    (CAL, "ell_c is not checked against rho_1", REC, "    if (ell != 0.0) if num <= 0 else not math.isclose(ell, -1.0 / math.log(rec[\"rho1\"]), rel_tol=1e-12, abs_tol=0.0): raise bad(\"a pool record's ell_c does not follow its rho_1\")\n", ""),
    (CAL, "a synthetic record may carry pool statistics", REC, "        if (rec[\"bin_cells\"], rec[\"empty_bins\"], rec[\"pool_elements\"], rec[\"rho1_numerator\"], rec[\"rho1_sum_squares\"], rec[\"rho1\"]) != (None, None, 0, None, None, None):\n            raise bad(\"a synthetic record carries no pool statistics\")\n", ""),
    (CAL, "the identity rounds sigma_seed to 12 places", REC, "tuple(hx(v) for v in sig)", "tuple(round(v, 12) for v in sig)"),
    (CAL, "a negative sigma_seed accepted", REC, "or not math.isfinite(v) or v < 0.0 for v in sig)", "or not math.isfinite(v) for v in sig)"),
    (CAL, "a pool element of floats accepted", REC, "if c.dtype.kind not in \"iu\" or c.shape", "if c.shape"),
    (CAL, "counts above the tail accepted", REC, "or int(c.min()) < 0 or int(c.max()) > C.F9_TAIL_TICKS:", "or int(c.min()) < 0:"),
    (CAL, "an empty pool accepted", REC, "    if n_elements == 0: raise F9CalibrationError(\"an empty pool\")\n", "    if n_elements == 0: return synthetic_record([0.0] * N_BINS, 0.0)\n"),
    # ---- generators: the noise
    (GEN, "the lag is not wrapped", OP, "lag = np.minimum(d, L - d).astype(np.float64)", "lag = d.astype(np.float64)"),
    (GEN, "the correlation length doubled", OP, "lam = np.fft.fft(np.exp(-lag / ell_c)).real", "lam = np.fft.fft(np.exp(-lag / (2.0 * ell_c))).real"),
    (GEN, "a Gaussian kernel in place of the exponential", OP, "lam = np.fft.fft(np.exp(-lag / ell_c)).real", "lam = np.fft.fft(np.exp(-(lag / ell_c) ** 2)).real"),
    (GEN, "the eigenvalues used without their square root", OP, "return np.sqrt(np.multiply.outer(lam, lam))", "return np.multiply.outer(lam, lam)"),
    (GEN, "correlation along one axis only", OP, "return np.sqrt(np.multiply.outer(lam, lam))", "return np.sqrt(np.multiply.outer(lam, np.ones(L)))"),
    (GEN, "the magnitude taken in place of the real part", OP, "return w if root is None else np.fft.ifft2(root * np.fft.fft2(w)).real", "return w if root is None else np.abs(np.fft.ifft2(root * np.fft.fft2(w)))"),
    (GEN, "ell_c = 0 is not independent cells", OP, "    if ell_c == 0.0: return None\n", "    if ell_c == 0.0: ell_c = 1.0\n"),
    (GEN, "the positivity stop removed", OP, "    if not float(lam.min()) > 0.0: raise F9GeneratorError(\"the declared covariance has an eigenvalue that is not positive at this ell_c: no exact factorization\")\n", "    lam = np.abs(lam)\n"),
    # ---- generators: the sample law
    (GEN, "the seed map is not clipped", LAW, "maps[s] = np.clip(level.mu0 + sig * unit_gaussian(generator_from_key(list(level.noise_key) + [s]), root), 0.0, 1.0)", "maps[s] = level.mu0 + sig * unit_gaussian(generator_from_key(list(level.noise_key) + [s]), root)"),
    (GEN, "the seed map is clipped below at 0.001", LAW, "root), 0.0, 1.0)", "root), 0.001, 1.0)"),
    (GEN, "the seed map rounded to thousandths", LAW, "maps[s] = np.clip(level.mu0 + sig * unit_gaussian(generator_from_key(list(level.noise_key) + [s]), root), 0.0, 1.0)", "maps[s] = np.rint(1000.0 * np.clip(level.mu0 + sig * unit_gaussian(generator_from_key(list(level.noise_key) + [s]), root), 0.0, 1.0)) / 1000.0"),
    (GEN, "the seed map passed through float32", LAW, "    maps.setflags(write=False)\n    return maps", "    maps = maps.astype(np.float32).astype(np.float64)\n    maps.setflags(write=False)\n    return maps"),
    (GEN, "every seed map from the first seed's stream", LAW, "generator_from_key(list(level.noise_key) + [s])", "generator_from_key(list(level.noise_key) + [0])"),
    (GEN, "the seed streams taken in reverse order", LAW, "generator_from_key(list(level.noise_key) + [s])", "generator_from_key(list(level.noise_key) + [C.F9_N_SEEDS - 1 - s])"),
    (GEN, "c_sigma ignored", LAW, "    return level.c_sigma * K.sigma_seed(calibration, level.mu0)", "    return K.sigma_seed(calibration, level.mu0)"),
    (GEN, "ell_c scaled by c_sigma", LAW, "sig = sigma(level, rec); root = root_eigenvalues(rec[\"ell_c\"])", "sig = sigma(level, rec); root = root_eigenvalues(rec[\"ell_c\"] * level.c_sigma)"),
    (GEN, "sigma taken at the clipped-mean map, not the pre-noise map", LAW, "    return level.c_sigma * K.sigma_seed(calibration, level.mu0)", "    return level.c_sigma * K.sigma_seed(calibration, Q.clipped_normal_mean(level.mu0, K.sigma_seed(calibration, level.mu0)))"),
    (GEN, "the population map is the pre-noise map", LAW, "    return Q.clipped_normal_mean(level.mu0, sigma(level, calibration))", "    return level.mu0.copy()"),
    (GEN, "the sample is writeable", "seed_map_is or one_sample_object", "    maps.setflags(write=False)\n", ""),
    (GEN, "a calibration record is not checked by the sampler", LAW, "    rec = K.check_record(calibration)\n    sig = sigma(level, rec)", "    rec = calibration\n    sig = level.c_sigma * np.array(rec[\"sigma_seed\"])[K.bins_of(level.mu0)]"),
    # ---- generators: streams
    (GEN, "the noise key ignores the level", STR, "noise = tuple(stream_key(master, row, quota, index, slot, level, PURPOSE_NOISE, 0)[:-1])", "noise = tuple(stream_key(master, row, quota, index, slot, 0, PURPOSE_NOISE, 0)[:-1])"),
    (GEN, "the noise key ignores the slot", STR, "noise = tuple(stream_key(master, row, quota, index, slot, level, PURPOSE_NOISE, 0)[:-1])", "noise = tuple(stream_key(master, row, quota, index, 0, level, PURPOSE_NOISE, 0)[:-1])"),
    (GEN, "the evaluator key ignores the level", STR, "return Level(level, _read_only(mu0), float(c_sigma), tuple(recipe), noise, (master, row, quota, index, slot, level))", "return Level(level, _read_only(mu0), float(c_sigma), tuple(recipe), noise, (master, row, quota, index, slot, 0))"),
    (GEN, "the key has no role", STR, "key = [QUALIFICATION_STREAM_ROLE, master, row, quota, candidate, slot, level, purpose, seed]\n    assert len(key) == KEY_LENGTH", "key = [master, row, quota, candidate, slot, level, purpose, seed]"),
    (GEN, "a retired master accepted", STR, "    R.check_master(master)\n", "    if type(master) is not int or not 1 <= master < 2 ** 64: raise F9GeneratorError(\"master\")\n"),
    (GEN, "a case may have more than one stream", STR, "    if purpose == PURPOSE_CASE and (slot, level, seed) != (0, 0, 0): raise F9GeneratorError(\"a case has one stream of its own\")\n", ""),
    (GEN, "the stream seeded by the key's sum", STR, "return np.random.Generator(np.random.PCG64(np.random.SeedSequence(list(key))))", "return np.random.Generator(np.random.PCG64(np.random.SeedSequence(sum(key))))"),
    (GEN, "the pre-noise map is writeable", STR, "    out.setflags(write=False)\n", ""),
    (GEN, "the pre-noise map can be the caller's array", STR, "    if out is a: out = a.copy()\n", ""),
    # ---- generators: the draws
    (GEN, "the case's draws ignore the candidate index", DRAW + " or depends_on_its_own", "self.gen = generator_from_key(stream_key(master, row, quota, index, 0, 0, PURPOSE_CASE, 0))", "self.gen = generator_from_key(stream_key(master, row, quota, 0, 0, 0, PURPOSE_CASE, 0))"),
    (GEN, "the case's draws ignore the quota", DRAW + " or depends_on_its_own", "self.gen = generator_from_key(stream_key(master, row, quota, index, 0, 0, PURPOSE_CASE, 0))", "self.gen = generator_from_key(stream_key(master, row, 0, index, 0, 0, PURPOSE_CASE, 0))"),
    (GEN, "the case's draws come from a noise stream", DRAW, "self.gen = generator_from_key(stream_key(master, row, quota, index, 0, 0, PURPOSE_CASE, 0))", "self.gen = generator_from_key(stream_key(master, row, quota, index, 0, 0, PURPOSE_NOISE, 0))"),
    (GEN, "a real draw is lo + hi*u", DRAW, "rng[0] + (rng[1] - rng[0]) * float(self.gen.random())", "rng[0] + rng[1] * float(self.gen.random())"),
    (GEN, "an integer draw never reaches its upper end", DRAW, "return self._note(name, int(self.gen.integers(lo, hi + 1)))", "return self._note(name, int(self.gen.integers(lo, hi)) if hi > lo else lo)"),
    (GEN, "the terrain drawn from all eight, T0 among them", DRAW, "C.F9_REQUIRED_TERRAINS[int(self.gen.integers(0, 7))]", "C.F9_TERRAINS[1 + int(self.gen.integers(0, 7)) % 6]"),
    (GEN, "the saturated map draws from the constant map's range", DRAW, "c = d.real(\"c\", CONSTANT_RANGE if construction == \"constant map\" else SATURATED_RANGE)", "c = d.real(\"c\", CONSTANT_RANGE)"),
    (GEN, "a quota accepted on rows other than 15", DRAW, "(len(STATES) if row == 15 else 1)", "len(STATES)"),
    # ---- generators: maps and constructions
    (GEN, "the scaling divides by the maximum only", "recipes or generic_sweep", "    return (omega - lo) / (hi - lo)", "    return omega / hi"),
    (GEN, "a translation toward lower index", "translated_untranslated", "    return np.roll(omega, (a, b), axis=(0, 1))", "    return np.roll(omega, (-a, -b), axis=(0, 1))"),
    (GEN, "a translation with its axes exchanged", "translated_untranslated", "    return np.roll(omega, (a, b), axis=(0, 1))", "    return np.roll(omega, (b, a), axis=(0, 1))"),
    (GEN, "class 4's map with x + 2y", "translated_untranslated", "    return omega_p[(i + j) % L, (j - i) % L]", "    return omega_p[(i + 2 * j) % L, (j - i) % L]"),
    (GEN, "class 4's map with the second coordinate unchanged", "translated_untranslated", "    return omega_p[(i + j) % L, (j - i) % L]", "    return omega_p[(i + j) % L, j % L]"),
    (GEN, "the rival-generated map is the arm's own array", "translated_untranslated or canonical_level", "z = scaled(canonical_array(arrays, \"TB\", other))", "z = scaled(canonical_array(arrays, \"TB\", comp))"),
    (GEN, "the untranslated row is translated by one cell", "translated_untranslated or canonical_level", "if construction == \"translated\" else (0, 0)", "if construction == \"translated\" else (1, 0)"),
    (GEN, "the island is one cell wider", "strip", "(x < STRIP_PERIOD * g + ISLAND_OFFSET + ISLAND_WIDTH)", "(x <= STRIP_PERIOD * g + ISLAND_OFFSET + ISLAND_WIDTH)"),
    (GEN, "the island does not wrap in y", "strip", "(((y - y0) % L) < b)", "((y >= y0) & (y < y0 + b))"),
    (GEN, "the strips are six cells wide", "strip", "    return (x % STRIP_PERIOD) < STRIP_WIDTH", "    return (x % STRIP_PERIOD) <= STRIP_WIDTH"),
    (GEN, "the absent map carries the island", "strip", "if present else strip_mask()", "if True else strip_mask()"),
    (GEN, "the present map lacks the island", "strip", "occupied = strip_mask() | island_mask(g, y0, height) if present else strip_mask()", "occupied = strip_mask()"),
    (GEN, "the strip contour lacks the island", "strip", "return {\"strip\": strip_index(c[\"g\"], c[\"y0\"], c[\"b\"])}", "return {\"strip\": strip_mask().astype(np.float64)}"),
    (GEN, "the strip map is 0.30 by literal on a 0.11 base", "strip", "mu0 = STRIP_BASE + STRIP_STEP * occupied.astype(np.float64)", "mu0 = np.where(occupied, 0.30, 0.11)"),
    (GEN, "the empty region is 0.03 + 0.05 z squared", "unavailable or generic_sweep", "EMPTY_MAP[0] + EMPTY_MAP[1] * z, c_sigma", "EMPTY_MAP[0] + EMPTY_MAP[1] * z * z, c_sigma"),
    (GEN, "the constant index compares with the drawn array", "unavailable", "    return {\"constant index\": constant_index()}", "    return {\"constant index\": constant_index() + 0.01 * (np.arange(L)[:, None] % 2)}"),
    (GEN, "the constant map is the drawn array's h", "unavailable", "mk(0, 0, np.full((L, L), c, dtype=np.float64), 1.0, ((\"map\", \"constant\"), (\"c\", c)))", "mk(0, 0, c * (0.5 + 0.5 * scaled(canonical_array(arrays, terr, comp))), 1.0, ((\"map\", \"constant\"), (\"c\", c)))"),
    (GEN, "the sweep's c1 ends short of 0.6", "generic_sweep", "C1_RANGE[0] + 0.4 * (k - 1) / 24", "C1_RANGE[0] + 0.4 * (k - 1) / 25"),
    (GEN, "the sweep's c0 does not rise", "generic_sweep", "return C0_RANGE[0] + 0.07 * (k - 1) / 24,", "return C0_RANGE[0],"),
    (GEN, "the adverse arm is translated along axis 1", "generic_sweep", "ADVERSE_SHIFT if construction == \"adverse\" else (0, 0), par[0]),)", "(0, 3) if construction == \"adverse\" else (0, 0), par[0]),)"),
    (GEN, "the arm rows all run at c_sigma = 1", "generic_sweep", "ADVERSE_SHIFT if construction == \"adverse\" else (0, 0), par[0]),)", "ADVERSE_SHIFT if construction == \"adverse\" else (0, 0), 1.0),)"),
    (GEN, "the low-information arm has one generic level", "generic_sweep or arm_constructions", "if k in (j, j + 1) else", "if k == j else"),
    (GEN, "the low-information arm's generic levels are j and j + 2", "generic_sweep", "if k in (j, j + 1) else", "if k in (j, j + 2) else"),
    (GEN, "no slot of the B flight is adverse", "flight", "ADVERSE_SHIFT if s == adverse else (0, 0), 1.0) for s, terr in enumerate(B_SLOTS))", "(0, 0), 1.0) for s, terr in enumerate(B_SLOTS))"),
    (GEN, "the B flight's adverse slot is the next one", "flight", "ADVERSE_SHIFT if s == adverse else (0, 0), 1.0) for s, terr in enumerate(B_SLOTS))", "ADVERSE_SHIFT if adverse is not None and s == (adverse + 1) % 7 else (0, 0), 1.0) for s, terr in enumerate(B_SLOTS))"),
    (GEN, "the B flight's slots are in reverse terrain order", "flight", "for s, terr in enumerate(B_SLOTS))", "for s, terr in enumerate(B_SLOTS[::-1]))"),
    (GEN, "D one index: each arm keeps its own array", "flight", "generating=(\"TB\", g_index)", "generating=None"),
    (GEN, "D one rival level: both arms take the rival level", "flight", "rival_level=k if s == which else None", "rival_level=k"),
    (GEN, "D one rival level: the level after the drawn one", "flight", "if rival_level is not None and k == rival_level:", "if rival_level is not None and k == min(rival_level + 1, N_LEVELS):"),
    (GEN, "D one rival level: the rival level is the arm's own array", "flight", "levels.append(_sweep_level(master, row, quota, index, slot, k, scaled(canonical_array(arrays, terrain, other)), c_sigma,", "levels.append(_sweep_level(master, row, quota, index, slot, k, scaled(canonical_array(arrays, terrain, composition)), c_sigma,"),
    # ---- generators: the report and provenance
    (GEN, "the near-theta sample count is the population's", "near_theta", "\"sample\": int(Q.continuous_sample_geometry(maps)[\"cells_within_1e-9_of_theta\"])", "\"sample\": int(Q.population_region(population(level, calibration))[1])"),
    (GEN, "the near-theta population count is the pre-noise map's", "near_theta or one_sample_object", "{\"population\": int(Q.population_region(population(level, calibration))[1]),", "{\"population\": int(Q.population_region(level.mu0 + 1e-6)[1]),"),
    (GEN, "the evaluator's source identity is its declaration digest", "identities_of_what", "\"source_sha256\": {m: source_identity(m) for m in (\"evaluator\", \"certification\", \"calibration\", \"generators\")}", "\"source_sha256\": dict({m: source_identity(m) for m in (\"certification\", \"calibration\", \"generators\")}, evaluator=E.verify_evaluator_declaration())"),
    (GEN, "the calibration record's identity is the declaration's", "identities_of_what", "\"calibration_record_sha256\": rec[\"record_sha256\"]", "\"calibration_record_sha256\": K.verify_calibration_declaration()"),
    (GEN, "a comparison array's identity is its shape's", "identities_of_what", "return hashlib.sha256(np.ascontiguousarray(a, dtype=\"<f8\").tobytes()).hexdigest()", "return hashlib.sha256(repr(a.shape).encode()).hexdigest()"),
    (GEN, "any module's source can be asked for", "identities_of_what", "    if module not in (\"evaluator\", \"certification\", \"calibration\", \"generators\"): raise F9GeneratorError(\"not a module whose identity a case carries\")\n", ""),
]

print(f"python {platform.python_version()} numpy {numpy.__version__} pytest {pytest.__version__}")
for m in (CAL, GEN): print(f"{m}.py {hashlib.sha256(SRC[m].encode()).hexdigest()}")
print("test_f9_q2.py " + hashlib.sha256(open(os.path.join(root, "tests", "test_f9_q2.py"), "rb").read()).hexdigest())
caught = 0
for mod, name, sel, old, new in MUTATIONS:
    if SRC[mod].count(old) != 1: print(f"ERROR   {name}: fragment occurs {SRC[mod].count(old)} times"); continue
    try:
        open(PATH[mod], "w", encoding="utf-8", newline="\n").write(SRC[mod].replace(old, new))
        r = subprocess.run([sys.executable, "-B", "-m", "pytest", "tests/test_f9_q2.py", "-x", "-q", "-p", "no:cacheprovider", "-k", sel], cwd=root, capture_output=True, text=True)
    finally:
        open(PATH[mod], "w", encoding="utf-8", newline="\n").write(SRC[mod])
    tail = [l for l in r.stdout.splitlines() if l.strip()][-1] if r.stdout.strip() else "(no output)"
    failed = [l.split("::")[1].split(" ")[0] for l in r.stdout.splitlines() if l.startswith("FAILED ")]
    ok = r.returncode == 1 and bool(failed)
    caught += ok
    print(f"{'CAUGHT ' if ok else 'MISSED '} {mod}: {name} | {', '.join(failed) if failed else tail}")
print(f"{caught} of {len(MUTATIONS)} caught")
for m in (CAL, GEN): print(f"{m}.py restored {hashlib.sha256(open(PATH[m], 'rb').read()).hexdigest()}")
