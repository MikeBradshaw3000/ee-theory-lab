"""mfa_instrument/f9/corpus.py — Flight 9 qualification, module Q3: the known-answer corpus of Contract F9 v0.7
§6.1.

§6.1 lists 24 classes of case with a known answer: "Every class returns exactly its named record and cause on ≥ 95
of 100; cross-trigger rule: the right record with the wrong cause fails. A deterministic class has one case and must
be exact." This module BUILDS the cases, STATES what each must return, and CHECKS what the placed evaluator returned.
It runs nothing of record and holds no master: a master and a calibration record are arguments.

QUALIFICATION APPARATUS, NEVER SCORED. Nothing here is called by the evaluator. Every map here is constructed.

WHAT A CASE IS. A `Case` holds 40 seed maps, the families it is compared with, which evaluator entries it goes
through, an evaluator key, and `expected`: for each index its result and cause, and where the class names them, the
level record on a declared arm, the point map's component sizes, region size, fitted discrepancy or typed counts.
`truth` is the certifier's record of the case's population map (§6.0), made when the case is built by code that
shares nothing with the evaluator's search. `evaluate(case)` runs the placed evaluator; `check(case, record)`
returns the list of ways the record differs from `expected` (empty: the case passed).

DECLARATIONS (build declarations of this module; D-numbers are Mike's decisions of 2026-12-03 on the Q3 build
declaration):
  1. A SYNTHETIC INDEX (D1). `SyntheticFamily(omega, name)` is an `evaluator.IndexFamily` in every line that traces,
     prunes and fits. It differs in two things only: it carries no terrain, and it labels a level by the comparison
     value itself (a synthetic index has no other value). It is built by the placed constructor and then stripped of
     the terrain that constructor requires; the label, which the placed text says "decides nothing", is the only
     method replaced. No terrain's name stands for a synthetic index in any record. `shared_with` is refused.
  2. NOISY AND DETERMINISTIC CLASSES (D2). Classes 1, 2, 3, 4, 5 and 8 are NOISY: the class's pre-noise map is h of a
     canonical array, h(z) = 0.06 + 0.40·z; a class has 100 cases, case n the same pre-noise map with its own noise
     streams under §6.2's law (the placed generators' `sample`); it passes on 95 or more. Every other class is
     DETERMINISTIC: each named sub-case is one case whose 40 seed maps are equal, and it must be exact.
  3. BOTH ENTRIES (D3). A deterministic case is integer tail counts, the same in all 40 seeds. It goes through the
     integer entry, which is the flight's own route, and through the continuous entry as counts / 1000.0, and must
     meet `expected` through each. Classes 22 and 24 go through the integer entry only (the contract builds them as
     integer counts). A noisy case goes through the continuous entry (Interpretation 003).
  4. A REGION EXACTLY AS DRAWN. `exact_counts(mask)` returns integer counts whose 3×3 sum is 9·201 inside the mask
     and 9·199 outside (mean occupancy 0.201 and 0.199), by dividing the mask's ±1 array by the box filter in the
     Fourier domain and rounding; it REFUSES a mask for which the rounded array does not reproduce those sums
     exactly in integers or leaves [0, 1000]. This is L2's construction of the TD-1-2 case (contract round 3). The
     post-estimator region of such counts is the mask itself.
  5. A MAP THE ESTIMATOR ACTS ON. `two_valued(mask, inside, outside)` puts one count on the mask and another off
     it; the 3×3 mean then does what it does (it erases a one-cell stripe, fills a one-cell gap, takes the corners
     off a block). Classes 12, 13, 14 and 16 are of this kind, and so is any case whose region has only straight
     edges at least three cells from one another.
  6. THE TRUTH OF A CASE (§6.0) is `certification.certify_level` on the case's population map and the families'
     comparison arrays: for a deterministic case the exact integer map; for a noisy case the placed generators'
     population map (the clipped mean). Where §6.1 says "as certified" (classes 14, 19 "each other", 23), the
     expected result IS the certified one: compatible when Δ* ≤ ε, adverse when Δ* > ε, the unavailable state
     otherwise. Where §6.1 names a result, the builder REFUSES to build the case if the certified truth is not the
     named one (a noisy class whose truth moves under a calibration record is reported as not built, never scored
     against a truth it does not have). Where §6.1 names a NUMBER for the truth it is part of the truth: class 8's
     certified Δ* must be exactly 1.0 and exactly 3.0 (Mike, 2026-12-03: exact equality; a refusal comes to him),
     and the named terms of declaration 12 must hold on the certifier's record. THE EXCEPTION: a case with
     constructed resamples (class 18; class 19's unresolved level) names a LIFECYCLE result, which its typed counts
     give and its population map does not; the certified result is not compared with it, and its counts are.
  7. THE LEVEL RECORD ON A DECLARED ARM is `outcomes.level_from_evaluation` on the evaluator's record, compared
     whole with `outcomes.level_tier` of the named results. On a synthetic index there is no arm; the record
     compared is the index's result and cause, and for class 19 the level record is `outcomes.level_tier` of the
     one index's result as own and rival of a same-family arm (one family, so "not adjudicable here").
  8. KEYS. A deterministic case's evaluator key is (CORPUS_KEY, class, sub-case). A noisy case's is (master,
     CORPUS_KEY, class, sub-case, case); its seed map s draws from Generator(PCG64(SeedSequence([CORPUS_STREAM_ROLE,
     master, class, sub-case, case, 0, 0, 1, s]))): the placed generators' key shape under this module's own role.
  9. CLASS 18's RESAMPLE SETS are constructed, not drawn: seed 0 is an adverse map, seed 1 a flat map with no edge,
     the other 38 a compatible map; a draw is all ones (compatible, as is the observed map), all 40 on seed 0
     (adverse), or all 40 on seed 1 (invalid). The typed counts are then exactly the numbers of each kind of row.
 10. CLASS 19's SWEEPS are 25 levels on the registered grid over one synthetic index of nested bands; a level is a
     band on its contour (compatible), the band moved three cells (adverse), a flat map (no edge), a level with
     constructed draws 900 compatible and 100 adverse (unresolved), or absent (a missing record).
 11. CLASS 20 is `pruned_against_unpruned`: for the maps it is given (the observed map and the listed resamples of
     a case), the pruned and the unpruned search must reach the same decision for every index, and the same level
     and Δ where Δ ≤ ε. `search_coverage` applies it to a case's observed map and to its resamples, grouped by the
     region each row ACTUALLY computes through the entry's own estimator (steps 3 to 7 read nothing but that
     region, so rows of one region are one search input; equal seed maps do NOT make equal regions in the
     continuous arithmetic, where the weighted sum rounds differently from row to row). One row of every distinct
     region is compared, and every row is accounted for. Which resamples of which cases a run of record covers is
     NOT decided by this module (Mike's decision 4: deferred, to be ruled before any corpus job).
 12. THE TERMS A CLASS NAMES are compared on the EVALUATOR's record of the observed map as well as on the
     certifier's (L2 round 1, D2): S; "both global terms 0"; a component term and its size; a component size that
     is NOT checked; the component sizes of each side. They are named only for one-contour indices, where the one
     contour is the one examined and its S is the family's minimum. An adverse pruned search over a larger family
     reports a descriptive least S only (§5.5), so class 24's minimum stays a statement about the certifier's record.

THE CLASSES, AS BUILT. §6.1 fixes some constructions and names others in a phrase. Each construction below is a
build declaration; those the contract gives only in a phrase are marked (reading).
   1, 2  TB; μ⁰ = h(z of ω_P); scored as the P arm (own compatible, rival adverse) and as the H arm (own adverse,
         rival compatible). One sample serves both: "the same maps".
   3     TB; μ⁰ = h(z of ω_H); as the H arm and as the P arm, indices exchanged.
   4     TB; μ⁰ = h(z of class 4's map of ω_P), the placed generators' `class_4_map`; both arms: own adverse, rival
         adverse.
   5     TA; μ⁰ = h(z of ω); both arms: own compatible, "not adjudicable here".
   6     counts 100 everywhere; counts 300 everywhere; TA arms: `no edge at θ`.
   7     a 5×10 block as an exact region of 50 cells; TA arms: `under-resolved`.
   8     TD-4-2 (reading: the contract names no terrain; A.7 certifies axis translations there); μ⁰ = h(z of ω moved
         1 cell, and 3 cells, along axis 0); own compatible; own adverse.
   9     TD-4-2 (reading): among the registered levels whose region {ω ≥ ℓ} is four discs of 40 bonds or more, the
         middle one; that region, exact, with its first disc absent; own adverse.
  10     index: five strips with a 10×10 island; map: the strips alone; adverse, certified S = 6.57.
  11     index: the strips with a 10×20 patch; map: the strips with 10×15 of it, an exact region; adverse, S = 5.0.
  12     index: five strips; map 300 on the strips and on a one-cell stripe in a gap, 50 elsewhere; the stripe is
         absent after the estimator; compatible with Δ = 0, region 2,500 cells.
  13     the same strips with a one-cell gap at 50 down the middle of one; the gap is filled; compatible, Δ = 0.
  14     (reading) index: a 40×40 block; maps 300 on 50 with a three-cell channel through the block; a 3×3 hole at
         its centre; a graded edge 300, 250, 200, 150, 100; a plateau at 204 beside the block; the same at 196.
         Each as certified.
  15     two 10×10 blocks touching at a corner; a 30×30 block with a 10×10 hole; a 10-cell strip across the seam;
         exact regions, each compared with itself as index: compatible, component sizes [40, 40], [40, 120],
         [100, 100].
  16     the placed strip fixture at g = 0, y₀ = 20, heights 10, 11, 12; maps 300 on the occupied set, 100 elsewhere,
         island absent and present; results and S as §6.1 states.
  17     a constant index: T0's indices on an informative map (`no eligible contour`; its one arm T0.P not scored); the
         constant array 0.8 as a synthetic index; T0's indices on a flat map (L2 before L3).
  18     (declaration 9) typed counts 950/0/50 compatible; 949/1/50 unresolved; 0/950/50 adverse; 949/0/51 and
         0/949/51 `unstable edge`.
  19     (declaration 10; reading) two adjacent adverse levels and nothing else informative: ADVERSE; two compatible
         levels and nothing else: NOT DISTINGUISHED, `insufficient informative levels`; 25 compatible: COMPATIBLE;
         three compatible: COMPATIBLE; one adverse among compatible: `isolated adverse level`; two adverse with a
         compatible level between, and with an uninformative level between: `isolated adverse level`; one
         unresolved among compatible: `finite resolution`; a missing level: `no qualified determination`.
  21     L2's displaced loop, exact regions; components of 100 and 3,900 bonds on each side; adverse; the 100-bond
         component term is 10.
  22     TC's highest contour moved two cells along axis 0, exact counts, integer entry; both arms compatible with
         Δ = 2.0.
  23     (reading) one contour matched (strips); equality at ε and the inclusive upper endpoint (a band two cells
         outside the outer contour of a two-contour index: Δ = 2.0 at that contour, the only one examined); the
         strict lower endpoint (a band two cells inside the inner contour: only the inner contour examined);
         periodic wrapping (a band across the seam, moved one cell: Δ = 1.0); no admissible contour (a band three
         cells outside: nothing examined, adverse); a lowest-level tie (a band two cells from both contours: the
         lower level).
  24     L2's TD-1-2 raw cut, exact counts, integer entry; both arms adverse; certified minimum 19.506 at ω =
         0.300000000001.
"""
from __future__ import annotations

from typing import Dict, Iterator, List, NamedTuple, Optional, Tuple

import numpy as np

from . import calibration as K
from . import certification as Q
from . import config as C
from . import evaluator as E
from . import generators as G
from . import outcomes as O
from . import streams as R
from . import terrain as T
from .config import F9ConfigError

L = C.F9_GRID
S = C.F9_N_SEEDS
KIND = "qualification apparatus; never scored"
CORPUS_STREAM_ROLE = 2 ** 64 + 907                   # first element of every corpus noise stream's seed sequence
CORPUS_KEY = 907                                     # first element of every corpus evaluator key but a noisy case's master
N_NOISY_CASES = 100
PASS_MIN = 95
H_MAP = (0.06, 0.40)                                 # §6.1: h(z) = 0.06 + 0.40·z
NOISY_CLASSES = (1, 2, 3, 4, 5, 8)
DETERMINISTIC_CLASSES = (6, 7, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 21, 22, 23, 24)
SWEEP_CLASS, SEARCH_CLASS = 19, 20
INTEGER_ONLY = (22, 24)
ENTRY_INTEGER, ENTRY_CONTINUOUS = "integer", "continuous"
HI, LO, LOW_BACKGROUND = 300, 100, 50                # the counts of a two-valued map: 0.30 on 0.10, or on 0.05
EXACT_BASE = 200                                     # exact_counts: 3×3 sums of 9·(200 ± 1)

CORPUS_DECLARATION = (
    ("module", "f9.corpus"), ("version", C.F9_VERSION), ("contract", C.F9_CONTRACT_SHA256),
    ("noisy", NOISY_CLASSES, N_NOISY_CASES, PASS_MIN, H_MAP), ("deterministic", DETERMINISTIC_CLASSES), ("sweeps", SWEEP_CLASS), ("search", SEARCH_CLASS),
    ("entries", "deterministic: integer and continuous (counts / 1000.0); classes 22 and 24: integer; noisy: continuous", INTEGER_ONLY),
    ("synthetic_family", "evaluator.IndexFamily with terrain None and label(k) = level k; shared_with refused"),
    ("exact_counts", "200 + rint(ifft2(fft2(+-1) / (f x f))), f = (1 + 2 cos(2 pi k / L)) / 3; 3x3 sums 9 * (200 +- 1) required exactly; counts in [0, 1000]"),
    ("two_valued", HI, LO, LOW_BACKGROUND), ("truth", "certification.certify_level on the population map; named results refused if not certified"),
    ("level_record", "outcomes.level_from_evaluation on a declared arm; outcomes.level_tier(result, result, True) on a synthetic index"),
    ("keys", CORPUS_KEY, CORPUS_STREAM_ROLE, "deterministic (CORPUS_KEY, class, sub); noisy (master, CORPUS_KEY, class, sub, case); noise [role, master, class, sub, case, 0, 0, 1, seed]"),
    ("class_18", "seed 0 adverse, seed 1 flat, 38 compatible; rows: ones, 40 on seed 0, 40 on seed 1"),
    ("class_19", "nested-band index; levels: on contour, moved 3 cells, flat, 900/100 constructed, absent"),
    ("class_20", "same decision per index; same level and delta where delta <= epsilon; extent of record not decided here"),
    ("class_20_coverage", "the observed map and one row of every distinct computed region of the case's resamples, through the entry's own estimator; every row accounted for"),
    ("class_8_truth", "certified delta exactly 1.0 and exactly 3.0, both indices; refused otherwise", (1.0, 3.0)),
    ("named_terms", "S, both global terms 0, a component term and its size, a size not checked, component sizes: on the evaluator's observed-map record and on the certifier's; one-contour indices only"),
    ("generators", G.GENERATOR_DECLARATION_SHA256_LITERAL), ("kind", KIND),
)
CORPUS_DECLARATION_SHA256_LITERAL = "3ac5e634af653597a706e9550b8769f5b84157f74520868bb49adeb1645b8146"


class F9CorpusError(F9ConfigError):
    """A corpus case cannot be built as §6.1 names it, or a request this module does not cover."""


def verify_corpus_declaration() -> str:
    G.verify_generator_declaration(); O.verify_outcome_declaration(); Q.verify_certification_declaration()
    E.verify_evaluator_declaration(); E.verify_continuous_declaration()
    if sorted(NOISY_CLASSES + DETERMINISTIC_CLASSES + (SWEEP_CLASS, SEARCH_CLASS)) != list(range(1, 25)): raise F9CorpusError("the classes are not the 24 of section 6.1")
    if CORPUS_STREAM_ROLE in (E.EVALUATOR_STREAM_ROLE, G.QUALIFICATION_STREAM_ROLE): raise F9CorpusError("the corpus stream role is another module's")
    lit = CORPUS_DECLARATION_SHA256_LITERAL
    if len(lit) != 64 or any(ch not in "0123456789abcdef" for ch in lit): raise F9CorpusError("corpus declaration digest literal is not a 64-hex sha256")
    if C.frozen_digest(CORPUS_DECLARATION) != lit: raise F9CorpusError("corpus declaration differs from its frozen literal digest")
    return lit


# ======================= a synthetic index (declaration 1) =======================
class SyntheticFamily(E.IndexFamily):
    """The registered family of a synthetic index: an `evaluator.IndexFamily` with no terrain, whose label of a level
    is the comparison value itself."""

    def __init__(self, omega: np.ndarray, name: str):
        if type(name) is not str or not name or name in C.F9_COMPOSITIONS or name in C.F9_TERRAINS: raise F9CorpusError("a synthetic index has a name of its own, not a composition's or a terrain's")
        om = np.asarray(omega)
        if om.dtype != np.float64 or om.shape != (L, L) or not bool(np.all(np.isfinite(om))): raise F9CorpusError("a synthetic index is a finite float64 (L, L) array")
        E.IndexFamily.__init__(self, om, C.F9_TERRAINS[1], C.F9_COMPOSITIONS[0])     # the placed constructor, which requires a declared pair
        self.terrain, self.composition = None, name                                   # ... neither of which this family keeps

    def label(self, k: int) -> float:
        return float(self.levels[k])

    def shared_with(self, composition: str):
        raise F9CorpusError("a synthetic index is not shared between compositions")


def synthetic(omega: np.ndarray, name: str = "index") -> Dict[str, E.IndexFamily]:
    return {name: SyntheticFamily(omega, name)}


def certified_families(families: Dict[str, E.IndexFamily]) -> Dict[str, Q.CertifiedFamily]:
    """The certifier's families over the same comparison arrays, by the same names."""
    return {n: Q.CertifiedFamily(f.family.omega, f.terrain, f.composition if f.terrain is not None else None) for n, f in families.items()}


# ======================= count maps (declarations 4 and 5) =======================
_X, _Y = np.meshgrid(np.arange(L), np.arange(L), indexing="ij")


def _mask(m) -> np.ndarray:
    m = np.asarray(m)
    if m.dtype != np.bool_ or m.shape != (L, L): raise F9CorpusError("a region is a boolean (L, L) array")
    return m


def box9(a: np.ndarray) -> np.ndarray:
    return sum(np.roll(np.roll(a, i, axis=0), j, axis=1) for i in (-1, 0, 1) for j in (-1, 0, 1))


def exact_counts(mask) -> np.ndarray:
    """Declaration 4: integer counts whose post-estimator region is exactly `mask`."""
    signed = np.where(_mask(mask), 1, -1).astype(np.int64)
    f = (1.0 + 2.0 * np.cos(2.0 * np.pi * np.arange(L) / L)) / 3.0
    a = EXACT_BASE + np.rint(np.fft.ifft2(np.fft.fft2(signed) / (f[:, None] * f[None, :])).real).astype(np.int64)
    if not np.array_equal(box9(a), 9 * (EXACT_BASE + signed)) or int(a.min()) < 0 or int(a.max()) > C.F9_TAIL_TICKS:
        raise F9CorpusError("no exact count map of this construction reproduces the region")
    return a


def two_valued(mask, inside: int = HI, outside: int = LO) -> np.ndarray:
    """Declaration 5."""
    return np.where(_mask(mask), inside, outside).astype(np.int64)


def seeds_of(counts: np.ndarray) -> np.ndarray:
    """Forty equal seed maps of one integer count map, as the integer entry takes them; not writeable."""
    c = np.asarray(counts)
    if c.dtype != np.int64 or c.shape != (L, L) or int(c.min()) < 0 or int(c.max()) > C.F9_TAIL_TICKS: raise F9CorpusError("a count map is (L, L) int64 in [0, tail]")
    out = np.ascontiguousarray(np.broadcast_to(c, (S, L, L)))
    out.setflags(write=False)
    return out


def occupancies(seeds: np.ndarray) -> np.ndarray:
    """The continuous entry's form of integer seed maps: counts / 1000.0, not writeable."""
    out = seeds / float(C.F9_TAIL_TICKS)
    out.setflags(write=False)
    return out


def strips() -> np.ndarray: return G.strip_mask()


def block(i0: int, i1: int, j0: int, j1: int) -> np.ndarray:
    return (_X >= i0) & (_X < i1) & (_Y >= j0) & (_Y < j1)


def band(lo: int, hi: int) -> np.ndarray:
    """Rows lo ≤ i < hi (mod L) at every j: a strip across axis 1."""
    return ((_X - lo) % L) < ((hi - lo) % L)


def index_of(mask) -> np.ndarray:
    """A two-valued index whose one contour is the edge of `mask`."""
    return _mask(mask).astype(np.float64)


def steps_index() -> np.ndarray:
    """Two nested bands: level 1 on rows [30, 70), level 2 on rows [34, 66). Two contours, four cells apart."""
    return band(30, 70).astype(np.float64) + band(34, 66).astype(np.float64)


def bands_index() -> np.ndarray:
    """Nested bands about row 50: ω = 50 − |i − 50|. The contour at level c is the edge of rows |i − 50| ≤ 50 − c."""
    return (50 - np.abs(_X - 50)).astype(np.float64)


def centred_band(half: int) -> np.ndarray:
    return np.abs(_X - 50) <= half


# ======================= cases =======================
class Case(NamedTuple):
    cls: int
    sub: int
    name: str
    seeds: np.ndarray                              # (40, L, L): int64 counts (deterministic) or float64 occupancies (noisy); not writeable
    entries: Tuple[str, ...]
    families: Dict[str, E.IndexFamily]
    arms: Tuple[Tuple[str, str], ...]              # the declared arms the level is scored as; () on a synthetic index
    key: Tuple[int, ...]
    multiplicities: Optional[np.ndarray]           # constructed resamples (class 18, class 19's unresolved level), or None
    expected: Dict[str, object]
    truth: Optional[Dict[str, object]]             # the certified level of the population map (declaration 6)


def _result_of(cert_index: Dict[str, object]) -> Tuple[str, Optional[str]]:
    """An index's expected result and cause, in the evaluator's own strings, from its certified truth."""
    if cert_index["state"] == "certified": return (E.RESULT_COMPATIBLE if cert_index["within_epsilon"] else E.RESULT_ADVERSE), None
    back = {contract: evaluator for evaluator, contract in O.EVALUATOR_CAUSES}
    return E.RESULT_NOT_INFORMATIVE, back[cert_index["cause"]]


def _level_expected(terrain: str, composition: str, results: Dict[str, Tuple[str, Optional[str]]]) -> Dict[str, object]:
    """The level record of a declared arm that the named index results give (declaration 7)."""
    own, rival = results[composition], results["H" if composition == "P" else "P"]
    same = O.is_same_family(terrain)
    if own[0] == E.RESULT_NOT_INFORMATIVE:
        return O.level_tier(None, None, same, not_informative_cause=dict(O.EVALUATOR_CAUSES)[own[1]])
    return O.level_tier(own[0], rival[0], same)


def _close(got, want, places: int) -> bool:
    return got is not None and round(float(got), places) == round(float(want), places)


def _certified_terms(cert_index: Dict[str, object]) -> Optional[Dict[str, object]]:
    """The certifier's record of an index in the evaluator's term names (for a one-contour index, Δ* is its S)."""
    if cert_index.get("state") != "certified": return None
    return {"S": cert_index["delta"], "global_E": cert_index["global_map"], "global_C": cert_index["global_contour"],
            "components_E": cert_index["components_map"], "components_C": cert_index["components_contour"]}


def _evaluator_terms(index_point: Dict[str, object]) -> Optional[Dict[str, object]]:
    """The terms of the contour the evaluator's observed-map record reports for an index, or None if it has none."""
    t = index_point.get("terms") if isinstance(index_point, dict) else None
    if not isinstance(t, dict) or any(k not in t for k in ("S", "global_E", "global_C", "components_E", "components_C")): return None
    return t


def _terms_bad(who: str, name: str, view: Optional[Dict[str, object]], spec: Dict[str, object]) -> List[str]:
    """The ways one record's terms differ from the terms a class names (declaration 12). `spec` may hold: "S":
    [value, places]; "global_zero": True; "component": [[side, size, value, places], ...] (exactly one term of
    that size on that side, with that value); "no_component_of": [size, ...] (on neither side); "component_sizes":
    {side: [sizes]}. A side is "E" (the map's edge) or "C" (the contour)."""
    if view is None: return [f"{name}: the {who} record carries no terms"]
    bad: List[str] = []
    if "S" in spec and not _close(view["S"], *spec["S"]): bad.append(f"{name}: {who} S {view['S']!r}, not {spec['S'][0]}")
    if spec.get("global_zero") and (view["global_E"] != 0.0 or view["global_C"] != 0.0):
        bad.append(f"{name}: {who} global terms ({view['global_E']!r}, {view['global_C']!r}), not both 0")
    for side, size, value, places in spec.get("component", ()):
        terms = [v for m, v in view["components_" + side] if m == size]
        if len(terms) != 1 or not _close(terms[0], value, places): bad.append(f"{name}: {who} {size}-bond component terms on {side} are {terms}, not one of {value}")
    for size in spec.get("no_component_of", ()):
        if any(m == size for m, _ in list(view["components_E"]) + list(view["components_C"])): bad.append(f"{name}: {who} record checks a {size}-bond component")
    for side, sizes in spec.get("component_sizes", {}).items():
        have = sorted(int(m) for m, _ in view["components_" + side])
        if have != sorted(sizes): bad.append(f"{name}: {who} component sizes on {side} are {have}, not {sorted(sizes)}")
    return bad


def _case(cls, sub, name, counts2d, families, arms=(), named=None, point=None, multiplicities=None, seeds=None, entries=None, key=None, population=None) -> Case:
    """Build a case, certify its truth, and settle what it must return: the named results if the class names them
    (refused if not certified), the certified ones otherwise."""
    sd = seeds_of(counts2d) if seeds is None else seeds
    if entries is None: entries = (ENTRY_INTEGER,) if cls in INTEGER_ONLY else (ENTRY_INTEGER, ENTRY_CONTINUOUS)
    if population is None: population = Q.IntegerMap(np.asarray(sd.sum(axis=0), dtype=np.int64), S * C.F9_TAIL_TICKS)
    truth = Q.certify_level(population, certified_families(families))
    certified = {n: _result_of(t) for n, t in truth["indices"].items()}
    if named is None: named = certified
    else:
        named = {n: (r, c) for n, (r, c) in named.items()}
        if multiplicities is None and named != certified: raise F9CorpusError(f"class {cls} ({name}): the certified truth {certified} is not the named one {named}")
    expected: Dict[str, object] = {"indices": {n: list(v) for n, v in named.items()}}
    if arms: expected["levels"] = {f"{t}.{c}": _level_expected(t, c, named) for t, c in arms}
    if point: expected["point"] = dict(point)
    for n, spec in (point or {}).get("terms", {}).items():                   # named terms are part of the truth (declarations 6, 12)
        if len(families[n]) != 1: raise F9CorpusError(f"class {cls} ({name}): terms are named for a one-contour index only")
        wrong = _terms_bad("certified", n, _certified_terms(truth["indices"][n]), spec)
        if wrong: raise F9CorpusError(f"class {cls} ({name}): the certified truth does not have the named terms: {wrong}")
    return Case(cls, sub, name, sd, tuple(entries), families, tuple(arms), (CORPUS_KEY, cls, sub) if key is None else key, multiplicities, expected, truth)


COMPATIBLE, ADVERSE = (E.RESULT_COMPATIBLE, None), (E.RESULT_ADVERSE, None)
NO_EDGE, UNDER, NO_CONTOUR, UNSTABLE = ((E.RESULT_NOT_INFORMATIVE, c) for c in (E.CAUSE_NO_EDGE, E.CAUSE_BELOW_MINIMUM, E.CAUSE_NO_CONTOUR, E.CAUSE_UNSTABLE))
UNRESOLVED = (E.RESULT_UNRESOLVED, None)
BOTH = lambda terrain: ((terrain, "P"), (terrain, "H"))


def components(mask: np.ndarray) -> List[np.ndarray]:
    """The 4-connected components of a region on the torus, each as a boolean array, in the order of their first
    cell (row-major)."""
    m = _mask(mask); seen = np.zeros((L, L), dtype=bool); out: List[np.ndarray] = []
    for i0, j0 in np.argwhere(m):
        if seen[i0, j0]: continue
        comp = np.zeros((L, L), dtype=bool); stack = [(int(i0), int(j0))]
        while stack:
            i, j = stack.pop()
            if seen[i, j] or not m[i, j]: continue
            seen[i, j] = True; comp[i, j] = True
            stack += [((i + 1) % L, j), ((i - 1) % L, j), (i, (j + 1) % L), (i, (j - 1) % L)]
        out.append(comp)
    return out


def four_disc_region(arrays) -> Tuple[np.ndarray, float]:
    """Class 9: on TD-4-2, among the registered levels whose region {ω ≥ ℓ} is four discs (four 4-connected
    components, the contour four components of 40 bonds or more), the middle one in level order; that region with
    its first disc absent; and ℓ."""
    om = G.canonical_array(arrays, "TD-4-2", "P")
    fam = Q.CertifiedFamily(om, "TD-4-2", "P")
    four = []
    for k in range(len(fam)):
        sizes = list(fam.bonds(k).sizes)
        if len(sizes) == 4 and min(sizes) >= C.F9_INFORMATIVE_MIN_BONDS and len(components(om >= float(fam.levels[k]))) == 4: four.append(k)
    if not four: raise F9CorpusError("TD-4-2 has no registered level whose region is four discs of 40 bonds or more")
    level = float(fam.levels[four[len(four) // 2]]); region = om >= level
    return region & ~components(region)[0], level


def deterministic_cases(cls: int, arrays: Dict[str, np.ndarray]) -> List[Case]:
    """The cases of a deterministic class (declaration 2), in sub-case order."""
    verify_corpus_declaration()
    if cls not in DETERMINISTIC_CLASSES: raise F9CorpusError(f"not a deterministic class: {cls!r}")
    st = strips(); s_index = lambda: synthetic(index_of(st))
    fams = lambda terrain: E.index_families(arrays, terrain)
    both = lambda r: {"P": r, "H": r}
    if cls == 6:
        return [_case(6, 0, "everywhere below theta", np.full((L, L), LO, dtype=np.int64), fams("TA"), BOTH("TA"), both(NO_EDGE)),
                _case(6, 1, "everywhere above theta", np.full((L, L), HI, dtype=np.int64), fams("TA"), BOTH("TA"), both(NO_EDGE))]
    if cls == 7:
        return [_case(7, 0, "a region of 50 cells", exact_counts(block(40, 45, 40, 50)), fams("TA"), BOTH("TA"), both(UNDER), point={"region_cells": 50})]
    if cls == 9:
        region, _ = four_disc_region(arrays)
        return [_case(9, 0, "four discs with one absent", exact_counts(region), fams("TD-4-2"), BOTH("TD-4-2"), both(ADVERSE), point={"region_cells": int(region.sum())})]
    if cls == 10:
        return [_case(10, 0, "an island in the contour and not in the map", two_valued(st), synthetic(index_of(st | block(8, 18, 20, 30))), named={"index": ADVERSE},
                      point={"region_cells": 2500, "certified_delta": {"index": [6.57, 2]}, "terms": {"index": {"S": [6.57, 2]}}})]
    if cls == 11:
        return [_case(11, 0, "a patch that has lost a quarter of its area", exact_counts(st | block(8, 18, 20, 35)), synthetic(index_of(st | block(8, 18, 20, 40))), named={"index": ADVERSE},
                      point={"certified_delta": {"index": [5.0, 6]}, "terms": {"index": {"S": [5.0, 6]}}})]
    if cls == 12:
        m = np.where(st | (_X == 10), HI, LOW_BACKGROUND).astype(np.int64)
        return [_case(12, 0, "a one-cell stripe in a gap", m, s_index(), named={"index": COMPATIBLE}, point={"region_cells": 2500, "component_sizes": [100] * 10, "delta": {"index": [0.0, 12]}})]
    if cls == 13:
        m = np.where(st & (_X != 2), HI, LOW_BACKGROUND).astype(np.int64)
        return [_case(13, 0, "a one-cell gap in a strip", m, s_index(), named={"index": COMPATIBLE}, point={"region_cells": 2500, "component_sizes": [100] * 10, "delta": {"index": [0.0, 12]}})]
    if cls == 14:
        blk = block(30, 70, 30, 70); idx = lambda: synthetic(index_of(blk))
        on = lambda mask: np.where(mask, HI, LOW_BACKGROUND).astype(np.int64)
        graded = on(blk)
        for i, v in ((69, 250), (70, 200), (71, 150), (72, 100)): graded[i, 30:70] = v
        plateau = lambda v: np.where(block(70, 80, 30, 70), v, on(blk)).astype(np.int64)
        return [_case(14, 0, "a three-cell channel", on(blk & ~block(49, 52, 0, L)), idx()),
                _case(14, 1, "a 3x3 hole", on(blk & ~block(49, 52, 49, 52)), idx()),
                _case(14, 2, "an asymmetric profile across an edge", graded, idx()),
                _case(14, 3, "a plateau at 0.204", plateau(204), idx()),
                _case(14, 4, "a plateau at 0.196", plateau(196), idx())]
    if cls == 15:
        out = []
        for sub, (name, mask, sizes) in enumerate((("two blocks touching at a corner", block(10, 20, 10, 20) | block(20, 30, 20, 30), [40, 40]),
                                                   ("a block with a hole", block(30, 60, 30, 60) & ~block(40, 50, 40, 50), [40, 120]),
                                                   ("a strip wrapping the torus", band(95, 5), [100, 100]))):
            out.append(_case(15, sub, name, exact_counts(mask), synthetic(index_of(mask)), named={"index": COMPATIBLE},
                             point={"region_cells": int(mask.sum()), "component_sizes": sizes, "delta": {"index": [0.0, 12]}}))
        return out
    if cls == 16:
        out = []
        table = ((10, False, COMPATIBLE, 0.0), (11, False, ADVERSE, 6.569), (12, False, ADVERSE, 6.519), (10, True, COMPATIBLE, 0.0), (11, True, COMPATIBLE, 0.707), (12, True, COMPATIBLE, 0.707))
        for sub, (b, present, result, s) in enumerate(table):
            occupied = st | G.island_mask(0, 20, b) if present else st
            bonds = 2 * (9 + b)
            terms: Dict[str, object] = {"S": [s, 3]}
            if not present and bonds >= C.F9_COMPONENT_MIN_BONDS: terms.update({"global_zero": True, "component": [["C", bonds, s, 3]]})   # "through the component term alone"
            if not present and bonds < C.F9_COMPONENT_MIN_BONDS: terms["no_component_of"] = [bonds]                                         # "not checked as a component"
            out.append(_case(16, sub, f"island of {2 * (9 + b)} bonds {'present' if present else 'absent'}", two_valued(occupied), synthetic(G.strip_index(0, 20, b), "strip"),
                             named={"strip": result}, point={"certified_delta": {"strip": [s, 3]}, "terms": {"strip": terms}}))
        return out
    if cls == 17:
        const = SyntheticFamily(G.constant_index(), "constant index")
        return [_case(17, 0, "T0's indices, an informative map", two_valued(st), fams("T0"), (("T0", "P"),), both(NO_CONTOUR)),
                _case(17, 1, "the constant array 0.8", two_valued(st), {"constant index": const}, named={"constant index": NO_CONTOUR}),
                _case(17, 2, "T0's indices, a flat map", np.full((L, L), LO, dtype=np.int64), fams("T0"), (("T0", "P"),), both(NO_CONTOUR))]
    if cls == 18:
        out = []
        for sub, (n_c, n_a, n_i, result) in enumerate(((950, 0, 50, COMPATIBLE), (949, 1, 50, UNRESOLVED), (0, 950, 50, ADVERSE), (949, 0, 51, UNSTABLE), (0, 949, 51, UNSTABLE))):
            sd, rows = constructed_level(n_c, n_a, n_i)
            out.append(_case(18, sub, f"{n_c}/{n_a}/{n_i}", None, s_index(), named={"index": result}, seeds=sd, multiplicities=rows, point={"counts": {"index": [n_c, n_a, n_i]}}))
        return out
    if cls == 21:
        a = np.where(_Y % 2 == 0, 2, 40)
        pred, obs = (_X >= a) & (_X < 60), (_X >= a) & (_X < 70)
        return [_case(21, 0, "a displaced loop", exact_counts(obs), synthetic(index_of(pred)), named={"index": ADVERSE},
                      point={"component_sizes": [100, 3900], "contour_component_sizes": [100, 3900], "certified_component_term": {"index": [100, 10.0]},
                             "terms": {"index": {"component_sizes": {"E": [100, 3900], "C": [100, 3900]}, "component": [["E", 100, 10.0, 9], ["C", 100, 10.0, 9]]}}})]
    if cls == 22:
        tc = G.canonical_array(arrays, "TC", "P")
        mask = np.roll(tc >= float(np.unique(tc)[-1]), 2, axis=0)
        return [_case(22, 0, "TC's highest contour moved two cells", exact_counts(mask), fams("TC"), BOTH("TC"), both(COMPATIBLE), point={"delta": {"P": [2.0, 12], "H": [2.0, 12]}})]
    if cls == 23:
        two = lambda: synthetic(steps_index())
        b = lambda lo: two_valued(band(lo, L - lo))
        wrap = band(90, 10)
        return [_case(23, 0, "one eligible contour, matched", two_valued(st), s_index(), named={"index": COMPATIBLE}, point={"delta": {"index": [0.0, 12]}, "examined": {"index": 1}}),
                _case(23, 1, "equality at epsilon; the inclusive upper endpoint", b(28), two(), named={"index": COMPATIBLE}, point={"delta": {"index": [2.0, 12]}, "level": {"index": 1.0}, "examined": {"index": 1}}),
                _case(23, 2, "the strict lower endpoint", b(36), two(), named={"index": COMPATIBLE}, point={"delta": {"index": [2.0, 12]}, "level": {"index": 2.0}, "examined": {"index": 1}}),
                _case(23, 3, "periodic wrapping", two_valued(np.roll(wrap, 1, axis=0)), synthetic(index_of(wrap)), named={"index": COMPATIBLE}, point={"delta": {"index": [1.0, 12]}}),
                _case(23, 4, "no admissible contour", b(27), two(), named={"index": ADVERSE}, point={"examined": {"index": 0}}),
                _case(23, 5, "a lowest-level tie", b(32), two(), named={"index": COMPATIBLE}, point={"delta": {"index": [2.0, 12]}, "level": {"index": 1.0}, "examined": {"index": 2}})]
    if cls == 24:
        raw = T.raw_index("TD-1-2", "H")
        mask = raw >= float(np.unique(raw)[1])
        return [_case(24, 0, "the TD-1-2 raw cut", exact_counts(mask), fams("TD-1-2"), BOTH("TD-1-2"), both(ADVERSE),
                      point={"region_cells": 9772, "component_sizes": [88], "certified_delta": {"P": [19.506, 3], "H": [19.506, 3]}, "certified_level": {"P": 0.300000000001, "H": 0.300000000001}})]
    raise F9CorpusError(f"no builder for class {cls}")


def constructed_level(n_c: int, n_a: int, n_i: int) -> Tuple[np.ndarray, np.ndarray]:
    """Declaration 9: forty seed maps and 1,000 resample rows giving exactly n_c compatible, n_a adverse and n_i
    invalid draws against the five-strip index."""
    if any(type(n) is not int or n < 0 for n in (n_c, n_a, n_i)) or n_c + n_a + n_i != E.N_RESAMPLES: raise F9CorpusError("the typed counts sum to the number of resamples")
    st = strips()
    sd = np.empty((S, L, L), dtype=np.int64)
    sd[:] = two_valued(st); sd[0] = two_valued(np.roll(st, 3, axis=0)); sd[1] = np.full((L, L), LO, dtype=np.int64)
    sd.setflags(write=False)
    ones = np.ones(S, dtype=np.int64); on0 = np.zeros(S, dtype=np.int64); on0[0] = S; on1 = np.zeros(S, dtype=np.int64); on1[1] = S
    rows = np.stack([ones] * n_c + [on0] * n_a + [on1] * n_i)
    return sd, rows


# ======================= noisy classes (declaration 2) =======================
NOISY_TABLE = {   # class -> (terrain, sub-cases); a sub-case: (name, source array, translation, {index: result})
    1: ("TB", (("h of the P array", ("TB", "P"), (0, 0), {"P": COMPATIBLE, "H": ADVERSE}),)),
    3: ("TB", (("h of the H array", ("TB", "H"), (0, 0), {"P": ADVERSE, "H": COMPATIBLE}),)),
    4: ("TB", (("h of class 4's map", "class 4", (0, 0), {"P": ADVERSE, "H": ADVERSE}),)),
    5: ("TA", (("h of the TA array", ("TA", "P"), (0, 0), {"P": COMPATIBLE, "H": COMPATIBLE}),)),
    8: ("TD-4-2", (("moved one cell", ("TD-4-2", "P"), (1, 0), {"P": COMPATIBLE, "H": COMPATIBLE}), ("moved three cells", ("TD-4-2", "P"), (3, 0), {"P": ADVERSE, "H": ADVERSE}))),
}
NOISY_TABLE[2] = NOISY_TABLE[1]                      # "the same maps scored as the H arm"
NOISY_CERTIFIED = {8: ({"P": 1.0, "H": 1.0}, {"P": 3.0, "H": 3.0})}   # §6.1 class 8: "certified Δ* = 1.0", "certified Δ* = 3.0"; exactly (declaration 6)
NOISY_ARMS = {1: (("TB", "P"),), 2: (("TB", "H"),), 3: (("TB", "H"), ("TB", "P")), 4: BOTH("TB"), 5: BOTH("TA"), 8: BOTH("TD-4-2")}


def noisy_level(cls: int, sub: int, case: int, master: int, arrays: Dict[str, np.ndarray]) -> G.Level:
    """The pre-noise map and stream keys of case `case` of a noisy class's sub-case (declarations 2 and 8)."""
    if cls not in NOISY_CLASSES: raise F9CorpusError(f"not a noisy class: {cls!r}")
    terrain, subs = NOISY_TABLE[cls]
    if type(sub) is not int or not 0 <= sub < len(subs) or type(case) is not int or not 0 <= case < N_NOISY_CASES: raise F9CorpusError("not a declared sub-case or case")
    R.check_master(master)
    _, source, shift, _ = subs[sub]
    om = G.class_4_map(G.canonical_array(arrays, "TB", "P")) if source == "class 4" else G.canonical_array(arrays, *source)
    mu0 = H_MAP[0] + H_MAP[1] * G.scaled(G.translate(om, *shift))
    mu0 = np.ascontiguousarray(mu0); mu0.setflags(write=False)
    kcls = 1 if cls == 2 else cls                                           # classes 1 and 2 are one set of maps
    noise = (CORPUS_STREAM_ROLE, master, kcls, sub, case, 0, 0, G.PURPOSE_NOISE)
    return G.Level(0, mu0, 1.0, (("class", cls), ("sub", sub), ("case", case), ("h", H_MAP), ("translation", tuple(shift))), noise, (master, CORPUS_KEY, kcls, sub, case))


def noisy_cases(cls: int, arrays: Dict[str, np.ndarray], calibration, master: int, cases: Optional[range] = None) -> Iterator[Case]:
    """The cases of a noisy class under a calibration record, one sub-case after another, made as they are asked for
    (a sample is 3.2 MB). The class's truth is certified once per sub-case on the population map and must be the
    named one (declaration 6)."""
    verify_corpus_declaration()
    if cls not in NOISY_CLASSES: raise F9CorpusError(f"not a noisy class: {cls!r}")
    rec = K.check_record(calibration)
    terrain, subs = NOISY_TABLE[cls]
    fams = E.index_families(arrays, terrain)
    for sub, (name, _, _, named) in enumerate(subs):
        first = noisy_level(cls, sub, 0, master, arrays)
        truth = Q.certify_level(G.population(first, rec), certified_families(fams))
        certified = {n: _result_of(t) for n, t in truth["indices"].items()}
        if certified != named: raise F9CorpusError(f"class {cls} ({name}): under this calibration record the certified truth {certified} is not the named one {named}")
        expected = {"indices": {n: list(v) for n, v in named.items()}, "levels": {f"{t}.{c}": _level_expected(t, c, named) for t, c in NOISY_ARMS[cls]}}
        if cls in NOISY_CERTIFIED:
            exact = NOISY_CERTIFIED[cls][sub]
            wrong = {n: truth["indices"][n]["delta"] for n, v in exact.items() if truth["indices"][n]["delta"] != v}
            if wrong: raise F9CorpusError(f"class {cls} ({name}): under this calibration record the certified discrepancy {wrong} is not the named {exact}")
            expected["point"] = {"certified_delta_exact": dict(exact)}
        for case in (range(N_NOISY_CASES) if cases is None else cases):
            lv = noisy_level(cls, sub, case, master, arrays)
            yield Case(cls, sub, f"{name}, case {case}", G.sample(lv, rec), (ENTRY_CONTINUOUS,), fams, NOISY_ARMS[cls], lv.evaluator_key, None, expected, truth)


# ======================= running and checking a case =======================
def evaluate(case: Case, entry: Optional[str] = None) -> Dict[str, Dict[str, object]]:
    """The placed evaluator's record of a case through each of its entries (or the one named)."""
    out = {}
    for e in (case.entries if entry is None else (entry,)):
        if e not in case.entries: raise F9CorpusError(f"class {case.cls} does not go through the {e} entry")
        if e == ENTRY_INTEGER: out[e] = E.evaluate_level(case.seeds, case.families, case.key, multiplicities=case.multiplicities)
        elif case.seeds.dtype == np.float64: out[e] = E.evaluate_level_continuous(case.seeds, case.families, case.key, multiplicities=case.multiplicities)
        else: out[e] = E.evaluate_level_continuous(occupancies(case.seeds), case.families, case.key, multiplicities=case.multiplicities)
    return out


def check(case: Case, record: Dict[str, object]) -> List[str]:
    """The ways one entry's record of a case differs from what the case must return. Empty: the case passed. The
    result AND the cause of every index are compared (the cross-trigger rule)."""
    bad: List[str] = []
    exp = case.expected
    got = record.get("indices", {})
    if set(got) != set(exp["indices"]): return [f"indices {sorted(got)} are not {sorted(exp['indices'])}"]
    for name, (result, cause) in exp["indices"].items():
        if got[name].get("result") != result: bad.append(f"{name}: result {got[name].get('result')!r}, not {result!r}")
        elif got[name].get("cause") != cause: bad.append(f"{name}: cause {got[name].get('cause')!r}, not {cause!r} (cross-trigger)")
    for arm, want in exp.get("levels", {}).items():
        t, c = arm.split(".")
        try: have = O.level_from_evaluation(record, t, c)
        except O.F9OutcomeError as err: bad.append(f"{arm}: no level record ({err})"); continue
        if have != want: bad.append(f"{arm}: level record {have}, not {want}")
    p = exp.get("point", {}); point = record["point"]; ti = case.truth["indices"] if case.truth is not None else {}
    if "region_cells" in p and point["region_cells"] != p["region_cells"]: bad.append(f"region of {point['region_cells']} cells, not {p['region_cells']}")
    if "component_sizes" in p and sorted(point["component_sizes"]) != sorted(p["component_sizes"]): bad.append(f"component sizes {sorted(point['component_sizes'])}, not {sorted(p['component_sizes'])}")
    for name, (value, places) in p.get("delta", {}).items():
        if not _close(point["indices"][name].get("delta"), value, places): bad.append(f"{name}: fitted discrepancy {point['indices'][name].get('delta')!r}, not {value}")
    for name, level in p.get("level", {}).items():
        if point["indices"][name].get("level") != level: bad.append(f"{name}: fitted level {point['indices'][name].get('level')!r}, not {level}")
    for name, n in p.get("examined", {}).items():
        if point["indices"][name].get("examined") != n: bad.append(f"{name}: {point['indices'][name].get('examined')!r} contours examined, not {n}")
    for name, counts in p.get("counts", {}).items():
        have = [got[name].get("n_C"), got[name].get("n_A"), got[name].get("n_I")]
        if have != list(counts): bad.append(f"{name}: typed counts {have}, not {list(counts)}")
    # what the class states about the certified truth (the certifier's, not the evaluator's)
    for name, (value, places) in p.get("certified_delta", {}).items():
        if not _close(ti[name].get("delta"), value, places): bad.append(f"{name}: certified discrepancy {ti[name].get('delta')!r}, not {value}")
    for name, value in p.get("certified_delta_exact", {}).items():
        if ti[name].get("delta") != value: bad.append(f"{name}: certified discrepancy {ti[name].get('delta')!r}, not exactly {value}")
    for name, level in p.get("certified_level", {}).items():
        if ti[name].get("level") != level: bad.append(f"{name}: certified level {ti[name].get('level')!r}, not {level}")
    if "contour_component_sizes" in p:
        for name in ti:
            if sorted(ti[name]["contour_component_sizes"]) != sorted(p["contour_component_sizes"]): bad.append(f"{name}: contour component sizes {sorted(ti[name]['contour_component_sizes'])}")
    for name, (n, value) in p.get("certified_component_term", {}).items():
        terms = [v for m, v in ti[name]["components_map"] + ti[name]["components_contour"] if m == n]
        if not terms or any(not _close(v, value, 9) for v in terms): bad.append(f"{name}: the {n}-bond component terms are {terms}, not {value}")
    # the terms a class names, on the evaluator's own record of the observed map and on the certifier's (declaration 12)
    for name, spec in p.get("terms", {}).items():
        bad += _terms_bad("evaluator", name, _evaluator_terms(point.get("indices", {}).get(name)), spec)
        bad += _terms_bad("certified", name, _certified_terms(ti[name]), spec)
    return bad


def class_result(cls: int, failures: List[List[str]]) -> Dict[str, object]:
    """A class's result from its cases' failure lists (one list per case and entry, in order): a deterministic class
    passes when every list is empty; a noisy class when at least 95 of its 100 are."""
    if cls not in NOISY_CLASSES + DETERMINISTIC_CLASSES: raise F9CorpusError(f"not a class with cases: {cls!r}")
    if not isinstance(failures, list) or not all(isinstance(f, list) and all(isinstance(x, str) for x in f) for f in failures) or not failures: raise F9CorpusError("failures is a non-empty list of lists of strings")
    passed = sum(1 for f in failures if not f)
    if cls in NOISY_CLASSES:
        if len(failures) != N_NOISY_CASES: raise F9CorpusError("a noisy class or sub-case is scored on its 100 cases")
        ok = passed >= PASS_MIN
    else:
        ok = passed == len(failures)
    return {"class": cls, "noisy": cls in NOISY_CLASSES, "cases": len(failures), "passed": passed, "result": "pass" if ok else "fail",
            "failures": [[i, f] for i, f in enumerate(failures) if f], "kind": KIND}


# ======================= class 19: the arm rule (declaration 10) =======================
SWEEP_ON, SWEEP_MOVED, SWEEP_FLAT, SWEEP_UNRESOLVED, SWEEP_MISSING = "C", "A", "-", "U", "x"
_ALL = lambda kind: kind * 25
SWEEPS: Tuple[Tuple[str, str, str, str, Tuple[str, ...]], ...] = (   # name, 25 level kinds, determination, rule, causes
    ("two adjacent adverse levels, nothing else informative", "-" * 11 + "AA" + "-" * 12, O.ARM_ADVERSE, "A2", ()),
    ("two compatible levels, nothing else informative", "-" * 11 + "CC" + "-" * 12, O.ARM_NOT_DISTINGUISHED, "A4", (O.CAUSE_INSUFFICIENT,)),
    ("twenty-five compatible levels", _ALL("C"), O.ARM_COMPATIBLE, "A3", ()),
    ("three compatible levels, nothing else informative", "-" * 4 + "CCC" + "-" * 18, O.ARM_COMPATIBLE, "A3", ()),
    ("one adverse level among compatible", "C" * 11 + "A" + "C" * 13, O.ARM_NOT_DISTINGUISHED, "A4", (O.CAUSE_ISOLATED,)),
    ("two adverse levels with a compatible level between", "C" * 9 + "ACA" + "C" * 13, O.ARM_NOT_DISTINGUISHED, "A4", (O.CAUSE_ISOLATED,)),
    ("two adverse levels with an uninformative level between", "C" * 9 + "A-A" + "C" * 13, O.ARM_NOT_DISTINGUISHED, "A4", (O.CAUSE_ISOLATED,)),
    ("one unresolved level among compatible", "C" * 11 + "U" + "C" * 13, O.ARM_NOT_DISTINGUISHED, "A4", (O.CAUSE_FINITE_RESOLUTION,)),
    ("a missing level", "C" * 11 + "x" + "C" * 13, O.ARM_NO_DETERMINATION, "A1", (O.CAUSE_APPARATUS.format(key="missing level record"),)),
)


def sweep_level(sweep: int, k: int) -> Optional[Case]:
    """Level k (1..25) of sweep `sweep` as a case against the nested-band index; None for a missing level."""
    if type(sweep) is not int or not 0 <= sweep < len(SWEEPS) or type(k) is not int or not 1 <= k <= 25: raise F9CorpusError("not a declared sweep and level")
    kind = SWEEPS[sweep][1][k - 1]
    fam = synthetic(bands_index(), "bands")
    on = centred_band(10 + k)
    name = f"sweep {sweep}, level {k}"
    if kind == SWEEP_MISSING: return None
    if kind == SWEEP_ON: return _case(19, 100 * sweep + k, name, two_valued(on), fam, named={"bands": COMPATIBLE})
    if kind == SWEEP_MOVED: return _case(19, 100 * sweep + k, name, two_valued(np.roll(on, 3, axis=0)), fam, named={"bands": ADVERSE})
    if kind == SWEEP_FLAT: return _case(19, 100 * sweep + k, name, np.full((L, L), LO, dtype=np.int64), fam, named={"bands": NO_EDGE})
    sd = np.empty((S, L, L), dtype=np.int64); sd[:] = two_valued(on); sd[0] = two_valued(np.roll(on, 3, axis=0)); sd.setflags(write=False)
    ones = np.ones(S, dtype=np.int64); on0 = np.zeros(S, dtype=np.int64); on0[0] = S
    return _case(19, 100 * sweep + k, name, None, fam, named={"bands": UNRESOLVED}, seeds=sd, multiplicities=np.stack([ones] * 900 + [on0] * 100), point={"counts": {"bands": [900, 100, 0]}})


def synthetic_level_record(record: Dict[str, object], name: str) -> Dict[str, object]:
    """The level record of a one-family arm from the evaluator's record of a synthetic index (declaration 7)."""
    r = record["indices"][name]
    if r["result"] == E.RESULT_NOT_INFORMATIVE: return O.level_tier(None, None, True, not_informative_cause=dict(O.EVALUATOR_CAUSES)[r["cause"]])
    return O.level_tier(r["result"], r["result"], True)


def arm_of_sweep(sweep: int, level_records: Dict[int, Optional[Dict[str, object]]]) -> Tuple[Dict[str, object], List[str]]:
    """The placed arm rule on a sweep's 25 level records (keyed 1..25; None or absent for a missing level), and the ways
    the arm record differs from what the sweep must return."""
    name, kinds, determination, rule, causes = SWEEPS[sweep]
    grid = C.F9_LEVELS_MICRO
    arm = O.arm_tier({grid[k - 1]: level_records.get(k) for k in range(1, 26) if level_records.get(k) is not None})
    bad = []
    if arm["determination"] != determination: bad.append(f"determination {arm['determination']!r}, not {determination!r}")
    if arm["rule"] != rule: bad.append(f"rule {arm['rule']!r}, not {rule!r}")
    if list(arm["causes"]) != list(causes): bad.append(f"causes {arm['causes']!r}, not {list(causes)!r} (cross-trigger)")
    informative = [grid[k - 1] for k in range(1, 26) if kinds[k - 1] in (SWEEP_ON, SWEEP_MOVED, SWEEP_UNRESOLVED)]
    if arm["informative_levels"] != informative: bad.append("the informative levels are not the sweep's")
    return arm, bad


# ======================= class 20: pruned against unpruned (declaration 11) =======================
def pruned_against_unpruned(case: Case, rows: Optional[np.ndarray] = None, entry: Optional[str] = None) -> List[str]:
    """For the observed map of a case and each given resample row ((n, 40) multiplicities), the ways the pruned
    search differs from the unpruned one: the decision of any index, or the level or Δ where Δ ≤ ε. Empty: none."""
    e = case.entries[0] if entry is None else entry
    if e not in case.entries: raise F9CorpusError(f"class {case.cls} does not go through the {e} entry")
    if e == ENTRY_INTEGER: seeds, one = case.seeds, E.evaluate_map
    else: seeds, one = (case.seeds if case.seeds.dtype == np.float64 else occupancies(case.seeds)), E.evaluate_map_continuous
    weights = [np.ones(S, dtype=np.int64)] + ([] if rows is None else [E.check_weights(r) for r in np.asarray(rows)])
    bad = []
    for n, w in enumerate(weights):
        a, b = one(seeds, w, case.families), one(seeds, w, case.families, brute=True)
        if (a["informative"], a["reason"], a["region_cells"], a["bonds"]) != (b["informative"], b["reason"], b["region_cells"], b["bonds"]): bad.append(f"map {n}: the two searches were given different maps"); continue
        for name in case.families:
            if not a["informative"]: continue
            fa, fb = a["indices"][name], b["indices"][name]
            if fa["within"] != fb["within"]: bad.append(f"map {n}, {name}: pruned within={fa['within']}, unpruned within={fb['within']}")
            elif fa["within"] and (fa["level_index"], fa["delta"]) != (fb["level_index"], fb["delta"]): bad.append(f"map {n}, {name}: pruned ({fa['level_index']}, {fa['delta']}), unpruned ({fb['level_index']}, {fb['delta']})")
    return bad


def resample_regions(case: Case, entry: Optional[str] = None) -> Tuple[np.ndarray, List[List[int]]]:
    """A case's resample rows (its constructed ones, or the 1,000 of the declared stream for its key) and their
    grouping by the region each row actually computes through the entry's own estimator: a list of lists of row
    numbers, every row in exactly one, each list's rows giving one region cell for cell, in order of first row."""
    e = case.entries[0] if entry is None else entry
    if e not in case.entries: raise F9CorpusError(f"class {case.cls} does not go through the {e} entry")
    rows = E.resample_multiplicities(case.key) if case.multiplicities is None else np.asarray(case.multiplicities)
    if e == ENTRY_INTEGER: seeds, region = case.seeds, E.occupied_region
    else: seeds, region = (case.seeds if case.seeds.dtype == np.float64 else occupancies(case.seeds)), E.occupied_region_continuous
    groups: Dict[bytes, List[int]] = {}
    for k in range(rows.shape[0]):
        mask = region(seeds, E.check_weights(rows[k]))[0]
        groups.setdefault(np.packbits(mask).tobytes(), []).append(k)
    return rows, list(groups.values())


def search_coverage(case: Case, entry: Optional[str] = None) -> Dict[str, object]:
    """Class 20 on a case through one entry: the observed map and the first row of every distinct computed region
    of its resamples, pruned against unpruned (declaration 11). `rows` = `sum of the regions' row counts`."""
    e = case.entries[0] if entry is None else entry
    rows, groups = resample_regions(case, e)
    first = [g[0] for g in groups]
    bad = pruned_against_unpruned(case, rows[first], e)
    return {"class": case.cls, "sub": case.sub, "entry": e, "rows": int(rows.shape[0]), "constructed_rows": case.multiplicities is not None,
            "regions": [[g[0], len(g)] for g in groups], "maps_compared": 1 + len(first), "differences": bad, "kind": KIND}

