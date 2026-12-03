"""mfa_instrument/f9/generators.py — Flight 9 qualification, module Q2 (generator half): the generator
declaration of Contract F9 v0.7 §6.2 — the noise law, the level, arm and flight constructions, the strip fixture
and the qualification streams.

THIS MODULE MAKES CANDIDATE CASES. It does not decide which candidates a stratum accepts, apply a band or a domain
condition, form an arm or flight truth, count an error or hold a budget: those are the ensemble module's (Mike's
decision 1 of 2026-12-02). It runs nothing of record and holds no master: a master is an argument.

WHAT A CANDIDATE IS. `candidate(master, row, quota, index, arrays)` makes candidate number `index` of the error
table's row `row` (and, for row 15, of its state `quota`), from the row's construction, as a `Candidate`: its
draws in the order they were made, and one or more `Arm`s of one or more `Level`s. A `Level` holds the pre-noise
map μ⁰, the factor c_σ, what it is compared with, and the keys of its streams. It does not hold σ, the population
map or the 40 seed maps; those are made from it, with a calibration record, by
    sigma(level, calibration)        σ_i = c_σ·σ_seed(μ⁰_i)
    population(level, calibration)   the clipped mean of §6.2, by the certifier's `clipped_normal_mean`
    sample(level, calibration)       X_s = clip(μ⁰ + σ·Z_s, 0, 1), s = 0..39: a plain float64 (40, L, L) array,
                                     unrounded, its write flag off
so that a flight of 175 levels is never held as 175 samples. The sample of a level is a function of its keys and
the calibration record alone; it does not depend on any other candidate or on whether anything was accepted.

THE SAMPLE LAW IS §6.2'S, UNALTERED. Nothing here rounds a seed map, converts it to counts, or scales it.

DECLARED READINGS AND ARITHMETIC (build declarations of this module; R-numbers are the build declaration's of
2026-12-02):
  1. WRAPPED LAG (R2). The lag of d on a ring of L is min(d, L − d). The correlation of Z between cells (i, j) and
     (i′, j′) is exp(−(lag(i − i′) + lag(j − j′))/ℓ_c).
  2. EXACT CIRCULANT FACTORIZATION (R3). With k the ring kernel exp(−lag(d)/ℓ_c), λ = Re fft(k) are the eigenvalues
     of the ring's circulant covariance, and the two-dimensional covariance has eigenvalues λ_a·λ_b. For one seed
     map, W = standard_normal((L, L)) from the seed map's own stream, and
         Z = Re ifft2( sqrt(λ_a·λ_b) · fft2(W) ).
     The operator is the symmetric square root of the covariance, so Z has exactly the declared covariance and unit
     variance in exact arithmetic. It requires every λ > 0; the module checks that for the ℓ_c it is given and stops
     otherwise. ℓ_c = 0 (R4): Z = W, no transform.
  3. σ (R1, R10). σ_i = c_σ·σ_seed(μ⁰_i), σ_seed the calibration module's step function; c_σ multiplies the table
     value in float64. ℓ_c is not scaled by c_σ.
  4. THE SEED MAP. X_s = numpy.clip(μ⁰ + σ·Z_s, 0.0, 1.0) in float64, cell by cell.
  5. SCALING (R7). z = (ω − min ω)/(max ω − min ω) on the one array, in float64. A constant array is refused.
  6. h. μ⁰ = c₀ + c₁·z in float64, as written. The strip fixture's maps are 0.10 + 0.20·(indicator), as written
     (so the occupied value is the float 0.10 + 0.20, not the literal 0.30).
  7. TRANSLATION (R5). By (a, b) cells: numpy.roll(ω, (a, b), axis=(0, 1)); the array moves a cells toward higher
     index along axis 0 and b along axis 1. The comparison family stays the untranslated array's.
  8. CLASS 4'S MAP (R6). new[i, j] = ω_P[(i + j) mod L, (j − i) mod L], ω_P the TB comparison array under P.
  9. THE GENERIC SWEEP (R8). At level k = 1..25: c₀ = 0.03 + 0.07·(k − 1)/24, c₁ = 0.2 + 0.4·(k − 1)/24.
 10. DRAWS (R9). Every draw of a case is made from the case's own stream, once, in the order `DRAW_ORDER` gives for
     its construction. A real uniform on [lo, hi] is lo + (hi − lo)·u, u = Generator.random() in [0, 1); an integer
     uniform on {lo, …, hi} is Generator.integers(lo, hi + 1). "Drawn from the canonical arms" is a composition
     from (P, H) by integers(0, 2), then a terrain from the seven required terrains in their registered order by
     integers(0, 7).
 11. WHICH ROWS TRANSLATE (R11, new here). §6.2 gives level cases four transformation rules: a drawn translation
     "for the discrepancy strata", none "for the untranslated stratum", class 4's map, and the rival's TB array.
     Rows 1 to 5 and row 7 ("Sensitivity, adverse: translated") take the drawn translation (a, b), each from
     {0, …, 4}; row 6 takes none.
 12. ROWS 13 AND 14 (R12, new here). The table fixes their array as TB. Row 13 draws the composition whose arm is
     scored ("own") and no terrain; its map is h of the other composition's TB array. Row 14 draws neither; its
     map is h of class 4's map.
 13. THE UNAVAILABLE STATES. Constant and saturated maps draw an array from the canonical arms (it does not enter
     the map) and then c. The empty region is 0.03 + 0.05·z of the drawn array. The constant index compares with the
     constant array 0.8 and takes h(z′) of a drawn array.
 14. STREAMS. Every stream is numpy.random.Generator(PCG64(SeedSequence(key))), `key` a list of nine integers:
         [QUALIFICATION_STREAM_ROLE, master, row, quota, candidate, slot, level, purpose, seed]
     The case's draws: slot = level = seed = 0, purpose = PURPOSE_CASE. Seed map s of a level: that level's slot and
     level, purpose = PURPOSE_NOISE, seed = s. Every key has the same length, so no key is another with zeros
     appended. A candidate is keyed by its index among the row's candidates, never by a count of acceptances. The
     evaluator's step-9 key for a level is the six integers (master, row, quota, candidate, slot, level), which the
     evaluator places under its own stream role. A level has no stream but its forty seed maps': §6.2 prescribes
     no draw at the level other than the noise, so the level enters every one of those keys and no separate level
     generator is made or consumed.
     Slot: 0 for a level or arm case; the slot 0..6 of a B flight; 0 (TB·P) or 1 (TB·H) of a D flight.
     Level: 0 for a level case; 1..25 in an arm.

NOT CLAIMED. The samples pass through numpy's normal draws, a Fourier transform and exp. They are reproducible in
one environment and are not claimed equal to the last bit across platforms or numpy versions; a design or held-out
record is a record of the canonical environment. No canonical σ_seed or ℓ_c exists before §8 step 4.
"""
from __future__ import annotations

import hashlib
import os
from typing import Dict, List, NamedTuple, Optional, Tuple

import numpy as np

from . import calibration as K
from . import certification as Q
from . import config as C
from . import evaluator as E
from . import identities as I
from . import streams as R
from .config import F9ConfigError

L = C.F9_GRID
N_LEVELS = 25
QUALIFICATION_STREAM_ROLE = 2 ** 64 + 906            # first element of every qualification stream's seed sequence
PURPOSE_CASE, PURPOSE_NOISE = 0, 1
KEY_LENGTH = 9
KIND = "qualification apparatus; never scored"

C0_RANGE, C1_RANGE = (0.03, 0.10), (0.2, 0.6)        # §6.2: c₀ uniform on [0.03, 0.10]; c₁ uniform on [0.2, 0.6]
TRANSLATION_MAX = 4                                  # a, b uniform on {0, …, 4}
ADVERSE_SHIFT = (3, 0)                               # the ADVERSE arm: 3 cells along axis 0
EMPTY_MAP = (0.03, 0.05)                             # 0.03 + 0.05·z; largest value 0.08
CONSTANT_RANGE = (0.03, 0.40)                        # rows 15 (constant map) and 25
SATURATED_RANGE = (0.60, 1.00)
CONSTANT_INDEX_VALUE = 0.8
STRIP_BASE, STRIP_STEP = 0.10, 0.20
STRIP_PERIOD, STRIP_WIDTH, STRIP_COUNT = 20, 5, 5
ISLAND_OFFSET, ISLAND_WIDTH = 8, 9                   # {20g + 8 ≤ x < 20g + 17}
ISLAND_HEIGHTS = (10, 11, 12)                        # 38, 40, 42 bonds
B_SLOTS = C.F9_REQUIRED_TERRAINS                     # TA, TB, TC, TD-1-2, TD-1-4, TD-4-2, TD-4-4, in this order
D_ARMS = (("TB", "P"), ("TB", "H"))
STATES = ("constant map", "saturated map", "empty region", "constant index")     # row 15's quotas 0..3

# row -> (unit, construction, parameters). Parameters: level rows of the strip fixture (b, island present);
# arm rows (c_sigma,); others ().
ROWS: Tuple[Tuple[int, str, str, Tuple], ...] = (
    (1, "level", "translated", ()), (2, "level", "translated", ()), (3, "level", "translated", ()), (4, "level", "translated", ()),
    (5, "level", "translated", ()), (6, "level", "untranslated", ()), (7, "level", "translated", ()),
    (8, "level", "strip", (11, False)), (9, "level", "strip", (12, False)), (10, "level", "strip", (10, False)),
    (11, "level", "strip", (11, True)), (12, "level", "strip", (12, True)),
    (13, "level", "rival-generated", ()), (14, "level", "neither-family", ()), (15, "level", "unavailable state", ()),
    (16, "arm", "compatible", (1.0,)), (17, "arm", "compatible", (1.5,)), (18, "arm", "adverse", (1.0,)), (19, "arm", "low-information", (1.0,)),
    (20, "flight", "B all compatible", ()), (21, "flight", "B one adverse", ()),
    (22, "flight", "D one index", ()), (23, "flight", "D one rival level", ()), (24, "flight", "D own-generated", ()),
    (25, "level", "constant map", ()),
)
# construction -> the names of its draws, in the order they are made (declaration 10)
DRAW_ORDER: Tuple[Tuple[str, Tuple[str, ...]], ...] = (
    ("translated", ("composition", "terrain", "a", "b", "c0", "c1")), ("untranslated", ("composition", "terrain", "c0", "c1")),
    ("strip", ("g", "y0")), ("rival-generated", ("composition", "c0", "c1")), ("neither-family", ("c0", "c1")),
    ("constant map", ("composition", "terrain", "c")), ("saturated map", ("composition", "terrain", "c")),
    ("empty region", ("composition", "terrain")), ("constant index", ("composition", "terrain", "c0", "c1")),
    ("compatible", ("composition", "terrain")), ("adverse", ("composition", "terrain")), ("low-information", ("composition", "terrain", "j")),
    ("B all compatible", ("composition",)), ("B one adverse", ("composition", "slot")),
    ("D one index", ("G",)), ("D one rival level", ("arm", "level")), ("D own-generated", ()),
)

GENERATOR_DECLARATION = (
    ("module", "f9.generators"), ("version", C.F9_VERSION), ("contract", C.F9_CONTRACT_SHA256),
    ("sample_law", "X_s = numpy.clip(mu0 + sigma * Z_s, 0.0, 1.0); sigma = c_sigma * sigma_seed(mu0); float64 (n_seeds, L, L), unrounded, not writeable"),
    ("lag", "min(d, L - d)"), ("correlation", "exp(-(lag_x + lag_y) / ell_c)"),
    ("factorization", "lam = fft(exp(-lag / ell_c)).real, every lam > 0 required; Z = ifft2(sqrt(outer(lam, lam)) * fft2(standard_normal((L, L)))).real; ell_c == 0: Z = standard_normal((L, L))"),
    ("scaling", "(w - w.min()) / (w.max() - w.min())"), ("h", "c0 + c1 * z"),
    ("translation", "numpy.roll(w, (a, b), axis=(0, 1))"), ("class_4", "new[i, j] = w_P[(i + j) % L, (j - i) % L] on TB.P"),
    ("sweep", "c0 = 0.03 + 0.07 * (k - 1) / 24; c1 = 0.2 + 0.4 * (k - 1) / 24; k = 1..25"),
    ("ranges", C0_RANGE, C1_RANGE, TRANSLATION_MAX, ADVERSE_SHIFT, EMPTY_MAP, CONSTANT_RANGE, SATURATED_RANGE, CONSTANT_INDEX_VALUE),
    ("strip", STRIP_BASE, STRIP_STEP, STRIP_PERIOD, STRIP_WIDTH, STRIP_COUNT, ISLAND_OFFSET, ISLAND_WIDTH, ISLAND_HEIGHTS),
    ("b_slots", B_SLOTS), ("d_arms", D_ARMS), ("states", STATES), ("rows", ROWS), ("draw_order", DRAW_ORDER),
    ("draws", "real: lo + (hi - lo) * Generator.random(); integer: Generator.integers(lo, hi + 1); canonical arm: composition integers(0, 2) then terrain integers(0, 7)"),
    ("stream_role", QUALIFICATION_STREAM_ROLE), ("bit_generator", "PCG64"), ("seed_rule", "SeedSequence(key)"),
    ("key", ("role", "master", "row", "quota", "candidate", "slot", "level", "purpose", "seed")), ("purposes", (PURPOSE_CASE, PURPOSE_NOISE)),
    ("evaluator_key", ("master", "row", "quota", "candidate", "slot", "level")),
    ("calibration", K.CALIBRATION_DECLARATION_SHA256_LITERAL), ("kind", KIND),
)
GENERATOR_DECLARATION_SHA256_LITERAL = "4ff30fd60394e9a21e44332a9a722731dba379c4b2b7cb5d3a2824c6ea37dccf"


class F9GeneratorError(F9ConfigError):
    """A request to the generators that the generator declaration of §6.2 does not cover."""


class Level(NamedTuple):
    level: int                       # 0 for a level case; 1..25 in an arm
    mu0: np.ndarray                  # the pre-noise map, float64 (L, L), not writeable
    c_sigma: float
    recipe: Tuple[Tuple[str, object], ...]   # how mu0 was made: the array, the transformation, c0 and c1 or the constant
    noise_key: Tuple[int, ...]       # the first eight integers of each seed map's key; the seed index is appended
    evaluator_key: Tuple[int, ...]


class Arm(NamedTuple):
    slot: int
    comparison: Tuple[Tuple[str, object], ...]   # ("kind", "canonical"), ("terrain", t), ("composition", c) | ("kind", "strip"), g, y0, b | ("kind", "constant index")
    levels: Tuple[Level, ...]


class Candidate(NamedTuple):
    master: int
    row: int
    quota: int
    index: int
    unit: str
    construction: str
    draws: Tuple[Tuple[str, object], ...]
    arms: Tuple[Arm, ...]


def verify_generator_declaration() -> str:
    K.verify_calibration_declaration(); R.verify_stream_declaration()
    if tuple(r for r, *_ in ROWS) != tuple(range(1, 26)) or {c for _, _, c, _ in ROWS if c != "unavailable state"} | set(STATES) != {c for c, _ in DRAW_ORDER}:
        raise F9GeneratorError("the row table and the draw orders do not cover the error table")
    if (C.F9_N_SEEDS, L, len(C.F9_LEVELS_MICRO), len(B_SLOTS)) != (40, 100, N_LEVELS, 7) or QUALIFICATION_STREAM_ROLE == E.EVALUATOR_STREAM_ROLE:
        raise F9GeneratorError("the generator declaration does not agree with the registered configuration")
    if ("calibration", K.CALIBRATION_DECLARATION_SHA256_LITERAL) not in GENERATOR_DECLARATION: raise F9GeneratorError("the generator declaration names another calibration declaration")
    lit = GENERATOR_DECLARATION_SHA256_LITERAL
    if len(lit) != 64 or any(ch not in "0123456789abcdef" for ch in lit): raise F9GeneratorError("generator declaration digest literal is not a 64-hex sha256")
    if C.frozen_digest(GENERATOR_DECLARATION) != lit: raise F9GeneratorError("generator declaration differs from its frozen literal digest")
    return lit


# ======================= streams =======================
def _nonneg(x, name: str, hi: Optional[int] = None) -> int:
    if type(x) is not int or x < 0 or (hi is not None and x > hi): raise F9GeneratorError(f"not a declared {name}: {x!r}")
    return x


def stream_key(master, row, quota, candidate, slot, level, purpose, seed) -> List[int]:
    """The nine integers of a qualification stream (declaration 14)."""
    R.check_master(master)
    _nonneg(row, "row", 25); _nonneg(quota, "quota", 3); _nonneg(candidate, "candidate index", 2 ** 32 - 1); _nonneg(slot, "slot", 6); _nonneg(level, "level", N_LEVELS); _nonneg(seed, "seed index", C.F9_N_SEEDS - 1)
    if row < 1 or purpose not in (PURPOSE_CASE, PURPOSE_NOISE): raise F9GeneratorError("not a declared row or purpose")
    if purpose == PURPOSE_CASE and (slot, level, seed) != (0, 0, 0): raise F9GeneratorError("a case has one stream of its own")
    key = [QUALIFICATION_STREAM_ROLE, master, row, quota, candidate, slot, level, purpose, seed]
    assert len(key) == KEY_LENGTH
    return key


def generator_from_key(key) -> np.random.Generator:
    return np.random.Generator(np.random.PCG64(np.random.SeedSequence(list(key))))


# ======================= arrays and maps =======================
def _read_only(a: np.ndarray) -> np.ndarray:
    out = np.ascontiguousarray(a, dtype=np.float64)
    if out is a: out = a.copy()
    out.setflags(write=False)
    return out


def canonical_array(arrays: Dict[str, np.ndarray], terrain: str, composition: str) -> np.ndarray:
    """The comparison array of a required terrain for a composition, from the arrays of an identity bundle. That the
    arrays are the canonical bundle's is the caller's to establish."""
    if terrain not in C.F9_REQUIRED_TERRAINS or composition not in C.F9_COMPOSITIONS: raise F9GeneratorError(f"not a required terrain and composition: {terrain!r}.{composition!r}")
    try: om = arrays[f"omega/{I.omega_key(terrain, composition)}.f64"]
    except (KeyError, TypeError): raise F9GeneratorError("the identity bundle's arrays do not carry this terrain")
    om = np.asarray(om)
    if om.dtype != np.float64 or om.shape != (L, L) or not bool(np.all(np.isfinite(om))): raise F9GeneratorError("a comparison array is a finite float64 (L, L) array")
    return om


def scaled(omega: np.ndarray) -> np.ndarray:
    """Declaration 5."""
    lo, hi = float(omega.min()), float(omega.max())
    if not hi > lo: raise F9GeneratorError("a constant array has no scaling to [0, 1]")
    return (omega - lo) / (hi - lo)


def translate(omega: np.ndarray, a: int, b: int) -> np.ndarray:
    """Declaration 7."""
    return np.roll(omega, (a, b), axis=(0, 1))


def class_4_map(omega_p: np.ndarray) -> np.ndarray:
    """Declaration 8: the TB product array under the periodic map (x, y) → (x + y, y − x)."""
    i, j = np.meshgrid(np.arange(L), np.arange(L), indexing="ij")
    return omega_p[(i + j) % L, (j - i) % L]


def strip_index(g: int, y0: int, b: int) -> np.ndarray:
    """ω_F(g, y₀, b) of §6.2: 1 on five full-height strips {20j ≤ x < 20j + 5} and on the island
    {20g + 8 ≤ x < 20g + 17, y₀ ≤ y < y₀ + b (mod L)}; 0 elsewhere. Cell (i, j): x = i, y = j."""
    if type(g) is not int or type(y0) is not int or not 0 <= g < STRIP_COUNT or not 0 <= y0 < L or b not in ISLAND_HEIGHTS: raise F9GeneratorError("not a strip fixture")
    return (strip_mask() | island_mask(g, y0, b)).astype(np.float64)


def strip_mask() -> np.ndarray:
    x = np.arange(L)[:, None] + np.zeros((1, L), dtype=np.int64)
    return (x % STRIP_PERIOD) < STRIP_WIDTH


def island_mask(g: int, y0: int, b: int) -> np.ndarray:
    x, y = np.meshgrid(np.arange(L), np.arange(L), indexing="ij")
    return (x >= STRIP_PERIOD * g + ISLAND_OFFSET) & (x < STRIP_PERIOD * g + ISLAND_OFFSET + ISLAND_WIDTH) & (((y - y0) % L) < b)


def constant_index() -> np.ndarray:
    return np.full((L, L), CONSTANT_INDEX_VALUE, dtype=np.float64)


def sweep_coefficients(k: int) -> Tuple[float, float]:
    """Declaration 9."""
    if type(k) is not int or not 1 <= k <= N_LEVELS: raise F9GeneratorError("a sweep has levels 1..25")
    return C0_RANGE[0] + 0.07 * (k - 1) / 24, C1_RANGE[0] + 0.4 * (k - 1) / 24


# ======================= draws =======================
class _Draws:
    """The case's stream, and a record of what was drawn from it, in order."""

    def __init__(self, master: int, row: int, quota: int, index: int, construction: str):
        self.gen = generator_from_key(stream_key(master, row, quota, index, 0, 0, PURPOSE_CASE, 0))
        self.order = dict(DRAW_ORDER)[construction]
        self.made: List[Tuple[str, object]] = []

    def _note(self, name: str, value):
        if len(self.made) >= len(self.order) or self.order[len(self.made)] != name: raise F9GeneratorError("a draw out of its declared order")
        self.made.append((name, value)); return value

    def real(self, name: str, rng: Tuple[float, float]) -> float:
        return self._note(name, rng[0] + (rng[1] - rng[0]) * float(self.gen.random()))

    def integer(self, name: str, lo: int, hi: int) -> int:
        return self._note(name, int(self.gen.integers(lo, hi + 1)))

    def composition(self) -> str:
        return self._note("composition", C.F9_COMPOSITIONS[int(self.gen.integers(0, 2))])

    def terrain(self) -> str:
        return self._note("terrain", C.F9_REQUIRED_TERRAINS[int(self.gen.integers(0, 7))])

    def done(self) -> Tuple[Tuple[str, object], ...]:
        if tuple(n for n, _ in self.made) != self.order: raise F9GeneratorError("a construction did not make its declared draws")
        return tuple(self.made)


# ======================= constructions =======================
def _level(master, row, quota, index, slot, level, mu0, c_sigma, recipe) -> Level:
    mu0 = np.asarray(mu0, dtype=np.float64)
    if mu0.shape != (L, L) or not bool(np.all(np.isfinite(mu0))) or float(mu0.min()) < 0.0 or float(mu0.max()) > 1.0: raise F9GeneratorError("a pre-noise map is a finite (L, L) array in [0, 1]")
    noise = tuple(stream_key(master, row, quota, index, slot, level, PURPOSE_NOISE, 0)[:-1])
    return Level(level, _read_only(mu0), float(c_sigma), tuple(recipe), noise, (master, row, quota, index, slot, level))


def _canonical(terrain: str, composition: str): return (("kind", "canonical"), ("terrain", terrain), ("composition", composition))


def _sweep_level(master, row, quota, index, slot, k, z, c_sigma, source) -> Level:
    c0, c1 = sweep_coefficients(k)
    return _level(master, row, quota, index, slot, k, c0 + c1 * z, c_sigma, source + (("c0", c0), ("c1", c1)))


def _empty_level(master, row, quota, index, slot, k, z, c_sigma, source) -> Level:
    return _level(master, row, quota, index, slot, k, EMPTY_MAP[0] + EMPTY_MAP[1] * z, c_sigma, source + (("map", "0.03 + 0.05 z"),))


def _generic_arm(master, row, quota, index, slot, arrays, terrain, composition, shift, c_sigma, generating: Optional[Tuple[str, str]] = None, rival_level: Optional[int] = None) -> Arm:
    """An arm of 25 levels: the generic sweep of the generating array (the arm's own unless `generating` names
    another), translated by `shift`; at `rival_level`, the other composition's TB array instead."""
    gt, gc = generating if generating is not None else (terrain, composition)
    z = scaled(translate(canonical_array(arrays, gt, gc), *shift))
    src = (("array", I.omega_key(gt, gc)), ("translation", tuple(shift)))
    levels = []
    for k in range(1, N_LEVELS + 1):
        if rival_level is not None and k == rival_level:
            other = "H" if composition == "P" else "P"
            levels.append(_sweep_level(master, row, quota, index, slot, k, scaled(canonical_array(arrays, terrain, other)), c_sigma, (("array", I.omega_key(terrain, other)), ("translation", (0, 0)))))
        else:
            levels.append(_sweep_level(master, row, quota, index, slot, k, z, c_sigma, src))
    return Arm(slot, _canonical(terrain, composition), tuple(levels))


def candidate(master, row, quota, index, arrays: Dict[str, np.ndarray]) -> Candidate:
    """Candidate `index` of row `row` (state `quota` of row 15; 0 elsewhere), by the row's construction."""
    verify_generator_declaration()
    table = {r: (u, c, p) for r, u, c, p in ROWS}
    if type(row) is not int or row not in table: raise F9GeneratorError(f"not a row of the error table: {row!r}")
    unit, construction, par = table[row]
    if type(quota) is not int or not 0 <= quota < (len(STATES) if row == 15 else 1): raise F9GeneratorError("a quota is one of row 15's four states; 0 on every other row")
    if row == 15: construction = STATES[quota]
    stream_key(master, row, quota, index, 0, 0, PURPOSE_CASE, 0)                       # refuses an undeclared master or index
    d = _Draws(master, row, quota, index, construction)
    mk = lambda slot, level, mu0, c_sigma, recipe: _level(master, row, quota, index, slot, level, mu0, c_sigma, recipe)

    if construction in ("translated", "untranslated"):
        comp, terr = d.composition(), d.terrain()
        a, b = (d.integer("a", 0, TRANSLATION_MAX), d.integer("b", 0, TRANSLATION_MAX)) if construction == "translated" else (0, 0)
        c0, c1 = d.real("c0", C0_RANGE), d.real("c1", C1_RANGE)
        z = scaled(translate(canonical_array(arrays, terr, comp), a, b))
        arms = (Arm(0, _canonical(terr, comp), (mk(0, 0, c0 + c1 * z, 1.0, (("array", I.omega_key(terr, comp)), ("translation", (a, b)), ("c0", c0), ("c1", c1))),)),)
    elif construction == "strip":
        height, present = par
        g, y0 = d.integer("g", 0, STRIP_COUNT - 1), d.integer("y0", 0, L - 1)
        occupied = strip_mask() | island_mask(g, y0, height) if present else strip_mask()
        mu0 = STRIP_BASE + STRIP_STEP * occupied.astype(np.float64)
        arms = (Arm(0, (("kind", "strip"), ("g", g), ("y0", y0), ("b", height)), (mk(0, 0, mu0, 1.0, (("map", "0.10 + 0.20 on the occupied set"), ("island", "present" if present else "absent"))),)),)
    elif construction == "rival-generated":
        comp = d.composition(); other = "H" if comp == "P" else "P"
        c0, c1 = d.real("c0", C0_RANGE), d.real("c1", C1_RANGE)
        z = scaled(canonical_array(arrays, "TB", other))
        arms = (Arm(0, _canonical("TB", comp), (mk(0, 0, c0 + c1 * z, 1.0, (("array", I.omega_key("TB", other)), ("translation", (0, 0)), ("c0", c0), ("c1", c1))),)),)
    elif construction == "neither-family":
        c0, c1 = d.real("c0", C0_RANGE), d.real("c1", C1_RANGE)
        z = scaled(class_4_map(canonical_array(arrays, "TB", "P")))
        arms = (Arm(0, (("kind", "canonical"), ("terrain", "TB"), ("composition", None)), (mk(0, 0, c0 + c1 * z, 1.0, (("array", "class 4 map of TB.P"), ("c0", c0), ("c1", c1))),)),)
    elif construction in ("constant map", "saturated map"):
        comp, terr = d.composition(), d.terrain()
        c = d.real("c", CONSTANT_RANGE if construction == "constant map" else SATURATED_RANGE)
        arms = (Arm(0, _canonical(terr, comp), (mk(0, 0, np.full((L, L), c, dtype=np.float64), 1.0, (("map", "constant"), ("c", c))),)),)
    elif construction == "empty region":
        comp, terr = d.composition(), d.terrain()
        z = scaled(canonical_array(arrays, terr, comp))
        arms = (Arm(0, _canonical(terr, comp), (_empty_level(master, row, quota, index, 0, 0, z, 1.0, (("array", I.omega_key(terr, comp)),)),)),)
    elif construction == "constant index":
        comp, terr = d.composition(), d.terrain()
        c0, c1 = d.real("c0", C0_RANGE), d.real("c1", C1_RANGE)
        z = scaled(canonical_array(arrays, terr, comp))
        arms = (Arm(0, (("kind", "constant index"), ("value", CONSTANT_INDEX_VALUE)), (mk(0, 0, c0 + c1 * z, 1.0, (("array", I.omega_key(terr, comp)), ("translation", (0, 0)), ("c0", c0), ("c1", c1))),)),)
    elif construction in ("compatible", "adverse"):
        comp, terr = d.composition(), d.terrain()
        arms = (_generic_arm(master, row, quota, index, 0, arrays, terr, comp, ADVERSE_SHIFT if construction == "adverse" else (0, 0), par[0]),)
    elif construction == "low-information":
        comp, terr = d.composition(), d.terrain()
        j = d.integer("j", 1, N_LEVELS - 1)
        z = scaled(canonical_array(arrays, terr, comp)); src = (("array", I.omega_key(terr, comp)), ("translation", (0, 0)))
        levels = tuple(_sweep_level(master, row, quota, index, 0, k, z, par[0], src) if k in (j, j + 1) else _empty_level(master, row, quota, index, 0, k, z, par[0], src[:1])
                       for k in range(1, N_LEVELS + 1))
        arms = (Arm(0, _canonical(terr, comp), levels),)
    elif construction in ("B all compatible", "B one adverse"):
        comp = d.composition()
        adverse = d.integer("slot", 0, len(B_SLOTS) - 1) if construction == "B one adverse" else None
        arms = tuple(_generic_arm(master, row, quota, index, s, arrays, terr, comp, ADVERSE_SHIFT if s == adverse else (0, 0), 1.0) for s, terr in enumerate(B_SLOTS))
    elif construction == "D one index":
        g_index = C.F9_COMPOSITIONS[d.integer("G", 0, 1)]
        arms = tuple(_generic_arm(master, row, quota, index, s, arrays, t, comp, (0, 0), 1.0, generating=("TB", g_index)) for s, (t, comp) in enumerate(D_ARMS))
    elif construction == "D one rival level":
        which, k = d.integer("arm", 0, 1), d.integer("level", 1, N_LEVELS)
        arms = tuple(_generic_arm(master, row, quota, index, s, arrays, t, comp, (0, 0), 1.0, rival_level=k if s == which else None) for s, (t, comp) in enumerate(D_ARMS))
    elif construction == "D own-generated":
        arms = tuple(_generic_arm(master, row, quota, index, s, arrays, t, comp, (0, 0), 1.0) for s, (t, comp) in enumerate(D_ARMS))
    else:
        raise F9GeneratorError(f"no construction: {construction!r}")
    return Candidate(master, row, quota, index, unit, construction, d.done(), arms)


# ======================= σ, the population map and the sample =======================
def sigma(level: Level, calibration) -> np.ndarray:
    """Declaration 3."""
    return level.c_sigma * K.sigma_seed(calibration, level.mu0)


def population(level: Level, calibration) -> np.ndarray:
    """The population-mean map of §6.2, for certification: the mean of the clipped normal at every cell."""
    return Q.clipped_normal_mean(level.mu0, sigma(level, calibration))


def root_eigenvalues(ell_c: float) -> Optional[np.ndarray]:
    """sqrt(λ_a·λ_b) of declaration 2, or None for ℓ_c = 0."""
    if type(ell_c) is not float or not np.isfinite(ell_c) or ell_c < 0.0: raise F9GeneratorError("ell_c is a finite non-negative float")
    if ell_c == 0.0: return None
    d = np.arange(L); lag = np.minimum(d, L - d).astype(np.float64)
    lam = np.fft.fft(np.exp(-lag / ell_c)).real
    if not float(lam.min()) > 0.0: raise F9GeneratorError("the declared covariance has an eigenvalue that is not positive at this ell_c: no exact factorization")
    return np.sqrt(np.multiply.outer(lam, lam))


def unit_gaussian(gen: np.random.Generator, root: Optional[np.ndarray]) -> np.ndarray:
    """One Z of declaration 2, from one stream."""
    w = gen.standard_normal((L, L))
    return w if root is None else np.fft.ifft2(root * np.fft.fft2(w)).real


def sample(level: Level, calibration) -> np.ndarray:
    """The 40 seed maps of a level (declaration 4): each from its own stream; float64, unrounded, not writeable.
    The write flag stops an accidental write in place. It does not stop a caller that turns the flag back on: that the
    one object generated is the object certified and evaluated, unchanged between the two, is the harness's to keep."""
    rec = K.check_record(calibration)
    sig = sigma(level, rec); root = root_eigenvalues(rec["ell_c"])
    maps = np.empty((C.F9_N_SEEDS, L, L), dtype=np.float64)
    for s in range(C.F9_N_SEEDS):
        maps[s] = np.clip(level.mu0 + sig * unit_gaussian(generator_from_key(list(level.noise_key) + [s]), root), 0.0, 1.0)
    maps.setflags(write=False)
    return maps


# ======================= what a case carries beside its maps =======================
def near_theta(level: Level, calibration, maps: np.ndarray) -> Dict[str, int]:
    """The certifier's count of cells within 1e-9 of θ, on the level's population map and on its sample (Mike's
    numerical policy of 2026-11-30). Both counts are of cells of a SMOOTHED map (at most 10,000): the 3×3 mean of the
    population map, and the 3×3 mean of the sample's seed mean. Neither is a count over the 400,000 seed values.
    A disclosed measure: it gates nothing and removes no case."""
    return {"population": int(Q.population_region(population(level, calibration))[1]), "sample": int(Q.continuous_sample_geometry(maps)["cells_within_1e-9_of_theta"])}


def source_identity(module: str) -> str:
    """SHA-256 of a module's source in this package as it is on the running machine, line ends as LF."""
    if module not in ("evaluator", "certification", "calibration", "generators"): raise F9GeneratorError("not a module whose identity a case carries")
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), module + ".py"), "rb") as fh:
        return hashlib.sha256(fh.read().replace(b"\r\n", b"\n")).hexdigest()


def array_identity(a: np.ndarray) -> str:
    return hashlib.sha256(np.ascontiguousarray(a, dtype="<f8").tobytes()).hexdigest()


def comparison_arrays(arm: Arm, arrays: Dict[str, np.ndarray]) -> Dict[str, np.ndarray]:
    """The comparison array or arrays of an arm, by name: both compositions' arrays of a canonical terrain (one array
    under both names on a same-family terrain); the strip index; the constant index."""
    c = dict(arm.comparison)
    if c["kind"] == "canonical": return {comp: canonical_array(arrays, c["terrain"], comp) for comp in C.F9_COMPOSITIONS}
    if c["kind"] == "strip": return {"strip": strip_index(c["g"], c["y0"], c["b"])}
    return {"constant index": constant_index()}


def provenance(cand: Candidate, calibration, arrays: Dict[str, np.ndarray]) -> Dict[str, object]:
    """What a case's record carries about where it came from. The evaluator's SOURCE identity is here beside its two
    declaration digests: neither digest stands in for the source (L2, M3C round 1)."""
    rec = K.check_record(calibration)
    return {
        "master": cand.master, "row": cand.row, "quota": cand.quota, "candidate": cand.index, "unit": cand.unit, "construction": cand.construction,
        "draws": [[n, v] for n, v in cand.draws],
        "generator_declaration_sha256": verify_generator_declaration(), "calibration_declaration_sha256": K.verify_calibration_declaration(),
        "calibration_record_sha256": rec["record_sha256"], "calibration_origin": rec["origin"],
        "certifier_declaration_sha256": Q.verify_certification_declaration(),
        "evaluator_declaration_sha256": E.verify_evaluator_declaration(), "evaluator_continuous_declaration_sha256": E.verify_continuous_declaration(),
        "source_sha256": {m: source_identity(m) for m in ("evaluator", "certification", "calibration", "generators")},
        "comparison_arrays": [[arm.slot, {name: array_identity(a) for name, a in comparison_arrays(arm, arrays).items()}] for arm in cand.arms],
        "kind": KIND,
    }
