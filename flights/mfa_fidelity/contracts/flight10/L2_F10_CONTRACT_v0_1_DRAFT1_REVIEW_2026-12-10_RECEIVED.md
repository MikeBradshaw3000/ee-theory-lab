# L2 review — Contract F10 v0.1, draft 1

**To:** Mike Bradshaw, Theory Architect  
**From:** L2  
**Date:** 10 December 2026  
**Object:** the submitted Contract F10 v0.1 draft 1; answers to its §15.3 Q1–Q7 and a freeze recommendation.

## 1. Receipt against PACKET_MANIFEST.txt

The receipt was computed and reported before the substantive review.

- **Archive:** `F10_CONTRACT_v0_1_L2_PACKET_2026-12-09.zip`.
- **Archive size:** 73,107 bytes.
- **Computed archive SHA-256:** `04e47bd8964f9e66ca7b3d14ca7b63adcf75dbb244ba0d1a38a05205991dfd07`.
- **Manifest size:** 1,024 bytes.
- **Computed PACKET_MANIFEST.txt SHA-256:** `bdbb439a652aeb9c276263f119552aa59ee67569f3308d30e7c89167fec4ce75`.
- **Contents:** 9 payload files plus the manifest; 10 archive members. No missing, extra or duplicate files.

| # | Payload file | Computed bytes | Computed SHA-256 | Against manifest |
|---:|---|---:|---|---|
| 1 | `FLIGHT_10_CONTRACT_v0_1.md` | 49,527 | `fd20800534e666da3619bc3e90da468908a5c905d7902fe2dd4d40e6f7739342` | Match: digest and size |
| 2 | `f10_contract_arith_d1.py` | 13,294 | `3bcb78a5c426d39fe22d98e264473645a53b0909df3684c7e737527c0252ea0b` | Match: digest and size |
| 3 | `f10_contract_arith_d1_output.txt` | 8,097 | `3e345878cbbbb2ee1761e5b3772b88e26c0b33f5479cd3e4ee32ebee5bef3f03` | Match: digest and size |
| 4 | `RULING_NOTE_TO_L1_F10_AND_Q_DRAFT2_2026-12-09.md` | 4,211 | `f8db4cdfe5be98140be7d74500cf79a1b1b67885a50f5f3edde223bd9ab194da` | Match: digest and size |
| 5 | `F10_MEASUREMENT_DECLARATION_AND_DESIGN_DRAFT2_2026-12-08.md` | 22,971 | `dabd38ea389d809edd5848967ccc2cd3e2d7851ce8a67e76a7e06084de4f03e6` | Match: digest and size |
| 6 | `RULING_NOTE_TO_L1_F10_AND_Q_DRAFT1_2026-12-08.md` | 4,786 | `69cc0c45d17392e4bf68c67bc28e7ce928a714e6f9c337e76dc5984eb841f7a4` | Match: digest and size |
| 7 | `DIRECTION_TO_L1_FLIGHT10_2026-12-08.md` | 6,566 | `28c609bf99c086d60203404fbdfc5806562b47b5d04cb4035bcd75e5cf7961a4` | Match: digest and size |
| 8 | `L2_F10_QUICK_TEST_CONSULTATION_RETURN_2026-12-08.md` | 39,021 | `8b8a8f6786071f49a9e948d8ae144b42c9c9819fe9992e9bad5313538045d52e` | Match: digest and size |
| 9 | `L2_F10_Q_ROUND2_RETURN_2026-12-08.md` | 29,293 | `6571b7702c57ac24935218c7a37331ffd4069cf83902edbc7da1a3e38bf33a0e` | Match: digest and size |

**Receipt result:** all nine payload files match both the manifest digest and the manifest byte size. The manifest does not self-list; its digest and size above are independently measured. No separately supplied expected archive digest was available, so the archive digest is reported as computed, without inventing an external comparison.

**Citation keys used below:** **C** is `FLIGHT_10_CONTRACT_v0_1.md`; **A2** is the measurement declaration/design draft 2; **RN2** is the ruling note dated 9 December; **RN1** is the ruling note draft 1 dated 8 December. Their byte identities are in the receipt above. **S1–S5** and the M2 placement note are the pinned repository sources in §2. Section references identify the governing evidence; numerical results labeled independent computation come from the reproduced audit in Appendix B.

## 2. Pinned repository and review method

I made a fresh clone of [ee-theory-lab](https://github.com/MikeBradshaw3000/ee-theory-lab) and checked out the requested commit detached:

- **Commit:** `d8b6f4cc1b02a48cf6cfbdcfedce79bf8e904945`.
- **Tree:** `533d735a5d1efbab9f074191aa07d9cf90dd9b78`.
- **Commit description:** `CLOSE Flight 9: discontinued at the Q3 placement, before canonical execution`.
- **Commit timestamp:** 2026-12-08 11:00:17 −0500.
- **Working tree:** clean after checkout and after the source review. No repository file was changed.

The following are my measured byte identities, not identities copied without checking. Paths are relative to `flights/mfa_fidelity/` at that commit.

| ID | Source path | Bytes | Computed SHA-256 | Match |
|---|---|---:|---|---|
| S1 | `governance/f9_stage1/FLIGHT_9_CLOSE_RECORD_v1_0.md` | 22,319 | `a5eee4f8ffb034e18b464be98c998d036736fc252dfde8bfe83a01c0daa11385` | Yes |
| S2 | `instrument/mfa_instrument/f9/dynamics.py` | 30,952 | `34bc6843c9a354746a2cccd4f32c7422456aff9acc17b1cb6df1b48a21d1f82e` | Yes |
| S3 | `instrument/mfa_instrument/f9/config.py` | 11,239 | `5295fef5e21e8350a41d5a57d11f8589272714dc75a179a282043f989f6bf6bb` | Yes |
| S4 | `instrument/mfa_instrument/f9/streams.py` | 10,856 | `5e6bb8afad20530d06a91f2cf6d0c937ac22aa004b207c0c14ce4f00d0981b06` | Yes |
| S5 | `instrument/mfa_instrument/dynamics.py` | 15,781 | `483b8a378ebc6186c49f8627dd5897ef59312ed953b5a33f507cdf5eb12ae7a8` | Yes |
| M2 placement note | `build_records/F9_M2_PLACEMENT_NOTE_2026-11-17.md` | 7,248 | `dcad23e31b50403b52faecd0aa195b0515cbabc5615d7b0ef72186c5b61d072e` | Yes |

All six match the contract. The five S-files and the placement note contain no carriage returns in this checkout. The stated new locations `design/flight10/`, `contracts/flight10/`, `instrument/mfa_instrument/f10/` and `governance/f10/` do not already exist at the pin.

The source supports §12's account. `f9.dynamics.step` computes the Moore-neighbour fraction through S5, computes `1 − exp(−(eta_floor + g*lam*d)*dt)`, and synchronously selects activation or survival using the supplied uniform array and S3's `q_deact`. The contract explicitly supplies the parameters that differ from F9's executor settings. The step does not enforce the new wrapper's validation requirements. The F9 stream constructor validates seven-element F9 keys, so it is correctly excluded from the new nine-element F10 key system. The close record permits inheritance of source identity and the component evidence stated in its placement note; it permits no inherited qualification or scientific outcome. [C §12; S1 §§2, 5, 10; S2 `local_density`, `activation_probability`, `step`; S3 `q_deact`; S4 `_check_key`, `generator_from_key`; S5 `_moore_sum_a`; M2 placement note.]

**Method and §6.4 compliance.** I compared C with A2 and the governing ruling notes, inspected the pinned source, and used independent deterministic arithmetic for Appendix A. The audit used Python 3.12.16 and mpmath 1.3.0 on Linux. It used exact integer/rational fixture sums, a 70-digit incomplete-beta computation of Student quantiles, scalar algebraic closure calculations, and deterministic propagation of a four-state Markov transition matrix. That matrix calculation propagates probabilities; it samples no trajectory.

**No random generator was constructed, no stream key of any phase was instantiated, no lattice advance was executed, and no D1, D2 or D3 estimate was obtained from a coupled lattice.** The fixture arrays are the explicit constructed histories required by the contract. I did not run the F9 suite or build any F10 instrument module. This is a contract review and arithmetic audit, not a qualification result. The independent arithmetic source is included in Appendix B of this return.

## 3. Overall disposition and the seven answers

**Contract F10 v0.1, draft 1 is not freezable as submitted.** Its scientific declarations preserve A2, and Appendix A's arithmetic is sound. Two operational specification defects require a short repair before freeze:

1. **F10-C1 — expected fixture outcomes versus failure rules.** The qualification and apparatus rules must explicitly treat F5's expected unavailability and F6's expected invalid-input rejection as successful fixture outcomes.
2. **F10-C2 — interruption, retained evidence and finalization.** A terminated process cannot guarantee Job 5. The contract needs truthful handling of surviving evidence, a reporting-only finalization path after an abrupt stop, and preservation of a qualification disposition already established before a later reporting failure.

These repairs preserve the accepted experiment. They do not call for different cases, tolerances, gains, floors, durations, replication counts, streams or endpoints. Two related drafting clarifications should be included in the same revision: restrict M3's 32×32 advance test explicitly to `g = 0`, and distinguish the 64-advance recorder horizon from the 5,120-advance calibration/evaluation horizon. The details follow under Q5–Q7.

| Question in C §15.3 | Answer |
|---|---|
| Q1. Does any clause change an A2 declaration? | **Scientific declarations preserved in substance.** No concealed redesign found in §§2–7. The literal F5/F6 qualification conflict must be repaired; it cannot be accepted as an operative reading of A2. |
| Q2. Are R1–R11 correct readings? | **Accept R1–R3 and R5–R11 in the scopes stated below; repair R4.** R9 also needs precise trajectory-horizon wording. No reading is a justified route to a new scientific gate. |
| Q3. Are the added arithmetic, stream and preflight provisions sound? | **Yes in substance.** The accumulators, literal critical values, fixture answers and fixed synthetic consumption preserve the declarations. Expected-error handling and interruption semantics need the identified repairs. |
| Q4. Does independent recomputation confirm Appendix A? | **Yes.** All displayed constants, planted answers, defined fixture values, counts, bounds and A.6 calculations agree. |
| Q5. Are the stops complete and consistent; should P5 stand? | **Not yet complete. Accept P5.** Stop before calibration/evaluation when qualification is not produced. Repair F10-C1 and F10-C2. |
| Q6. Is §6.4 suitable for protecting the prediction and building the modules? | **Yes, with explicit application to the module tests.** No enlargement of the permitted coupled envelope is needed. |
| Q7. Is anything needed for the contract still missing? | **The two operational repairs, associated scope clarifications, and Mike's rulings on the six disclosed proposals.** Serialization and similar implementation details may be settled in the assigned reviewed modules. |

## 4. Q1 — item-by-item preservation of A2

I found no substituted estimand, estimator, planted law, tolerance, scientific setting, calibration rule, matching family, primary decision threshold, budget or phase-1–4 stream mapping. RN2's withdrawal of the phrase “mostly floor-driven” is correctly carried in C §1.3. The contract also retains the restrictions to a two-copy laboratory estimator, weak coupling, fixed uniform conditions, Q off, and no coherence or transition claim. [A2 §§1–6; RN2, “What the contract must hold fixed”; C §§1–7.]

| Declared item | A2 | C | Review |
|---|---|---|---|
| D1, D2, D2a, lag components and D3 | §2 | §2 | Same pair sets, formulas, units, lags 1/4/16 and averaging. No self-pair or time wrap is introduced. |
| Reference and D1–D2 identity | §2 | §2 | Whole-history independence retained. Signed estimates, non-neighbour residual and limits on interpretation retained. |
| Two-copy estimator | §3 | §§3.1–3.3 | Same unbiased replica-difference construction. Integer accumulation expresses the same sums. |
| Replication and uncertainty | §§3, 5, 6 | §§3.4, 5.4, 5.5 | Same 24 independent pairs, ordinary 95% intervals, four-contrast adjustment and ten-quantity matching adjustment. |
| Availability and inadequate evidence | §3 | §3.5 | Component-specific availability is correct. Required evidence remains the scope of gates; see R4/R5 below. |
| Thirteen planted cases and tolerances | §4 | §§4.1–4.4 | Same constructions, stationary starts, parameters, tolerances and six qualification quantities per case. |
| Deterministic fixtures | §4 | §4.5 | The specified fixtures are retained. Choosing F3's first 16 ticks makes the existing short-history test concrete. Exact build-test answers introduce no new stochastic criterion. |
| Recorder noninterference | §4 | §4.6 | Same two short trajectories, settings, starts, state comparison and generator-state comparison. |
| Precision and dependent-check limits | §4 | §4.7 | Lag-16 sensitivity limit and dependent-check caveats retained; forecasts remain forecasts. |
| Lattice world and observation segment | §5 | §5.1 | Same 32×32 grid, λ=1, μ=.2, Δt=1, gains, targets, Bernoulli starts, 5,120 advances and 4,096 retained states. |
| Independent floors | §5 | §5.2 | Same analytic formula and stationary-balance ceiling. Expressions govern rounded displays. |
| Nine-candidate calibration | §5 | §5.3 | Same nine floors, four trajectories each, closest retained occupancy and lowest-j exact tie. Selected candidate is evaluated even if the descriptive flag is raised. |
| Matching | §5 | §5.4 | Same six target deviations and four adjacent differences, ±.03 bands and paired occupancy scores. First/second halves are correctly specified. |
| Primary contrasts and terminal outcomes | §6 | §§5.5–5.7 | D1 alone carries ordering. Same four contrasts, δ=.001 and strict bounds. Secondary measurements remain reported, not gated. |
| Maximum budgets and one attempt | §6 | §§1.7, 7, 10 | Maxima retained; no extension, scientific rerun or changed settings is introduced. Interruption reporting needs repair. |
| Keys and lattice draw consumption | §6 | §§6.1–6.2 | Same nine-field key, IDs, unused zero fields and one initialization grid plus one grid per advance. |
| Specification, record and retained evidence | §6 | §§8–11 | Concrete implementation structure is added as requested. Counts suffice for occupancy-only calibration recomputation; the short-trajectory wording needs correction. |

P5 is a disclosed procedural addition within RN2's request for execution order and stops. A2 calls the budgets maxima; it does not require spending the coupled budget after the instrument has failed to qualify. P5 therefore does not disguise a changed sample count for an executed case or a changed outcome rule. [A2 §§4, 6; RN2, “What the contract adds”; C §§10.4, 15.1.]

## 5. Q2 — readings R1 to R11

| Reading | Disposition | Reason and scope |
|---|---|---|
| **R1: case numbers** | Accept | The tuple ordering and local-before-distant convention implement A2's stream declaration. Calibration correctly uses global gain IDs 1 and 2 for .1 and .2. |
| **R2: availability by component** | Accept | D1 and D2 remain defined at T=16; L16 and D3 do not. D2 does not need a neighbour edge set. This unpacks A2's “affected measurement” correctly. |
| **R3: containment and strict comparisons** | Accept | Closed containment in the tolerance band, strict separation from it, and strict comparisons against δ preserve the specified rules. Equality at δ is unresolved. |
| **R4: qualification result** | Repair | Failed deterministic checks and disjoint stochastic intervals may establish disagreement, but the global availability/validity veto must exclude the expected results of F5 and F6. F10-C1 supplies the repair. |
| **R5: absent variation / zero SE** | Accept with explicit gate scope | Required stochastic evidence with zero SE cannot produce a qualification pass or a resolved lattice result. Reported-only secondary lattice endpoints must not become additional gates. |
| **R6: calibration totals and flag** | Accept | All candidates have one common denominator; minimizing the exact integer distance is identical to minimizing occupancy distance. The .03 point-mean flag is descriptive and does not stop evaluation. |
| **R7: occupancy scores and differences** | Accept | The pair denominator is exactly 2×4,096×1,024=8,388,608. Same-index differences between independent arms implement A2. |
| **R8: kinds of not-ordered result** | Accept | The labels refine reporting only. The fallback correctly avoids calling a wide interval that extends below −δ “negligible.” No outcome threshold changes. |
| **R9: retained evidence** | Accept substance; clarify horizons | Packed qualification/evaluation histories and calibration counts support the required recomputations. Counts through 5,120 cannot be required of a recorder check ending at 64 or an interrupted prefix. |
| **R10: type meanings** | Accept | One frozen specification of the experiment and one execution record are reasonable exact meanings for the two names A2 declared. |
| **R11: letters** | Accept | `r_M` and row/column letters remove collisions without changing a parameter, coordinate or construction. |

**R5 is not permission to promote secondary lattice quantities into gates.** Qualification still checks all six declared quantities in every planted case. In the lattice application, adequacy applies to required matching and primary D1 evidence. A zero SE in reported-only D2, D2a, a lag component, D3 or their secondary contrasts is flagged; by itself it must not change Row 2. M3's reviewed declaration should list its adequacy inputs explicitly, including its treatment of D1 arm scores and their primary contrasts. [A2 §§3, 6; RN2's fixed primary-endpoint rule; C §§3.5, 5.5–5.7.]

I do not find that A2 requires an inadequate stochastic interval to erase every diagnostic disagreement. A2 separately says that a disjoint interval is disagreement and that zero SE blocks a qualification pass or a resolved lattice ordering. A disjoint degenerate interval may therefore be recorded as disagreement **with the inadequacy flag retained**, without claiming valid Student coverage or a conclusive null. Requiring inadequacy to override all diagnostic disagreement would be an additional priority choice, not an obvious correction of A2. This does not weaken F10-C1: expected validation-test outputs are a different issue. [A2 §§3–4; C §§3.5, 4.4.]

## 6. Q3 — additions and their mathematical effect

### Integer accumulators and fixed fixture answers

The accumulators are correct. For identically distributed independent copies a and b, including nonstationary observation times,

\[
\frac12\mathbb E[(X_i^a(t)-X_i^b(t))(X_j^a(s)-X_j^b(s))]
=\mathbb E[X_i(t)X_j(s)]-p_i(t)p_j(s)=C_{ij}(t,s).
\]

The denominator 2T|E| for D1 and the denominator 4|E|(T−ℓ) for each bidirectional lag follow directly. Also,

\[
\left(\sum_i\Delta_i\right)^2-\sum_i\Delta_i^2
=2\sum_{i<j}\Delta_i\Delta_j,
\]

which gives the D2 accumulator and the exact finite-record identity. All required accumulators fit well within int64. This is exact re-expression of A2's estimator, not a changed estimator. [A2 §3; C §§3.2–3.3; independent arithmetic in §7 and Appendix B.]

The build tests' additional exact answers are sound. They detect a common error that might otherwise affect both the recorder and its direct comparator. They do not change the stochastic qualification tolerances or add a run-of-record gate. The implementation must retain signed intermediate values and avoid Boolean subtraction or narrow-integer overflow. Per-pair estimates must not be rejected merely for exceeding population covariance bounds: F4 legitimately has D1=1/2 and D2=2,016. [C §4.5 and Appendix A.4; arithmetic below.]

### Critical values, synthetic streams and preflight

| Addition | Disposition |
|---|---|
| Three literal Student critical values | Sound. All are correctly rounded to the declared twelve decimal places; probability points and degrees of freedom agree with A2. |
| Fixed float64-uniform synthetic consumption | Sound. Fixed draw counts/order preserve the planted probability laws and make consumption reproducible. The exact order can be fixed in M2's reviewed source before any phase-1 run. |
| Independent direct scorer and fixture answers | Sound. They strengthen implementation checking without selecting new cases or tolerances. |
| Source/specification/environment preflight | Sound in purpose and scope. It enforces identity and does not confer inherited F9 qualification. It must fail before any protected key is instantiated. |
| Full record/report structure | Appropriate addition, subject to F10-C1/F10-C2 and the trajectory-horizon clarification. |

The preflight must bind the source actually imported by the running interpreter, not merely hash another copy bearing the same relative filename. M4 must also distinguish the last-placement **source commit** named in the authorization from the later commit that adds the authorization itself. The present contract does not demand the erroneous check `HEAD == last_placement_commit`; these are implementation obligations for the reviewed M4, not additional scientific choices. [C §§9–12.]

## 7. Q4 — independent recomputation of Appendix A

**All numerical checks pass.** The independent computation did not merely rerun L1's script. Edges were found by toroidal distances over unordered cell pairs; fixture D2 was computed from all-pair products and independently checked by the count-square identity; quantiles came from the incomplete-beta CDF; the closure used an inverse stationary relation; D1 precision used four-state probability propagation. The source and execution-output identities are recorded in Appendix B.

### A.1: constants and floors

| Quantity | Recomputed value | Hex where declared |
|---|---:|---|
| q=1−exp(−.2) | 0.18126924692201818 | `0x1.733d4a7a67a9cp-3` |
| Stationary-balance ceiling | 0.8465470531850857 | — |
| η_ind(.25) | 0.062325592598896105 | `0x1.fe923dbd5083bp-5` |
| η_ind(.5) | 0.20000000000000004 | `0x1.999999999999bp-3` |

The nine-point grids also agree. Mathematically the second independent floor is .2; the displayed last-place difference is the evaluation of the declared floating-point expression. C already distinguishes expressions, displayed approximations and the canonical machine's values. [C §§5.2–5.3, Appendix A.1; independent computation.]

### A.2: Student critical values, 23 degrees of freedom

| CDF probability | Independent quantile | Contract literal | Absolute rounding error |
|---:|---:|---:|---:|
| .975 | 2.068657610419048651508524782283 | 2.068657610419 | 4.8652×10⁻¹⁴ |
| .99375 | 2.709720420119225177086575933525 | 2.709720420119 | 2.2518×10⁻¹³ |
| .9975 | 3.103996963140881575001584318626 | 3.103996963141 | 1.1842×10⁻¹³ |

All three are correctly rounded. This confirms the constants; it does not upgrade the stated approximate Student intervals into exact finite-sample coverage guarantees.

### A.3: planted answers and geometry

The edge counts are 256 on 8×8 and 4,096 on 32×32. All 32 local pairs are Moore edges; none of the 32 distant pairs is. Both pairings partition all 64 cells once. The thirteen population-answer rows agree with their declared laws:

- Cases 1–4: all cross-cell quantities are zero, including positive lags despite within-cell persistence.
- Cases 5–8: neighbour covariance is θp(1−p), and D2=N(N−1)θp(1−p); positive lags are zero.
- Cases 9–10: L16 is exactly `805306368/152587890625` and `1073741824/152587890625`; D3 is .0773592186044416 and .10314562480592214.
- Cases 11–13: (D1,D2,D2a) is (1/32,16,1/252), (0,16,1/252), and (−1/32,−16,−1/252), respectively; positive-lag means are zero.

These checks confirm every entry of C §4.1 and Appendix A.3. They are analytic truths of the constructed worlds, not sampled qualification results.

### A.4: fixture accumulators and exact answers

| Fixture | acc_D1 | acc_D2 | acc_L1 | acc_L4 | acc_L16 |
|---|---:|---:|---:|---:|---:|
| F1/F2 | 0 | 0 | 0 | 0 | 0 |
| F3 | −1,298 | −1,814 | −1,546 | 1,138 | −628 |
| F4 | 16,384 | 258,048 | −10,752 | −10,240 | −8,192 |
| F5 | −323 | −454 | −358 | 217 | unavailable |

| Fixture | D1 | D2 | D2a | L1 | L4 | L16 | D3 |
|---|---|---|---|---|---|---|---|
| F1/F2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| F3 | −649/16384 | −907/64 | −907/258048 | −773/32256 | 569/30720 | −157/12288 | −23507/3870720 |
| F4 | 1/2 | 2016 | 1/2 | −1/6 | −1/6 | −1/6 | −1/6 |
| F5 | −323/8192 | −227/16 | −227/64512 | −179/7680 | 217/12288 | unavailable | unavailable |

Every value matches Appendix A.4 exactly. The all-pairs identity holds in integer arithmetic in all five defined fixtures. The non-neighbour residual D2−2|E|D1 is 391/64 for F3, 1,760 for F4 and 6 for F5, matching direct non-neighbour sums. F6 is an input-validation requirement; no F10 implementation yet exists whose rejection behavior could be executed in this review.

### A.5: budgets, sizes, denominators and bounds

| Quantity | Independent result |
|---|---:|
| Qualification histories | 624 |
| Calibration trajectories | 144 |
| Evaluation trajectories | 288 |
| Distinct phase-1–4 keys, counted without instantiation | 1,058 |
| Calibration/evaluation lattice advances | 2,211,840 |
| Uniform grids per full calibration/evaluation stream | 5,121 |
| Packed qualification history bytes | 20,447,232 |
| Packed evaluation history bytes | 150,994,944 |
| Total packed history bytes | 171,442,176 |
| Calibration cell-ticks per candidate | 16,777,216 |
| Calibration target totals | 4,194,304 and 8,388,608 |
| Evaluation occupancy denominator per replica pair | 8,388,608 |

The byte total is approximately 171 MB in decimal units, before record/container overhead. The published accumulator bounds are conservative and valid. The sharper D2 bound is T·N(N−1)=4,290,772,992, below the published 4,294,967,296. The exact lag bounds are 33,546,240, 33,521,664 and 33,423,360, each below the published common bound 33,554,432. All fit safely within signed int64. These are counts and algebraic bounds, not executed lattice workloads.

### A.6: carried forecasts reproduced here

| Target | Gain | Selected j in scalar closure | Floor | Closure occupancy | Floor share of mean hazard |
|---:|---:|---:|---:|---:|---:|
| .25 | .1 | 5 | .03895349537431006 | .2566060960575941 | .6028636531655968 |
| .25 | .2 | 2 | .01558139814972402 | .2711094399589806 | .2232186908526639 |
| .50 | .1 | 6 | .15 | .5 | .75 |
| .50 | .2 | 4 | .1 | .5 | .5 |

For the first-order calculation, write a=qp/(1−p), R=1−a−q and v=p(1−p). The stationary neighbour-covariance derivative at g=0 obeys

\[
c'=R^2c'+\frac{2R(1-a)(1-p)v}{8}.
\]

Solving gives the following D1 increases per .1 of gain:

- p=.25: **.005894169143158748**.
- p=.5: **.002747387161036715**.

The four-state Markov calculation gives D1's anticipated ordinary 24-pair half-widths **.004017549416432022** and **.003519643979803464**, respectively. All round to the values in Appendix A.6. The closure and first-order expansion remain approximations to the coupled application; agreement with their arithmetic is not evidence that the eventual lattice will order or match.

The additional lag-component/D3 half-widths and linear-noise occupancy half-widths carried by reference in A2 were **not** independently recomputed in this review. They are not displayed as new calculations in Appendix A, and no decision rule reads them. This limits the arithmetic verification claim precisely to what was recomputed.

## 8. Q5 — stopping rules and P5

### P5 should be accepted

Stop before calibration and evaluation if qualification is not produced. Qualification is the principal contribution, and A2 requires it before interpreting the lattice ordering. Its budgets are maxima. An uninterpreted coupled run would neither repair a disagreement nor resolve inadequate qualification evidence. It is not an obligation of the accepted declaration. Preserve Row 1's result, report Row 2 as **cannot tell**, and say that the downstream jobs were not run because qualification was not produced. [A2 §§4, 6; RN2, execution-order instruction; C §§1.1, 7, 10.4, P5.]

The other intended stopping choices are appropriate. A preflight refusal instantiates no key and is not the attempt. A deterministic failure stops before qualification. A calibration point-mean flag does not stop evaluation or authorize refinement. Failed/unresolved evaluation matching leaves all trajectories and contrasts visible, with Row 2 cannot tell. An interrupted or failed attempt is not resumed as though it had never occurred. [C §§1.7, 5.3–5.6, 10.3–10.4.]

### F10-C1 — expected fixture outcomes must pass their tests

**Concrete conflict:** C §4.4 says that qualification requires that “nothing” be unavailable, invalid or inadequate. Yet §4.5 requires F5 to return unavailable L16 and D3, and F6 to refuse invalid input. A global application of §4.4 therefore disqualifies a correct execution. Section 10.4's apparatus row compounds the ambiguity by treating an exception or invalid value as failure without distinguishing expected negative-test behavior.

The intended reading is evident, but an executable contract must state it. This is not a proposal to weaken invalid-input rejection. It ensures that correct rejection is credited as a passed check.

**Required repair, suitable in substance for §4.4:**

> Qualified means that every deterministic fixture and recorder check returns its prescribed outcome, including F5's expected unavailability and F6's expected invalid-input rejection; all 78 required stochastic intervals are available, valid and adequate and lie wholly within their tolerance bands.

**Companion repair to §10.4:** expected unavailable statuses and expected caught validation rejections inside the deterministic fixture harness are not apparatus failures. A fixture that does not produce its required outcome is a deterministic disagreement. Unexpected exceptions or invalid values remain apparatus failures. Preserve all diagnostic records.

This repairs R4 while preserving A2's fixtures and stochastic pass requirements. [A2 §§3–4; C §§3.5, 4.4–4.5, 10.4.]

### F10-C2 — an interrupted process cannot guarantee its own final report

C §10.3 promises one process started by one command. Section 10.4 expressly includes interruption, and §15.1 expressly includes a machine restart, yet §10.4 promises that Job 5 runs after every stop after Job 0. A terminated process cannot perform that operation. A final-only record also does not define what survives or justify exact statements about keys and draw counts after abrupt termination.

There is also a specific precedence defect. A deterministic check can establish **Row 1 = disagreement** and stop before Job 2. If subsequent report writing raises an exception, §10.4's catch-all apparatus row says Row 1 is unresolved unless Job 2 completed. That can erase a disagreement already established by the fixture. [C §§4.4, 10.3–10.4, 11.1, 15.1.]

**Required contract-level repair:**

1. Distinguish an ordinary handled stop, after which Job 5 runs, from abrupt termination, after which the scientific attempt is closed and cannot resume.
2. Require durable partial evidence sufficient to identify completed work and the last known execution status. M4 may choose the file/journal format and write mechanics. Surviving incomplete files must be identified as incomplete.
3. Provide a fixed **reporting-only finalization** operation after an abrupt stop. It may read surviving evidence and write the incomplete record/report. It instantiates no generator, replays no trajectory, advances no lattice, fills in no missing measurements and does not replace the attempt.
4. Record uncertain stream instantiation or consumption as unknown or conservatively bounded where the surviving evidence cannot establish the exact value. Do not turn an assumed draw count into an observed count.
5. Preserve an already established, retained Row 1 disposition and record the later apparatus failure separately. If qualification ended before a disposition was established, record unresolved. If corruption invalidates the evidence supporting an earlier disposition, explicitly identify that loss of support; do not silently present the disposition as valid.

This makes the interrupted-attempt branch implementable without adding scientific execution. It does not authorize simulation recovery, a fresh seed, an extended duration or repetition of a completed job. The normal attempt can still have one simulation command. [A2 §6's incomplete-attempt rule; C §§1.7, 10–11.]

## 9. Q6 — pre-run protection and feasible module tests

**Section 6.4 is substantively adequate, and the coupled allowance need not be enlarged.** It protects phases 1–4, reserves phase 0 for tests, permits only small coupled mechanics, forbids coupled endpoint estimation, and leaves full-scale independent worlds and planted histories available for implementation checking. The fixed gain/target/floor panel and no-extension rule remain intact. [C §§1.7, 6.4, 9–10.]

The following application of that boundary should be explicit in the revised contract and the module declarations:

| Development task | Permitted route |
|---|---|
| Scoring, signs, lags, identities and availability | Deterministic fixtures and phase-0 planted histories. |
| Coupled step mechanics and on/off noninterference | At most 8×8 cells and 64 advances, phase 0; compare states and generator states without estimating D1/D2/D3 from the coupled trajectory. |
| M3's 32×32 advance comparison against a cell-by-cell implementation | **g=0**, phase 0. Section 9 is not an exception to §6.4. |
| Full-size memory, recording and runtime checks | Full-scale g=0 or planted data under phase 0, as §6.4 permits. |
| Candidate selection, matching and terminal branches | Constructed integer totals, score arrays and intervals; no scientific coupled run is needed. |
| M4 replay and orchestration tests | Phase-0 streams and constructed records. |
| Post-run L2 arithmetic review | Read recorded accumulators and retained evidence; no new stochastic execution is needed. |

The 32×32 M3 line is not inherently impossible: g=0 satisfies it. It should say so to prevent a later implementation from treating the module table as permission for a forbidden 32×32 coupled test. Coupled mechanics at 8×8, plus direct geometry checks on deterministic arrays, cover the distinct implementation concerns without expanding the scientific exposure.

Similarly, M4's listed replay capability is not authority to instantiate canonical phase-1–4 keys outside the declared sequence. Its build tests use phase 0. The specified phase-4 on/off replay is already authorized within Job 1; §10.5 asks for a recorded-arithmetic audit, not a canonical trajectory rerun. Any wider canonical replay would need a separate explicit ruling and cannot replace the original result. [C §§6.1, 6.4, 9, 10.5.]

## 10. Q7 — remaining contract needs and Mike's proposals

The required pre-freeze work is bounded: resolve F10-C1 and F10-C2, make the module-test scope and trajectory horizons explicit, and record Mike's rulings on P1–P6. I find no need to reopen the accepted scientific design to do that.

### Precise horizon wording

C §11.1 currently requires counts from tick 0 through 5,120 for “every lattice trajectory.” The recorder-check trajectories stop at 64. Interrupted trajectories may end still earlier. Replace that phrase with the appropriate per-phase obligations:

- Completed calibration and evaluation trajectories: counts 0 through 5,120.
- Recorder checks: their actual 0-through-64 horizon if counts are stored, alongside the required state/generator-state comparison.
- Interrupted trajectories: only the surviving recorded prefix, with completion/validity explicitly identified.

Retain packed qualification/evaluation observation histories as already declared. Counts alone are sufficient to recompute calibration's occupancy-only totals; packed calibration histories are not needed merely to perform that calculation. No invented values should fill an interrupted prefix. [A2 §6; C §§4.6, 5.1, 11.1; F10-C2.]

### P1–P6 recommendations

| Proposal | Recommendation |
|---|---|
| **P1: locations, test names, version string** | Accept. The named new locations are available at the pin. Place the proposed notation rows by the project's append-only procedure, without changing existing meanings. |
| **P2: retained histories outside git** | Accept. Keep the files under Mike's custody and commit their names, sizes and hashes. Their approximately 171 MB payload does not need to be committed merely to make the record auditable. |
| **P3: four modules and placement order** | Accept. The divisions and individual L2 byte-review/placement gates are appropriate. Apply §6.4 to each module explicitly. |
| **P4: one authorization and one simulation command** | Accept after F10-C2 clarifies reporting after abrupt termination. One authorization covers a deterministic sequence whose only choices are already fixed rules. |
| **P5: stop when qualification is not produced** | Accept. The reasons are given under Q5. |
| **P6: phase 0 and the pre-run boundary** | Accept with the explicit module-test application under Q6. Keep the coupled size/duration limit and no-coupled-endpoint rule. |

These are technical recommendations for Mike's ruling, not rulings made on his behalf. His ratification and freeze remain distinct from L2's review. [RN2; C §§10.1, 15.1.]

### Details properly left to reviewed implementation

The exact canonical JSON schema, bit-packing order, synthetic draw order, parser rules, within-job execution order, durable-write format and authorization representation can be declared in their assigned modules before placement and before the run. They need not be invented in this contract review. The reviewed source, declaration/specification digests and authorization must then bind them. M4 must check the imported source actually in use and distinguish source and authorization commits, as noted under Q3. [C §§6.3, 8.3, 9–12.]

Do not add a new scientific arm, post hoc sensitivity search, lag, tolerance adjustment, secondary endpoint gate or extended execution to address these implementation details. No such addition is necessary to close the findings.

## 11. Required disposition

Return a revised contract that resolves **F10-C1 and F10-C2** and includes the stated scope/horizon clarifications. Keep the scientific declarations, phase-1–4 mapping, fixed budget and analytical forecasts unchanged. The revised text and Mike's P1–P6 decisions should be checked before freeze. No module build or run is authorized by this return.

**Scientific declaration fidelity:** preserved, subject to repairing the literal fixture-status conflict.

**Appendix A arithmetic:** verified independently; no numerical correction required.

**P5:** recommend acceptance.

**Freezability of the submitted bytes:** no.

## Appendix B — independent arithmetic evidence

The following source is the exact executed independent audit, included so this return is self-contained. It uses the standard library and mpmath. It does not import the instrument, create an RNG, instantiate a key or execute lattice dynamics. Its output contains the numerical results summarized in §7. The complete script, including its final LF, has the identity below; its JSON output has the second identity. These are evidence identities, not declarations to be imported into the F10 instrument.

| Audit artifact | Bytes | SHA-256 |
|---|---:|---|
| `independent_audit.py` | 12,658 | `75589db89d0976c729f93a060fa2f8ba7063090b812fbe0d2560f61802760950` |
| `independent_audit_output.json` | 12,116 | `52ef45324f590b1cf7f1d2f8850e65d843749a1db6409815b8cc34ef3be19670` |

The script's environment fields record the Python executable and platform, so output-byte identity is tied to the audited environment; numerical comparisons remain available when rerunning elsewhere.

```python
"""Independent deterministic audit of Contract F10 v0.1 Appendix A.

No random generator, SeedSequence, PCG64, lattice step, or run-of-record key
is instantiated. Arrays below are explicit deterministic fixtures; the
shared-Markov calculation propagates probabilities, not a sampled trajectory.
This is audit evidence and is not successor instrument source.
"""
from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path
from importlib.metadata import version
import json
import math
import platform
import sys

import mpmath as mp

mp.mp.dps = 70
OUT = Path(__file__).parent


def exact(value):
    return None if value is None else str(value)


def nearest(a, b, n):
    distance = abs(a - b)
    return min(distance, n - distance)


def pairs(n):
    """Classify every unordered pair using toroidal distance, not offsets."""
    coords = list(product(range(n), repeat=2))
    all_pairs = list(combinations(range(n * n), 2))
    edges = []
    for i, j in all_pairs:
        ri, ci = coords[i]
        rj, cj = coords[j]
        if max(nearest(ri, rj, n), nearest(ci, cj, n)) == 1:
            edges.append((i, j))
    return coords, all_pairs, edges


coords, all_pairs, edges = pairs(8)
assert len(edges) == 256
_, _, big_edges = pairs(32)
assert len(big_edges) == 4096
edge_set = set(edges)


def fixture(name, length, a, b):
    values = [[int(a(t, r, c)) - int(b(t, r, c))
               for r, c in coords] for t in range(length)]
    # Pair-first accumulation provides a route distinct from a total-count
    # square. Cross-check that count-square identity independently afterward.
    pair_totals = {pair: sum(row[pair[0]] * row[pair[1]] for row in values)
                   for pair in all_pairs}
    d1_acc = sum(pair_totals[pair] for pair in edges)
    d2_acc = 2 * sum(pair_totals.values())
    square_route = sum(sum(row) ** 2 - sum(v * v for v in row)
                       for row in values)
    assert d2_acc == square_route
    accumulators = [d1_acc, d2_acc]
    scores = [F(d1_acc, 2 * length * len(edges)),
              F(d2_acc, 2 * length),
              F(d2_acc, 2 * length * 64 * 63)]
    lag_scores = []
    for lag in (1, 4, 16):
        if length <= lag:
            accumulators.append(None)
            lag_scores.append(None)
            continue
        ordered_sum = 0
        for i, j in edges:
            # Accumulate both orientations independently.
            ordered_sum += sum(values[t][i] * values[t + lag][j]
                               for t in range(length - lag))
            ordered_sum += sum(values[t][j] * values[t + lag][i]
                               for t in range(length - lag))
        accumulators.append(ordered_sum)
        lag_scores.append(F(ordered_sum, 4 * len(edges) * (length - lag)))
    d3 = None if None in lag_scores else sum(lag_scores, F(0)) / 3
    scores += lag_scores + [d3]
    residual = scores[1] - 2 * len(edges) * scores[0]
    nonedges = sum(v for pair, v in pair_totals.items() if pair not in edge_set)
    assert residual == F(nonedges, length)
    return {"name": name, "T": length, "accumulators": accumulators,
            "scores_exact": list(map(exact, scores)),
            "scores_decimal": [None if x is None else float(x) for x in scores],
            "all_pairs_product_sum": sum(pair_totals.values()),
            "nonedge_product_sum": nonedges,
            "identity_exact": d2_acc == square_route,
            "residual_exact": exact(residual)}


f3a = lambda t, r, c: (t + 3 * r + 5 * c) % 7 < 3
f3b = lambda t, r, c: (2 * t + r + 4 * c) % 11 < 5
f4a = lambda t, r, c: t % 3 in (0, 1)
fixtures = [fixture("F1", 64, lambda *_: 0, lambda *_: 0),
            fixture("F2", 64, lambda *_: 1, lambda *_: 1),
            fixture("F3", 64, f3a, f3b),
            fixture("F4", 64, f4a, lambda t, r, c: not f4a(t, r, c)),
            fixture("F5", 16, f3a, f3b)]
expected_acc = [[0, 0, 0, 0, 0], [0, 0, 0, 0, 0],
                [-1298, -1814, -1546, 1138, -628],
                [16384, 258048, -10752, -10240, -8192],
                [-323, -454, -358, 217, None]]
assert [row["accumulators"] for row in fixtures] == expected_acc


def t_cdf(x):
    """Student CDF through the regularized incomplete beta, at 70 digits."""
    nu = mp.mpf(23)
    return 1 - mp.betainc(nu / 2, mp.mpf(".5"), 0,
                          nu / (nu + x * x), regularized=True) / 2


criticals = []
for prob, literal in [(".975", "2.068657610419"),
                      (".99375", "2.709720420119"),
                      (".9975", "3.103996963141")]:
    target = mp.mpf(prob)
    value = mp.findroot(lambda x: t_cdf(x) - target, (2, 4))
    residual = abs(t_cdf(value) - target)
    error = abs(value - mp.mpf(literal))
    assert error < mp.mpf(".5e-12")
    criticals.append({"probability": prob, "exact_numeric_65_digits": mp.nstr(value, 65),
                      "literal": literal, "absolute_rounding_error": mp.nstr(error, 20),
                      "cdf_residual": mp.nstr(residual, 10)})

q = 1 - math.exp(-.2)
ceiling = 1 / (1 + q)
floor_values = []
for p in (.25, .5):
    eta = -math.log(1 - q * p / (1 - p))
    floor_values.append({"p": p, "floor": eta, "hex": eta.hex(),
                         "candidates": [j * eta / 8 for j in range(9)]})
rule_constants = {"q": q, "q_hex": q.hex(), "ceiling": ceiling,
                  "floors": floor_values}


def answer(case, d1, d2, lags):
    values = [F(d1), F(d2), F(d2, 64 * 63)] + list(lags) + [sum(lags, F(0)) / 3]
    return {"case": case, "scores_exact": list(map(exact, values)),
            "scores_decimal": list(map(float, values))}


planted = [answer(case, F(0), F(0), [F(0)] * 3) for case in range(1, 5)]
case = 5
for p, theta in product((F(1, 4), F(1, 2)), (F(1, 2), F(1))):
    covariance = theta * p * (1 - p)
    planted.append(answer(case, covariance, 64 * 63 * covariance, [F(0)] * 3))
    case += 1
for p in (F(1, 4), F(1, 2)):
    variance = p * (1 - p)
    planted.append(answer(case, variance, 64 * 63 * variance,
                          [variance * F(4, 5) ** lag for lag in (1, 4, 16)]))
    case += 1
local_pairs = {(8 * row + col, 8 * row + col + 1)
               for row in range(8) for col in range(0, 8, 2)}
distant_pairs = {(8 * row + col, 8 * (row + 4) + col)
                 for row in range(4) for col in range(8)}
for pairs_set, covariance in ((local_pairs, F(1, 4)),
                              (distant_pairs, F(1, 4)),
                              (local_pairs, F(-1, 4))):
    assert len(pairs_set) == 32
    assert len({site for pair in pairs_set for site in pair}) == 64
    planted.append(answer(case, len(pairs_set & edge_set) * covariance / len(edges),
                          2 * len(pairs_set) * covariance, [F(0)] * 3))
    case += 1


# Cardinalities are counted directly; there is no stream or seed constructor.
histories = {"qualification": 13 * 24 * 2,
             "calibration": 2 * 2 * 9 * 4,
             "evaluation": 2 * 3 * 24 * 2,
             "recorder_keys": 2}
budget = {"counts": histories,
          "distinct_keys_by_disjoint_phase_cardinality": sum(histories.values()),
          "lattice_advances": (histories["calibration"] + histories["evaluation"]) * 5120,
          "uniform_grids_per_lattice_stream": 1 + 5120,
          "qualification_bytes_per_history": 64 * 4096 // 8,
          "evaluation_bytes_per_history": 1024 * 4096 // 8,
          "qualification_bytes_total": 624 * 64 * 4096 // 8,
          "evaluation_bytes_total": 288 * 1024 * 4096 // 8,
          "calibration_cell_ticks_per_candidate": 4 * 1024 * 4096,
          "calibration_target_totals": [4 * 1024 * 4096 // 4, 4 * 1024 * 4096 // 2],
          "evaluation_cell_ticks_per_pair": 2 * 1024 * 4096,
          "d1_accumulator_bound": 4096 * 4096,
          "d2_published_conservative_bound": 4096 * 1024 ** 2,
          "d2_sharper_bound": 4096 * 1024 * 1023,
          "lag_published_conservative_bound": 2 * 4096 * 4096,
          "lag_exact_bounds": {str(lag): 2 * 4096 * (4096 - lag) for lag in (1, 4, 16)}}
budget["retained_bytes_total"] = budget["qualification_bytes_total"] + budget["evaluation_bytes_total"]
assert budget["distinct_keys_by_disjoint_phase_cardinality"] == 1058


# High-precision scalar stationary closure: solve for eta as a monotone
# function of p, instead of stepping any dynamical process.
Q = 1 - mp.exp(-mp.mpf(".2"))
cap = 1 / (1 + Q)


def eta_curve(occupancy, gain):
    return -mp.log(1 - Q * occupancy / (1 - occupancy)) - gain * occupancy


def closure(eta, gain):
    if eta == 0 and gain <= Q:
        return mp.mpf(0)
    # The positive stable branch is above eta_curve's minimum. Its derivative
    # is q/[(1-p)(1-(1+q)p)]-g, increasing on (0, ceiling).
    if gain > Q:
        lo = mp.findroot(lambda x: Q / ((1 - x) * (1 - (1 + Q) * x)) - gain,
                         (mp.mpf(0), mp.mpf(".2")))
    else:
        lo = mp.mpf(0)
    hi = cap * (1 - mp.mpf("1e-60"))
    for _ in range(240):
        mid = (lo + hi) / 2
        if eta_curve(mid, gain) < eta:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


forecast = []
first_order = []
for p in (mp.mpf(".25"), mp.mpf(".5")):
    independent_floor = eta_curve(p, mp.mpf(0))
    for gain in (mp.mpf(".1"), mp.mpf(".2")):
        candidates = [independent_floor * j / 8 for j in range(9)]
        occupancies = [closure(eta, gain) for eta in candidates]
        best = min(range(9), key=lambda j: (abs(occupancies[j] - p), j))
        eta, occ = candidates[best], occupancies[best]
        derivative = 1 / (Q / ((1 - p) * (1 - (1 + Q) * p)) - gain)
        forecast.append({"target": str(p), "gain": str(gain), "best_j": best,
                         "floor": mp.nstr(eta, 25), "occupancy": mp.nstr(occ, 25),
                         "error": mp.nstr(occ - p, 25),
                         "dp_deta_at_target": mp.nstr(derivative, 25),
                         "floor_share": mp.nstr(eta / (eta + gain * occ), 25)})
    a = Q * p / (1 - p)
    retention = 1 - Q - a
    # At g=0, stationary covariance derivative solves c' = R^2 c' +
    # 2 R(1-a)(1-p) Var(X)/8. This is an algebraic linear response.
    forcing = 2 * retention * (1 - a) * (1 - p) * p * (1 - p) / 8
    derivative = forcing / (1 - retention ** 2)
    first_order.append({"target": str(p), "coefficient_per_gain": mp.nstr(derivative, 25),
                        "increase_per_point_one": mp.nstr(derivative / 10, 25)})


# Independent shared-Markov D1 precision calculation: the pair has four
# states. Propagate P^h times the discordance score deterministically.
precision = []
states = list(product((0, 1), repeat=2))
tcrit = mp.mpf(criticals[0]["exact_numeric_65_digits"])
for p in (mp.mpf(".25"), mp.mpf(".5")):
    persistence = mp.mpf(".8")
    up = p * (1 - persistence)
    down = (1 - p) * (1 - persistence)
    single = [[1 - up, up], [down, 1 - down]]
    transition = [[single[a][c] * single[b][d] for c, d in states] for a, b in states]
    pi = [(p if a else 1 - p) * (p if b else 1 - p) for a, b in states]
    score = [mp.mpf(a != b) / 2 for a, b in states]
    mean = sum(pi[i] * score[i] for i in range(4))
    propagated = score[:]
    T = 4096
    weighted = mp.mpf(0)
    for lag in range(T):
        autocov = sum(pi[i] * score[i] * propagated[i] for i in range(4)) - mean ** 2
        weighted += T * autocov if lag == 0 else 2 * (T - lag) * autocov
        propagated = [sum(transition[i][j] * propagated[j] for j in range(4)) for i in range(4)]
    variance = weighted / T ** 2
    halfwidth = tcrit * mp.sqrt(variance / 24)
    precision.append({"p": str(p), "one_pair_variance": mp.nstr(variance, 30),
                      "halfwidth_24_pairs": mp.nstr(halfwidth, 30)})

results = {"method": "Independent deterministic arithmetic; no RNG, no lattice evolution, no key instantiation.",
           "environment": {"python": platform.python_version(), "executable": sys.executable,
                           "platform": platform.platform(), "mpmath": version("mpmath")},
           "rule_constants": rule_constants, "criticals": criticals,
           "geometry": {"E_8x8": len(edges), "E_32x32": len(big_edges),
                        "local_pairs_that_are_edges": len(local_pairs & edge_set),
                        "distant_pairs_that_are_edges": len(distant_pairs & edge_set)},
           "planted_answers": planted, "fixtures": fixtures,
           "budget": budget, "closure_forecast": forecast,
           "first_order": first_order, "shared_markov_precision": precision}
text = json.dumps(results, indent=2) + "\n"
(OUT / "independent_audit_output.json").write_text(text)
print(text)
```

## Final disposition

Not freezable as submitted. The operational repairs identified above are required; the accepted scientific design and independently verified Appendix A do not need redesign.

FINAL VERDICT: NOT SOUND
