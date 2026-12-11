# Receipt — Flight 10 M1 build review, round 1

**Archive:** `F10_M1_L2_PACKET_R1_2026-12-10.zip`  
**Expected SHA-256:** `ec0b8ff493277be10b9d5787513f92d9905f3bb13599a4aff6b1fb310415d7b4`  
**Independently recomputed SHA-256:** `ec0b8ff493277be10b9d5787513f92d9905f3bb13599a4aff6b1fb310415d7b4`  
**Result:** MATCH. **Archive size:** 104,090 bytes.

**File count:** 16 regular files: 15 manifest-listed payload files plus `MANIFEST.txt`. All 15 payload digests and byte sizes match. No missing, unexpected or duplicate archive entries were found.

**MANIFEST.txt SHA-256:** `c7b32ac0f95dfa4f358dbd513db67b527a429140f4888cb5079272e1d89810f8`. The manifest is not self-listed; this digest is independently reported, without claiming a self-comparison.

The table gives the full digest independently computed from each archive member. “Match” means equality with that path's complete digest in `MANIFEST.txt`.

| # | File | Computed SHA-256 | Against MANIFEST.txt |
|---:|---|---|---|
| 1 | `flights/mfa_fidelity/build_records/L1_TO_L2_F10_M1_BUILD_PACKET_2026-12-10.md` | `59dabeef8c8b19c3fc27936f6c68b207e5f77b4a2ef625cbd8306f014b067194` | Match |
| 2 | `flights/mfa_fidelity/build_records/f10_m1_module_container_2026-12-10.txt` | `2db4404b85ecbafd7408303f515fe1dbac93ed753bea47ce875253612c05f670` | Match |
| 3 | `flights/mfa_fidelity/instrument/mfa_instrument/f10/__init__.py` | `7fcf8450a768facc7858ac35b56b9eaaf39753007fd757d4b13c94b770daf927` | Match |
| 4 | `flights/mfa_fidelity/instrument/mfa_instrument/f10/config.py` | `0cffebc52d7115a169bc25b1ecd16b55c2ba1730f19bcc18fe3bd62af9629b0b` | Match |
| 5 | `flights/mfa_fidelity/instrument/mfa_instrument/f10/streams.py` | `fc43ad6ffc4ee92b6633f974943b4d6a681360c54cee3d700130df0e4f16ba31` | Match |
| 6 | `flights/mfa_fidelity/instrument/mfa_instrument/f10/measures.py` | `79ba280733a9d5e099edf6e9cdecc695a425534afda228d8bd31c1af8518a02e` | Match |
| 7 | `flights/mfa_fidelity/instrument/mfa_instrument/f10/recorder.py` | `fe931667c8beb962249857a5f6eb378b1aa9bfba09615f75acb072e7e484729b` | Match |
| 8 | `flights/mfa_fidelity/instrument/tests/test_f10_m1.py` | `62a2f3752d00f3564b42debd6b68672c9cddc2d9f020b83e5fcf61b6046d4e46` | Match |
| 9 | `flights/mfa_fidelity/contracts/flight10/FLIGHT_10_CONTRACT_v0_2.md` | `b544fe8d64aa2cca21b8f12f81156295f1459b41a420280cf3fd8ea8e3764f14` | Match |
| 10 | `flights/mfa_fidelity/contracts/flight10/FLIGHT_10_FREEZE_RECORD.md` | `b7f99a8fb055a8fa10b3007040e8bae13b41c7eef26d8bac14e0489fab15521f` | Match |
| 11 | `flights/mfa_fidelity/design/flight10/F10_MEASUREMENT_DECLARATION_AND_DESIGN_DRAFT2_2026-12-08.md` | `dabd38ea389d809edd5848967ccc2cd3e2d7851ce8a67e76a7e06084de4f03e6` | Match |
| 12 | `flights/mfa_fidelity/instrument/mfa_instrument/__init__.py` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | Match |
| 13 | `flights/mfa_fidelity/instrument/mfa_instrument/dynamics.py` | `483b8a378ebc6186c49f8627dd5897ef59312ed953b5a33f507cdf5eb12ae7a8` | Match |
| 14 | `flights/mfa_fidelity/instrument/mfa_instrument/f9/config.py` | `5295fef5e21e8350a41d5a57d11f8589272714dc75a179a282043f989f6bf6bb` | Match |
| 15 | `flights/mfa_fidelity/instrument/mfa_instrument/f9/dynamics.py` | `34bc6843c9a354746a2cccd4f32c7422456aff9acc17b1cb6df1b48a21d1f82e` | Match |
| 16 | `MANIFEST.txt` | `c7b32ac0f95dfa4f358dbd513db67b527a429140f4888cb5079272e1d89810f8` | Not self-listed; digest reported above |

**Receipt result:** 15/15 payload matches; archive hash and 16-file count match. The receipt was rechecked before review execution.

## 1. Disposition and scope

**Disposition: DEFECT-WITH-REPAIR. The submitted M1 bytes are not cleared for placement.** Three bounded repairs are required: reject masked/missing observations consistently; distinguish F6's prescribed shape refusal from unexpected invalid-input failures; and complete the canonical specification's coverage of the frozen settings. The ordinary-array estimator arithmetic, stream declarations, single-division D2a interpretation, and proposed bit-packed layout are acceptable. No contract amendment or new interpretation ruling is needed for these repairs.

**Date:** 10 December 2026. **Register:** L2 module build review, round 1, following Mike's `execute`. This review covers the transmitted packet, including the frozen contract and freeze record. The packet declares repository pin `93764a283a0ee2840a7e77a8215ff5830d9f607c`. I verified the packet's bytes and the included source identities; I did not independently fetch that Git commit. The contract's draft-era header is superseded by the included freeze record, which expressly preserves that header in the frozen object. [P, opening; F §§1, 5.]

**Execution boundary observed.** No phase 1–4 SeedSequence or generator was instantiated. No lattice was advanced, and no D1, D2 or D3 estimate was made on a coupled lattice. The supplied suite uses phase 0 for actual random draws, while the added counterexamples use deterministic arrays and temporary in-process fault injection only. No packet file was edited. The source hashes were rechecked after the work. This review supplies neither qualification results nor authorization for the run of record. [C §§6.4, 9–10.]

### Source references used below

All source references are to the exact files in the receipt. Paths in this table are relative to `flights/mfa_fidelity/`. Function names identify the implementation being discussed; line numbers refer to these round-1 bytes.

| Citation | Source |
|---|---|
| C | `contracts/flight10/FLIGHT_10_CONTRACT_v0_2.md` |
| F | `contracts/flight10/FLIGHT_10_FREEZE_RECORD.md` |
| P | `build_records/L1_TO_L2_F10_M1_BUILD_PACKET_2026-12-10.md` |
| CFG | `instrument/mfa_instrument/f10/config.py` |
| S | `instrument/mfa_instrument/f10/streams.py` |
| M | `instrument/mfa_instrument/f10/measures.py` |
| R | `instrument/mfa_instrument/f10/recorder.py` |
| T | `instrument/tests/test_f10_m1.py` |
| LOG | `build_records/f10_m1_module_container_2026-12-10.txt` |
| A | The independently executed reproduction program in Appendix A of this return |

## 2. L2 execution and evidence

### 2.1 Supplied suite: independently executed

I ran the supplied test file from the extracted packet's instrument directory, without changing it. The review environment was:

| Component | L2 environment |
|---|---|
| Python | 3.12.16, Clang 23.1.3 |
| NumPy | 2.3.5 |
| pytest | 9.2.0 |
| Platform | Linux 6.18.64, x86_64, glibc 2.41 |

The runtime initially lacked pytest. I installed it in a separate review-dependency directory, leaving the packet untouched. External pytest plugin auto-loading and pytest's cache provider were disabled. The substantive command was:

```text
python3 -m pytest -q -p no:cacheprovider tests/test_f10_m1.py
```

**My observed result: `53 passed in 3.23s`, exit code 0.** This is my execution, separately from L1's `53 passed in 3.06s` in LOG. Neither is a canonical Windows test log. The packet declares that placement will use Python 3.14.4 and NumPy 2.4.4 on the canonical machine; that run remains outstanding. [P §4.1; LOG.]

The suite checks the Appendix A.4 fixture integers and rational answers, direct-sum agreement, signs, unwrapped lags, component availability, malformed ordinary arrays, packing, prefix retention, copied state, key enumeration, guarded refusals, critical values by quadrature, and the floor expressions. Those are substantive checks. Their passing does not establish the three properties the counterexamples below show are missing. [T, named tests throughout.]

L1's reported campaign of 29 source mutations is **L1-reported evidence**. I did not rerun that campaign and do not count it as my own execution. [P §3.]

### 2.2 Identity and arithmetic findings

The submitted specification reconstructs to **9,654 canonical JSON bytes**, with SHA-256:

`5d39daafd81172fca47700edcf4f6216afe46831ac0b771571708a20765648de`

The submitted declaration digest is:

`fd4117cd4803e235510900c2268abf19630a59d8e2c1cfcbe37c726a3f7d2628`

`verify_frozen_identity()` succeeds on these bytes. The contract, freeze record and S2/S3/S5 digest literals match the included files. The canonical serialization and digest calculations are internally consistent; defect D3 concerns **what the specification contains**, not the SHA-256 calculation. [CFG `canonical_json`, `specification`, `verify_frozen_identity`; T identity tests; A.]

The governing expressions produce q = `0.18126924692201818`, η_ind(.25) = `0.062325592598896105`, and η_ind(.5) = `0.20000000000000004` in this environment. These agree with the supplied arithmetic. Keeping the last value as the expression produces it, rather than replacing it with the literal `.2`, follows the contract's expression-governs rule. The canonical machine's values will be recorded later. [C §5.2, Appendix A.1; F §4; CFG floor functions; T `test_floor_expressions_of_section_5_2`.]

## 3. Required repairs

### D1 — Missing observations can be silently scored or stripped of their mask

**Requirement.** Contract §3.5 prohibits silently omitting missing samples and requires malformed input to be refused. M1-9 declares complete Boolean or 0/1 integer histories; M1-13 declares recording by reading and copying the supplied states. [C §3.5; P M1-9, M1-13.]

**Location.** `M._history`, especially lines 84–101, accepts an `ndarray` subclass with Boolean or integer dtype without inspecting a mask. The same gap exists in `R.pack_states` (lines 42–46), `Recorder.observe` (lines 105–115), and `record_history` (lines 143–150).

**Independent counterexample.** Take an all-one Boolean history of shape `(17, 8, 8)`, mark cell `(0,0)` as missing at every tick using `np.ma.MaskedArray`, and compare it with an ordinary all-zero history. These are constructed arrays, not a lattice trajectory. The submitted code produces:

| Operation on the masked input | L2 observation |
|---|---|
| `score_pair` | D1 = D2a = L_1 = L_4 = L_16 = D3 = `0.484375`; D2 = `1953.0` |
| Availability reported by `score_pair` | Empty unavailable map; every score presented as available |
| `record_history` | Accepts the history as complete; records 64 active cells per tick |
| `score_recorded` after that recording | D1 = `0.5`, differing from direct `score_pair` on the same masked input |
| `pack_states` | Accepts the masked history and returns 136 bytes |
| `direct_sum_score` | Raises NumPy `MaskError`, rather than the declared invalid-input exception |

The arithmetic explains the discrepancy. A missing cell removes eight incident Moore edges from masked reductions, leaving 248 products per tick, while normalization still uses all 256 edges: `17*248/(2*17*256) = 0.484375`. The recorder copies the hidden underlying values and loses the mask, so it scores the full all-one history instead. This is neither rounding nor legitimate component unavailability. The same input has silently acquired two different interpretations. [M `score_pair`; R `observe`, `packed`, `score_recorded`; A, D1 output.]

**Required repair.** Refuse missing/masked data before arithmetic, counting, copying or packing can omit observations or discard their missingness. Rejecting `MaskedArray` at the relevant boundaries is a simple sufficient policy. An alternative may accept an explicitly verified all-false mask, but must inspect the mask before normalization; blindly applying `np.asarray` would discard the evidence of missingness. Keep the scorer refusal in `F10InvalidInput` and recorder-boundary refusals in their declared error family.

**Required regression coverage.** Cover masked Boolean and integer histories in both replica positions, both scorers, recording and direct packing. Check that a refused `observe` call leaves `observed`, counts and retained data unchanged. Preserve the existing valid ordinary-array and zero-length scoring behavior. These checks need no random stream or lattice. [C §§3.5, 6.4.]

### D2 — F6 can pass an unexpected nonfinite-input failure

**Requirement.** F6's prescribed shape refusal is a pass. An unexpected nonfinite or invalid value is an apparatus failure, and unexpected exceptions must reach the later orchestration layer. M1-14 explicitly claims that only F6's prescribed refusal is caught. [C §§4.5, 10.4; P M1-14.]

**Location.** `R.run_fixture`, lines 186–190, wraps the whole `_through_recorder("F6")` call and converts every `M.F10InvalidInput` into `passed=True` with outcome `refused as prescribed`. It does not distinguish the intended mismatched-shape condition from any other invalid-input cause.

**Independent counterexample.** I temporarily replaced `unpack_states` in memory with a wrapper that calls the real unpacker and introduces one NaN **only for the 7×8 readback used by F6**. All 8×8 readbacks, F1–F5, the supplied fixture generator and the actual scorer remained unchanged. The real scorer then correctly raised `F10InvalidInput("replica a holds a nonfinite value")`. The harness swallowed that unexpected cause as F6's prescribed success. The full harness returned:

```text
all_fixture_pass_flags = [True, True, True, True, True, True]
F6.passed = True
F6.outcome = "refused as prescribed"
F6.detail = "replica a holds a nonfinite value"
```

The original function was restored immediately, and no source bytes changed. This is an **injected readback fault demonstrating error misclassification**. It does not claim that the correct bit unpacker spontaneously produces NaN. Confining the fault to F6 also establishes that preceding fixtures need not catch it. [R `run_fixture`; M `_history`; A, D2 output.]

**Required repair.** Identify the intended replica-shape mismatch with a stable reason or specific exception subtype after validating the individual histories. Catch only that prescribed cause around the intended operation. Exceptions from fixture construction, unexpected invalid readback, and unrelated scorer failures must propagate for M4's apparatus-failure handling. Merely checking that F6 originally had different shapes, while continuing to catch every invalid-input error, would not distinguish the demonstrated failure.

**Required regression coverage.** Retain the normal F6 pass and same-shape F6 disagreement checks. Add the unexpected `F10InvalidInput` path, including the nonfinite-readback case, and require propagation rather than a fixture pass. The existing test injects `RuntimeError`, which correctly propagates; it does not exercise the exception class the handler actually catches. [T `test_the_harness_reports_an_outcome_that_is_not_the_prescribed_one`, lines 443–481.]

### D3 — The canonical specification omits frozen settings

**Requirement.** `F10DependenceSpec` is the one whole-test specification and must carry every setting of §§2–7. That is part of M1 now, even where execution belongs to M2 or M3. [C §8.3/R10, §9; P M1-2.]

**Location.** `CFG._settings`, particularly `lattice` at lines 313–318 and `primary` at lines 329–332.

| Frozen requirement | What the canonical JSON currently contains | Required completion |
|---|---|---|
| §5.1: fixed uniform conditions, v = u = r = 1, λ_i = 1 throughout, Q off | `lambda: 1.0`; the bases and Q-off appear only in the source comment at line 157 | Bind the condition components and Q-off explicitly in the canonical settings |
| §5.1: literal gains, no spectral gain normalization | The numeric gains; no normalization declaration. The latter appears only in the comment at line 160 | Bind the interpretation of the gains as literal, without spectral normalization |
| §5.7: six secondary measurements **and their fixed adjacent contrasts**, all reported with **ordinary uncertainty**, forming no gate | A list of six names under `primary.reported_not_gated`; that enclosing object assigns `critical_value: "ordering"` to the primary contrasts | Bind the reported levels and fixed adjacent contrasts, their ordinary critical-value assignment, and their absence from the gate |

The emitted settings and identity are printed by Appendix A. The identity verifier succeeds even though these settings are absent. A source comment, or the outer declaration's hash of the complete contract, does not place the setting inside the canonical specification required by §8.3. This is an incomplete declaration, **not evidence that M1 has executed the wrong lattice or applied the wrong interval calculation**. Those operations are not implemented in this module. [CFG `_settings`, `F10_DECLARATION`; A, D3 output.]

**Required repair.** Add the missing settings as literal fields or faithful rule text, recompute the specification identity and declaration digest, and update the independently anchored specification assertions. L1 may choose the field names. The repair must preserve the frozen values and meanings; it does not need a new scientific decision or a changed contract.

In the same completeness pass, make two presently under-specified operational rules explicit: the calibration flag means the selected mean differs from the target by **strictly more than .03** and is descriptive only, with the selected candidate still evaluated; and the g=0 reference uses the analytical `eta_ind(p)` without search. Currently the JSON carries the flag number and floor expression but leaves those assignments/effects to inference or comments. These are part of D3's declaration repair, not requests to implement M3 early. [C §§5.2–5.3; CFG lines 168–178, 319–324.]

The §6.4 prohibition on declaration changes after any phase 1–3 output should also be stated in the specification's shortened pre-run rule. That governance wording remains binding through the frozen contract regardless; the placement decision here does not depend on treating every explanatory sentence as a JSON field. Forecasts and interpretive cautions need not be copied wholesale.

**Required regression coverage.** Check the missing values and rule assignments against independent expectations derived from the contract, rather than merely checking a new self-consistent hash. In particular, assert ordinary uncertainty for secondary contrasts separately from the ordering critical value for the four D1 contrasts. [T `test_specification_is_canonical_json_with_the_settings`, lines 75–100.]

## 4. Answers to Q1–Q8

### Q1 — Estimators and independence of the explicit scorer

**Arithmetic: ACCEPTABLE on complete ordinary arrays. Input validation: REQUIRES CHANGE under D1.**

`edge_pairs` enumerates four opposite-pair representatives of the Moore offsets, canonicalizes each unordered pair, removes self-pairs and deduplicates coincident wrapped neighbours. This yields 256 edges on 8×8 and 4,096 on 32×32. Small-grid deduplication follows the distinct-unordered-pair definition; it does not change either declared grid. [C §2; M `edge_pairs`; T edge-set tests.]

The difference is formed in signed `int8`; each difference and pair product stays in {−1,0,1}. Reductions use `int64`, and the squared cell-total arithmetic also uses `int64`, comfortably within the declared bounds. The two lag orders are both present, with slices ending before the horizon rather than wrapping. [C §§3.2–3.3, Appendix A.5; M `signed_difference`, `score_pair`.]

| Returned quantity | Implemented normalization |
|---|---|
| D1 | `acc_D1 / (2*T*|E|)` |
| D2 | `acc_D2 / (2*T)` |
| D2a | `acc_D2 / (2*T*N*(N-1))` |
| L_l | `acc_Ll / (4*|E|*(T-l))` |
| D3 | `((L_1 + L_4) + L_16) / 3.0` |

These implement §§3.2–3.3, including D3's evaluation order and preservation of negative estimates. Availability is component-specific and agrees with R2 for empty time series, single-cell grids and each lag boundary. [M `_availability`, `_pair_score`; T single-division, sign, lag and availability tests.]

The explicit scorer is sufficiently independent for §4.5: it constructs neighbours from all eight offsets using unordered cell-pair sets, forms differences with Python integers, and obtains D2 as twice the explicit sum over all unordered cell pairs. It does not reuse the fast scorer's four-offset array enumeration or its squared-count formula. The common final normalization is independently checked against Appendix A.4 rational answers in the supplied suite. [M `_direct_neighbour_pairs`, `direct_sums`, `direct_sum_score`; T fixture-answer tests.]

**Declaration wording correction:** M1-12's claim that only input validation and final divisions are shared is too strong. Both implementations also use `_availability`. Correct that sentence in the next packet. This does not make the independent integer sums inadequate or require a second availability implementation.

### Q2 — D2a as one integer-ratio division

**ACCEPTABLE. No contract ambiguity requiring Mike's ruling.** Section 3.2 states the mathematical identity D2a = D2/[N(N−1)]. Section 3.3 specifies how each non-D3 score is evaluated: one float64 division of an integer by an integer. Combining the denominator gives `acc_D2/(2*T*N*(N-1))`, exactly as implemented. Dividing an already rounded D2 would introduce another rounding step. The current implementation should be retained. [C §§3.2–3.3; CFG estimator rules; M `_pair_score`.]

### Q3 — Specification coverage and faithfulness

**REQUIRES CHANGE under D3.** The specification is canonical and internally reproducible, but its setting coverage is incomplete. The numeric settings and the substantive rules actually represented agree with the contract. I found no contradictory added scientific setting.

| Contract section | Audit result |
|---|---|
| §2 | Edge rule, lags, temporal averaging, history-independence reference and signed scores preserved |
| §3 | Accumulator formulas, 24 pairs, 23 degrees of freedom, three critical literals, interval arithmetic, closed containment/strict disjointness, availability and inadequacy scopes preserved |
| §4 | Thirteen cases, parameter order, tolerances, stationary starts, pair constructions, 78 checks, fixture requirements and recorder-check settings preserved |
| §5 | Numeric grid, dynamics, gains, targets, horizons, halves, candidate counts, integer selection, matching and primary decision rules preserved; declaration omissions listed in D3 require completion |
| §6 | Label, phase ranges, counts, generator expression, synthetic sampler and principal pre-run limits preserved; shortened governance wording noted in D3 |
| §7 | Budgets of 624/144/288 and 2,211,840 lattice advances preserved |

The type/version envelope, derived counts and declared fixture completion details are legitimate implementation representations. Excluding instrument version and external source identities from the settings object, while binding them in the declaration digest, is acceptable. There is no requirement to place analytic-answer code or the Student implementation in M1; the **settings they must obey** must nevertheless be complete now. [C §§8.3–9; CFG `_settings`; P M1-2, M1-3, M1-16.]

### Q4 — Keys, phase 0 and the module guard

**ACCEPTABLE at module scope.** Independent enumeration in the supplied suite agrees with all declared phase ranges:

| Phase | Purpose | Distinct tuples |
|---:|---|---:|
| 1 | Qualification | 624 |
| 2 | Calibration | 144 |
| 3 | Evaluation | 288 |
| 4 | Recorder checks | 2 |
| Total | | 1,058 |

The two phase-4 cases are encoded in `case_id`, all unused elements remain zero, and evaluation's `floor_id` is zero. Enumeration uses Cartesian products and builds no SeedSequence. The keys remain separate from Flight 9's system. [C §6.1; CFG `F10_PHASES`; S `declared_keys`; T key enumeration.]

The six free phase-0 elements restricted to nonnegative 32-bit integers are an acceptable test-key declaration within §6.4's reserved suffix. They do not enlarge any phase 1–4 domain. `Generator(PCG64(SeedSequence(list(key))))` implements the contract's integer-sequence seeding expression; changing the validated tuple to a list does not change its elements. `F10Stream` uses the prescribed float64 uniform sampler, counts individual uniforms and returns copied generator state. [S `check_key`, `generator_from_key`, `F10Stream`; T stream-expression and draw-count tests.]

The guard rejects phases 1–4 before constructing a seed unless the argument is the singleton `True`. It is adequate as the disclosed accident guard; it is not authorization. M4 must still enforce the authorized run and named identities. The AST check for a literal `True` is supplementary: the actual call sites and SeedSequence refusal sentinel are what support the present execution-boundary conclusion. [C §§6.4, 9–10; S lines 91–96; T lines 223–226, 275–305.]

### Q5 — Recorder, retained histories and packed layout

**Core design and layout: ACCEPTABLE. Missing-data boundaries: REQUIRES CHANGE under D1.**

The recorder owns its retained-state storage, reads rather than writes supplied live states, holds no generator, and returns copies of counts. It keeps counts for every observed tick and exposes only the surviving prefix after interruption. A partial recorder is not complete and cannot be scored as a complete pair. `score_recorded` reads the packed form back before scoring. [C §§9, 11.1; R `Recorder`, `score_recorded`; T recorder tests.]

Tick order, row-major cells, most-significant-bit-first packing and zero tail padding are sufficiently precise to fix now. The unpacker checks length and padding; the declared 32,768-byte and 524,288-byte history sizes are confirmed by tests using planted data. Durability, files and completion journaling remain M4's responsibility; an in-memory surviving prefix does not itself provide disk durability. [C §§8.2, 9–11; R `pack_states`, `unpack_states`; T record-size and prefix tests.]

**M3 integration obligation, not an additional M1 blocking defect:** `score_recorded` validates completeness and resulting array shapes, but does not compare the recorders' original retention intervals or horizon metadata. M3 must guarantee that paired histories have identical settings and observation times. Checking those metadata directly would also be reasonable, but the future trajectory layer can satisfy the requirement by construction. [C §§3.1, 5.1; R `score_recorded`.]

### Q6 — Fixture outcomes and unexpected exceptions

**The ordinary prescribed outcomes are correct; unexpected-invalid handling REQUIRES CHANGE under D2.** My suite execution produced the following prescribed outcomes:

| Fixture | Prescribed behavior confirmed |
|---|---|
| F1, F2 | All seven values exactly zero |
| F3 | Explicit sums and recorded scores agree; `acc_D2 = -1814 = 2*(-907)` |
| F4 | L_1, L_4, L_16 and D3 equal −1/6 within 1e−12; positive contemporaneous values remain valid |
| F5 | Precisely L_16 and D3 unavailable; the other five values returned |
| F6 | Ordinary incompatible-shape input refused and counted as its prescribed pass |

The build tests also hold the full fixture score sets to Appendix A.4. The runtime harness correctly uses the narrower Required column and does not turn every Appendix value into an extra run-of-record gate. [C §4.5; R `run_fixture`; T `APPENDIX_A4`, fixture tests.]

Leaving unexpected exceptions uncaught is correct for M1, because M4 owns recording the apparatus failure and stopping the attempt. D2 is required precisely to make that division work for unexpected `F10InvalidInput` causes. M1's synthetic recorder on/off test does not fulfill the separate placed-step comparison of §4.6, which belongs to M3. [C §§4.6, 9, 10.4.]

### Q7 — Individual declarations M1-1 through M1-16

These are L2's technical dispositions for Mike's ratification, not substituted ratifications. Each disposition applies to the declaration as presented and its submitted implementation. [P §2.]

| Declaration | Disposition | Reason or required change |
|---|---|---|
| M1-1 — package initializer | ACCEPTABLE | A docstring-only `__init__.py` establishes the regular package contemplated by §8.1. It adds no execution and changes no placed file. |
| M1-2 — specification | REQUIRES CHANGE | Complete the canonical settings under D3. The serialization recipe is acceptable. |
| M1-3 — declaration digest | ACCEPTABLE | The binding recipe and derived-count checks are internally consistent. Recompute both identity literals after the specification repair. |
| M1-4 — floor expressions | ACCEPTABLE | The exact governing expressions are used; platform-tolerant comparison is appropriate. |
| M1-5 — keys | ACCEPTABLE | Exact phase 1–4 domains and a reasonable bounded phase-0 suffix; enumeration does not instantiate streams. |
| M1-6 — pre-run guard | ACCEPTABLE | It refuses before SeedSequence construction unless explicitly marked as the run of record; M4 authorization remains required. |
| M1-7 — stream object | ACCEPTABLE | Prescribed generator, one public uniform sampler, count per uniform and copied state. |
| M1-8 — small-grid edges | ACCEPTABLE | Deduplication follows the unordered distinct-neighbour definition and preserves declared-grid edge counts. |
| M1-9 — valid input | REQUIRES CHANGE | Explicitly reject missing/masked data consistently under D1; retain complete ordinary Boolean/0–1 integer support and T=0 scoring semantics. |
| M1-10 — D2a single division | ACCEPTABLE | It follows §3.3's numerical evaluation rule; no separate ruling is needed. |
| M1-11 — unavailable values | ACCEPTABLE | `None`, component-specific causes and unavailable lag accumulators correctly implement R2. |
| M1-12 — explicit scorer | REQUIRES CHANGE | **Wording only:** acknowledge shared availability logic as well as validation and final divisions. The independent edge/sum implementation is acceptable. |
| M1-13 — recorder | REQUIRES CHANGE | Repair masked-state acceptance under D1. The copying behavior, prefix behavior and declared packing layout are acceptable for complete ordinary arrays. |
| M1-14 — fixture harness | REQUIRES CHANGE | Under D2, catch only F6's prescribed shape refusal and propagate unrelated invalid-input failures. |
| M1-15 — F6 histories | ACCEPTABLE | 64 zero ticks are a reasonable completion of the unspecified temporal/value detail; the required shapes remain 7×8 and 8×8. |
| M1-16 — interval code in M2 | ACCEPTABLE | Implementing intervals, band tests and adequacy with their first user in M2, then sharing them with M3, follows §9's module allocation. Their declarations must be complete in M1. |

### Q8 — Boundary compliance, remaining repairs and rulings

**The submitted tests stay inside §6.4.** Every actual generator call in the tests uses phase 0. The 1,058 run keys are tuples only; before the refusal tests, SeedSequence is replaced with a sentinel that raises if called. The large 32×32 recorder exercise uses planted independent grids. The long estimator smoke tests use planted shared or independent histories. The short Markov replay reads no neighbours and is not the imported lattice step. M1 imports no earlier-flight module. [T phase-0 helper, key guards, planted-history tests, import/AST tests; S generator guard.]

Required before placement: D1, D2, D3 and the M1-12 wording correction. The current 53 passing tests should be retained, with targeted regressions for the identified gaps. A repaired packet must carry the changed file identities and the regenerated specification/declaration digests. The canonical test log remains a placement requirement. [C §§9–10.1.]

No finding here calls for changing a frozen scientific setting, extending the budget, using a run key, or estimating a coupled lattice. No new contract ambiguity needs Mike's ruling. M1-10 is resolved by §§3.2–3.3 together, and M1-1/M1-16 fit the declared package and module arrangement. Mike retains placement and ratification authority.

## 5. Repair acceptance criteria

| Item | Evidence needed in the repair round |
|---|---|
| D1 | Both scorers and recording/packing boundaries refuse missing/masked input before reductions or copying; rejected observations leave the recorder unchanged; valid ordinary inputs still pass. |
| D2 | Ordinary F6 remains a prescribed pass; a same-shape substitute remains a disagreement; unexpected invalid/nonfinite readback propagates instead of producing a pass. |
| D3 | Canonical settings explicitly carry the missing lattice/secondary-report rules and completed floor/flag assignments; independently anchored assertions check them; both digests are regenerated. |
| M1-12 | The build declaration accurately acknowledges the shared availability function. |
| Regression and scope | The supplied suite and focused repairs pass; the next declaration states compliance with §6.4; no coupled measurement or phase 1–4 instantiation is used to obtain the evidence. |

These repairs are confined to validation, error classification, declaration completeness and tests. The identified estimator formulas, key domains, tolerances, fixed budgets and accepted packed layout need no alteration.

## Appendix A — Executable reproducer on the packet's bytes

Save the following Python block as `l2_m1_counterexamples.py`, then run:

```text
python3 l2_m1_counterexamples.py /path/to/extracted/packet
```

It requires NumPy, verifies the three source files it imports, reproduces D1 and D2, and prints the canonical settings supporting D3. It creates no stream, draws no random number and executes no lattice. The assertions deliberately establish the faulty round-1 behavior; they are **reproduction assertions**, not the expected post-repair behavior. A repaired implementation should refuse the D1 input and propagate the D2 error, so this exact program will no longer complete unchanged.

The exact UTF-8/LF program below, including its final newline, is 4,207 bytes; SHA-256 `3700be7ad7b8bec1671d23c746dac582cbdf371ecc95eb13993620aef4096be5`. I executed it successfully against the extracted round-1 bytes, exit code 0. Its D1/D2 observations are transcribed in §3, and D3 prints the actual canonical objects rather than searching source comments.


```python
"""Reproduce review findings on the unchanged F10 M1 round-1 packet.

Usage: python3 l2_m1_counterexamples.py /path/to/extracted/packet
No stream is created, no random number is drawn, and no lattice is advanced.
"""
import hashlib
import json
from pathlib import Path
import sys

import numpy as np


root = Path(sys.argv[1]).resolve()
instrument = root / "flights/mfa_fidelity/instrument"
expected = {
    "config.py": "0cffebc52d7115a169bc25b1ecd16b55c2ba1730f19bcc18fe3bd62af9629b0b",
    "measures.py": "79ba280733a9d5e099edf6e9cdecc695a425534afda228d8bd31c1af8518a02e",
    "recorder.py": "fe931667c8beb962249857a5f6eb378b1aa9bfba09615f75acb072e7e484729b",
}
for name, digest in expected.items():
    assert hashlib.sha256((instrument / "mfa_instrument/f10" / name).read_bytes()).hexdigest() == digest
sys.path.insert(0, str(instrument))
sys.dont_write_bytecode = True
from mfa_instrument.f10 import config as C
from mfa_instrument.f10 import measures as M
from mfa_instrument.f10 import recorder as R


# D1: a missing cell at every observation time must not be silently omitted
# or turned into its hidden underlying data. These are deterministic arrays.
data = np.ones((17, 8, 8), dtype=np.bool_)
mask = np.zeros_like(data)
mask[:, 0, 0] = True
masked = np.ma.array(data, mask=mask)
zero = np.zeros_like(data)
plain = M.score_pair(data, zero)
scored = M.score_pair(masked, zero)
recorded = R.record_history(masked)
through = R.score_recorded(recorded, R.record_history(zero))
direct_error = None
try:
    M.direct_sum_score(masked, zero)
except Exception as exc:
    direct_error = {"type": type(exc).__name__, "message": str(exc)}
assert plain.value("D1") == 0.5 and plain.value("D2") == 2016.0
assert scored.value("D1") == 0.484375 and scored.value("D2") == 1953.0
assert not scored.unavailable
assert through.value("D1") == 0.5
assert np.all(recorded.counts() == 64)
print("D1", json.dumps({
    "unmasked_scores": dict(plain.scores),
    "masked_scores": dict(scored.scores),
    "masked_unavailable": dict(scored.unavailable),
    "through_recorder_D1": through.value("D1"),
    "recorded_first_count": int(recorded.counts()[0]),
    "pack_states_accepts_masked_bytes": len(R.pack_states(masked)),
    "direct_scorer_error": direct_error,
}, sort_keys=True))


# D2: simulate a corrupt unpacker result, keeping the actual M1 scorer and
# F6 histories unchanged. Its nonfinite-input error is an apparatus failure,
# not F6's expected shape-mismatch refusal. Restore the function afterwards.
original_unpack = R.unpack_states


def corrupt_unpack(*args, **kwargs):
    result = original_unpack(*args, **kwargs)
    # The error is confined to F6's 7x8 replica. F1-F5 remain unchanged.
    if result.shape[1:] == (7, 8):
        result = result.astype(np.float64)
        result.flat[0] = np.nan
    return result


R.unpack_states = corrupt_unpack
try:
    fixtures = R.run_fixtures()
    fixture = fixtures[-1]
finally:
    R.unpack_states = original_unpack
assert all(item.passed for item in fixtures)
assert fixture.passed is True
assert fixture.outcome == "refused as prescribed"
assert "nonfinite" in fixture.detail
print("D2", json.dumps({
    "passed": fixture.passed, "outcome": fixture.outcome, "detail": fixture.detail,
    "all_fixture_pass_flags": [item.passed for item in fixtures],
}, sort_keys=True))


# D3: inspect the actual canonical data, not comments in config.py.
spec = C.specification()
settings = spec.as_dict()["settings"]
identities = C.verify_frozen_identity()
assert spec.sha256 == "5d39daafd81172fca47700edcf4f6216afe46831ac0b771571708a20765648de"
print("D3", json.dumps({
    "specification_bytes": len(spec.canonical),
    "verified_identities": identities,
    "estimator": settings["estimator"],
    "lattice": settings["lattice"],
    "calibration": settings["calibration"],
    "primary": settings["primary"],
    "pre_run_boundary": settings["streams"]["pre_run_boundary"],
}, sort_keys=True))

assert not any(name.startswith("mfa_instrument.") and not name.startswith("mfa_instrument.f10") for name in sys.modules)
for name, digest in expected.items():
    assert hashlib.sha256((instrument / "mfa_instrument/f10" / name).read_bytes()).hexdigest() == digest
```

FINAL VERDICT: DEFECT-WITH-REPAIR
