"""mfa_instrument.f10.config — the frozen declarations of Contract F10 v0.2 (Flight 10, the indicator test).

Every setting of contract §§2–7 is a literal in this file. The literals are assembled into the one
specification of the whole test, `F10DependenceSpec` v1 (§8.3, reading R10), whose identity is the
SHA-256 of its canonical JSON. The declaration digest binds that identity to the instrument version
string, the frozen contract, its freeze record and the three imported source identities of §0.
A changed literal changes a digest, and `verify_frozen_identity()` refuses.

Three floats are not literals, because they pass through libm: q, and the two analytical floors
η_ind(p). Their expressions are functions here (§5.2: the expressions govern, and the canonical
machine's float64 values are of record). The specification carries the expressions as text.

Module M1 of four (§9). Nothing in this file draws a random number, builds a generator or advances a
lattice. It imports nothing from e1, f8 or f9.
"""
from __future__ import annotations

import dataclasses
import hashlib
import json
import math
from typing import Dict, Tuple

# ---------------------------------------------------------------------------------------------------
# Identities (§0, §8.3, freeze record §1)
# ---------------------------------------------------------------------------------------------------
F10_VERSION = "f10_dependence_v1"                                                              # §8.3 [RULED 10 Dec, P1]
F10_SPEC_TYPE = "F10DependenceSpec"                                                            # §8.3 [A2 §6]
F10_SPEC_VERSION = 1
F10_RECORD_TYPE = "F10DependenceRecord"                                                        # §8.3 [A2 §6]; written by M4
F10_RECORD_VERSION = 1
F10_CONTRACT_SHA256 = "b544fe8d64aa2cca21b8f12f81156295f1459b41a420280cf3fd8ea8e3764f14"      # FLIGHT_10_CONTRACT_v0_2.md, frozen
F10_FREEZE_RECORD_SHA256 = "b7f99a8fb055a8fa10b3007040e8bae13b41c7eef26d8bac14e0489fab15521f" # FLIGHT_10_FREEZE_RECORD.md
# §0 and §12.1: LF-normalised SHA-256 of the three files the imported step's computation reaches. Paths under instrument/.
F10_IMPORTED_SOURCE_SHA256: Tuple[Tuple[str, str, str], ...] = (
    ("S2", "mfa_instrument/f9/dynamics.py", "34bc6843c9a354746a2cccd4f32c7422456aff9acc17b1cb6df1b48a21d1f82e"),
    ("S3", "mfa_instrument/f9/config.py", "5295fef5e21e8350a41d5a57d11f8589272714dc75a179a282043f989f6bf6bb"),
    ("S5", "mfa_instrument/dynamics.py", "483b8a378ebc6186c49f8627dd5897ef59312ed953b5a33f507cdf5eb12ae7a8"),
)

# ---------------------------------------------------------------------------------------------------
# §2 The three measurements
# ---------------------------------------------------------------------------------------------------
F10_LAGS: Tuple[int, ...] = (1, 4, 16)                                # exactly these, equal weight in D3
F10_SCORE_NAMES: Tuple[str, ...] = ("D1", "D2", "D2a", "L_1", "L_4", "L_16", "D3")            # "the seven values"
F10_ACCUMULATOR_NAMES: Tuple[str, ...] = ("acc_D1", "acc_D2", "acc_L1", "acc_L4", "acc_L16")  # §3.3
F10_EDGE_RULE = "each unordered pair of distinct Moore neighbours once; periodic boundaries; no self-pair"
F10_REFERENCE = "independence between whole cell histories; shuffling single ticks is not the reference; signed estimates kept; nothing clipped at zero"
F10_TEMPORAL_RULE = ("arithmetic average of instantaneous products; overlapping time pairs included; no wrap from end to beginning; "
                     "no active-at-any-tick windows")
F10_LAG_WEIGHTS = "equal"
F10_D2A_ROLE = "D2a = D2 / [N*(N - 1)], the all-pairs mean covariance, reported solely as a comparison scale"

# ---------------------------------------------------------------------------------------------------
# §3 Estimator, uncertainty, unavailable and invalid cases
# ---------------------------------------------------------------------------------------------------
F10_ESTIMATOR_RULES: Tuple[Tuple[str, str], ...] = (
    ("difference", "Delta_i(t) = Xa_i(t) - Xb_i(t), formed in signed integers"),
    ("acc_D1", "sum over t and E of Delta_i(t)*Delta_j(t); D1 = acc_D1 / (2*T*|E|)"),
    ("acc_D2", "sum over t of [(sum_i Delta_i(t))^2 - sum_i Delta_i(t)^2]; D2 = acc_D2 / (2*T)"),
    ("D2a", "D2 / [N*(N - 1)]"),
    ("acc_L", "sum over t = 1..T-l and E of [Delta_i(t)*Delta_j(t+l) + Delta_j(t)*Delta_i(t+l)]; L_l = acc_Ll / (4*|E|*(T - l))"),
    ("D3", "(L_1 + L_4 + L_16) / 3 in float64, in that order"),
    ("score", "one float64 division of an integer by an integer; no range check of a per-pair score"),
)
F10_REPLICA_RULE = "one replication unit is two independent complete replicas a and b with identical settings and independent initialization and dynamics streams"   # §3.1
F10_N_PAIRS = 24                                                      # §3.4 independent replica pairs per mean
F10_REPLICATE_RULE = "the replicates are the 24 pair scores; cells and ticks are not replicates"
F10_CRITICAL_VALUE_RULE = "the instrument uses the three literals; it calls no library quantile at run time"
F10_T_DOF = 23
F10_T_ORDINARY = 2.068657610419                                       # t(23, .975): qualification and reported quantities
F10_T_ORDERING = 2.709720420119                                       # t(23, 1 - .05/8): the four D1 contrasts (§5.5)
F10_T_MATCH = 3.103996963141                                          # t(23, 1 - .05/20): the ten match quantities (§5.4)
F10_CRITICAL_VALUES: Tuple[Tuple[str, str, float], ...] = (
    ("ordinary", "t(23, .975)", F10_T_ORDINARY),
    ("ordering", "t(23, 1 - .05/8)", F10_T_ORDERING),
    ("match", "t(23, 1 - .05/20)", F10_T_MATCH),
)
F10_INTERVAL_RULE = "m +- t*s/sqrt(24); s the sample standard deviation with divisor 23"
F10_BAND_RULES: Tuple[Tuple[str, str], ...] = (                       # reading R3
    ("wholly_inside", "lo <= m - h and m + h <= hi"),
    ("disjoint", "m + h < lo or m - h > hi"),
    ("exceeds_delta", "strict"),
    ("below_delta", "strict"),
)
F10_AVAILABILITY_RULES: Tuple[Tuple[str, str], ...] = (               # reading R2
    ("D1", "T >= 1 and a valid non-empty E"),
    ("D2", "T >= 1 and N >= 2"),
    ("D2a", "T >= 1 and N >= 2"),
    ("L_l", "T > l and a valid non-empty E"),
    ("D3", "all three lag components, so T > 16"),
)
F10_MISSING_RULE = "missing samples are never silently omitted"                                # §3.5
F10_VARIANCE_DENOMINATOR_RULE = "no empirical variance appears in a denominator"
F10_INVALID_RULE = "nonfinite or malformed input is invalid and is refused"
F10_INADEQUATE_EFFECT = "inadequate evidence, not a conclusive null; it prevents a stochastic qualification pass and a resolved lattice ordering"
F10_FAILED_CASES_RULE = "failed cases keep their records"
F10_INADEQUATE_RULE = ("s = 0 for any quantity a rule reads in a stochastic case, arm or contrast; or every sampled history of a "
                       "stochastic case or arm constant over cells and ticks")       # reading R5
F10_INADEQUATE_SCOPE: Tuple[Tuple[str, str], ...] = (
    ("qualification", "all six quantities of every case"),
    ("lattice", "the ten match quantities, the D1 scores of each arm and the four D1 contrasts"),
    ("reported_only", "flagged; does not change Row 2"),
)

# ---------------------------------------------------------------------------------------------------
# §4 Qualification against planted truth
# ---------------------------------------------------------------------------------------------------
F10_QUAL_GRID = 8                                                     # 8x8 periodic; N = 64; |E| = 256
F10_QUAL_T = 4096                                                     # states per history
F10_QUAL_QUANTITIES: Tuple[str, ...] = ("D1", "D2a", "L_1", "L_4", "L_16", "D3")              # §4.3; D2 is checked on the D2a scale
F10_QUAL_INTERVALS = 78                                               # 13 cases x 6 quantities
F10_QUAL_START = "each history started in its declared stationary law"
F10_QUAL_RULE = "each ordinary interval wholly inside the analytic answer +- the case tolerance; D2 is checked on the D2a scale"   # §4.3
F10_ROW1_RULES: Tuple[Tuple[str, str], ...] = (                       # §4.4, reading R4
    ("qualified", "every fixture and the recorder check returns its prescribed outcome, F5 unavailable values and F6 refusal included; "
                  "and all 78 stochastic intervals are available, valid and adequate and lie wholly inside their bands"),
    ("disagreement", "a fixture or the recorder check does not return its prescribed outcome, or at least one stochastic interval is disjoint from its band; "
                     "an inadequacy flag on such an interval is kept beside the disagreement"),
    ("unresolved", "neither of the above"),
)
# (case, construction, parameters, tolerance). Case numbers by reading R1. r_M is the planted persistence (reading R11).
F10_CASES: Tuple[Tuple[int, str, Tuple[Tuple[str, float], ...], float], ...] = (
    (1, "independent_markov", (("p", 0.25), ("r_M", 0.0)), 0.002),
    (2, "independent_markov", (("p", 0.25), ("r_M", 0.8)), 0.002),
    (3, "independent_markov", (("p", 0.5), ("r_M", 0.0)), 0.002),
    (4, "independent_markov", (("p", 0.5), ("r_M", 0.8)), 0.002),
    (5, "shared_iid_mixture", (("p", 0.25), ("theta", 0.5)), 0.005),
    (6, "shared_iid_mixture", (("p", 0.25), ("theta", 1.0)), 0.005),
    (7, "shared_iid_mixture", (("p", 0.5), ("theta", 0.5)), 0.005),
    (8, "shared_iid_mixture", (("p", 0.5), ("theta", 1.0)), 0.005),
    (9, "shared_markov", (("p", 0.25), ("r_M", 0.8)), 0.01),
    (10, "shared_markov", (("p", 0.5), ("r_M", 0.8)), 0.01),
    (11, "local_pairs_shared", (), 0.002),
    (12, "distant_pairs_shared", (), 0.002),
    (13, "local_pairs_complementary", (), 0.002),
)
F10_QUAL_INCOMPLETE_RULE = "disagreement and unresolved both leave qualification incomplete"            # §4.4
F10_QUAL_FIXED_RULE = "the cases, their tolerances and their repetitions are not changed after any result exists"   # §4.1
F10_CONSTRUCTION_RULES: Tuple[Tuple[str, str], ...] = (              # §4.2
    ("markov", "P(0->1) = p*(1 - r_M); P(1->0) = (1 - p)*(1 - r_M); r_M = 0 is iid"),
    ("mixture", "each tick independently: B ~ Bernoulli(theta), Z ~ Bernoulli(p), Y_i ~ Bernoulli(p) independent over cells; X_i = B*Z + (1 - B)*Y_i"),
    ("local_pairs", "columns 2k and 2k + 1 within each row"),
    ("distant_pairs", "row m to row m + 4, m = 0..3, at the same column"),
    ("pair_signals", "independent fair iid signals, one per pair; complementary local pairs carry Z and 1 - Z"),
)
F10_ROW1_VALUES: Tuple[str, ...] = ("qualified", "disagreement", "unresolved")                # §1.6, §4.4
# §4.5 deterministic fixtures: 8x8, t = 0..T-1, cell (m, n). (name, ticks, histories, required)
F10_FIXTURE_TOL = 1e-12
F10_FIXTURES: Tuple[Tuple[str, int, str, str], ...] = (
    ("F1", 64, "both replicas all zero", "all seven values exactly 0"),
    ("F2", 64, "both replicas all one", "all seven values exactly 0"),
    ("F3", 64, "Xa = 1{(t + 3m + 5n) mod 7 < 3}; Xb = 1{(2t + m + 4n) mod 11 < 5}",
     "direct sums and the recorder agree within 1e-12; acc_D2 equals twice the direct sum over all unordered pairs, exactly"),
    ("F4", 64, "Xa = 1{t mod 3 in {0, 1}}; Xb = 1 - Xa at every cell", "L_1 = L_4 = L_16 = D3 = -1/6 within 1e-12"),
    ("F5", 16, "the first 16 ticks of F3", "L_16 and D3 unavailable; the other five values returned"),
    ("F6", 64, "replicas of shapes 7x8 and 8x8", "invalid input, refused"),
)
# §4.6 recorder on and off: two fixed short trajectories of the placed step. (case, eta, g)
F10_RECORDER_CHECK_GRID = 8
F10_RECORDER_CHECK_ADVANCES = 64
F10_RECORDER_CHECK_START_P = 0.25
F10_RECORDER_CHECK_CASES: Tuple[Tuple[int, float, float], ...] = ((0, 0.02, 0.0), (1, 0.02, 0.2))
F10_RECORDER_CHECK_REQUIRED = "identical states at every tick and identical final generator states"
F10_RECORDER_CHECK_KEY_RULE = "each trajectory's key is used only for its own on and off replay; the toggle never enters the key"

# ---------------------------------------------------------------------------------------------------
# §5 The lattice application
# ---------------------------------------------------------------------------------------------------
F10_GRID = 32                                                         # 32x32 periodic Moore lattice; N = 1024; |E| = 4096
F10_GEOMETRY = "32x32 periodic Moore lattice"                                                  # §5.1
F10_BASES: Tuple[Tuple[str, float], ...] = (("v", 1.0), ("u", 1.0), ("r", 1.0))               # §5.1: conditions fixed and uniform
F10_LAMBDA = 1.0                                                      # v = u = r = 1, so lambda_i = 1 throughout
F10_CONDITIONS_RULE = "conditions fixed and uniform: v = u = r = 1, so lambda_i = 1 throughout"
F10_Q_OPERATOR = "off"                                                # §5.1: Q off
F10_MU = 0.2                                                          # deactivation rate (the Overview's lapse rate; not the Overview's mu(rho))
F10_DT = 1
F10_GAINS: Tuple[float, ...] = (0.0, 0.1, 0.2)                        # literal gains by gain_id
F10_GAIN_RULE = "literal gains g; no spectral gain normalization"                             # §5.1
F10_TARGETS: Tuple[float, ...] = (0.25, 0.5)                          # target activities by target_id
F10_ADVANCES = 5120
F10_DISCARD = 1024                                                    # ticks 1..1024 discarded
F10_RETAIN_FIRST = 1025
F10_RETAIN_LAST = 5120                                                # T = 4096 retained states
F10_HALVES: Tuple[Tuple[int, int], ...] = ((1025, 3072), (3073, 5120))                         # §5.4 transient diagnostic
F10_INIT_RULE = "independent Bernoulli(p) cells in every trajectory; a cell is active where the uniform is below p"
F10_INIT_STATUS = "for g = 0 the chosen floor makes this start the stationary law; for coupled arms it is only a declared start"
F10_UNIFORM_RULE = "one full-grid uniform per advance, including through any zero-activity period"
F10_N_ARMS = 6                                                        # two targets by three gains
F10_EVALUATION_STREAM_RULE = "24 independent replica pairs per target and gain arm, on unused streams"
F10_LABEL_RULE = ("the comparison follows a path through both floor and gain; worlds are labelled by their actual floor and gain; "
                  "no event-cause share is inferred and no hazard-share recording is added")
F10_Q_RULE = "q = 1 - exp(-mu*dt)"                                                             # §5.2
F10_ETA_IND_RULE = "eta_ind(p) = -log(1 - q*p/(1 - p)), for p < 1/(1 + q)"
F10_FLOOR_OF_RECORD_RULE = "the expressions govern, not the rounded displays; the canonical machine's float64 values are of record"
F10_G0_FLOOR_RULE = "at g = 0 the floor is the analytical eta_ind(p); it needs no search"
F10_CANDIDATE_RULE = "eta_j = j*eta_ind(p)/8, j = 0..8"                                        # §5.3
F10_N_CANDIDATES = 9
F10_CANDIDATE_DIVISOR = 8
F10_CAL_TRAJECTORIES = 4                                              # per candidate
F10_CAL_COMBINATIONS: Tuple[Tuple[int, int], ...] = ((0, 1), (0, 2), (1, 1), (1, 2))           # (target_id, gain_id): the four coupled ones
F10_CAL_SELECTION_RULE = "minimise |tot_j - p*16777216| in exact integers; an exact tie goes to the lowest j; no refinement, interpolation or rerun"
F10_CAL_CELL_TICKS = 16777216                                         # 4 trajectories x 1024 cells x 4096 ticks (reading R6)
F10_CAL_TARGET_TOTALS: Tuple[int, ...] = (4194304, 8388608)
F10_CAL_FLAG = 0.03                                                   # descriptive flag only (reading R6)
F10_CAL_FLAG_RULE = ("flagged when the selected candidate's calibration mean is more than .03 from the target, strictly; the flag changes nothing: "
                     "the chosen candidate is evaluated anyway on the fixed unused streams")
F10_CAL_HORIZON_RULE = "four independent calibration trajectories per candidate, with the same initialization and time horizon as evaluation"
F10_CAL_KEPT_RULE = "all candidate means and the chosen floor are kept"
F10_CAL_NO_MATCH_RULE = "if no candidate appears to match, that is recorded as failure to match within this candidate set, not as proof that no floor could work"
F10_CAL_TERMINAL_RULE = "nine points and the fixed budget remain; a failed or unresolved match stays visible and is terminal"
F10_PAIR_CELL_TICKS = 8388608                                         # 2 copies x 1024 cells x 4096 ticks (reading R7)
F10_MATCH_BAND = 0.03                                                 # §5.4: all ten intervals wholly inside [-.03, +.03]
F10_MATCH_QUANTITIES = 10                                             # six target deviations and four adjacent-gain differences
F10_MATCH_VALUES: Tuple[str, ...] = ("matched", "failed", "unresolved")
F10_MATCH_RULES: Tuple[Tuple[str, str], ...] = (                      # §5.4, reading R7
    ("occupancy_score", "o_k = active cell-ticks of both copies over the retained segment / 8388608"),
    ("deviations", "o_k - p, one per arm: six"),
    ("differences", "o_k(g = .1) - o_k(g = 0) and o_k(g = .2) - o_k(g = .1) at each target, at the same replication index: four"),
    ("matched", "all ten intervals wholly inside [-.03, +.03]"),
    ("failed", "some interval is disjoint from that band"),
    ("unresolved", "otherwise"),
    ("effect", "a failed or unresolved match makes Row 2 cannot tell; it removes no trajectory"),
)
F10_HALVES_RULE = ("targets refer to expected activity over the fixed observation segment; first-half and second-half occupancy are reported as a "
                   "transient diagnostic; no claim of stationarity is made for coupled arms")                # §5.4
F10_DELTA = 0.001                                                     # §5.5 declared resolution, covariance units
F10_PRIMARY_QUESTION = "does the mean of D1 increase by more than delta at each adjacent gain change, at both targets"
F10_PRIMARY_FAMILY = "four contrasts; an approximate simultaneous 95% family under the Student approximation"
F10_CONTRASTS: Tuple[Tuple[int, int, int], ...] = ((0, 1, 0), (0, 2, 1), (1, 1, 0), (1, 2, 1))  # (target_id, gain_id, minus gain_id), same replication index
F10_CONTRAST_RULE = "D1(g) - D1(g - .1) at the same replication index; mean and Student interval from the 24 differences"   # §5.5
F10_ROW2_VALUES: Tuple[str, ...] = ("ordered", "not ordered at the declared resolution", "cannot tell")   # §1.6, §5.6
F10_ROW2_RULES: Tuple[Tuple[str, str], ...] = (
    ("ordered", "Row 1 qualified, matched, and all four lower bounds exceed delta"),
    ("not ordered at the declared resolution", "Row 1 qualified, matched, and at least one upper bound is below delta"),
    ("cannot tell", "neither rule resolved; or qualification, matching or any required evidence unavailable, invalid or inadequate"),
)
F10_KIND_RULES: Tuple[Tuple[str, str], ...] = (                       # reading R8; labels only
    ("reversal", "hi < 0"),
    ("an increase smaller than delta", "lo > 0"),
    ("negligible change", "-delta <= lo <= 0 <= hi"),
    ("an increase of delta is excluded and the sign is not resolved", "otherwise"),
)
F10_ROW2_READ_RULE = "read only after qualification and activity matching"                     # §5.6
F10_KIND_STATUS = "these labels describe; they do not alter the outcome"
F10_REPORTED_NOT_GATED: Tuple[str, ...] = ("D2", "D2a", "L_1", "L_4", "L_16", "D3")            # §5.7
F10_REPORTED_RULE = "the six quantities and their fixed adjacent contrasts are reported with ordinary uncertainty; they form no gate; there is no all-three requirement"
F10_REPORTED_CRITICAL_VALUE = "ordinary"                              # not the ordering value, which belongs to the four D1 contrasts alone
F10_REPORTED_GATE = "none"

# ---------------------------------------------------------------------------------------------------
# §6 Streams, §7 budget
# ---------------------------------------------------------------------------------------------------
F10_STREAM_RULE = "numpy.random.Generator(PCG64(SeedSequence(key)))"
F10_KEY_LABEL: Tuple[int, int] = (10, 20261208)
F10_KEY_ELEMENTS: Tuple[str, ...] = ("phase", "case_id", "target_id", "gain_id", "floor_id", "replication_id", "copy_id")
# phase -> (use, then for each of the six elements after phase the inclusive range (lo, hi))
F10_PHASES: Tuple[Tuple[int, str, Tuple[Tuple[int, int], ...]], ...] = (
    (1, "qualification", ((1, 13), (0, 0), (0, 0), (0, 0), (0, 23), (0, 1))),
    (2, "calibration", ((0, 0), (0, 1), (1, 2), (0, 8), (0, 3), (0, 0))),
    (3, "evaluation", ((0, 0), (0, 1), (0, 2), (0, 0), (0, 23), (0, 1))),
    (4, "recorder checks", ((0, 1), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0))),
)
F10_KEY_ID_RULES: Tuple[Tuple[str, str], ...] = (                     # §6.1
    ("target_id", "0 and 1 are p = .25 and .5"),
    ("gain_id", "0, 1 and 2 are g = 0, .1 and .2, in displayed order"),
    ("floor_id", "the candidate index j in calibration"),
    ("unused", "every unused element is zero, the evaluation floor_id included"),
    ("phase_4", "case 0 is (eta, g) = (.02, 0) and case 1 is (.02, .2); the on and off replays use the same key, and the toggle never enters the key"),
    ("flight_9", "these keys are outside the Flight 9 key system; f9.streams is not used"),
)
F10_TEST_PHASE = 0                                                    # §6.4: keys (10, 20261208, 0, ...) are never of record
F10_PRE_RUN_MAX_GRID = 8                                              # §6.4: before the run of record the lattice runs at g > 0 only for
F10_PRE_RUN_MAX_ADVANCES = 64                                         # mechanics, on at most 8x8 cells and 64 advances; nothing is estimated
F10_PRE_RUN_RULE = ("keys of phases 1 to 4 are instantiated only in the run of record; before it the lattice is run at g > 0 only for mechanics, "
                    "on at most 8x8 cells and 64 advances, and no one estimates D1, D2 or D3 on a coupled lattice; at g = 0 tests may run at full scale; "
                    "planted constructions and fixtures may be tested at any scale with phase 0 keys; once any output of phases 1 to 3 exists, "
                    "no declaration is changed; no key of phases 1 to 4 is replayed outside the run of record")
F10_STREAM_COUNTS: Tuple[int, ...] = (624, 144, 288, 2)               # phases 1 to 4
F10_DISTINCT_KEYS = 1058
F10_LATTICE_GRIDS_PER_STREAM = 5121                                   # one initialization grid, then one per advance (§6.2)
F10_RECORDER_CHECK_GRIDS_PER_STREAM = 65
F10_SYNTHETIC_DRAW_RULE = ("one stream per history; every draw a float64 uniform from Generator.random; an event of probability a is "
                           "uniform < a; no other sampler; the number and order of draws never depend on realized states")   # §6.3
F10_BUDGET_QUALIFICATION_HISTORIES = 624                              # §7
F10_BUDGET_CALIBRATION_TRAJECTORIES = 144
F10_BUDGET_EVALUATION_TRAJECTORIES = 288
F10_BUDGET_LATTICE_ADVANCES = 2211840
F10_BUDGET_ON_OFF_EXECUTIONS = 4                                      # two recorder-check trajectories, each on and off


class F10ConfigError(ValueError):
    """A frozen declaration does not hold."""


# ---------------------------------------------------------------------------------------------------
# §5.2 The floor expressions. The expressions govern; the float64 values of the running machine are used.
# ---------------------------------------------------------------------------------------------------
def q_deact() -> float:
    """Per-tick deactivation probability q = 1 − exp(−μ·Δt) (§5.2)."""
    return 1.0 - math.exp(-F10_MU * F10_DT)


def stationary_ceiling() -> float:
    """1/(1 + q): the independent reference exists for targets strictly below it (§5.2)."""
    return 1.0 / (1.0 + q_deact())


def eta_ind(p: float) -> float:
    """The analytical floor of the independent reference, η_ind(p) = −log(1 − q·p/(1 − p)) (§5.2)."""
    if isinstance(p, bool) or not isinstance(p, float) or not math.isfinite(p):
        raise F10ConfigError("the target must be a finite float")
    q = q_deact()
    if not (0.0 <= p < 1.0 / (1.0 + q)):
        raise F10ConfigError("the target is not below the stationary-balance ceiling 1/(1 + q)")
    return -math.log(1.0 - q * p / (1.0 - p))


def candidate_floor(target_id: int, j: int) -> float:
    """Calibration candidate η_j = j·η_ind(p)/8 for j = 0..8 (§5.3). At g = 0 the floor is η_ind(p), which is j = 8."""
    if isinstance(target_id, bool) or not isinstance(target_id, int) or target_id not in range(len(F10_TARGETS)):
        raise F10ConfigError("target_id is not a declared target")
    if isinstance(j, bool) or not isinstance(j, int) or j not in range(F10_N_CANDIDATES):
        raise F10ConfigError("j is not a declared candidate index")
    return j * eta_ind(F10_TARGETS[target_id]) / F10_CANDIDATE_DIVISOR


# ---------------------------------------------------------------------------------------------------
# The specification, F10DependenceSpec v1 (§8.3, reading R10)
# ---------------------------------------------------------------------------------------------------
def canonical_json(obj) -> bytes:
    """Canonical JSON: sorted keys, no spaces, ASCII, no NaN or infinity."""
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=True, allow_nan=False).encode("ascii")


def _settings() -> Dict[str, object]:
    """Every setting of contract §§2–7, assembled from the literals above. A fresh object at each call."""
    adjacent = [list(c) for c in F10_CONTRASTS]
    return {
        "measurements": {
            "names": list(F10_SCORE_NAMES), "lags": list(F10_LAGS), "lag_weights": F10_LAG_WEIGHTS, "edge_rule": F10_EDGE_RULE,
            "reference": F10_REFERENCE, "temporal_rule": F10_TEMPORAL_RULE, "d2a_role": F10_D2A_ROLE,
        },
        "estimator": {
            "replica_pairs": F10_REPLICA_RULE, "accumulators": list(F10_ACCUMULATOR_NAMES), "rules": dict(F10_ESTIMATOR_RULES),
            "pairs_per_mean": F10_N_PAIRS, "replicates": F10_REPLICATE_RULE, "degrees_of_freedom": F10_T_DOF, "interval_rule": F10_INTERVAL_RULE,
            "critical_values": [{"use": u, "point": pt, "value": v} for u, pt, v in F10_CRITICAL_VALUES],
            "critical_value_rule": F10_CRITICAL_VALUE_RULE, "band_rules": dict(F10_BAND_RULES),
            "availability": dict(F10_AVAILABILITY_RULES), "missing": F10_MISSING_RULE, "variance_denominator": F10_VARIANCE_DENOMINATOR_RULE,
            "invalid": F10_INVALID_RULE, "inadequate": F10_INADEQUATE_RULE, "inadequate_effect": F10_INADEQUATE_EFFECT,
            "inadequate_scope": dict(F10_INADEQUATE_SCOPE), "failed_cases": F10_FAILED_CASES_RULE,
        },
        "qualification": {
            "grid": F10_QUAL_GRID, "states_per_history": F10_QUAL_T, "pairs_per_case": F10_N_PAIRS, "start": F10_QUAL_START,
            "quantities": list(F10_QUAL_QUANTITIES), "intervals": F10_QUAL_INTERVALS, "critical_value": "ordinary", "rule": F10_QUAL_RULE,
            "cases": [{"case": c, "construction": k, "parameters": dict(par), "tolerance": tol} for c, k, par, tol in F10_CASES],
            "fixed": F10_QUAL_FIXED_RULE, "constructions": dict(F10_CONSTRUCTION_RULES),
            "row1_values": list(F10_ROW1_VALUES), "row1_rules": dict(F10_ROW1_RULES), "incomplete": F10_QUAL_INCOMPLETE_RULE,
        },
        "fixtures": {
            "grid": F10_QUAL_GRID, "tolerance": F10_FIXTURE_TOL,
            "list": [{"name": n, "ticks": t, "histories": h, "required": r} for n, t, h, r in F10_FIXTURES],
        },
        "recorder_check": {
            "grid": F10_RECORDER_CHECK_GRID, "advances": F10_RECORDER_CHECK_ADVANCES, "lambda": F10_LAMBDA, "mu": F10_MU, "dt": F10_DT,
            "start_probability": F10_RECORDER_CHECK_START_P, "required": F10_RECORDER_CHECK_REQUIRED, "key_rule": F10_RECORDER_CHECK_KEY_RULE,
            "cases": [{"case": c, "eta": e, "g": g} for c, e, g in F10_RECORDER_CHECK_CASES],
        },
        "lattice": {
            "rule": "the placed mfa_instrument.f9.dynamics.step, imported unchanged", "grid": F10_GRID, "geometry": F10_GEOMETRY,
            "conditions": {"bases": dict(F10_BASES), "lambda": F10_LAMBDA, "rule": F10_CONDITIONS_RULE, "Q": F10_Q_OPERATOR},
            "mu": F10_MU, "dt": F10_DT, "gains": list(F10_GAINS), "gain_rule": F10_GAIN_RULE, "targets": list(F10_TARGETS),
            "initialization": F10_INIT_RULE, "initialization_status": F10_INIT_STATUS, "uniform_rule": F10_UNIFORM_RULE,
            "advances": F10_ADVANCES, "discarded_ticks": [1, F10_DISCARD], "retained_ticks": [F10_RETAIN_FIRST, F10_RETAIN_LAST],
            "halves": [list(h) for h in F10_HALVES], "halves_rule": F10_HALVES_RULE, "arms": F10_N_ARMS, "pairs_per_arm": F10_N_PAIRS,
            "evaluation_streams": F10_EVALUATION_STREAM_RULE, "labelling": F10_LABEL_RULE,
        },
        "floors": {"q": F10_Q_RULE, "eta_ind": F10_ETA_IND_RULE, "g0": F10_G0_FLOOR_RULE, "candidates": F10_CANDIDATE_RULE, "of_record": F10_FLOOR_OF_RECORD_RULE},
        "calibration": {
            "candidates": F10_N_CANDIDATES, "divisor": F10_CANDIDATE_DIVISOR, "trajectories_per_candidate": F10_CAL_TRAJECTORIES,
            "trajectories": F10_CAL_HORIZON_RULE, "combinations": [list(c) for c in F10_CAL_COMBINATIONS], "selection": F10_CAL_SELECTION_RULE,
            "cell_ticks_per_candidate": F10_CAL_CELL_TICKS, "target_totals": list(F10_CAL_TARGET_TOTALS), "kept": F10_CAL_KEPT_RULE,
            "flag": F10_CAL_FLAG, "flag_rule": F10_CAL_FLAG_RULE, "no_match": F10_CAL_NO_MATCH_RULE, "terminal": F10_CAL_TERMINAL_RULE,
        },
        "match": {
            "cell_ticks_per_pair": F10_PAIR_CELL_TICKS, "band": F10_MATCH_BAND, "quantities": F10_MATCH_QUANTITIES,
            "critical_value": "match", "values": list(F10_MATCH_VALUES), "rules": dict(F10_MATCH_RULES),
        },
        "primary": {
            "endpoint": "D1", "question": F10_PRIMARY_QUESTION, "delta": F10_DELTA, "contrasts": adjacent, "contrast_rule": F10_CONTRAST_RULE,
            "critical_value": "ordering", "family": F10_PRIMARY_FAMILY, "read": F10_ROW2_READ_RULE,
            "row2_values": list(F10_ROW2_VALUES), "row2_rules": dict(F10_ROW2_RULES), "kinds": dict(F10_KIND_RULES), "kind_status": F10_KIND_STATUS,
        },
        "reported_not_gated": {
            "quantities": list(F10_REPORTED_NOT_GATED), "adjacent_contrasts": adjacent, "rule": F10_REPORTED_RULE,
            "critical_value": F10_REPORTED_CRITICAL_VALUE, "gate": F10_REPORTED_GATE,
        },
        "streams": {
            "rule": F10_STREAM_RULE, "label": list(F10_KEY_LABEL), "elements": list(F10_KEY_ELEMENTS), "ids": dict(F10_KEY_ID_RULES),
            "test_phase": F10_TEST_PHASE,
            "phases": [{"phase": ph, "use": use, "ranges": [list(r) for r in ranges]} for ph, use, ranges in F10_PHASES],
            "counts": list(F10_STREAM_COUNTS), "distinct_keys": F10_DISTINCT_KEYS,
            "lattice_grids_per_stream": F10_LATTICE_GRIDS_PER_STREAM,
            "recorder_check_grids_per_stream": F10_RECORDER_CHECK_GRIDS_PER_STREAM, "synthetic_draws": F10_SYNTHETIC_DRAW_RULE,
            "pre_run_boundary": {"max_grid": F10_PRE_RUN_MAX_GRID, "max_advances": F10_PRE_RUN_MAX_ADVANCES, "rule": F10_PRE_RUN_RULE},
        },
        "budget": {
            "qualification_histories": F10_BUDGET_QUALIFICATION_HISTORIES, "calibration_trajectories": F10_BUDGET_CALIBRATION_TRAJECTORIES,
            "evaluation_trajectories": F10_BUDGET_EVALUATION_TRAJECTORIES, "lattice_advances": F10_BUDGET_LATTICE_ADVANCES,
            "on_off_executions": F10_BUDGET_ON_OFF_EXECUTIONS,
        },
    }


@dataclasses.dataclass(frozen=True)
class F10DependenceSpec:
    """F10DependenceSpec v1: the one frozen specification of the whole test. Its identity is the SHA-256 of its canonical JSON."""

    canonical: bytes

    @property
    def sha256(self) -> str:
        return hashlib.sha256(self.canonical).hexdigest()

    def as_dict(self) -> Dict[str, object]:
        return json.loads(self.canonical.decode("ascii"))


def specification() -> F10DependenceSpec:
    return F10DependenceSpec(canonical_json({"type": F10_SPEC_TYPE, "version": F10_SPEC_VERSION, "settings": _settings()}))


F10_SPEC_SHA256_LITERAL = "8a7fc634a5ebe2e33af0acf71a78ad43b68c553b01f69f7b930130790db985df"

F10_DECLARATION = (
    ("version", F10_VERSION), ("contract_sha256", F10_CONTRACT_SHA256), ("freeze_record_sha256", F10_FREEZE_RECORD_SHA256),
    ("imported_source_sha256", F10_IMPORTED_SOURCE_SHA256),
    ("spec_type", F10_SPEC_TYPE), ("spec_version", F10_SPEC_VERSION), ("spec_sha256", F10_SPEC_SHA256_LITERAL),
    ("record_type", F10_RECORD_TYPE), ("record_version", F10_RECORD_VERSION),
)


def frozen_digest(obj) -> str:
    return hashlib.sha256(repr(obj).encode()).hexdigest()


F10_DECLARATION_SHA256_LITERAL = "e65385e4cd39db7de8827fba0f38cdafb757f93f460a0828777e5bce3870918c"


def _is_sha256(s) -> bool:
    return isinstance(s, str) and len(s) == 64 and all(ch in "0123456789abcdef" for ch in s) and s != "0" * 64


def verify_frozen_identity() -> Dict[str, str]:
    """Recompute every derived count from its rule, the specification identity and the declaration digest; raise on any difference."""
    n_q, n_l = F10_QUAL_GRID * F10_QUAL_GRID, F10_GRID * F10_GRID
    retained = F10_RETAIN_LAST - F10_RETAIN_FIRST + 1
    if F10_LAGS != (1, 4, 16) or len(F10_SCORE_NAMES) != 7 or len(F10_ACCUMULATOR_NAMES) != 5:
        raise F10ConfigError("the measurements are not the three of contract §2 with lags 1, 4 and 16")
    if F10_T_DOF != F10_N_PAIRS - 1 or tuple(v for _, _, v in F10_CRITICAL_VALUES) != (F10_T_ORDINARY, F10_T_ORDERING, F10_T_MATCH):
        raise F10ConfigError("the critical values are not the three literals of contract §3.4 at 23 degrees of freedom")
    if tuple(c for c, _, _, _ in F10_CASES) != tuple(range(1, 14)) or F10_QUAL_INTERVALS != len(F10_CASES) * len(F10_QUAL_QUANTITIES):
        raise F10ConfigError("the qualification panel is not thirteen cases and 78 intervals")
    if retained != F10_QUAL_T or F10_ADVANCES - F10_DISCARD != retained or F10_RETAIN_FIRST != F10_DISCARD + 1 or F10_RETAIN_LAST != F10_ADVANCES:
        raise F10ConfigError("the retained segment is not ticks 1,025 to 5,120 with T = 4096")
    if F10_HALVES != ((F10_RETAIN_FIRST, F10_RETAIN_FIRST + retained // 2 - 1), (F10_RETAIN_FIRST + retained // 2, F10_RETAIN_LAST)):
        raise F10ConfigError("the two halves do not split the retained segment")
    if F10_CAL_CELL_TICKS != F10_CAL_TRAJECTORIES * n_l * retained or F10_PAIR_CELL_TICKS != 2 * n_l * retained:
        raise F10ConfigError("a cell-tick total does not follow from the grid and the retained segment")
    if any(float(tot) != p * F10_CAL_CELL_TICKS for p, tot in zip(F10_TARGETS, F10_CAL_TARGET_TOTALS)) or len(F10_CAL_TARGET_TOTALS) != len(F10_TARGETS):
        raise F10ConfigError("a calibration target total is not p times the cell-tick total")
    if F10_N_CANDIDATES != F10_CANDIDATE_DIVISOR + 1 or set(F10_CAL_COMBINATIONS) != {(t, g) for t in range(len(F10_TARGETS)) for g in range(1, len(F10_GAINS))}:
        raise F10ConfigError("the calibration candidates or combinations are not those of contract §5.3")
    if F10_MATCH_QUANTITIES != len(F10_TARGETS) * len(F10_GAINS) + len(F10_CONTRASTS):
        raise F10ConfigError("the match quantities are not six target deviations and four adjacent-gain differences")
    if set(F10_CONTRASTS) != {(t, g, g - 1) for t in range(len(F10_TARGETS)) for g in range(1, len(F10_GAINS))}:
        raise F10ConfigError("the contrasts are not the four adjacent-gain contrasts")
    counts = []
    for _, _, ranges in F10_PHASES:
        n = 1
        for lo, hi in ranges:
            n *= hi - lo + 1
        counts.append(n)
    if tuple(ph for ph, _, _ in F10_PHASES) != (1, 2, 3, 4) or tuple(counts) != F10_STREAM_COUNTS or sum(counts) != F10_DISTINCT_KEYS:
        raise F10ConfigError("the stream counts do not follow from the phase ranges")
    if (F10_STREAM_COUNTS[0], F10_STREAM_COUNTS[1], F10_STREAM_COUNTS[2]) != (
            F10_BUDGET_QUALIFICATION_HISTORIES, F10_BUDGET_CALIBRATION_TRAJECTORIES, F10_BUDGET_EVALUATION_TRAJECTORIES):
        raise F10ConfigError("the budget is not the stream counts of phases 1 to 3")
    if F10_STREAM_COUNTS[0] != len(F10_CASES) * F10_N_PAIRS * 2 or F10_STREAM_COUNTS[1] != len(F10_CAL_COMBINATIONS) * F10_N_CANDIDATES * F10_CAL_TRAJECTORIES:
        raise F10ConfigError("a stream count does not follow from the design")
    if F10_STREAM_COUNTS[2] != len(F10_TARGETS) * len(F10_GAINS) * F10_N_PAIRS * 2 or F10_STREAM_COUNTS[3] != len(F10_RECORDER_CHECK_CASES):
        raise F10ConfigError("a stream count does not follow from the design")
    if F10_BUDGET_ON_OFF_EXECUTIONS != 2 * F10_STREAM_COUNTS[3] or F10_PRE_RUN_MAX_GRID != F10_RECORDER_CHECK_GRID or F10_PRE_RUN_MAX_ADVANCES != F10_RECORDER_CHECK_ADVANCES:
        raise F10ConfigError("the on and off executions or the pre-run boundary are not those of contract §§6.4 and 7")
    if F10_BUDGET_LATTICE_ADVANCES != (F10_STREAM_COUNTS[1] + F10_STREAM_COUNTS[2]) * F10_ADVANCES:
        raise F10ConfigError("the advance budget does not follow from the trajectories")
    if F10_LATTICE_GRIDS_PER_STREAM != F10_ADVANCES + 1 or F10_RECORDER_CHECK_GRIDS_PER_STREAM != F10_RECORDER_CHECK_ADVANCES + 1:
        raise F10ConfigError("a stream's grid count is not one initialization grid and one per advance")
    if F10_N_ARMS != len(F10_TARGETS) * len(F10_GAINS) or F10_LAMBDA != F10_BASES[0][1] * F10_BASES[1][1] * F10_BASES[2][1] or F10_Q_OPERATOR != "off":
        raise F10ConfigError("the arms or the fixed uniform conditions are not those of contract §5.1")
    if F10_REPORTED_CRITICAL_VALUE != F10_CRITICAL_VALUES[0][0] or F10_REPORTED_GATE != "none" or set(F10_REPORTED_NOT_GATED) & {"D1"}:
        raise F10ConfigError("the reported quantities are not ungated and at ordinary uncertainty (contract §5.7)")
    if n_q != 64 or n_l != 1024 or not all(p < stationary_ceiling() for p in F10_TARGETS):
        raise F10ConfigError("a grid or a target is not as declared")
    for lit in (F10_CONTRACT_SHA256, F10_FREEZE_RECORD_SHA256, F10_SPEC_SHA256_LITERAL, F10_DECLARATION_SHA256_LITERAL) + tuple(h for _, _, h in F10_IMPORTED_SOURCE_SHA256):
        if not _is_sha256(lit):
            raise F10ConfigError("an identity literal is not a 64-hex sha256 (no sentinel or placeholder is accepted)")
    if specification().sha256 != F10_SPEC_SHA256_LITERAL:
        raise F10ConfigError("the specification differs from its frozen identity")
    if frozen_digest(F10_DECLARATION) != F10_DECLARATION_SHA256_LITERAL:
        raise F10ConfigError("the F10 declaration differs from its frozen literal digest")
    return {"version": F10_VERSION, "declaration_sha256": F10_DECLARATION_SHA256_LITERAL, "spec_sha256": F10_SPEC_SHA256_LITERAL,
            "contract_sha256": F10_CONTRACT_SHA256, "freeze_record_sha256": F10_FREEZE_RECORD_SHA256}
