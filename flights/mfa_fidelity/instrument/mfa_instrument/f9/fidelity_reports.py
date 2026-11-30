"""mfa_instrument/f9/fidelity_reports.py — Flight 9 module M6, part 3: the fidelity summaries of Contract
F9 v0.7 §1.2′ (ii) and (iii) with their uncertainty (§5.7 row 4), as F9 Interpretation 002 fixes them
(`rulings/F9_INTERPRETATION_002_FIDELITY_SUMMARIES.md`), and the assembly of items (i) and (iv).

FIDELITY ONLY. Nothing here is scored, enters B or D, gates an endpoint, or changes a scored tolerance,
the estimator of §5.5, the resample count or any placed module. A poor comparison is published as such
(§1.2′). The module holds no master, runs no lattice dynamics, reads no run record and writes no file.
"Point n" below is a point of Interpretation 002.

`fidelity_level` IS ONE ARM, OBJECT AND LEVEL. From the level's 40 seed maps (integer tail counts, as the
evaluator takes them), the arm's context, the level, the object and the level's evaluator stream key:

  LOCAL m ON THE OBSERVED EDGE (§1.2′ (ii); Points 1 to 4). Realization, the fourteen arms other than T0.
    The region and edge are §5.5 steps 1 to 3 (the placed `evaluator.occupied_region` and
    `geometry.edge`). The INSIDE edge cells are the distinct cells of the region with at least one
    4-neighbour outside it; the OUTSIDE edge cells the distinct cells outside it with at least one
    4-neighbour inside. Each cell counts once; cells of every component are included.
    m is the placed `spectral.local_m` of the arm's raw index at the level's gain. Per side: the number
    of cells, the minimum, 0.25, 0.50 and 0.75 quantiles and maximum of m, the median minus 1, and the
    median minus κ̂_c,T0 as κ. κ̂_c,T0 is computed here by the placed `outcomes.persistence_record` from
    T0's skeleton-high survivor counts and is the same number on every draw (Point 3).
    These exist wherever the region has at least one bond, with a flag when step 4's minimums are not
    met (Point 4). The skeleton has none (Point 8: §1.2″ defines the observed edge in the realization).
  OCCUPANCY AGAINST THE CLOSURE (§1.2′ (iii); Point 5). e = p̄ − p*, with p̄ the UNSMOOTHED seed-mean
    occupancy (seed-summed counts ÷ (n_seeds · tail)) and p* the converged site-closure map for the same
    arm, level and object, computed here by the placed `closure.site_closure`. On the whole lattice, on
    the region and on its complement: bias (mean of e), RMSE (√ mean of e²) and M (max |e|), with the
    cell of the largest |e| for the observed map. The two regional cell counts are lattice fields and
    are reported when the closure is unavailable. T0 has the whole lattice only (§4.3).
  THE §5.5 RULE ON THE CLOSURE'S MAP (Point 6). Steps 1 to 4 on the one float map: its 3×3 periodic
    mean, the region {p̃* ≥ θ} with ties included, the edge, components and step-4 minimums; the number
    of cells with |p̃* − θ| ≤ 1e-9, which gates nothing and certifies nothing; and, when the closure map
    passes step 4, the placed fit to each registered family. Step 9 does not apply to it.
  THE TWO EDGES COMPARED (Point 7). When both maps pass step 4: S of §5.5 step 6 in full (the placed
    `joint_discrepancy` with no early exit), its two global terms, the terms of the resolved components
    of the observed maps, and the indicator S ≤ ε as a description.
  THE FITTED LEVELS (Point 7; item (iv); Point 10). Per index Y: the lattice map's point λ* (the point
    of the evaluation recomputed here), the closure's λ*, their difference when both exist, and the
    evaluator's compatible-draw range shifted by the closure's label. The level's evaluation is
    recomputed here by the placed `evaluate_level` on the level's key (see READING 2).

THE DRAWS (§5.7 row 4; Point 8). The 1,000 resamples of the 40 seed maps are the placed
`evaluator.resample_multiplicities(key)`: for a realization level the scored evaluation's stream
(`evaluator.arm_level_key`), for a skeleton level the stream M6 part 2 declared (its reading 3, placed at
de8d445): the arm-and-level key with the skeleton's object code appended. `level_key` builds both; the
skeleton key is written here and tested equal to part 2's `skeleton_level_key` (see NO IMPORT OF THE
OTHER REPORT MODULES). One draw matrix serves every summary of the level. On
each draw the seed-summed map is re-formed and, where a summary needs them, its region, edge and edge
cells; m, the closure map with its geometry and fit, and κ̂_c,T0 are fixed. This module's own summaries
make no contour-family fit on a draw; the fits of the recomputed evaluation are the placed evaluator's.
  Every numeric scalar that applies to the arm, object and level is assessed on all 1,000 draws,
  whether or not its observed value exists. Its record: the observed value (or its causes), the 1,000
  attempts, the number of draws on which it is defined, the causes of the others with their counts, and
  the 2.5 and 97.5 percentiles over the defined draws. No defined draw gives no percentiles.
  A scalar that needs a fixed dependency which is unavailable (the closure map, the closure's edge,
  κ̂_c,T0) is "not assessed on the draws" with the fixed causes, kept apart from "assessed on 1,000
  draws, defined on none".
  The ranges are conditional empirical ranges. They are not confidence intervals, not simultaneous
  bands, and the scored 950-of-1,000 rule is not an acceptance rule here.
  Not given a range: identifiers, causes, flags, the location of a maximum, component lists.

ASSEMBLY OF ITEMS (i) AND (iv) (Point 10; no new calculation). `threshold_fidelity_report` is the placed
`closure.threshold_fidelity` for each of the fifteen arms from survivor counts. `fitted_level_item`
restates one index's entry of a placed evaluation record with the separations Point 10 lists; it
restates what it is given and authenticates nothing.

READINGS AND BUILD DECLARATIONS THIS MODULE MAKES, each for Mike's ratification with the governance
record. 1 and 3 are decisions Mike took before the build (2026-11-24, "accept"); 2 and 8 are decisions he
took on L2's round-1 return (2026-11-24, "Accept"); the others are L1's build declarations inside the
bounds Interpretation 002 sets ("Left to that build's declarations").
  1. One module holds Points 1 to 9 and the assembly of Point 10.
  2. The level's evaluation is RECOMPUTED here: `evaluator.evaluate_level(counts, families, key)`, the
     placed function on the level's key (for a skeleton level this is the call M6 part 2's
     `skeleton_boundary` makes). No evaluation record is accepted. Round 1 of this module took a supplied
     record and checked it for internal consistency; L2 showed (D1) that a coherent record of other
     draws passes such checks, so they could not make a range the declared evaluator's. The cost is a
     second evaluation of each level beside the runner's scored one (seconds to minutes per level). The
     record carries each index's result, typed counts and compatible range, so a runner can compare
     them with its scored record; that comparison, and binding the maps to a run, are the runner's.
  3. On a map or draw whose region is empty or full, every edge-cell number, the count included, is
     unavailable with `no edge at theta` (Point 4: "has no edge cells and the summaries carry `no edge
     at θ`"). The count is not reported as zero. (Point 5's regional counts are different: there a zero
     is a defined count.)
  4. Quantiles. The spatial 0.25, 0.50, 0.75 quantiles use M6 part 1's rule (linear interpolation
     between order statistics: x[k] + (x[k+1] − x[k])·(r/4), k, r = divmod(j·(n − 1), 4)), written here
     as `quartiles` and tested equal to part 1's function. The 2.5 and 97.5 percentiles over n defined draws are
     x[k] + (x[k+1] − x[k])·(r/40) with k, r = divmod(j·(n − 1), 40), j = 1 and 39 (x[k] alone when
     r = 0). One defined draw gives that value for both.
  5. The cell of the largest |e| on a set is the first such cell in row-major order.
  6. The closure's 3×3 mean is the placed `evaluator.box_sum` of p* divided by 9.0; θ and the 1e-9 are
     compared as floats (θ = 200000/10^6).
  7. Point 4 is applied to each draw on its own: the edge-cell numbers are defined on every draw whose
     region has at least one bond; the number of those draws that do not meet step 4's minimums is
     reported.
  8. κ̂_c,T0 is computed from T0's skeleton-high survivor counts; no persistence record is accepted.
     Three states are kept apart (L2 round 1, D2; Point 9). (a) A complete panel with a threshold: the
     reference, with its profile, bracket and lower-unbracketed state. (b) A complete panel without one
     (criterion met nowhere; non-monotone profile): the scientific state `reference unavailable`, with
     the profile and its cause. (c) No counts, or a panel with a missing level: an APPARATUS failure
     (`missing required input`), with the missing levels listed. It is never coded as a scientific
     cause: the contrast then has no scientific cause from the reference, carries `apparatus_failure`,
     and the level's record is marked `complete: False` with the reason. Every other summary of the
     level is still computed. Malformed counts raise.
  9. The closure is computed here by the placed `closure.site_closure`; no closure record or map is
     accepted. Its record is carried in this module's record, so a runner need not compute it twice.
 10. Causes. The contract's are used unchanged: `no edge at theta`, `below the informative minimum`,
     `no eligible contour`, `comparator unavailable`, `reference unavailable`. Detail added here: `the
     region is empty` and `the complement is empty` (a regional statistic on an empty subset); the
     prefix `closure map: ` on a step-4 cause of the closure's map; `no registered contour within
     epsilon` and `no contour examined` from the placed fit; `not applicable` with its reason. Where
     several apply, all are kept, in a fixed order.
 11. The floats. Sums, means and maxima are numpy float64 reductions over the selected cells in
     row-major order. They are reproducible to rounding and are NOT claimed bit-equal across machines;
     the closure map itself is not (see `closure.py`). The region, the edges, the cell counts and S's
     distances are decided on integers as the placed evaluator decides them.

NO IMPORT OF THE OTHER REPORT MODULES. The placed tests of M6 parts 1 and 2 assert that no other file of
this package imports part 1's module or names part 2's. Their purpose is that no scored module depends
on a report; as written they bind every file. This module therefore imports neither: the quartile rule
(six lines) and the skeleton key (two lines) are written here, the two declarations' digests are
carried as literals, and this module's tests assert all four equal to the placed modules' own. Narrowing
those two placed tests to the scored modules is carried to their next touch; it is not done here, so
no placed byte changes.

WHAT THIS MODULE DOES NOT ESTABLISH. It does not know that the maps, the arm context, the families, the
survivor counts belong to the run, arm, object and level named: binding them
is the runner's, with the persisted encoding (a level's record is plain data with no arrays; the item (i)
report carries the placed persistence records, whose level keys are integers), the identified artifact
that persists local m (§2.8; this record names it by the SHA-256 of its serialized array), and the
completeness of §5.9. The record carries the identities it can compute: the seed maps as received, the
closure map, the raw index and the identity record, the stream key, and the declarations it was built
on. An omitted mandatory record prevents a claim of complete reporting; it is not a failure of B or D.
A malformed input raises: that is an apparatus failure (§7), never a scientific unavailable state.
"""
from __future__ import annotations

import hashlib
import math
from typing import Dict, List, Optional, Tuple

import numpy as np

from . import closure as CL
from . import config as C
from . import dynamics as D
from . import evaluator as E
from . import geometry as G
from . import outcomes as O
from . import spectral as SP
from . import streams as R
from . import terrain as T
from .config import F9ConfigError

KIND = "fidelity; never scored"
INTERPRETATION = "F9_INTERPRETATION_002_FIDELITY_SUMMARIES"
INTERPRETATION_SHA256 = "be9fae842c04e9088e47a0c398db78c88ab93bd208e4b7a5c13149cfb5f7636e"
OBJECTS = CL.CLOSURE_OBJECTS                                   # ("skeleton", "realization")
SKELETON_OBJECT_CODE = dict(R.OBJECT_CODES)["skeleton"]        # 1: appended to the arm-and-level key (M6 part 2, reading 3)
PART1_DECLARATION_SHA256 = "169a8d62bb568388729d88f7cd80c4750fbe7cdb7955a67285fea490607aa1d9"   # M6 part 1's declaration, as placed (tested equal)
PART2_DECLARATION_SHA256 = "a9227f81c1b088dfdcd86d625747b3b2c26323cf25c3092cbc4d4e6fe071e979"   # M6 part 2's declaration, as placed (tested equal)
QUARTILES = (1, 2, 3)                                          # quarters: 0.25, 0.50, 0.75
THETA = C.F9_THETA_MICRO / C.MICRO_UNITS                       # 0.2, for the closure's float map only
NEAR_THETA = 1e-9                                              # Point 6: a count beside the closure's region; gates nothing
PERCENTILES = (1, 39)                                          # 2.5 and 97.5 as fortieths
OCC_DENOMINATOR = C.F9_N_SEEDS * C.F9_TAIL_TICKS               # seed-summed counts ÷ this = the unsmoothed seed-mean occupancy
SIDES = ("inside", "outside")
M_FIELDS = ("cells", "min", "q25", "median", "q75", "max", "median_minus_1", "median_minus_kappa_c_t0")
SETS = ("whole", "region", "complement")
E_FIELDS = ("bias", "rmse", "max_abs")
S_FIELDS = ("S", "global_lattice", "global_closure")
CAUSE_EMPTY_REGION, CAUSE_EMPTY_COMPLEMENT = "the region is empty", "the complement is empty"
CLOSURE_PREFIX = "closure map: "
NOT_APPLICABLE = "not applicable"
NOT_ASSESSED = "not assessed on the draws"
MISSING_INPUT = "missing required input"                       # an apparatus failure (Point 9), never a scientific cause
CAUTION = ("the lattice map is a finite-tail mean and the closure a fixed point: their difference includes finite-time effects and is not an "
           "isolated stationary closure error (contract §1.2′ (iii))")
RANGE_NOTE = "conditional empirical ranges over the defined draws; not confidence intervals; not simultaneous bands; no acceptance rule"

FIDELITY_REPORTS_DECLARATION = (
    ("module", "f9.fidelity_reports"), ("version", C.F9_VERSION), ("contract", C.F9_CONTRACT_SHA256),
    ("interpretation", INTERPRETATION), ("interpretation_sha256", INTERPRETATION_SHA256),
    ("evaluator_declaration", E.EVALUATOR_DECLARATION_SHA256_LITERAL), ("closure_declaration", CL.CLOSURE_DECLARATION_SHA256_LITERAL),
    ("m6_part1_declaration", PART1_DECLARATION_SHA256), ("m6_part2_declaration", PART2_DECLARATION_SHA256),
    ("edge_cells", "inside: region cells with a 4-neighbour outside; outside: cells outside with a 4-neighbour inside; distinct, equal weight, every component"),
    ("m", "spectral.local_m(raw index, spectral.gain(level, g_spec))"),
    ("m_fields", M_FIELDS), ("m_availability", "every non-T0 realization level and draw whose region has at least one bond; under-resolved flagged"),
    ("no_edge", "every edge-cell number, the count included, unavailable with 'no edge at theta'"),
    ("t0_reference", "kappa_c of outcomes.persistence_record(T0 skeleton-high survivors) / 10^6; fixed across draws"),
    ("t0_reference_states", "threshold; complete panel without one = reference unavailable (scientific); no counts or a missing level = apparatus failure, record incomplete"),
    ("causes_kept", "every applicable cause; a missing closure label does not remove the evaluation's own draw state"),
    ("residual", "e = seed-summed counts / (n_seeds * tail) - closure map; bias = mean(e); rmse = sqrt(mean(e^2)); max_abs = max(|e|)"),
    ("sets", SETS), ("region_on_a_draw", "rebuilt from that draw's smoothed mean"), ("regional_counts", "lattice fields; reported when the closure is unavailable"),
    ("max_location", "first cell in row-major order; observed map only"),
    ("closure_geometry", "evaluator.box_sum(p*) / 9.0 >= theta as floats; geometry.edge; evaluator.step4; no step 9"),
    ("near_theta", repr(NEAR_THETA)), ("closure_fit", "evaluator.fit, only when the closure map passes step 4"),
    ("edge_comparison", "evaluator.joint_discrepancy(lattice, closure), no bound, when both maps pass step 4"), ("s_fields", S_FIELDS),
    ("fitted_level_difference", "lattice lambda* - closure lambda*, same index; range = the evaluation's compatible range shifted by the closure label"),
    ("evaluation", "recomputed here: evaluator.evaluate_level(counts, families, key); no evaluation record is accepted"),
    ("draws", "evaluator.resample_multiplicities(key): realization evaluator.arm_level_key; skeleton that key + (skeleton object code,), M6 part 2's stream"), ("skeleton_object_code", SKELETON_OBJECT_CODE),
    ("percentiles", "x[k] + (x[k+1] - x[k]) * (r/40); k, r = divmod(j*(n-1), 40); j = 1, 39"), ("spatial_quantiles", "x[k] + (x[k+1] - x[k]) * (r/4); k, r = divmod(j*(n-1), 4); j = 1, 2, 3"),
    ("blocked", NOT_ASSESSED), ("floats", "numpy float64 reductions in row-major order; not claimed bit-equal across machines"),
    ("coverage", (("realization non-T0", "Points 1 to 7"), ("skeleton non-T0", "Points 5 to 7"), ("T0.P either object", "Point 5, whole lattice"))),
    ("kind", KIND),
)
FIDELITY_REPORTS_DECLARATION_SHA256_LITERAL = "8fde44b9c8520abba078ce9e426ec8c89e28b3aaecd48cbd04ff4a9661847170"


class F9FidelityReportError(F9ConfigError):
    """An input outside a report's domain, or a declaration that differs from its frozen digest."""


def verify_fidelity_reports_declaration() -> str:
    C.verify_frozen_identity()
    if E.verify_evaluator_declaration() != E.EVALUATOR_DECLARATION_SHA256_LITERAL: raise F9FidelityReportError("the evaluator's declaration is not the placed one")
    CL.verify_closure_declaration(); O.verify_outcome_declaration(); R.verify_stream_declaration()
    digest = C.frozen_digest(FIDELITY_REPORTS_DECLARATION)
    if digest != FIDELITY_REPORTS_DECLARATION_SHA256_LITERAL: raise F9FidelityReportError("the fidelity-reports declaration differs from its frozen digest")
    if THETA != 0.2 or E.EPSILON != 2.0 or E.N_RESAMPLES != 1000 or OCC_DENOMINATOR != 40_000 or OBJECTS != ("skeleton", "realization") or SKELETON_OBJECT_CODE != 1:
        raise F9FidelityReportError("a registered resolution is not the one this module was declared for")
    return digest


# ======================= small pieces =======================
def edge_cells(mask: np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
    """The inside and outside edge cells of a region (Point 1), as boolean (L, L) arrays."""
    m = G._check_mask(mask)
    differs = (m != np.roll(m, 1, axis=0)) | (m != np.roll(m, -1, axis=0)) | (m != np.roll(m, 1, axis=1)) | (m != np.roll(m, -1, axis=1))
    return m & differs, ~m & differs


def quartiles(sorted_values: np.ndarray) -> List[float]:
    """The 0.25, 0.50 and 0.75 quantiles of a non-empty sorted array, by M6 part 1's rule (declaration 4)."""
    n = int(sorted_values.shape[0])
    if n == 0: raise F9FidelityReportError("no quantile of an empty set")
    out = []
    for j in QUARTILES:
        k, r = divmod(j * (n - 1), 4)
        lo = float(sorted_values[k])
        out.append(lo if r == 0 else lo + (float(sorted_values[k + 1]) - lo) * (r / 4))
    return out


def percentiles(values: np.ndarray) -> Optional[List[float]]:
    """The 2.5 and 97.5 percentiles of the defined draws' values, by the rule of declaration 4; None for no values."""
    x = np.sort(np.asarray(values, dtype=np.float64))
    n = int(x.shape[0])
    if n == 0: return None
    out = []
    for j in PERCENTILES:
        k, r = divmod(j * (n - 1), 40)
        lo = float(x[k])
        out.append(lo if r == 0 else lo + (float(x[k + 1]) - lo) * (r / 40))
    return out


def _m_numbers(m: np.ndarray, sel: np.ndarray, kappa_t0: Optional[float]) -> Dict[str, Optional[float]]:
    """Point 2 and 3 for one non-empty set of cells."""
    x = np.sort(m[sel])
    q = quartiles(x)
    return {"cells": int(x.shape[0]), "min": float(x[0]), "q25": q[0], "median": q[1], "q75": q[2], "max": float(x[-1]),
            "median_minus_1": q[1] - 1.0, "median_minus_kappa_c_t0": None if kappa_t0 is None else q[1] - kappa_t0}


def _e_numbers(e: np.ndarray, sel: Optional[np.ndarray]) -> Dict[str, float]:
    """Point 5 for one non-empty set of cells (None: the whole lattice)."""
    x = e.ravel() if sel is None else e[sel]
    return {"bias": float(np.mean(x)), "rmse": float(math.sqrt(float(np.mean(x * x)))), "max_abs": float(np.max(np.abs(x)))}


def _first_max(e: np.ndarray, sel: Optional[np.ndarray]) -> List[int]:
    a = np.abs(e) if sel is None else np.where(sel, np.abs(e), -1.0)
    return [int(k) for k in np.unravel_index(int(np.argmax(a)), a.shape)]       # argmax returns the first maximum in row-major order


def _map_cause(reason: Optional[str]) -> Optional[str]:
    if reason is None: return None
    return E.CAUSE_NO_EDGE if reason.startswith("no edge") else E.CAUSE_BELOW_MINIMUM


def _same(a, b) -> bool:
    """Equality of two records, type for type, numpy arrays included (nan equal to nan)."""
    if isinstance(a, np.ndarray) or isinstance(b, np.ndarray):
        return isinstance(a, np.ndarray) and isinstance(b, np.ndarray) and a.dtype == b.dtype and a.shape == b.shape and \
            (np.array_equal(a, b, equal_nan=True) if a.dtype.kind == "f" else np.array_equal(a, b))
    if type(a) is not type(b): return False
    if isinstance(a, dict): return list(a) == list(b) and all(_same(a[k], b[k]) for k in a)
    if isinstance(a, (list, tuple)): return len(a) == len(b) and all(_same(x, y) for x, y in zip(a, b))
    return a == b


class _Draws:
    """Per-draw values of named scalars: a value where defined, a cause where not. Every scalar is attempted exactly once
    on every draw: a second attempt on a draw raises, and a record is refused while any draw is unattempted."""

    def __init__(self):
        self.values: Dict[str, np.ndarray] = {}
        self.defined: Dict[str, np.ndarray] = {}
        self.attempted: Dict[str, np.ndarray] = {}
        self.causes: Dict[str, Dict[str, int]] = {}

    def start(self, name: str) -> None:
        if name in self.values: raise F9FidelityReportError(f"{name}: started twice")
        self.values[name] = np.zeros(E.N_RESAMPLES, dtype=np.float64); self.defined[name] = np.zeros(E.N_RESAMPLES, dtype=bool)
        self.attempted[name] = np.zeros(E.N_RESAMPLES, dtype=bool); self.causes[name] = {}

    def _attempt(self, name: str, r: int) -> None:
        if type(r) is not int or not 0 <= r < E.N_RESAMPLES: raise F9FidelityReportError(f"{name}: not a draw index: {r!r}")
        if self.attempted[name][r]: raise F9FidelityReportError(f"{name}: draw {r} attempted twice")
        self.attempted[name][r] = True

    def put(self, name: str, r: int, value) -> None:
        v = float(value)
        if not math.isfinite(v): raise F9FidelityReportError(f"{name}: a draw's value is not finite")
        self._attempt(name, r)
        self.values[name][r] = v; self.defined[name][r] = True

    def miss(self, name: str, r: int, cause: str) -> None:
        self._attempt(name, r)
        self.causes[name][cause] = self.causes[name].get(cause, 0) + 1

    def record(self, name: str) -> Dict[str, object]:
        d = self.defined[name]; n = int(d.sum()); c = dict(sorted(self.causes[name].items()))
        if not bool(self.attempted[name].all()) or n + sum(c.values()) != E.N_RESAMPLES: raise F9FidelityReportError(f"{name}: the draws are not all accounted for")
        p = percentiles(self.values[name][d])
        return {"assessed": True, "attempts": E.N_RESAMPLES, "defined": n, "undefined_causes": c,
                "p2_5": None if p is None else p[0], "p97_5": None if p is None else p[1]}


def _scalar(observed, observed_causes: List[str], draws: Dict[str, object], apparatus_failure: Optional[str] = None) -> Dict[str, object]:
    """One scalar's record. A value, or its scientific causes, and not both; an apparatus failure is neither and is
    carried in its own field."""
    if apparatus_failure is None and (observed is None) == (not observed_causes): raise F9FidelityReportError("an observed value is given, or its causes are, and not both")
    if apparatus_failure is not None and observed is not None: raise F9FidelityReportError("a value beside an apparatus failure")
    out = {"observed": observed, "observed_causes": list(observed_causes), "draws": draws}
    if apparatus_failure is not None: out["apparatus_failure"] = apparatus_failure
    return out


def _blocked(causes: List[str], apparatus_failure: Optional[str] = None) -> Dict[str, object]:
    out = {"assessed": False, "status": NOT_ASSESSED, "causes": list(causes)}
    if apparatus_failure is not None: out["apparatus_failure"] = apparatus_failure
    return out


# ======================= the closure's map under §5.5 (Point 6) =======================
def closure_geometry(p_star: np.ndarray) -> Dict[str, object]:
    """Steps 1 to 4 on the closure's float map. Returns the plain record and, under "_mask" and "_edge", the region
    and its edge for the caller."""
    p = np.asarray(p_star)
    if p.dtype != np.float64 or p.shape != (C.F9_GRID, C.F9_GRID) or not np.all(np.isfinite(p)) or float(p.min()) < 0.0 or float(p.max()) > 1.0:
        raise F9FidelityReportError("a closure map is a float64 (L, L) array of probabilities")
    smooth = E.box_sum(p) / 9.0
    mask = smooth >= THETA
    e = G.edge(mask)
    reason = E.step4(mask, e)
    return {"region_cells": int(mask.sum()), "bonds": e.n_bonds, "component_sizes": [int(k) for k in e.component_sizes()],
            "informative": reason is None, "reason": reason, "cause": None if reason is None else CLOSURE_PREFIX + _map_cause(reason),
            "cells_within_1e-9_of_theta": int((np.abs(smooth - THETA) <= NEAR_THETA).sum()),
            "near_theta_note": "gates nothing and certifies nothing: the solver's stop is a change of one iteration, not a distance to the fixed point",
            "step9": "does not apply: one map, no seeds", "_mask": mask, "_edge": e}


def _fit_entry(f: Dict[str, object], fam: E.IndexFamily) -> Dict[str, object]:
    """One index's entry from a placed fit record, with λ* only when the fit is within ε."""
    out: Dict[str, object] = {"status": f["status"], "family_size": f["family_size"]}
    if f.get("within"):
        out.update(available=True, causes=[], lambda_star=float(fam.label(f["level_index"])), level_index=int(f["level_index"]), level=float(f["level"]), delta=float(f["delta"]))
    else:
        out.update(available=False, causes=[E.CAUSE_NO_CONTOUR if f["family_size"] == 0 else f["status"]], lambda_star=None)
        if "least_S_examined" in f:
            out.update(least_S_examined=float(f["least_S_examined"]), least_S_level_index=int(f["level_index"]),
                       least_S_note="least S among the contours examined; descriptive; need not be the family minimum; not lambda*")
    return out


# ======================= item (iv), assembled (Point 10) =======================
def fitted_level_item(point_entry: Optional[Dict[str, object]], index_entry: Dict[str, object]) -> Dict[str, object]:
    """Item (iv) for one index from a placed evaluation record: `point_entry` = record["point"]["indices"][Y] (None when
    the observed map is not informative), `index_entry` = record["indices"][Y]. No new calculation."""
    if not isinstance(index_entry, dict) or "result" not in index_entry or "resampled" not in index_entry:
        raise F9FidelityReportError("not an index entry of an evaluation record")
    out: Dict[str, object] = {"result": index_entry["result"], "cause": index_entry.get("cause"),
                              "result_note": "the scored status is shown beside the fidelity values and removes none of them"}
    if point_entry is None:
        out["point"] = {"lambda_star": None, "status": "the observed map is not informative"}
    else:
        if not isinstance(point_entry, dict) or "status" not in point_entry: raise F9FidelityReportError("not a point entry of an evaluation record")
        pt: Dict[str, object] = {"lambda_star": point_entry.get("lambda_star"), "status": point_entry["status"]}
        if point_entry.get("within"): pt["delta"] = float(point_entry["delta"])
        if "least_S_examined" in point_entry:
            pt.update(least_S_examined=float(point_entry["least_S_examined"]),
                      least_S_note="least S among the contours examined; descriptive; need not be the family minimum; not lambda*")
        out["point"] = pt
    if type(index_entry["resampled"]) is not bool: raise F9FidelityReportError("not an index entry of an evaluation record")
    if index_entry["resampled"] and any(k not in index_entry for k in ("n_C", "n_A", "n_I", "lambda_star_range")):
        raise F9FidelityReportError("a resampled index entry carries its typed counts and its range")
    if not index_entry["resampled"]:
        out["draws"] = {"resampled": False, "status": "not resampled", "cause": index_entry.get("cause"), "lambda_star_range": None, "compatible": None}
    else:
        rng = index_entry["lambda_star_range"]
        out["draws"] = {"resampled": True, "n_C": int(index_entry["n_C"]), "n_A": int(index_entry["n_A"]), "n_I": int(index_entry["n_I"]),
                        "compatible": int(index_entry["n_C"]),
                        "lambda_star_range": None if rng is None else [float(rng[0]), float(rng[1])],
                        "status": "no compatible resample" if rng is None else "range over the resamples with delta <= epsilon",
                        "range_note": "least to greatest over the compatible resamples; conditional on compatibility; not a confidence interval; not a percentile range"}
    return out


# ======================= one arm, object and level =======================
def level_key(master: int, terrain: str, composition: str, level_micro: int, obj: str) -> Tuple[int, ...]:
    """The evaluator stream key of an arm, object and level: the placed keys, and nothing else."""
    if obj == "realization": return E.arm_level_key(master, terrain, composition, level_micro)
    if obj == "skeleton":
        R.check_run_identity(master, terrain, composition, "skeleton", "all_active", level_micro, 0)
        return (master, dict(R.TERRAIN_CODES)[terrain], dict(R.COMPOSITION_CODES)[composition], level_micro, SKELETON_OBJECT_CODE)
    raise F9FidelityReportError(f"not a fidelity object: {obj!r}")


def fidelity_level(counts, arm: D.ArmContext, level_micro: int, obj: str, key, *, families: Optional[Dict[str, E.IndexFamily]] = None,
                   t0_survivors: Optional[Dict[int, Optional[int]]] = None) -> Dict[str, object]:
    """The fidelity summaries of one arm, object and level (module docstring).

    `families` are required for the fourteen arms other than T0 and must be None for T0 (no region, no edge item and
    no fit: §4.3). `t0_survivors` (T0's skeleton-high survivor counts by level) is a required input of a non-T0
    realization level: without it, or with a level missing, the record is made and marked incomplete (reading 8). It
    must be None for a skeleton level and for T0."""
    verify_fidelity_reports_declaration()
    counts = E.check_counts(counts)
    if not isinstance(arm, D.ArmContext) or (arm.terrain, arm.composition) not in C.F9_ARMS: raise F9FidelityReportError("not an arm context")
    if obj not in OBJECTS: raise F9FidelityReportError(f"not a fidelity object: {obj!r}")
    key = E.stream_key(key)
    if key != level_key(key[0], arm.terrain, arm.composition, level_micro, obj): raise F9FidelityReportError("the key is not this arm's, object's and level's")
    is_t0 = arm.terrain == "T0"
    edge_m = (not is_t0) and obj == "realization"                              # Points 1 to 4 apply
    if is_t0:
        if families is not None: raise F9FidelityReportError("T0 has no region, edge item or fit: no families")
    else:
        families = E._check_families(families)
        if list(families) != list(C.F9_COMPOSITIONS) or any(f.terrain != arm.terrain or f.composition != n for n, f in families.items()):
            raise F9FidelityReportError("families are this terrain's two indices, P then H")
    if t0_survivors is not None and not edge_m: raise F9FidelityReportError("T0's survivor counts are used for a non-T0 realization level only")

    ones = np.ones(C.F9_N_SEEDS, dtype=np.int64)
    g = SP.gain(level_micro, arm.g_spec)
    closure = CL.site_closure(arm, level_micro, obj)
    p_star = closure["map"]
    closure_causes = [] if p_star is not None else [CL.CAUSE_UNAVAILABLE]
    total = np.tensordot(ones, counts, axes=(0, 0))
    p_bar = total / float(OCC_DENOMINATOR)
    draws = _Draws()
    mult = E.resample_multiplicities(key)
    out: Dict[str, object] = {
        "record": "F9FidelityLevel", "kind": KIND, "terrain": arm.terrain, "composition": arm.composition, "object": obj, "level_micro": level_micro,
        "g": g, "g_spec": arm.g_spec, "index_sha256": arm.index_sha256, "identity_record_sha256": arm.identity_record_sha256,
        "stream_key": list(key), "stream_role": E.EVALUATOR_STREAM_ROLE, "n_resamples": E.N_RESAMPLES,
        "theta_micro": C.F9_THETA_MICRO, "epsilon_cells": E.EPSILON, "component_min_bonds": C.F9_COMPONENT_MIN_BONDS,
        "interpretation": INTERPRETATION, "interpretation_sha256": INTERPRETATION_SHA256, "caution": CAUTION, "range_note": RANGE_NOTE,
        "counts_sha256": hashlib.sha256(np.ascontiguousarray(counts).tobytes()).hexdigest(),
        "counts_identity_note": "SHA-256 of the 40 seed maps as int64 in C order, as this module received them; binding them to runs is the runner's",
        "bindings": {"contract": C.F9_CONTRACT_SHA256, "evaluator_declaration": E.EVALUATOR_DECLARATION_SHA256_LITERAL,
                     "closure_declaration": CL.CLOSURE_DECLARATION_SHA256_LITERAL, "m6_part1_declaration": PART1_DECLARATION_SHA256,
                     "m6_part2_declaration": PART2_DECLARATION_SHA256, "fields": {"m": list(M_FIELDS), "e": list(E_FIELDS), "S": list(S_FIELDS), "sets": list(SETS)}},
        "closure": {"record": closure["record"]},
    }

    # ---- observed geometry of the lattice map, the closure's geometry and fit, and the observed fitted levels
    mask = lat_edge = lat_reason = LT = CT = cg = None
    if not is_t0:
        mask, _B = E.occupied_region(counts, ones)
        lat_edge = G.edge(mask)
        lat_reason = E.step4(mask, lat_edge)
        out["lattice"] = {"region_cells": int(mask.sum()), "bonds": lat_edge.n_bonds, "component_sizes": [int(k) for k in lat_edge.component_sizes()],
                          "informative": lat_reason is None, "reason": lat_reason, "cause": _map_cause(lat_reason),
                          "under_resolved": bool(lat_edge.n_bonds > 0 and lat_reason is not None)}
        evaluation = E.evaluate_level(counts, families, key)                  # reading 2: recomputed, never accepted
        point = evaluation["point"]
        if (point["region_cells"], point["bonds"], point["informative"]) != (out["lattice"]["region_cells"], lat_edge.n_bonds, lat_reason is None):
            raise F9FidelityReportError("the evaluation's point is not this module's observed map")
        if lat_reason is None: LT = E._Traced(lat_edge)
        fits: Dict[str, Dict[str, object]] = {}
        if p_star is None:
            out["closure"].update(geometry=None, causes=[CL.CAUSE_UNAVAILABLE])
            for name, fam in families.items():                              # every applicable cause: an empty family is known without the map
                fits[name] = {"available": False, "causes": ([E.CAUSE_NO_CONTOUR] if len(fam) == 0 else []) + [CL.CAUSE_UNAVAILABLE], "lambda_star": None}
        else:
            cg = closure_geometry(p_star)
            out["closure"].update(geometry={k: v for k, v in cg.items() if not k.startswith("_")}, causes=[])
            if cg["informative"]: CT = E._Traced(cg["_edge"])
            done: Dict[int, Dict[str, object]] = {}
            for name, fam in families.items():
                causes = ([E.CAUSE_NO_CONTOUR] if len(fam) == 0 else []) + ([cg["cause"]] if not cg["informative"] else [])
                if causes:
                    fits[name] = {"available": False, "causes": causes, "lambda_star": None}
                else:
                    if fam.contours_id not in done: done[fam.contours_id] = E.fit(CT, fam)
                    fits[name] = _fit_entry(done[fam.contours_id], fam)
        out["closure"]["fit"] = fits
        levels: Dict[str, object] = {}
        for name, fam in families.items():
            pe = point["indices"].get(name)
            ent = evaluation["indices"][name]
            item = fitted_level_item(pe, ent)
            lam_lat = None if pe is None or not pe.get("within") else float(pe["lambda_star"])
            lam_clo = fits[name]["lambda_star"]
            lat_causes = [] if lam_lat is not None else ([E.CAUSE_NO_CONTOUR] if len(fam) == 0 else []) + \
                ([_map_cause(lat_reason)] if lat_reason is not None else ([] if len(fam) == 0 else [pe["status"]]))
            d_causes = lat_causes + [c for c in fits[name]["causes"] if c not in lat_causes]
            diff = {"observed": None if d_causes else lam_lat - lam_clo, "observed_causes": d_causes}
            rng = item["draws"].get("lambda_star_range")
            draw_causes = [] if rng is not None else [item["draws"]["status"]] + ([item["draws"]["cause"]] if item["draws"].get("cause") else [])
            r_causes = list(fits[name]["causes"]) + [c for c in draw_causes if c not in fits[name]["causes"]]      # the closure's and the evaluation's own, together
            if r_causes:
                diff["range"] = {"available": False, "causes": r_causes}
            else:
                diff["range"] = {"available": True, "causes": [], "low": rng[0] - lam_clo, "high": rng[1] - lam_clo, "compatible": item["draws"]["compatible"],
                                 "note": "the evaluator's compatible-draw range shifted by the closure's label; never a percentile range"}
            levels[name] = {"lattice": item, "lattice_lambda_star": lam_lat, "lattice_causes": lat_causes,
                            "closure_lambda_star": lam_clo, "closure_causes": list(fits[name]["causes"]), "difference": diff}
        out["fitted_levels"] = levels
    else:
        na = {"status": NOT_APPLICABLE, "why": "T0's spatial edge is never compared with anything (contract §4.3)"}
        out.update(lattice=dict(na), edge_cells=dict(na), edges=dict(na), fitted_levels=dict(na))
        out["closure"].update(geometry=dict(na) if p_star is not None else None, causes=closure_causes, fit=dict(na))

    # ---- which scalars are assessed on the draws, and which are blocked by a fixed dependency
    m = kappa_t0 = t0_failure = None
    incomplete: List[str] = []
    t0_block: Dict[str, object] = {}
    if edge_m:
        m = SP.local_m(arm.lam, g)
        t0_block = {"available": False, "state": None, "cause": None, "reference_cause": None, "apparatus_failure": None, "missing_levels": None,
                    "kappa_c_micro": None, "kappa_c": None, "profile": None, "bracket_micro": None, "lower_unbracketed": None}
        ref = None if t0_survivors is None else O.persistence_record(t0_survivors)       # malformed counts raise here
        if ref is None or ref["kind"] is not None:                             # (c) an apparatus failure: a required input is missing
            missing = list(C.F9_LEVELS_MICRO) if ref is None else list(ref["missing_levels"])
            t0_failure = MISSING_INPUT + ": T0 skeleton-high survivor counts" + (" (not supplied)" if ref is None else f" ({len(missing)} of {len(C.F9_LEVELS_MICRO)} levels missing)")
            t0_block.update(state="apparatus failure", apparatus_failure=t0_failure, missing_levels=missing, reference_cause=None if ref is None else ref["cause"])
            incomplete.append(t0_failure)
        elif ref["kappa_c_micro"] is None:                                     # (b) a complete panel without a threshold: scientific
            t0_block.update(state="scientific unavailable", cause=CL.CAUSE_REFERENCE, reference_cause=ref["kappa_c_cause"], profile=ref["profile"], missing_levels=[])
        else:                                                                  # (a) the reference
            kappa_t0 = ref["kappa_c_micro"] / C.MICRO_UNITS
            t0_block.update(available=True, state="available", kappa_c_micro=ref["kappa_c_micro"], kappa_c=kappa_t0, profile=ref["profile"], missing_levels=[],
                            bracket_micro=ref["bracket_micro"], lower_unbracketed=ref["bracket_micro"] is None,
                            note="T0's recorded skeleton-high threshold, held fixed across the draws: the contrast's range includes none of the reference's own uncertainty, which is §5.4's")
        for side in SIDES:
            for f in M_FIELDS:
                if f != "median_minus_kappa_c_t0" or kappa_t0 is not None: draws.start(f"m.{side}.{f}")
    sets = ("whole",) if is_t0 else SETS
    if p_star is not None:
        for u in sets:
            for f in E_FIELDS: draws.start(f"e.{u}.{f}")
    if not is_t0:
        draws.start("n.region"); draws.start("n.complement")
        s_block = closure_causes + ([cg["cause"]] if cg is not None and not cg["informative"] else [])
        if not s_block:
            for f in S_FIELDS: draws.start(f"S.{f}")
    under_resolved_draws = 0

    # ---- the draws
    for r in range(E.N_RESAMPLES):
        w = mult[r]
        tot = np.tensordot(w, counts, axes=(0, 0))
        e_map = None if p_star is None else tot / float(OCC_DENOMINATOR) - p_star
        if e_map is not None:
            for f, v in _e_numbers(e_map, None).items(): draws.put(f"e.whole.{f}", r, v)
        if is_t0: continue
        mk, _B = E.occupied_region(counts, w)
        n_in = int(mk.sum())
        draws.put("n.region", r, n_in); draws.put("n.complement", r, C.F9_N_CELLS - n_in)
        if e_map is not None:
            for u, sel, n_u, cause in (("region", mk, n_in, CAUSE_EMPTY_REGION), ("complement", ~mk, C.F9_N_CELLS - n_in, CAUSE_EMPTY_COMPLEMENT)):
                if n_u == 0:
                    for f in E_FIELDS: draws.miss(f"e.{u}.{f}", r, cause)
                else:
                    for f, v in _e_numbers(e_map, sel).items(): draws.put(f"e.{u}.{f}", r, v)
        has_edge = 0 < n_in < C.F9_N_CELLS
        reason = None; ed = None
        if has_edge and (edge_m or not s_block):
            ed = G.edge(mk); reason = E.step4(mk, ed)
        if edge_m:
            if not has_edge:
                for side in SIDES:
                    for f in M_FIELDS:
                        if f"m.{side}.{f}" in draws.values: draws.miss(f"m.{side}.{f}", r, E.CAUSE_NO_EDGE)
            else:
                under_resolved_draws += reason is not None
                for side, sel in zip(SIDES, edge_cells(mk)):
                    for f, v in _m_numbers(m, sel, kappa_t0).items():
                        if v is not None: draws.put(f"m.{side}.{f}", r, v)
        if not s_block:
            cause = E.CAUSE_NO_EDGE if not has_edge else _map_cause(reason)
            if cause is not None:
                for f in S_FIELDS: draws.miss(f"S.{f}", r, cause)
            else:
                s = E.joint_discrepancy(E._Traced(ed), CT)
                draws.put("S.S", r, s["S"]); draws.put("S.global_lattice", r, s["global_E"]); draws.put("S.global_closure", r, s["global_C"])

    # ---- observed values beside the draws
    if edge_m:
        ec: Dict[str, object] = {"reference_t0": t0_block, "under_resolved": out["lattice"]["under_resolved"], "draws_under_resolved": int(under_resolved_draws),
                                 "note": "spatial summaries across cells; m_i = 1 is a local homogeneous benchmark; neither contrast is a pointwise prediction (§1.2′ (ii))",
                                 "local_m_sha256": hashlib.sha256(T.serialize(m)).hexdigest(), "local_m_min": float(m.min()), "local_m_max": float(m.max())}
        has_edge = lat_edge.n_bonds > 0
        cells = edge_cells(mask) if has_edge else (None, None)
        for side, sel in zip(SIDES, cells):
            obs = _m_numbers(m, sel, kappa_t0) if has_edge else None
            block: Dict[str, object] = {}
            for f in M_FIELDS:
                causes = [] if has_edge else [E.CAUSE_NO_EDGE]
                if f == "median_minus_kappa_c_t0" and kappa_t0 is None:
                    fixed = [] if t0_failure is not None else [CL.CAUSE_REFERENCE]   # an apparatus failure is not a scientific cause
                    block[f] = _scalar(None, fixed + causes, _blocked(fixed, t0_failure), t0_failure)
                else:
                    block[f] = _scalar(None if causes else obs[f], causes, draws.record(f"m.{side}.{f}"))
            ec[side] = block
        out["edge_cells"] = ec
    elif not is_t0:
        out["edge_cells"] = {"status": NOT_APPLICABLE, "why": "the observed edge of §1.2′ (ii) is the realization's (contract §1.2″; Interpretation 002 Point 8)"}

    occ: Dict[str, object] = {"caution": CAUTION, "comparator_available": p_star is not None}
    e_obs = None if p_star is None else p_bar - p_star
    for u in sets:
        sel = None if u == "whole" else (mask if u == "region" else ~mask)
        n_u = C.F9_N_CELLS if sel is None else int(sel.sum())
        causes = list(closure_causes) + ([CAUSE_EMPTY_REGION if u == "region" else CAUSE_EMPTY_COMPLEMENT] if n_u == 0 else [])
        obs = None if causes else _e_numbers(e_obs, sel)
        block = {f: _scalar(None if causes else obs[f], causes, _blocked(closure_causes) if closure_causes else draws.record(f"e.{u}.{f}")) for f in E_FIELDS}
        block["max_abs_cell"] = None if causes else _first_max(e_obs, sel)
        occ[u] = block
    if not is_t0:
        n_in = int(mask.sum())
        occ["region_cells"] = _scalar(n_in, [], draws.record("n.region"))
        occ["complement_cells"] = _scalar(C.F9_N_CELLS - n_in, [], draws.record("n.complement"))
        occ["regional_counts_note"] = "fields of the lattice map alone; a count of zero is a defined count"
    else:
        occ["regional"] = {"status": NOT_APPLICABLE, "why": "T0 has no region (contract §4.3)"}
    out["occupancy"] = occ

    if not is_t0:
        obs_causes = list(s_block) + ([_map_cause(lat_reason)] if lat_reason is not None else [])
        edges: Dict[str, object] = {"note": "a fidelity comparison of two unoriented edges; takes no word of the scored vocabulary; says nothing about which side is occupied",
                                    "epsilon_cells": E.EPSILON}
        s_obs = None if obs_causes else E.joint_discrepancy(LT, CT)
        for f, k in zip(S_FIELDS, ("S", "global_E", "global_C")):
            edges[f] = _scalar(None if obs_causes else float(s_obs[k]), obs_causes, _blocked(s_block) if s_block else draws.record(f"S.{f}"))
        if s_obs is None:
            edges.update(within_epsilon=None, components_lattice=None, components_closure=None)
        else:
            edges.update(within_epsilon=bool(s_obs["S"] <= E.EPSILON),
                         components_lattice=[{"bonds": int(n), "q95_distance": float(v)} for n, v in s_obs["components_E"]],
                         components_closure=[{"bonds": int(n), "q95_distance": float(v)} for n, v in s_obs["components_C"]],
                         no_resolved_component_checked_on_lattice=bool(s_obs["no_resolved_component_checked_on_E"]),
                         no_resolved_component_checked_on_closure=bool(s_obs["no_resolved_component_checked_on_C"]),
                         components_note="resolved components of the observed maps only; components have no correspondence between draws and get no range")
        out["edges"] = edges
    out["complete"] = not incomplete
    out["incomplete_reasons"] = incomplete
    out["complete_note"] = "complete = every required input of this level's record was supplied; it says nothing of the panel's completeness (§5.9), which is the runner's"
    out["declaration_sha256"] = FIDELITY_REPORTS_DECLARATION_SHA256_LITERAL
    return out


# ======================= item (i), assembled (Point 10) =======================
def threshold_fidelity_report(survivors_by_arm: Dict[str, Optional[Dict[int, Optional[int]]]], g_spec_by_arm: Dict[str, float]) -> Dict[str, object]:
    """§1.2′ (i) for the panel: the placed `closure.threshold_fidelity` for each of the fifteen arms, with T0.P's
    counts and gain as the reference. `survivors_by_arm["TA.P"][κ micro]` = survivors of the arm's 40 skeleton-high
    runs at that level; `g_spec_by_arm["TA.P"]` = the arm's g_spec. An arm that is absent or None is listed as missing."""
    verify_fidelity_reports_declaration()
    names = [f"{t}.{c}" for t, c in C.F9_ARMS]
    for d in (survivors_by_arm, g_spec_by_arm):
        if not isinstance(d, dict) or any(type(k) is not str or k not in names for k in d):
            raise F9FidelityReportError("survivors and g_spec are keyed by the declared arms, 'terrain.composition'")
    t0 = names[0]
    ref_s, ref_g = survivors_by_arm.get(t0), g_spec_by_arm.get(t0)
    have_ref = ref_s is not None and ref_g is not None
    arms: Dict[str, object] = {}
    missing = []
    for (terrain, comp), n in zip(C.F9_ARMS, names):
        s, gs = survivors_by_arm.get(n), g_spec_by_arm.get(n)
        if s is None or gs is None:
            arms[n] = None; missing.append(n)
        else:
            arms[n] = CL.threshold_fidelity(terrain, comp, s, gs, ref_s if have_ref else None, ref_g if have_ref else None)
    incomplete = [n for n in names if arms[n] is not None and arms[n]["persistence"]["profile"] is None]
    return {"record": "F9ThresholdFidelityReport", "kind": KIND, "arms": arms, "missing_arms": missing, "arms_with_missing_levels": incomplete,
            "reference_arm": t0, "reference_supplied": have_ref, "complete": not missing and not incomplete,
            "note": "the uncertainty of κ̂_c is §5.4's panel-and-grid description; a descriptive suffix of a non-monotone profile is not a threshold",
            "declaration_sha256": FIDELITY_REPORTS_DECLARATION_SHA256_LITERAL}
