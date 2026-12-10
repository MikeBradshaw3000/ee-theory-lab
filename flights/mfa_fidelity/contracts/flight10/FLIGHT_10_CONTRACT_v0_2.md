# Contract F10 — Flight 10: the indicator test (v0.2, DRAFT 2)

**10 December 2026 · Drafted by L1 for L2's round 2 and Mike's ratification. Not ratified and not frozen. It authorizes no code and no run.**

**What this is.** Mike accepted Part A draft 2 as the measurement declaration and design for the Flight 10 indicator test and directed that the contract be drafted from it (ruling note of 9 December). This contract fixes what Part A draft 2 declares. It adds only what a contract needs: where the work lives, the order of execution and what stops it, the modules, the execution record and the final report, and the statement about imported source.

**What changed in v0.2.** It repairs the two defects L2 found in v0.1 (F10-C1 and F10-C2), makes the scope clarifications L2 asked for, and records Mike's rulings of 10 December on P1 to P6. Every declared item and every number in Appendix A are unchanged. §17 lists every change.

**Tags used in the text.**

- `[A2 §n]`: carried from Part A draft 2, section n. Not changed.
- `[RULED]`: Mike's ruling note of 9 December.
- `[ADDED]`: added by this contract. It alters no declared item.
- `[RULED 10 Dec, Pn]`: an addition proposed in v0.1 and accepted by Mike on 10 December (§15.1).
- `[READING Rn]`: L1's reading of a declared item where a contract needs one exact meaning. L2 checked each in round 1 (§15.2).
- `[REPAIR C1]`, `[REPAIR C2]`: text repaired after L2's round 1.
- `[CLARIFIED]`: a scope made explicit at L2's request in round 1.

**No declared item is changed.** Where this draft and Part A draft 2 differ on a declared item, the difference is a defect of this draft, and Part A draft 2 stands until Mike rules.

## 0. Identities, source and method

**Governing documents**, as received by L1 on 9 and 10 December. SHA-256 and size were measured from the received bytes. The first six match the identities Mike supplied.

| Tag | Document | SHA-256 | Bytes |
|---|---|---|---:|
| RN2 | `RULING_NOTE_TO_L1_F10_AND_Q_DRAFT2_2026-12-09.md` | `f8db4cdfe5be98140be7d74500cf79a1b1b67885a50f5f3edde223bd9ab194da` | 4,211 |
| A2 | `F10_MEASUREMENT_DECLARATION_AND_DESIGN_DRAFT2_2026-12-08.md` | `dabd38ea389d809edd5848967ccc2cd3e2d7851ce8a67e76a7e06084de4f03e6` | 22,971 |
| RN1 | `RULING_NOTE_TO_L1_F10_AND_Q_DRAFT1_2026-12-08.md` | `69cc0c45d17392e4bf68c67bc28e7ce928a714e6f9c337e76dc5984eb841f7a4` | 4,786 |
| DIR | `DIRECTION_TO_L1_FLIGHT10_2026-12-08.md` | `28c609bf99c086d60203404fbdfc5806562b47b5d04cb4035bcd75e5cf7961a4` | 6,566 |
| LA | `L2_F10_QUICK_TEST_CONSULTATION_RETURN_2026-12-08.md` | `8b8a8f6786071f49a9e948d8ae144b42c9c9819fe9992e9bad5313538045d52e` | 39,021 |
| LB | `L2_F10_Q_ROUND2_RETURN_2026-12-08.md` | `6571b7702c57ac24935218c7a37331ffd4069cf83902edbc7da1a3e38bf33a0e` | 29,293 |
| LC | `L2_F10_CONTRACT_v0_1_DRAFT1_REVIEW_2026-12-10.md` | `47fd27d53c8e134a99bfbea2266f8d61043f8f20e966061d91873074593fea73` | 52,233 |

LC is L2's round-1 review of v0.1 (`fd20800534e666da3619bc3e90da468908a5c905d7902fe2dd4d40e6f7739342`, 49,527 bytes). Its verdict: not freezable as submitted. It found the declared items preserved and recomputed Appendix A with no correction. It required two operational repairs, F10-C1 and F10-C2, and recommended that Mike accept P1 to P6.

Part B (the Q prospectus) is accepted and held by RN2. Nothing in this contract builds toward it.

**Source.** `github.com/MikeBradshaw3000/ee-theory-lab`, fresh clone on 9 December: remote `main` and HEAD at `d8b6f4cc1b02a48cf6cfbdcfedce79bf8e904945`, tree `533d735a5d1efbab9f074191aa07d9cf90dd9b78`, working tree clean ("CLOSE Flight 9: discontinued at the Q3 placement, before canonical execution", 2026-12-08 11:00:17 −0500). Remote `main` was checked again on 10 December and had not moved. Files this contract relies on, measured from that clone (all LF, no carriage returns):

| ID | File under `flights/mfa_fidelity/` | SHA-256 | Bytes |
|---|---|---|---:|
| S1 | `governance/f9_stage1/FLIGHT_9_CLOSE_RECORD_v1_0.md` | `a5eee4f8ffb034e18b464be98c998d036736fc252dfde8bfe83a01c0daa11385` | 22,319 |
| S2 | `instrument/mfa_instrument/f9/dynamics.py` | `34bc6843c9a354746a2cccd4f32c7422456aff9acc17b1cb6df1b48a21d1f82e` | 30,952 |
| S3 | `instrument/mfa_instrument/f9/config.py` | `5295fef5e21e8350a41d5a57d11f8589272714dc75a179a282043f989f6bf6bb` | 11,239 |
| S4 | `instrument/mfa_instrument/f9/streams.py` | `5e6bb8afad20530d06a91f2cf6d0c937ac22aa004b207c0c14ce4f00d0981b06` | 10,856 |
| S5 | `instrument/mfa_instrument/dynamics.py` | `483b8a378ebc6186c49f8627dd5897ef59312ed953b5a33f507cdf5eb12ae7a8` | 15,781 |

**Method.** L1 read all eight documents Mike supplied in full (the six above govern this contract; the other two are the Q prospectus draft 2 and L2's short round on it), the Flight 9 close record and the vocabulary quarantine, and read S2, S3 and S4 in full and the Moore-sum routine of S5 at the pin. No instrument code was written. No lattice step was executed, no random number was drawn and no stream key of this contract was instantiated. The numbers in Appendix A come from one deterministic script (`f10_contract_arith_d1.py`, `3bcb78a5c426d39fe22d98e264473645a53b0909df3684c7e737527c0252ea0b`, 13,294 bytes; its output `3e345878cbbbb2ee1761e5b3772b88e26c0b33f5479cd3e4ee32ebee5bef3f03`, 8,097 bytes). Not recomputed by L1: L2's half-widths for the lag components and D3, and its linear-noise occupancy half-widths (A2 §§4–5). They are carried by reference and no rule reads them.

For v0.2, L1 read LC in full, extracted L2's audit script from its Appendix B (12,658 bytes, `75589db89d0976c729f93a060fa2f8ba7063090b812fbe0d2560f61802760950`, as LC states) and ran it. It completes and agrees with Appendix A. It draws no random number and executes no lattice step. The changes in v0.2 are changes of text; no new arithmetic was needed.

## 1. Object, scope and claim grammar

**1.1 Purpose** `[A2 Purpose; RN1 A.1]`. Qualify three dependence measurements against planted truth, then apply them to a bounded, analytically expected lattice ordering question at approximately matched activity. Qualification of the measurements is the principal contribution. D1 is the single primary endpoint of the lattice application.

**1.2 Scope** `[A2 §1; RULED]`. Weak coupling at g = .1 and .2, conditions fixed and uniform, Q off. The test speaks to faint dependence under ordinary activation coupling and to nothing nearer the activation boundary. It supports no claim about coherence, a collective mode or a transition.

**1.3 The floor description** `[RULED]`. The arms are not described as "mostly floor-driven"; that description is withdrawn. In the mean-density forecast the floor's share of the mean hazard is about .22 in the low-target, high-gain arm (Appendix A.6). The rule does not label event causes. No setting changes.

**1.4 The estimator's limit** `[A2 §3; RN1 A.2]`. The estimator needs two independent complete copies of the same world. It qualifies the measurements in the laboratory. It is not a method for a single observed record, and splitting one history does not supply the copies.

**1.5 What D3 is not** `[A2 §2; RN1 A.3]`. D3 measures the strength of dependence between neighbours across the three declared lags. It does not measure how long a pattern lasts and does not identify a stable spatial pattern.

**1.6 Claim grammar** `[A2 §6; RULED]`. The result has two rows, reported in this order.

| Row | Values |
|---|---|
| 1. Qualification against planted truth | qualified / disagreement / unresolved |
| 2. Primary lattice ordering | ordered / not ordered at the declared resolution / cannot tell |

Outcomes are written as produced or not produced:

- qualified: "Qualification against planted truth was produced at the declared tolerances."
- disagreement or unresolved: "Qualification against planted truth was not produced," with which of the two.
- ordered: "The declared ordering of D1 was produced at the declared resolution."
- not ordered: "The declared ordering of D1 was not produced at the declared resolution," with its kind (§5.6).
- cannot tell: neither ordering sentence is written.

The lattice ordering is a prediction, not planted truth `[DIR A.6]`. An unexpected lattice result from a qualified instrument is a result about this path of floor and gain; it does not make the instrument defective `[A2 §6]`. Qualification is restricted to the declared laboratory panel.

**1.7 One attempt** `[A2 §6; RULED]`. The budget is fixed. There is no extension, added gain, lag selection, boundary search, seed extension or rerun after any outcome. Incomplete or failed execution closes as incomplete evidence within this attempt. Replacing or extending it requires a separately ruled attempt, with the original result retained. An unresolved result closes the test.

## 2. The three measurements `[A2 §2]`

Let X_i(t) ∈ {0, 1}. E holds each unordered pair of distinct Moore neighbours once, with periodic boundaries; there is no self-pair; on both declared grids |E| = 4N. Write p_i(t) = E[X_i(t)], S(t) = Σ_i X_i(t), and C_ij(t, s) = Cov(X_i(t), X_j(s)). T is the number of retained instantaneous states.

| Measurement | Exact estimand and scale |
|---|---|
| **D1: mean neighbour covariance** | D1 = (T·\|E\|)⁻¹ Σ_t Σ_{{i,j}∈E} C_ij(t, t). Raw occupancy-covariance units. |
| **D2: excess variance of the total count** | D2 = T⁻¹ Σ_t [ Var S(t) − Σ_i p_i(t)(1 − p_i(t)) ]. Raw count-squared units. D2a = D2 / [N(N − 1)], the all-pairs mean covariance, is reported solely as a comparison scale. |
| **D3: mean lagged neighbour covariance** | L_ℓ = [2\|E\|(T − ℓ)]⁻¹ Σ_{t=1}^{T−ℓ} Σ_{{i,j}∈E} [ C_ij(t, t+ℓ) + C_ji(t, t+ℓ) ]; D3 = (L_1 + L_4 + L_16)/3. The three components are reported as well. |

- The temporal operation is arithmetic averaging of instantaneous products. Lags are exactly 1, 4 and 16 ticks with equal weight in D3. Overlapping time pairs are included. No pair wraps from the end to the beginning. There are no active-at-any-tick windows.
- The estimands are averages of ensemble covariances at the specified observation times. Under stationarity they reduce to the usual stationary formulas. This finite-horizon definition does not presume that a coupled lattice has reached a stationary state.
- **Reference: independence between whole cell histories.** P(X_1(0:T), …, X_N(0:T)) = Π_i P_i(X_i(0:T)). Each marginal keeps its own activity level and its own temporal persistence. All three measurements are then zero at the population level. Shuffling single ticks is not the reference. Signed estimates are kept; nothing is clipped at zero.
- **Identity.** With C̄_ij = T⁻¹ Σ_t C_ij(t, t): D2 = 2|E|·D1 + 2 Σ_{i<j, {i,j}∉E} C̄_ij.
- D1 against D2a compares the average neighbour covariance with the average over all pairs. The residual D2 − 2|E|·D1 is twice the sum over unordered non-neighbour pairs, and signed cancellation is possible. These summaries do not determine a correlation length. Their agreement is not independent corroboration. Zero pairwise scores do not establish joint independence.

## 3. Estimator, uncertainty, unavailable and invalid cases `[A2 §3]`

**3.1 Replica pairs.** One replication unit is two independent complete replicas a and b with identical settings and independent initialization and dynamics streams. Δ_i(t) = X_i^a(t) − X_i^b(t), so that ½·E[Δ_i(t)·Δ_j(s)] = C_ij(t, s).

**3.2 Estimators.**

- K̂_ij(ℓ) = [2(T − ℓ)]⁻¹ Σ_{t=1}^{T−ℓ} Δ_i(t)·Δ_j(t+ℓ), where t counts the T retained states in order
- D̂1 = |E|⁻¹ Σ_E K̂_ij(0)
- L̂_ℓ = (2|E|)⁻¹ Σ_E [ K̂_ij(ℓ) + K̂_ji(ℓ) ], and D̂3 = (L̂_1 + L̂_4 + L̂_16)/3
- D̂2 = (2T)⁻¹ Σ_t [ (Σ_i Δ_i(t))² − Σ_i Δ_i(t)² ], and D̂2a = D̂2 / [N(N − 1)]

The D1–D2 identity holds for every finite recorded pair, before averaging over replications. The subtraction in D̂2 estimates each cell's own variance; no baseline from a global mean is substituted.

**3.3 Integer accumulators** `[ADDED]`. Every sum above is a sum of products of values in {−1, 0, 1}, so it is an integer. The instrument accumulates and records, per replica pair, the exact integers

- acc_D1 = Σ_t Σ_E Δ_i(t)Δ_j(t), with D̂1 = acc_D1 / (2T|E|)
- acc_D2 = Σ_t [ (Σ_i Δ_i(t))² − Σ_i Δ_i(t)² ], with D̂2 = acc_D2 / (2T)
- acc_Lℓ = Σ_{t=1}^{T−ℓ} Σ_E [ Δ_i(t)Δ_j(t+ℓ) + Δ_j(t)Δ_i(t+ℓ) ], with L̂_ℓ = acc_Lℓ / (4|E|(T − ℓ)), for ℓ = 1, 4, 16

Each score is one float64 division of an integer by an integer; D̂3 is (L̂_1 + L̂_4 + L̂_16)/3 in float64 in that order. Appendix A.5 gives the bounds: every accumulator is far inside int64. `[CLARIFIED]` Differences are formed in signed integers, never by Boolean subtraction. A per-pair score is not refused for lying outside the range a population covariance can take: F4 has D̂1 = 1/2 and D̂2 = 2016.

**3.4 Uncertainty.** Each qualification or evaluation mean uses **24 independent replica pairs**. Cells and ticks are not replicates. From the 24 pair scores y_k: m = their mean, s = their sample standard deviation (divisor 23), and the interval is m ± t·s/√24. These are approximate Student intervals, not an exact finite-sample or universal error guarantee.

| Use | Probability point | Critical value `[ADDED]` |
|---|---|---:|
| Ordinary 95% interval (qualification; reported quantities) | t(23, .975) | 2.068657610419 |
| Primary ordering, four contrasts (§5.5) | t(23, 1 − .05/8) | 2.709720420119 |
| Activity matching, ten quantities (§5.4) | t(23, 1 − .05/20) | 3.103996963141 |

The instrument uses these three literals; it calls no library quantile at run time (Appendix A.2 gives two independent computations of each). `[READING R3]` "Lies wholly inside" a band [lo, hi] means lo ≤ m − h and m + h ≤ hi, with h the half-width. "Disjoint from" the band means m + h < lo or m − h > hi. "Exceeds δ" and "is below δ" are strict.

**3.5 Unavailable, invalid and inadequate.**

- No empirical variance appears in a denominator. Known deterministic all-zero or all-one worlds legitimately have zero raw covariance.
- An empty or invalid edge set, N < 2, or T ≤ 16 makes the affected measurement **unavailable**; missing samples are never silently omitted. `[READING R2]` Availability is by component: L̂_ℓ needs T > ℓ and a valid non-empty E; D̂3 needs all three components, so T > 16; D̂1 needs T ≥ 1 and a valid non-empty E; D̂2 and D̂2a need T ≥ 1 and N ≥ 2.
- Nonfinite or malformed input is **invalid** and is refused.
- Unexpected absence of variation across all sampled histories, or a zero estimated standard error in a stochastic case, is **inadequate evidence**, not a conclusive null. It prevents a stochastic qualification pass and a resolved lattice ordering. `[READING R5]` Operationally: s = 0 for any quantity a rule reads in a stochastic case, arm or contrast; or every sampled history of a stochastic case or arm is constant over cells and ticks. `[CLARIFIED]` In qualification this covers all six quantities of every case. In the lattice application it covers only what Row 2 reads: the ten match quantities, the D1 scores of each arm and the four D1 contrasts. Absent variation in a reported-only quantity (D2, D2a, a lag component, D3 or their contrasts) is flagged and does not change Row 2.
- Failed cases keep their records.

## 4. Qualification against planted truth `[A2 §4]`

**4.1 The thirteen cases.** 8×8 periodic grid, N = 64, |E| = 256, T = 4096 states per history, 24 independent replica pairs per case, each history started in its declared stationary law. The cases, their tolerances and their repetitions are fixed here and are not changed after any result exists. `[READING R1]` The case numbers follow A2 §6: parameter tuples in ascending lexicographic order, local before distant.

| Case | Construction | Parameters | D1 | D2 | D2a | L_1, L_4, L_16 | D3 | Tolerance |
|---:|---|---|---:|---:|---:|---|---:|---:|
| 1 | Independent cell Markov histories | p = .25, r_M = 0 | 0 | 0 | 0 | 0, 0, 0 | 0 | .002 |
| 2 | Independent cell Markov histories | p = .25, r_M = .8 | 0 | 0 | 0 | 0, 0, 0 | 0 | .002 |
| 3 | Independent cell Markov histories | p = .5, r_M = 0 | 0 | 0 | 0 | 0, 0, 0 | 0 | .002 |
| 4 | Independent cell Markov histories | p = .5, r_M = .8 | 0 | 0 | 0 | 0, 0, 0 | 0 | .002 |
| 5 | Shared iid mixture | p = .25, θ = .5 | .09375 | 378 | .09375 | 0, 0, 0 | 0 | .005 |
| 6 | Shared iid mixture | p = .25, θ = 1 | .1875 | 756 | .1875 | 0, 0, 0 | 0 | .005 |
| 7 | Shared iid mixture | p = .5, θ = .5 | .125 | 504 | .125 | 0, 0, 0 | 0 | .005 |
| 8 | Shared iid mixture | p = .5, θ = 1 | .25 | 1008 | .25 | 0, 0, 0 | 0 | .005 |
| 9 | All cells share one stationary Markov process | p = .25, r_M = .8 | .1875 | 756 | .1875 | .15, .0768, .00527766 | .0773592 | .010 |
| 10 | All cells share one stationary Markov process | p = .5, r_M = .8 | .25 | 1008 | .25 | .2, .1024, .00703687 | .103146 | .010 |
| 11 | Independent fair iid signals shared within disjoint **local** pairs | — | .03125 | 16 | 1/252 | 0, 0, 0 | 0 | .002 |
| 12 | Independent fair iid signals shared within disjoint **distant** pairs | — | 0 | 16 | 1/252 | 0, 0, 0 | 0 | .002 |
| 13 | Local pairs carry complementary fair iid bits | — | −.03125 | −16 | −1/252 | 0, 0, 0 | 0 | .002 |

The answers are exact population values: with c = θ·p(1 − p), cases 5 to 8 have D1 = c and D2 = N(N − 1)·c; cases 9 and 10 have D1 = p(1 − p), D2 = N(N − 1)·p(1 − p) and L_ℓ = p(1 − p)·r_M^ℓ. The expressions govern, not the rounded displays (Appendix A.3 lists them; 1/252 = .0039682540).

**4.2 The constructions.** `[READING R11]` A2 writes r for the planted persistence and r, c for row and column. This contract writes r_M, and m, n for row and column, because r and c also name bases.

- **Markov chain.** P(0→1) = p(1 − r_M), P(1→0) = (1 − p)(1 − r_M); r_M = 0 is iid.
- **Mixture.** At each tick independently, B ~ Bernoulli(θ), Z ~ Bernoulli(p), and Y_i ~ Bernoulli(p) independently over cells; X_i = B·Z + (1 − B)·Y_i. The θ = 0 cases are already in the independent panel.
- **Local pairs** join columns 2k and 2k + 1 within each row. **Distant pairs** join row m to row m + 4, m = 0, …, 3, at the same column. Different pairs carry independent signals. Complementary local pairs carry Z and 1 − Z.

**4.3 The qualification rule.** For every case and for each of D1, D2a, L_1, L_4, L_16 and D3, the ordinary interval must lie wholly inside the analytic answer ± the case's tolerance. D2 is checked on the D2a scale. That is 78 intervals. These are fixed diagnostic accuracy requirements, not fitted tolerances and not a familywise error certification.

**4.4 The qualification result** `[READING R4]`.

| Value | Rule |
|---|---|
| qualified | every fixture of §4.5 and the recorder check of §4.6 returns its prescribed outcome, F5's unavailable values and F6's refusal included; and all 78 stochastic intervals are available, valid and adequate and lie wholly inside their bands `[REPAIR C1]` |
| disagreement | a fixture or the recorder check does not return its prescribed outcome, or at least one stochastic interval is disjoint from its band. An inadequacy flag on such an interval is kept beside the disagreement. |
| unresolved | neither of the above |

Disagreement and unresolved both leave qualification incomplete.

**4.5 Deterministic fixtures** (8×8, t = 0, …, T − 1; cell (m, n)). Exact answers are in Appendix A.4.

| Fixture | Histories | Required |
|---|---|---|
| F1 | 64 ticks; both replicas all zero | all seven values exactly 0 |
| F2 | 64 ticks; both replicas all one | all seven values exactly 0 |
| F3 | 64 ticks; X^a = 1{(t + 3m + 5n) mod 7 < 3}, X^b = 1{(2t + m + 4n) mod 11 < 5} | scored by explicit direct sums and through the recorder; absolute agreement within 10⁻¹². Signed arithmetic and the finite-record identity are checked on it: acc_D2 equals twice the direct sum over all unordered pairs, exactly. |
| F4 | 64 ticks; X^a = 1{t mod 3 ∈ {0, 1}} and X^b = 1 − X^a at every cell | L̂_1 = L̂_4 = L̂_16 = D̂3 = −1/6 within 10⁻¹² |
| F5 | length 16: F3's first 16 ticks `[ADDED]` | L̂_16 and D̂3 unavailable; the other five values returned |
| F6 | replicas of shapes 7×8 and 8×8 | invalid input, refused |

F4 replaces the period-two fixture and checks that a negative aggregate is preserved `[RN1 A.1]`. `[ADDED]` Module M1's tests also hold every fixture value to the exact answers of Appendix A.4 within 10⁻¹² (F3: D1 = −649/16384, D2 = −907/64; F4: D1 = 1/2, D2 = 2016). That is a build test. It adds no condition to the run of record.

`[REPAIR C1]` F5's unavailable values and F6's refusal are the prescribed outcomes of those fixtures. Returning them is a pass.

**4.6 Recorder on and off.** Two fixed short trajectories of the placed step, 8×8, 64 advances, with λ = 1, μ = .2, Δt = 1 and independent Bernoulli(.25) starts: one at (η, g) = (.02, 0), one at (.02, .2). Each trajectory's key is used only for its own on and off replay. Required: identical states at every tick and identical final generator states. This checks that recording does not interfere. It says nothing about lattice ordering.

**4.7 What qualification does and does not show.**

- All deterministic checks and all thirteen stochastic cases must qualify before the ordering result is interpreted.
- **Qualification at ±.010 does not establish sensitivity to the lag-16 signal or its positive sign.** The true L_16 values in cases 9 and 10 are below .010.
- In fully shared records D2a equals D1 exactly. With one critical value and one tolerance, containment of the three lag-component intervals implies containment of D3's interval. These are dependent checks, not independent corroboration.
- The precision forecast of A2 §4 (L2's finite-record calculation) is carried by reference. It is a forecast; realized centres and widths are stochastic and qualification is not guaranteed.

## 5. The lattice application `[A2 §5–6]`

**5.1 Settings.**

| Choice | Declaration |
|---|---|
| Rule | the placed `f9.dynamics.step`, imported unchanged (§12) |
| Geometry and conditions | 32×32 periodic Moore lattice; v = u = r = 1, so λ_i = 1 throughout; Q off |
| Dynamics | μ = .2, Δt = 1; literal gains g = 0, .1, .2; no spectral gain normalization |
| Target activities | p = .25 and .5 |
| Initialization | independent Bernoulli(p) cells in every trajectory. For g = 0 the chosen floor makes this the stationary law. For coupled arms it is only a declared start. |
| Time | 5,120 advances; ticks 1 to 1,024 discarded; ticks 1,025 to 5,120 retained (T = 4096). One full-grid uniform per advance, including through any zero-activity period. |
| Evaluation | 24 independent replica pairs per target and gain arm, on unused streams: 6 arms, 288 trajectories |

The comparison follows a path through both floor and gain. Worlds are labelled by their actual floor and gain. No event-cause share is inferred and no hazard-share recording is added.

**5.2 Floors.** With q = 1 − exp(−μΔt) = .181269246922018…, the independent reference has

η_ind(p) = −log(1 − q·p/(1 − p)), for p < 1/(1 + q) = .846547053185086…

Both targets lie below that stationary-balance ceiling. The floors are approximately .0623255925988961 and .2. The expressions govern, not the rounded displays; the canonical machine's float64 values are of record (Appendix A.1). The g = 0 floor is analytical and needs no search. These are deductions from the placed step, not a certificate of finite-horizon matching.

**5.3 Calibration.** For each of the four coupled target and gain combinations, exactly nine floor candidates η_j = j·η_ind(p)/8, j = 0, …, 8, with four independent calibration trajectories each, using the same initialization and time horizon as evaluation: **144 trajectories**. The candidate whose mean retained occupancy is closest to the target is selected; an exact tie goes to the lowest j. There is no refinement, interpolation or rerun.

- `[READING R6]` "Closest" is determined in exact integers: with tot_j the total of active cell-ticks over the retained segments of candidate j's four trajectories (out of 16,777,216), the selected j minimises |tot_j − p·16,777,216|. The two target totals are the integers 4,194,304 and 8,388,608.
- All candidate means and the chosen floor are kept.
- If no candidate appears to match, that is recorded as failure to match within this candidate set, not as proof that no floor could work. `[READING R6]` The record flags it when the selected candidate's calibration mean is more than .03 from the target. The flag changes nothing: the chosen candidate is evaluated anyway on the fixed unused streams.
- The coupled-sensitivity forecast of A2 §5 is carried by reference (Appendix A.6 reproduces its closure table). **Nine points and the fixed budget remain. A failed or unresolved match stays visible and is terminal.**

**5.4 The match requirement.** `[READING R7]` The occupancy score of replica pair k in an arm is o_k = (active cell-ticks of both copies over the retained segment) / 8,388,608. Ten quantities are formed from the 24 scores per arm:

- six target deviations, o_k − p, one per arm;
- four adjacent-gain differences, two at each target: o_k(g = .1) − o_k(g = 0) and o_k(g = .2) − o_k(g = .1), taken at the same replication index.

Each gets a Student interval with the ten-quantity critical value of §3.4. **Matched** means all ten intervals lie wholly inside [−.03, +.03]. Otherwise the match is failed (some interval is disjoint from that band) or unresolved. A failed or unresolved match makes Row 2 **cannot tell**. It removes no trajectory.

Targets refer to expected activity over the fixed observation segment. First-half (ticks 1,025 to 3,072) and second-half (ticks 3,073 to 5,120) occupancy are reported as a transient diagnostic. No claim of stationarity is made for coupled arms.

**5.5 The primary question.** Does the mean of D1 increase by more than **δ = .001** covariance units at each adjacent gain change, at both targets? There are four contrasts: D1(g = .1) − D1(g = 0) and D1(g = .2) − D1(g = .1), at p = .25 and at p = .5. For each, the two arm scores at the same replication index are subtracted; their streams remain independent. The mean and Student interval come from the 24 differences with the four-contrast critical value of §3.4. This gives an approximate simultaneous 95% family under the Student approximation.

The first-order expansion of A2 §6 predicts increases of about .00589 and .00275 per .1 of gain at the two targets (Appendix A.6). It explains why the ordering is expected. It does not prove it for finite gains, imperfect matching or the retained segment.

**5.6 Terminal lattice outcome.** Read only after qualification and activity matching.

| Row 2 value | Rule |
|---|---|
| **ordered** | Row 1 is qualified, the match is matched, and all four lower bounds exceed δ |
| **not ordered at the declared resolution** | Row 1 is qualified, the match is matched, and at least one upper bound is below δ |
| **cannot tell** | neither rule is resolved; or qualification, matching or any required evidence is unavailable, invalid or inadequate |

For "not ordered" the report states, for each contrast whose upper bound is below δ, whether a meaningful increase is excluded through reversal, negligible change or an increase smaller than δ. `[READING R8]` With [lo, hi] the contrast's interval: reversal if hi < 0; an increase smaller than δ if lo > 0; negligible change if −δ ≤ lo ≤ 0 ≤ hi; otherwise "an increase of δ is excluded and the sign is not resolved". These labels describe; they do not alter the outcome.

**5.7 Reported, not gated** `[RULED]`. D2, D2a, L_1, L_4, L_16, D3 and their fixed adjacent contrasts are reported with ordinary uncertainty. They form no gate. There is no all-three requirement.

## 6. Streams `[A2 §6]`

**6.1 The key.** Every stream is `numpy.random.Generator(PCG64(SeedSequence(key)))` with

key = (10, 20261208, phase, case_id, target_id, gain_id, floor_id, replication_id, copy_id).

| Phase | Use | case_id | target_id | gain_id | floor_id | replication_id | copy_id | Streams |
|---:|---|---|---|---|---|---|---|---:|
| 1 | qualification | 1 to 13 | 0 | 0 | 0 | 0 to 23 | 0, 1 | 624 |
| 2 | calibration | 0 | 0, 1 | 1, 2 | 0 to 8 | 0 to 3 | 0 | 144 |
| 3 | evaluation | 0 | 0, 1 | 0, 1, 2 | 0 | 0 to 23 | 0, 1 | 288 |
| 4 | recorder checks | 0, 1 | 0 | 0 | 0 | 0 | 0 | 2 |

target_id 0 and 1 are p = .25 and .5; gain_id 0, 1, 2 are g = 0, .1, .2 (displayed order). floor_id is the candidate index j in calibration. Every unused element is zero, the evaluation floor_id included. Phase 4's case 0 is (η, g) = (.02, 0) and case 1 is (.02, .2); the on and off replays use the same key, and the toggle never enters the key. That is 1,058 distinct keys (Appendix A.5).

These keys are outside the Flight 9 key system. The successor builds its own generators; it does not call `f9.streams.generator_from_key`, which accepts only Flight 9's seven-element keys (S4).

**6.2 Lattice consumption.** Each lattice stream supplies one full-grid uniform for initialization (cell active where the uniform is below the start probability), then one full-grid uniform per advance: 5,121 grids for a calibration or evaluation stream, 65 for a recorder check.

**6.3 Synthetic consumption** `[ADDED]`. One stream per history. Every draw is a float64 uniform from `Generator.random`, and an event of probability a is "uniform < a"; no other sampler is called. The number and order of draws never depend on realized states. The exact draw order of each construction is declared in its module's source and reviewed by L2 before placement.

**6.4 Test keys and the pre-run boundary** `[RULED 10 Dec, P6]`.

- Phase 0 is reserved for tests: keys (10, 20261208, 0, …) are never of record.
- Keys of phases 1 to 4 are instantiated only in the run of record (§10).
- Before the run of record the lattice is run at g > 0 only for mechanics, on at most 8×8 cells and 64 advances. This binds everyone, L1 and L2 included. No one estimates D1, D2 or D3 on a coupled lattice.
- At g = 0, where the answer is zero by construction, tests may run at full scale; that run also prices the cost.
- Planted constructions and fixtures may be tested at any scale with phase 0 keys.
- Once any output of phases 1 to 3 exists, no declaration is changed.

`[CLARIFIED]` The module tests keep inside this boundary by these routes:

| What is tested | Route |
|---|---|
| Scoring, signs, lags, identities, availability | the fixtures, and planted histories under phase 0 |
| Coupled step mechanics; recorder on and off | at most 8×8 cells and 64 advances, phase 0; states and generator states are compared and nothing is estimated |
| The step against a cell-by-cell computation at 32×32 | **g = 0 only**, phase 0 |
| Full-size memory, recording and timing | g = 0, or planted data, under phase 0 |
| Candidate selection, matching, the terminal branches | constructed integer totals, score arrays and intervals; no coupled run |
| Record replay and orchestration (M4) | phase 0 streams and constructed records |
| L2's check after the run (§10.5) | the recorded accumulators and retained evidence; nothing is executed |

No key of phases 1 to 4 is replayed outside the run of record. A wider replay would need Mike's separate ruling and could not replace the original result.

## 7. Budget `[A2 §6]`

At most **624 synthetic qualification histories, 144 calibration trajectories and 288 lattice evaluation trajectories**, plus the deterministic fixtures and the four short on and off executions. That is 2,211,840 lattice advances on 32×32 cells (Appendix A.5). No cost is certified here; nothing was run. The full-scale g = 0 test of §6.4 prices the run before authorization.

## 8. Where things live, and names

**8.1 Locations** `[RULED 10 Dec, P1]`, all under `flights/mfa_fidelity/`. Every file is new and no tracked file is changed. `build_records/` and `instrument/tests/` exist already; the other folders are new.

| What | Path |
|---|---|
| Design record: the direction, both ruling notes, both draft 2 documents, L2's returns | `design/flight10/` |
| Contract drafts, review register, freeze record, design arithmetic | `contracts/flight10/` (`FLIGHT_10_CONTRACT_v0_1.md`, …; `arith_v0_1/`) |
| Successor code | `instrument/mfa_instrument/f10/`, a new package beside `e1/`, `f8/` and `f9/`. Nothing in those is modified. |
| Tests | `instrument/tests/test_f10_m1.py` to `test_f10_m4.py` |
| Review packets, placement notes, canonical test logs | `build_records/`, names beginning `F10_` or `f10_` |
| Authorization, execution record, final report, close record | `governance/f10/` |

**8.2 Retained histories** `[RULED 10 Dec, P2]`. The bit-packed observation histories total about 171 MB (20,447,232 bytes for qualification and 150,994,944 for evaluation; Appendix A.5). They are written on the canonical machine to one records folder outside the repository and kept by Mike. The committed execution record carries each file's name, size and SHA-256. They are not committed; the repository's `.git` is about 148 MB today.

**8.3 Type names** `[A2 §6]`. `F10DependenceSpec` v1 and `F10DependenceRecord` v1, as declared. `[READING R10]` The specification is the one frozen specification of the whole test, with every setting of §§2–7; its identity is the SHA-256 of its canonical JSON. The record is the execution record of the run (§11). Instrument version string `f10_dependence_v1` `[RULED 10 Dec, P1]`.

## 9. Modules `[RULED 10 Dec, P3]`

Four modules, built in this order. Each goes to L2 in its own packet and is placed by Mike only after L2 returns SOUND on those bytes. Each placement carries a placement note and a canonical test log.

| Module | Files in `f10/` | Holds |
|---|---|---|
| M1 | `config.py`, `streams.py`, `measures.py`, `recorder.py` | the frozen declarations under a declaration digest; the specification and its identity; keys for phases 0 to 4; the three critical values; the floor expressions; the estimators with integer accumulators; an explicit direct-sum scorer; unavailable and invalid branches; the recorder; fixtures F1 to F6 |
| M2 | `planted.py`, `qualification.py` | the thirteen constructions with their draw orders; the analytic answers; the qualification rule and result |
| M3 | `lattice.py`, `calibration.py`, `ordering.py` | the validated wrapper on the imported step, with a test of the step against an independent cell-by-cell computation, at 8×8 for at most 64 advances and at 32×32 at g = 0 only `[CLARIFIED]`; trajectories; the recorder on and off check; candidate selection; the match requirement; the D1 contrasts; the terminal outcome |
| M4 | `record.py`, `runner.py`, `report.py` | `F10DependenceRecord` v1 (write, parse, replay of one stream from its key, tested with phase 0 keys only `[CLARIFIED]`); the preflight; the single sequence with its stops; the durable journal and the reporting-only finalization `[REPAIR C2]`; the authorization check; the final report |

The wrapper validates what the placed step does not `[A2 §6]`: grid and shape, Boolean states, finite float64 arrays, uniforms in [0, 1), the declared condition domain, non-negative floor and gain, and the fixed time and lag settings. Recording consumes no dynamics randomness and cannot write to live states. `[CLARIFIED]` Each module's build declaration states how its tests keep inside §6.4.

## 10. Order of execution, and what stops it

**10.1 Before any run.**

| Step | What | Gate |
|---:|---|---|
| 0 | L2 reviews this contract; Mike ratifies and freezes it | nothing is built or run before the freeze `[RULED]` |
| 1 | M1 to M4 are built and placed, one at a time | L2 SOUND on the bytes; Mike places |
| 2 | Mike issues the authorization | all four modules placed; canonical test log of the whole F10 suite |

**10.2 The authorization** `[RULED 10 Dec, P4]`. One authorization covers the whole fixed sequence, because nothing between its jobs is a choice. It covers the one run command and, should the process die, the reporting-only finalization of §10.4. It names the source commit (the commit of the last placement), the SHA-256 of every `f10/` source file, the frozen contract's SHA-256, the specification identity and the environment versions. It is committed once. `[CLARIFIED]` That commit comes after the source commit, so the preflight checks the named identities and does not require HEAD to equal the source commit. Its exact form is declared with M4.

**10.3 The run of record.** One process started by one command on the canonical machine, by Mike. The jobs run in this order and never out of it.

| Job | What | Keys |
|---:|---|---|
| 0 | Preflight: a clean working tree; every identity the authorization names; the declaration digest; the identities of the imported source (§12); the environment as authorized | none |
| 1 | Deterministic checks: F1 to F6, then the recorder on and off check | phase 4 |
| 2 | Qualification against planted truth | phase 1 |
| 3 | Calibration | phase 2 |
| 4 | Evaluation: matching, then the D1 contrasts | phase 3 |
| 5 | The execution record and the final report are written | none |

**Durable evidence** `[REPAIR C2]`. The runner writes its evidence as it goes. When a job ends, its results are written and closed before the next job starts. A journal line is written when a stream is opened, and another when it is completed, with its draw count. M4 declares the file and journal formats and how a write is made durable. The preflight refuses to start where the journal of an earlier attempt is present, so a closed attempt cannot be started again by mistake.

**10.4 What stops the sequence.**

| Event | Effect |
|---|---|
| Preflight refuses | Nothing starts and no key is instantiated. This is not the attempt `[ADDED]`. The cause is recorded and goes to Mike. |
| A fixture or the recorder check does not return its prescribed outcome (job 1) | Stop. Row 1 = disagreement. Row 2 = cannot tell. Jobs 2 to 4 are not run. |
| Qualification is not produced (job 2 ends in disagreement or unresolved) | Stop. Row 2 = cannot tell. Calibration and evaluation are not run. `[RULED 10 Dec, P5]` |
| No calibration candidate appears to match (job 3) | **Does not stop.** The selected candidate is evaluated `[A2 §5]`. |
| The match is failed or unresolved (job 4) | Row 2 = cannot tell. The contrasts are still computed and reported, uninterpreted. |
| Handled apparatus failure, the process still running: an unexpected exception, an unexpected nonfinite or invalid value, a record that does not match its stated identity `[REPAIR C2]` | Stop. Job 5 runs. The attempt closes as incomplete evidence `[A2 §6]`. Row 2 = cannot tell. Everything written so far is kept. |
| Abrupt termination, the process dies: power loss, a machine restart, a killed process `[REPAIR C2]` | The attempt is closed and is never resumed. Job 5 cannot run. Mike runs the reporting-only finalization. The attempt closes as incomplete evidence `[A2 §6]`. Row 2 = cannot tell. |

**Expected outcomes are not failures** `[REPAIR C1]`. F5's unavailable values and F6's refusal, caught inside the fixture harness, are prescribed outcomes. They are not apparatus failures and they stop nothing. A fixture that does not return its prescribed outcome is a deterministic disagreement. Only an unexpected exception or an unexpected invalid value is an apparatus failure. Every diagnostic record is kept.

**Row 1 once established** `[REPAIR C2]`. Row 1 is established when job 1 ends in a disagreement or when job 2 completes. An established value that is durably recorded is kept through any later failure, a failure of job 5 included, and the later failure is recorded beside it. If neither event had happened when the attempt stopped, Row 1 is unresolved. If the evidence supporting an established value did not survive, or fails its identity check, the report says that the support is lost and does not present the value as valid.

**Reporting-only finalization** `[REPAIR C2]`. One fixed command of M4, for use after an abrupt termination, or when job 5 itself fails. It reads the surviving evidence and writes the execution record and the report, both marked incomplete. It builds no generator, instantiates no key, advances no lattice, replays nothing, fills in no missing measurement and does not replace the attempt. A stream that the journal shows opened and not completed has unknown consumption: it is recorded as unknown and at most its declared total, and an assumed count is never written as an observed one. A surviving file with no completion line is listed as incomplete.

Job 5 runs after every handled stop that follows job 0, so such an attempt leaves its record and report. No job is rerun inside the attempt, and an interrupted attempt is not resumed. A stop is a completed outcome of this bounded attempt, never a reason to extend it. Whether a further attempt is made is a separate ruling by Mike, and the record states which keys had been opened when the attempt stopped.

**10.5 After the run** `[ADDED]`. Mike commits the execution record and the report. They go to L2 for a check of the arithmetic from the recorded accumulators and the retained evidence. `[CLARIFIED]` No stream is executed again for that check. L1 drafts the close record for Mike's ruling.

## 11. Execution record and final report

**11.1 The execution record**, `F10DependenceRecord` v1 `[A2 §6]`: one canonical JSON file, with the histories beside it.

- **Identities:** the specification and its SHA-256; the frozen contract's SHA-256; the commit; the SHA-256 of every `f10/` source file and of S2, S3 and S5; the authorization; Python, numpy and platform versions; the machine.
- **Completion:** for each job, whether it ran, whether it completed, and any stop with its cause; and whether the record was written by job 5 or by the reporting-only finalization `[REPAIR C2]`.
- **Streams:** every key opened, whether it was completed, and the number of draws it consumed, or "unknown, at most" its declared total where the journal cannot establish the count `[REPAIR C2]`.
- **Deterministic checks:** each fixture's values and its pass or fail; the recorder on and off comparison.
- **Qualification:** per case and replica pair, the integer accumulators and the seven scores; per case and quantity, the mean, standard deviation, interval, analytic answer, tolerance and verdict; the Row 1 value.
- **Calibration:** per candidate and trajectory, the active total; all candidate means; the selected j and its floor as a float64 hex literal; the flag of §5.3.
- **Evaluation:** per arm and replica pair, the integer accumulators, the seven scores and the occupancy totals for the whole retained segment and for each half; the ten match quantities; the four D1 contrasts; the reported contrasts of §5.7; the Row 2 value and, where it applies, its kind.
- **Retained histories** `[READING R9]`: for every qualification history and every evaluation trajectory, the bit-packed states of the T = 4096 retained ticks, each listed with name, size and SHA-256. `[CLARIFIED]` Active counts are kept at every tick of each trajectory's own horizon: ticks 0 to 5,120 for every completed calibration and evaluation trajectory, and ticks 0 to 64 for the two recorder-check trajectories. An interrupted trajectory keeps only its surviving prefix, marked incomplete; nothing is filled in. Calibration computes occupancy only, so its counts allow its direct recomputation.

A lattice trajectory passes through `exp`. It is reproducible on the writing machine and environment and is not claimed bit for bit across platforms. The canonical machine's record is the record. No output is called a Flight 9 run record.

**11.2 The final report** is computed from the execution record by `report.py`. It holds no free text beyond the fixed statements of this contract.

1. **Row 1, qualification against planted truth:** its value in the sentence form of §1.6; the deterministic checks; the 13 × 6 table of answers, tolerances, means, intervals and verdicts, with D2 shown beside D2a.
2. **Row 2, primary lattice ordering:** its value in the sentence form of §1.6; the four D1 contrasts with their adjusted intervals against δ; for "not ordered", the kind.
3. **Activity matching:** every candidate mean and the selected floors; each arm's actual floor and gain, achieved occupancy and interval; the ten match quantities; first-half and second-half occupancy. A failed match is shown, not removed.
4. **Reported, not gated:** per arm, D1, D2, D2a, L_1, L_4, L_16 and D3 with ordinary intervals; their adjacent contrasts; D1 beside D2a and the residual D2 − 2|E|·D1.
5. **Fixed statements of scope and limits:** §1.2 to §1.5; the lag-16 limit and the dependent checks of §4.7; that zero pairwise scores do not establish joint independence; that the comparison follows a path through both floor and gain.
6. **Stops, failures and anything unavailable, invalid or inadequate**, each with its cause. The prescribed outcomes of F5 and F6 are shown as passes `[REPAIR C1]`.
7. **Identities**, as in the record.

The forecasts of A2 are not restated by the instrument. The close record sets them beside the results.

## 12. Imported source, and what is not inherited

**12.1 The placed Flight 9 step is imported unchanged.** The successor calls `mfa_instrument.f9.dynamics.step(x, u, *, eta_floor, g, lam, mu, dt)` from S2 as it stands at the pin. It copies, edits and re-declares nothing. As read at the pin, the step computes the eight-neighbour active fraction from the state it is given, the activation probability 1 − exp(−(η_floor + g·λ_i·d_i)·Δt), and one synchronous advance from one supplied full-grid uniform: an inactive cell activates where u < that probability, and an active cell stays active where u ≥ q. Within the project its computation reaches S5 (`_moore_sum_a`) and S3 (`q_deact`) only. Importing S2 also loads other `f9` modules; none takes part in the step.

`[ADDED]` The preflight requires the LF-normalised SHA-256 of S2, S3 and S5 to equal the values in §0. A difference refuses the run. `[CLARIFIED]` It hashes the files the running interpreter actually imported, each module's own file, not another copy of the same name.

The successor passes a Boolean state, a full float64 array of ones for `lam`, and μ = .2 and Δt = 1 explicitly. It does not use the Flight 9 executor `run`, `F9RunSpec`, the Flight 9 run record or the Flight 9 stream keys.

**12.2 No Flight 9 qualification or result is inherited.** Flight 9 was discontinued at the Q3 placement before canonical qualification and scientific execution; no qualification result and no B or D determination exists (S1 §§2, 5). A later flight may inherit source identity and each component's evidence as its placement note states it, and nothing else; a different measurement needs its own qualification (S1 §10). This contract inherits the identity of S2 and the evidence its placement note states, limits included (`build_records/F9_M2_PLACEMENT_NOTE_2026-11-17.md`, `dcad23e31b50403b52faecd0aa195b0515cbabc5615d7b0ef72186c5b61d072e`, 7,248 bytes: L2's SOUND of round 2 on those bytes). That evidence concerns the step's mechanics under Flight 9's own tests. It qualifies no measurement here, and module M3 tests the step at this contract's grid sizes itself (§9). Flight 9 is not reopened and its qualification apparatus is not completed `[DIR]`.

## 13. Trace: what RN2 requires held fixed, and where

| RN2 requires fixed | Here | A2 |
|---|---|---|
| The three measurements; the reference of independence between whole cell histories; the two-replica estimator | §2, §3 | §2, §3 |
| D1 the single primary endpoint; D2, D2a, lag components and D3 reported, not gated | §1.1, §5.5, §5.7 | §6 |
| The thirteen planted cases and tolerances; the deterministic fixtures; the recorder on and off checks | §4 | §4 |
| The lattice settings; the nine-candidate calibration; the match requirement | §5.1 to §5.4 | §5 |
| The budgets; the stream declaration | §7, §6 | §6 |
| The three terminal outcomes and their rules; no extension, added gain, lag selection or rerun | §5.6, §1.7 | §6 |
| The scope | §1.2 | §1 |

| RN2 asks the contract to add | Here |
|---|---|
| Where the successor code and records live; names of the specification and record types | §8 |
| The order of execution and what stops the sequence | §10 |
| The modules, each reviewed by L2 before placement | §9 |
| The execution record and the final report, leading with qualification | §11 |
| The placed step imported unchanged; nothing inherited from Flight 9 | §12 |

## 14. Notation rows to append (append-only; the table governs)

| Object | O (Overview) | C (this contract) | Nature |
|---|---|---|---|
| Mean neighbour covariance | none | D1 | C-only |
| Excess variance of the total count; all-pairs mean covariance | none | D2; D2a | C-only |
| Mean lagged neighbour covariance | none | L_ℓ at ℓ = 1, 4, 16; D3 their mean | C-only. No correspondence to Ψ is stated. |
| Declared resolution | none | δ = .001 covariance units | C-only |
| Gain | g₀ | literal g in η + g·λ_i·d_i; Flight 9's κ is not used | as Flight 8's row |
| Occupancy | ρ | p the target; achieved occupancy the mean of X over cells and retained ticks | projection |
| Planted persistence | none | r_M (A2 writes r) | C-only; not the base r |

The measurement names D1, D2 and D3 are unrelated to the rulings named D2 and D5 (`rulings/D2_RULING_RECORD.md`, `rulings/D5_RULING_RECORD.md`).

## 15. Rulings of record, readings, and what goes to L2 in round 2

**15.1 Mike's rulings of 10 December.** Given in the L1 chat, in answer to two questions put to him after L2's round 1. He chose "Accept all" for L2's repairs and clarifications and "Accept all six" for P1 to P6; L1 had marked both options as its recommendation, and L2 had recommended each.

| | Ruling | Where |
|---|---|---|
| P1 | Accepted: the locations, the test file names and the version string | §8.1, §8.3 |
| P2 | Accepted: retained histories kept outside the repository, with their identities committed | §8.2 |
| P3 | Accepted: four modules, in the stated order | §9 |
| P4 | Accepted: one authorization for the whole fixed sequence; one run command | §10.2 |
| P5 | Accepted: qualification not produced stops the sequence before calibration and evaluation | §10.4 |
| P6 | Accepted: phase 0 for tests, and the pre-run boundary | §6.4 |
| L2's round-1 repairs and clarifications | Accepted in full | §17 |

Kept as declared: an interrupted process, a machine restart included, is incomplete execution. Under A2 §6 the attempt then closes and a rerun needs Mike's separate ruling. §10.4 now says how such an attempt is reported.

**15.2 Readings, with L2's round-1 dispositions.** R1 case numbers (§4.1), R2 availability by component (§3.5), R3 closed containment and strict comparisons (§3.4), R6 the calibration choice on integer totals and the descriptive flag (§5.3), R7 the occupancy score and same-index differences (§5.4), R8 the kind labels (§5.6), R10 what the two types denote (§8.3) and R11 renamed letters (§4.2): accepted. R4 the qualification result (§4.4): repaired under F10-C1. R5 absent variation (§3.5): accepted, with its gate scope now explicit. R9 what is retained (§11.1): accepted, with the horizons now exact.

**15.3 What L2 is asked in round 2.**

1. Do §4.4, §4.5 and the "expected outcomes" paragraph of §10.4 close F10-C1?
2. Do §§10.2 to 10.4 and §11.1 close F10-C2: the handled stop against abrupt termination, durable evidence, the reporting-only finalization, unknown consumption, and Row 1 once established? Is L1's added refusal to start over an earlier attempt's journal sound?
3. Are the clarifications as you asked: R5's scope, with the D1 arm scores listed among what Row 2 reads (§3.5), the module-test routes and the g = 0 limit on the 32×32 test (§§6.4, 9), the horizons (§11.1), and the imported-file and commit points (§§10.2, 12.1)?
4. Does any change alter a declared item, or anything you cleared in round 1? The packet carries the full difference between v0.1 and v0.2. Check that it accounts for every changed line.
5. Is v0.2 freezable?

L2 remains bound by §6.4 in its own review: no coupled lattice run beyond 8×8 cells and 64 advances, and no key of phases 1 to 4.

## 16. What this contract does not claim

Nothing about coherence, Ψ, a collective mode, a second transition, P4, the activation boundary, or any world with Q on. Nothing about a single observed record. No general sensitivity to dependence: qualification covers the declared constructions only. The fading-trace experiment and its stronger controls are not carried in `[DIR]`. Part B is held and nothing here builds toward it. Gemini's pre-freeze audit is at Mike's word.

## 17. Changes from v0.1

v0.1 is `fd20800534e666da3619bc3e90da468908a5c905d7902fe2dd4d40e6f7739342`, 49,527 bytes. No declared item changed. No number in Appendix A changed.

| # | Change | Where | Source |
|---:|---|---|---|
| 1 | "Qualified" now means every fixture returns its prescribed outcome, F5's unavailable values and F6's refusal included, and all 78 stochastic intervals are available, valid, adequate and inside their bands | §4.4, §4.5, §11.2 | F10-C1 |
| 2 | Expected fixture outcomes are not apparatus failures; only an unexpected exception or invalid value is | §10.4 | F10-C1 |
| 3 | A handled stop is separated from an abrupt termination; job 5 is promised only after a handled stop; the preflight refuses to start over an earlier attempt's journal | §10.3, §10.4 | F10-C2; the journal refusal is L1's addition |
| 4 | Durable evidence as the run goes: job results closed before the next job; a journal of streams opened and completed | §10.3, §9 (M4), §11.1 | F10-C2 |
| 5 | A reporting-only finalization after an abrupt termination or a failure of job 5; it executes nothing | §10.2, §10.4, §9 (M4) | F10-C2 |
| 6 | Unknown stream consumption is recorded as unknown, at most the declared total | §10.4, §11.1 | F10-C2 |
| 7 | Row 1, once established and recorded, is kept through a later failure | §10.4 | F10-C2 |
| 8 | The absent-variation rule's scope: all six quantities in qualification; in the lattice only what Row 2 reads | §3.5 | L2 on R5; listing the D1 arm scores is L1's choice |
| 9 | The 32×32 step test is at g = 0 only; the module-test routes are tabulated; no key of phases 1 to 4 is replayed outside the run | §6.4, §9, §10.5 | L2 Q6 |
| 10 | Count horizons by trajectory: 0 to 5,120, 0 to 64 for recorder checks, the surviving prefix if interrupted | §11.1 | L2 on R9 |
| 11 | The preflight hashes the files actually imported; the authorization's own commit follows the source commit | §10.2, §12.1 | L2 Q3 |
| 12 | Signed integer differences; no range check of per-pair scores against population bounds | §3.3 | L2 Q3 |
| 13 | P1 to P6 recorded as accepted by Mike; §15 rewritten for round 2 | §§6.4, 8, 9, 10, 15 | Mike, 10 December |
| 14 | Header, tags, §0 identities and method brought up to date; this section added | top, §0, §17 | n/a |

## Appendix A — design arithmetic

Unchanged from v0.1. L2 recomputed it independently in round 1 and asked for no correction.

From `f10_contract_arith_d1.py` (identity in §0), run in L1's container (Python 3.13.18, numpy 2.5.3, scipy 1.18.1). Deterministic: no random number, no stream key, no lattice step.

**A.1 Rule constants** (float64 in L1's container; the canonical machine's values are of record).

| Quantity | Value | Hex |
|---|---:|---|
| q = 1 − exp(−.2) | 0.18126924692201818 | `0x1.733d4a7a67a9cp-3` |
| ceiling 1/(1 + q) | 0.84654705318508572 | |
| η_ind(.25) | 0.062325592598896105 | `0x1.fe923dbd5083bp-5` |
| η_ind(.5) | 0.20000000000000004 | `0x1.999999999999bp-3` |

**A.2 Critical values**, 23 degrees of freedom, by 200-point Gauss–Legendre quadrature of the density with bisection, and by scipy's quantile. The two agree to better than 10⁻¹³.

| Probability point | Value |
|---|---:|
| .975 | 2.068657610419 |
| .99375 | 2.709720420119 |
| .9975 | 3.103996963141 |

**A.3 Planted answers.** As tabulated in §4.1, derived by the script from the constructions on the 8×8 edge set (256 edges). All 32 local pairs are Moore edges; none of the 32 distant pairs is. Exactly: L_16 = 805306368/152587890625 = .0052776558133 in case 9 and 1073741824/152587890625 = .0070368744178 in case 10; D3 = .0773592186 and .1031456248; D2a = 1/252 in cases 11 and 12 and −1/252 in case 13.

**A.4 Fixtures**, by explicit sums in integers and rationals.

| Fixture | acc_D1 | acc_D2 | acc_L1 | acc_L4 | acc_L16 | D1 | D2 | D2a | L_1 | L_4 | L_16 | D3 |
|---|---:|---:|---:|---:|---:|---|---|---|---|---|---|---|
| F1, F2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| F3 | −1298 | −1814 | −1546 | 1138 | −628 | −649/16384 | −907/64 | −907/258048 | −773/32256 | 569/30720 | −157/12288 | −23507/3870720 |
| F4 | 16384 | 258048 | −10752 | −10240 | −8192 | 1/2 | 2016 | 1/2 | −1/6 | −1/6 | −1/6 | −1/6 |
| F5 | −323 | −454 | −358 | 217 | unavailable | −323/8192 | −227/16 | −227/64512 | −179/7680 | 217/12288 | unavailable | unavailable |

In every fixture acc_D2 equals twice the direct sum over all unordered pairs (F3: −1814 = 2 × −907). Decimals: F3 has D1 = −.03961181640625, D2 = −14.171875, L_1 = −.0239645337301587, L_4 = .0185221354166667, L_16 = −.0127766927083333, D3 = −.00607303034060847.

**A.5 Budgets, sizes and keys.**

- 13 × 24 × 2 = 624; 2 × 2 × 9 × 4 = 144; 2 × 3 × 24 × 2 = 288.
- Lattice advances: (144 + 288) × 5,120 = 2,211,840. Full-grid uniforms per lattice stream: 5,121.
- Bit-packed sizes: 32,768 bytes per 8×8 history; 524,288 bytes per 32×32 retained segment; 20,447,232 bytes for qualification; 150,994,944 bytes for evaluation.
- Calibration: 16,777,216 cell-ticks per candidate; target totals 4,194,304 and 8,388,608. Evaluation: 8,388,608 cell-ticks per replica pair.
- Distinct key tuples of phases 1 to 4: 1,058 = 624 + 144 + 288 + 2, counted as tuples; none was instantiated.
- Accumulator bounds at 32×32, T = 4096: |acc_D2| ≤ 4,294,967,296 and |acc_Lℓ| ≤ 33,554,432.

**A.6 Forecasts carried by reference** (calculations; no rule reads them). The script reproduces A2's mean-density closure table and first-order coefficients.

| Target | Gain | Best j | Floor | Closure occupancy | Floor's share of mean hazard |
|---:|---:|---:|---:|---:|---:|
| .25 | .1 | 5 | .03895350 | .25660610 | .60 |
| .25 | .2 | 2 | .01558140 | .27110944 | .22 |
| .50 | .1 | 6 | .15000000 | .50000000 | .75 |
| .50 | .2 | 4 | .10000000 | .50000000 | .50 |

First-order D1 increase per .1 of gain: .00589 at p = .25 and .00275 at p = .5. D1 interval half-widths in the shared-Markov cases 9 and 10: .004018 and .003520, as in A2 §4.

*Draft 2 by L1, 10 December 2026. Not ratified. Nothing has been built or run.*
