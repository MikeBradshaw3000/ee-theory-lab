# Receipt — Flight 10 M1 build review, round 2

**Archive:** `F10_M1_L2_PACKET_R2_2026-12-10.zip`  
**Expected SHA-256:** `dd7b736deb8de12e39532fa14e5801286cc0d11e200f83e1d2cc1c9de40264d8`  
**Independently recomputed SHA-256:** `dd7b736deb8de12e39532fa14e5801286cc0d11e200f83e1d2cc1c9de40264d8`  
**Archive comparison:** MATCH. **Archive size:** 147,660 bytes.

**File count:** 21 regular files, comprising 20 manifest-listed payload files and `MANIFEST.txt`. All 20 payload digests and byte sizes match. No missing, unexpected or duplicate archive entries were found.

**MANIFEST.txt SHA-256:** `d87c7992dedb8e9b8e343307ef53a34b5828f3bad4ed56e39a5e816605c6e669`. The manifest is not self-listed; its digest is independently reported without a self-comparison claim.

Each digest in the table was independently computed from the named archive member. “Match” means equality with that path's complete digest in `MANIFEST.txt`.

| # | File | Computed SHA-256 | Against MANIFEST.txt |
|---:|---|---|---|
| 1 | `flights/mfa_fidelity/build_records/L1_TO_L2_F10_M1_ROUND2_RESPONSE_2026-12-10.md` | `71f1191e27a2c0e7807f1df7efbce1543c3188ab8ad5c4f32a9c1134f4917e30` | Match |
| 2 | `flights/mfa_fidelity/build_records/L1_TO_L2_F10_M1_BUILD_PACKET_2026-12-10.md` | `59dabeef8c8b19c3fc27936f6c68b207e5f77b4a2ef625cbd8306f014b067194` | Match |
| 3 | `flights/mfa_fidelity/build_records/L2_F10_M1_ROUND1_REVIEW_2026-12-10_RECEIVED.md` | `723a76c1890c9cb13a78920d307b0426ad352966e2111f0ae49099764d88b8e8` | Match |
| 4 | `flights/mfa_fidelity/build_records/F10_M1_R1_to_R2.diff` | `fb95f0cd9b44d1f152c9f93eaab9945034041b5e773c5271daf7d07646a42ac5` | Match |
| 5 | `flights/mfa_fidelity/build_records/f10_m1_module_container_r2_2026-12-10.txt` | `c8edc89a3ada2ec5dae16168b08e8b072972a178fddd022bd5f4c0ced3b2c9f9` | Match |
| 6 | `flights/mfa_fidelity/build_records/f10_m1_r2_l2_scenarios.py` | `addeea9691f35bc80f0ccdfe8694aae905a86d34bc74b9738590741fb1bab6a6` | Match |
| 7 | `flights/mfa_fidelity/build_records/f10_m1_r2_l2_scenarios_output.txt` | `a6139f7e647936dd0e4a9d755afa742d28a1b91c9fe62f351f333cb66907a8e4` | Match |
| 8 | `flights/mfa_fidelity/instrument/mfa_instrument/f10/__init__.py` | `7fcf8450a768facc7858ac35b56b9eaaf39753007fd757d4b13c94b770daf927` | Match |
| 9 | `flights/mfa_fidelity/instrument/mfa_instrument/f10/config.py` | `318717575381cfb7a0a213ab9e9da7d9ab3d19b77224c218f876b992e908b864` | Match |
| 10 | `flights/mfa_fidelity/instrument/mfa_instrument/f10/streams.py` | `fc43ad6ffc4ee92b6633f974943b4d6a681360c54cee3d700130df0e4f16ba31` | Match |
| 11 | `flights/mfa_fidelity/instrument/mfa_instrument/f10/measures.py` | `81ee32e2e9e1a9b8ed9875ba383412bffaf6a82ecd12cbd13b7e98541a50a6d7` | Match |
| 12 | `flights/mfa_fidelity/instrument/mfa_instrument/f10/recorder.py` | `d93838892f701ca44da7f11405b306b4dbf9eca7a9370f309678c3bfae7ccead` | Match |
| 13 | `flights/mfa_fidelity/instrument/tests/test_f10_m1.py` | `7fa8b96e0b00187e10a89947c5521cfde54df6ce9ac2ab49ba56ad176358ea99` | Match |
| 14 | `flights/mfa_fidelity/contracts/flight10/FLIGHT_10_CONTRACT_v0_2.md` | `b544fe8d64aa2cca21b8f12f81156295f1459b41a420280cf3fd8ea8e3764f14` | Match |
| 15 | `flights/mfa_fidelity/contracts/flight10/FLIGHT_10_FREEZE_RECORD.md` | `b7f99a8fb055a8fa10b3007040e8bae13b41c7eef26d8bac14e0489fab15521f` | Match |
| 16 | `flights/mfa_fidelity/design/flight10/F10_MEASUREMENT_DECLARATION_AND_DESIGN_DRAFT2_2026-12-08.md` | `dabd38ea389d809edd5848967ccc2cd3e2d7851ce8a67e76a7e06084de4f03e6` | Match |
| 17 | `flights/mfa_fidelity/instrument/mfa_instrument/__init__.py` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | Match |
| 18 | `flights/mfa_fidelity/instrument/mfa_instrument/dynamics.py` | `483b8a378ebc6186c49f8627dd5897ef59312ed953b5a33f507cdf5eb12ae7a8` | Match |
| 19 | `flights/mfa_fidelity/instrument/mfa_instrument/f9/config.py` | `5295fef5e21e8350a41d5a57d11f8589272714dc75a179a282043f989f6bf6bb` | Match |
| 20 | `flights/mfa_fidelity/instrument/mfa_instrument/f9/dynamics.py` | `34bc6843c9a354746a2cccd4f32c7422456aff9acc17b1cb6df1b48a21d1f82e` | Match |
| 21 | `MANIFEST.txt` | `d87c7992dedb8e9b8e343307ef53a34b5828f3bad4ed56e39a5e816605c6e669` | Not self-listed; independently computed |

**Receipt result:** 20/20 payload matches; archive hash and 21-file count match. The receipt was rechecked before review execution.

## 1. Disposition

**SOUND for the submitted Flight 10 M1 round-2 bytes. D1, D2 and D3 are closed.** The corrected M1-12 declaration and the new M1-17 recorder-pairing check are acceptable. I found no further source repair required before placement. One documentary correction is recorded in Q6: the supplied diff contains **287 additions and 42 removals**, rather than the response's stated 264 additions and 42 removals. The diff itself is complete and reproduces the reviewed bytes exactly.

**Date:** 10 December 2026. **Register:** L2 module build review, round 2, after Mike's `execute`. This clears these M1 bytes for Mike's placement process under Contract §9. Placement, declaration ratification and the canonical test log remain Mike's process; this review does not authorize any phase 1–4 execution. [C §§9–10.1.]

| Round-1 finding or round-2 addition | Disposition | Basis |
|---|---|---|
| D1 — masked/missing observations | CLOSED | Plain-array checks precede scoring, counting, copying and packing; the original inputs are refused consistently. |
| D2 — F6 exception classification | CLOSED | A specific shape-mismatch subtype identifies the expected refusal; unrelated invalid-input errors propagate. |
| D3 — specification omissions | CLOSED | The omitted settings and rule assignments are present in canonical JSON, with regenerated identities. |
| M1-12 — shared scorer machinery | ACCEPTABLE | The declaration now accurately includes shared availability logic. |
| M1-17 — recorder alignment | ACCEPTABLE | Complete recorders must have identical horizons and retained intervals before scoring. |

### Source references

All references below identify files in the receipt, at the exact round-2 bytes. Paths in this table are relative to `flights/mfa_fidelity/`; function names and line numbers refer to those bytes.

| Reference | Source |
|---|---|
| C | `contracts/flight10/FLIGHT_10_CONTRACT_v0_2.md` |
| FR | `contracts/flight10/FLIGHT_10_FREEZE_RECORD.md` |
| R1 | `build_records/L2_F10_M1_ROUND1_REVIEW_2026-12-10_RECEIVED.md` |
| R2 | `build_records/L1_TO_L2_F10_M1_ROUND2_RESPONSE_2026-12-10.md` |
| DIFF | `build_records/F10_M1_R1_to_R2.diff` |
| CFG | `instrument/mfa_instrument/f10/config.py` |
| S | `instrument/mfa_instrument/f10/streams.py` |
| M | `instrument/mfa_instrument/f10/measures.py` |
| R | `instrument/mfa_instrument/f10/recorder.py` |
| T | `instrument/tests/test_f10_m1.py` |
| SC | `build_records/f10_m1_r2_l2_scenarios.py` |

## 2. Independently checked identities and execution

### 2.1 The round-1 return and the complete difference

The received round-1 return is an exact byte copy of my delivered file: **38,324 bytes**, SHA-256 `723a76c1890c9cb13a78920d307b0426ad352966e2111f0ae49099764d88b8e8`. Its accepted findings and repair criteria are the baseline for this round. [R1; R2 opening and §1.]

I independently applied **DIFF in reverse to copies of the four round-2 files**. Every reconstructed file matched the retained round-1 bytes, including its full digest below. I then applied DIFF forward to those reconstructed copies; every result matched the round-2 file byte for byte. This establishes both the predecessor identities and the completeness of the supplied difference. The packet files themselves were not edited.

| File under `instrument/` | Reconstructed round-1 SHA-256 | R1 bytes | Result |
|---|---|---:|---|
| `mfa_instrument/f10/config.py` | `0cffebc52d7115a169bc25b1ecd16b55c2ba1730f19bcc18fe3bd62af9629b0b` | 31,843 | Exact match |
| `mfa_instrument/f10/measures.py` | `79ba280733a9d5e099edf6e9cdecc695a425534afda228d8bd31c1af8518a02e` | 12,611 | Exact match |
| `mfa_instrument/f10/recorder.py` | `fe931667c8beb962249857a5f6eb378b1aa9bfba09615f75acb072e7e484729b` | 11,543 | Exact match |
| `tests/test_f10_m1.py` | `62a2f3752d00f3564b42debd6b68672c9cddc2d9f020b83e5fcf61b6046d4e46` | 48,338 | Exact match |

DIFF is **44,808 bytes**, SHA-256 `fb95f0cd9b44d1f152c9f93eaab9945034041b5e773c5271daf7d07646a42ac5`. Its four paths are exactly the changed paths above. `streams.py`, the F10 initializer, the frozen contract, freeze record and the included imported-source files are unchanged from round 1. The packet's declared repository pin remains `93764a283a0ee2840a7e77a8215ff5830d9f607c`; my identity check is of the supplied and retained bytes, not a fresh remote Git verification. [DIFF; R2 opening and §5.]

### 2.2 Supplied tests: my execution

I inspected the changed tests and scenario driver for §6.4 compliance before execution, then ran the unchanged round-2 suite from the extracted instrument directory:

```text
python3 -m pytest -q -p no:cacheprovider tests/test_f10_m1.py
```

| Component | L2 review environment |
|---|---|
| Python | 3.12.16, Clang 23.1.3 |
| NumPy | 2.3.5 |
| pytest | 9.2.0 |
| Platform | Linux 6.18.64, x86_64, glibc 2.41 |
| Observed result | **57 passed in 3.40s; exit code 0** |

The separate review-dependency directory from round 1 supplied pytest. External plugin auto-loading and the pytest cache provider were disabled. No test or source file in the packet was changed. All old test functions remain; four new test functions add coverage for specification completeness, subclass refusal, F6 cause discrimination and recorder alignment. The two changed existing tests accommodate the expanded specification and add changed-literal checks. [T; DIFF.]

This is my own suite execution. L1 separately reports **57 passed in 3.28s** in its container and a 38-mutation campaign. I have not rerun that mutation campaign and do not attribute it to my execution. The canonical Windows suite has not been run in this review. Its placement log remains required. [R2 §§5–6; C §9.]

### 2.3 Original counterexample inputs on the repaired code

I executed SC against the extracted round-2 packet after reading it. It exited 0. I also parsed its output and asserted the refusal classes, unchanged-recorder flag and ordinary-F6 outcome; the driver's exit code alone is not the evidence, because its `outcome` helper reports exceptions as data.

| Scenario | My observed round-2 result |
|---|---|
| Original masked history through `score_pair` | `F10InvalidInput`: masked array refused |
| Same history through `direct_sum_score` | `F10InvalidInput`: masked array refused |
| Same history through `record_history` or `pack_states` | `F10RecorderError` |
| Masked instantaneous state through `observe` | `F10RecorderError`; recorder unchanged |
| Complete plain all-one versus all-zero arrays | Still score D1 = `0.5` |
| Nonfinite readback injected only into F6's 7×8 replica | `run_fixtures` propagates `F10InvalidInput("replica a holds a nonfinite value")` |
| F1–F5 under the same confined readback fault | All five still pass |
| Ordinary F6 after restoring the unpacker | Passes with `refused as prescribed`, naming the declared shapes |

The readback check is the same type of deliberate in-process fault injection used in round 1. It tests exception classification; it does not claim that the ordinary unpacker produces nonfinite data. The original Appendix A program's embedded round-1 source hashes are intentionally unsuitable for the revised files, so stopping at those identity guards would not itself establish repair. The scenario execution and assertions above test the repaired behavior directly. [R1 §3 and Appendix A; SC; T repair tests.]

### 2.4 Specification identity and change inventory

I independently reconstructed both versions of the canonical specification and verified the new declaration:

| Object | Round-2 identity |
|---|---|
| Canonical specification | **14,016 bytes** |
| Specification SHA-256 | `8a7fc634a5ebe2e33af0acf71a78ad43b68c553b01f69f7b930130790db985df` |
| Declaration SHA-256 | `e65385e4cd39db7de8827fba0f38cdafb757f93f460a0828777e5bce3870918c` |
| `verify_frozen_identity()` | Succeeds |

For the settings comparison, a leaf means a non-dictionary value; lists count as single values. Under that explicit convention, my comparison confirms R2's stated inventory: **128 to 174 leaves; 122 unchanged at identical paths; four expanded rule texts; two value-preserving moves; and 46 added leaves excluding the moves.** No existing numeric setting changed. [CFG `specification`, `_settings`, `verify_frozen_identity`; R2 §3.]

The moves are `lattice.lambda` to `lattice.conditions.lambda`, retaining `1.0`, and `primary.reported_not_gated` to `reported_not_gated.quantities`, retaining the same six-name list. The expanded texts are the history-independence reference, temporal rule, qualification disagreement rule and pre-run boundary. Each adds faithful clauses without withdrawing an old clause.

## 3. Answers to the six round-2 questions

### Q1 — D1 closure and the stricter plain-array policy

**D1 CLOSED. The plain-array policy is ACCEPTABLE.**

`M._history` now requires `type(x) is np.ndarray` before accessing the history's dtype, shape-dependent arithmetic or reductions. All scorer entry points reach this validator through `signed_difference`: the fast scorer, direct scorer, direct sums and signed-difference helper. Masked data can no longer reach masked reductions, and a subclass cannot substitute different array operations. Ordinary Boolean and 0/1 integer arrays remain supported; T=0 scoring retains its unavailable outcomes. [M lines 95–123; T `test_masked_and_subclassed_arrays_are_refused_before_any_arithmetic`.]

The recorder's `_plain_boolean` helper uses the same exact-type requirement, followed by Boolean dtype and dimensionality checks. `pack_states`, `record_history` and `Recorder.observe` apply it before their data operations. A rejected observation does not change the observed prefix, counts, retained bytes or completion state. The supplied regression test checks that property after a valid prefix, then confirms that subsequent valid observations still complete the recorder. [R lines 39–54, 113–123, 151–158; T repair test.]

Refusing an all-false mask, memory-mapped array or other subclass is stricter than the minimum missing-data repair, but it is a clear implementation-domain declaration. The frozen experiment does not require those representations. Review checks also exercised an actual memory-mapped array and a subclass whose dtype property raises if touched; the type check refused them before inspecting that property. This confirms the disclosed strictness rather than relying only on the behavior of masked arrays.

M4 must provide ordinary arrays at these interfaces when reading retained evidence. That integration obligation follows from the declared interface and does not require changing the experiment. Normalization of an external representation must occur only after its validity and missingness have been dealt with; the M1 boundary itself appropriately refuses it. [R2 §6.2; C §§3.5, 9, 11.1.]

### Q2 — D2 closure and F6's prescribed refusal

**D2 CLOSED.** The exception handling now distinguishes the prescribed shape refusal from unrelated invalid input.

`F10ShapeMismatch` is a subtype of `F10InvalidInput` carrying both shapes. `signed_difference` first validates each replica independently, then compares their shapes and raises that subtype. Thus a nonfinite or otherwise invalid replica cannot be relabeled as the expected shape error simply because the spatial dimensions also differ. [M lines 45–50, 117–123.]

In `run_fixture("F6")`, fixture generation and recording occur outside the `try`. The scoring call is inside it, and the handler catches only `F10ShapeMismatch`. A pass requires the exact declared ordered pair of shapes, `(64,7,8)` and `(64,8,8)`. Construction or recording failures propagate even if they use the shape-mismatch exception class. Unexpected scorer-invalid errors and the original nonfinite-readback error also propagate. [R lines 197–205; T `test_f6_passes_only_on_its_prescribed_shape_refusal`; SC.]

There is one necessary qualification to the question's phrase “every other failure.” A validly detected shape mismatch with different dimensions, such as 6×8 against 8×8, returns `passed=False`, `not as prescribed`; it does not propagate. That is correct deterministic disagreement, expressly covered by the test. A same-shape substitute that gets scored likewise fails the fixture. Unrelated invalid-input causes remain apparatus failures for M4 to handle. These outcomes preserve the distinction in §10.4 without swallowing unexpected errors. [C §§4.5, 10.4; T F6 tests.]

The full-harness rerun is material: F1–F5 continue to pass under the fault confined to F6, and the harness now propagates F6's unexpected nonfinite error instead of returning six successes. Ordinary F6 remains a prescribed pass once the fault is removed. The repair therefore corrects the specific round-1 failure while retaining its intended positive case.

### Q3 — D3 closure, added specification text and analytic answers

**D3 CLOSED. Revised M1-2 is ACCEPTABLE, including the allocation of analytic-answer implementation to M2.**

The canonical specification now contains each setting identified in the round-1 repair criteria:

| Requirement | Verified round-2 representation |
|---|---|
| Fixed uniform v=u=r=1, λ=1 throughout and Q off | `lattice.conditions`, including explicit bases, rule and Q state |
| Literal gains without spectral normalization | `lattice.gain_rule` |
| Six secondary quantities and four fixed adjacent contrasts for each | Separate `reported_not_gated.quantities` and `adjacent_contrasts` |
| Ordinary secondary uncertainty and no gate | `reported_not_gated.critical_value = "ordinary"`, `gate = "none"`, plus the rule text |
| Analytical reference floor at g=0, without search | `floors.g0` |
| Selected calibration deviation strictly greater than .03; descriptive flag; evaluate the chosen candidate anyway | `calibration.flag_rule` |
| Declaration freeze after phase 1–3 output and no record-key replay outside the run | Expanded `streams.pre_run_boundary.rule` |

These are data in the canonical specification, not merely source comments. The new specification test checks them against independently written contract expectations. It separately checks the secondary ordinary critical value, `2.068657610419`, and the primary ordering value, `2.709720420119`, so moving both into a self-consistent but incorrect declaration would not satisfy those assertions. [CFG `_settings`, lines 336–412; T lines 103–135.]

L1's additional sentence-by-sentence pass also produced faithful declarations:

| Frozen provisions | Added or expanded text checked |
|---|---|
| §2 | Equal lag weights, D2a's comparison role, no active-at-any-tick windows, and no single-tick-shuffling reference |
| §§3.1, 3.4, 3.5 | Independent complete replicas with identical settings; pair scores as replicates; literal critical values; missing-data treatment; inadequate-evidence effect; failed records kept |
| §§4.1, 4.4, 4.6 | Fixed qualification panel; inadequacy flags kept beside disagreements; incomplete qualification outcomes; recorder-check key reuse |
| §§5.1–5.4 | Initialization status, uniforms through zero activity, six arms and unused evaluation streams, actual floor/gain labels, floor-expression authority, calibration evidence and flag rules, transient half-segment interpretation |
| §§5.5–5.6 | Primary question and approximate interval family, prerequisites for interpretation, descriptive status of kind labels |
| §6.1 and §6.4 | Key-index meanings, phase-4 cases and toggle, separation from Flight 9's key system, planted-data allowance and the remaining pre-run restrictions |

I found no conflicting addition or changed scientific choice. The `calibration.terminal` sentence should be read with `flag_rule` and the contract's execution rules: a poor calibration candidate still proceeds to fixed-stream evaluation; the terminal match determination is the evaluation match requirement. The text carries the contract's distinction and must not be used in M3 to stop at a descriptive calibration flag. [C §§5.3–5.4, 10.4; CFG calibration rules.]

The analytic values in §4.1 are determined by the frozen estimands, construction laws, parameters and geometry. They are derived answers, not another set of adjustable settings. The specification holds the choices that determine them, while §9 explicitly gives the analytic answers to M2. Excluding a duplicate numerical answer table from M1's canonical JSON is therefore acceptable. M2 must implement and independently test the exact governing expressions, including the distinction between those expressions and rounded table displays. [C §§4.1–4.2, 9; Appendix A.3.]

The new invariant checks on six arms, fixed conditions/Q-off and ordinary/no-gate secondary reporting agree with the declared values. The identity recipe and floor-expression code remain unchanged. The resulting q and two independent floors are the same as in round 1: `0.18126924692201818`, `0.062325592598896105` and `0.20000000000000004`. [CFG floor functions and `verify_frozen_identity`; independent reconstruction in §2.4.]

### Q4 — Pairing of reported secondary contrasts

**SETTLED by §§3.4, 5.5 and 5.7 read together. No separate Mike ruling is needed before M3 for this point.**

This is an explicit reading of the contract as a whole; §5.7 does not independently repeat the same-index sentence. Section 3.4 fixes the 24-score replication and Student calculation. Section 5.5 fixes the four adjacent-arm contrasts and their same-replication-index subtraction. Section 5.7 applies the fixed adjacent contrasts to the six reported quantities, assigns ordinary uncertainty and removes them from gating. Section 5.4 independently uses the same replication-index convention for the occupancy contrasts. Together these provisions supply the intended calculation. [C §§3.4, 5.4–5.7.]

For each secondary quantity

`Y ∈ {D2, D2a, L_1, L_4, L_16, D3}`,

each target p, and either adjacent gain change `(g_high, g_low) = (.1,0)` or `(.2,.1)`, M3 should form the 24 differences

\[
d_k = \widehat{Y}_{k,p,g_{\mathrm{high}}}
      - \widehat{Y}_{k,p,g_{\mathrm{low}}},
\qquad k=0,\ldots,23.
\]

With

\[
\bar d=\frac{1}{24}\sum_{k=0}^{23}d_k,
\qquad
s_d^2=\frac{1}{23}\sum_{k=0}^{23}(d_k-\bar d)^2,
\]

report the ordinary interval

\[
\bar d\ \pm\ 2.068657610419\,\frac{s_d}{\sqrt{24}}.
\]

That gives four reported contrasts per secondary quantity. Their streams remain independent; matching replication indices is bookkeeping and introduces no common random numbers. Their inadequacy flags remain reported-only under the scope of R5. They do not become additional Row 2 gates. [C §§3.5, 5.5, 5.7, 6.1.]

Arbitrary re-pairing could change the realized sample standard deviation, despite the arm streams being independent. The fixed same-index rule avoids that extra choice. A different variance estimator or pairing selection is not supplied by §5.7. M3 should state the same-index reading explicitly in its declaration and use the common contrast calculation with the appropriate measurement and critical-value class. This is an implementation of the existing declarations and requires no present M1 source change.

### Q5 — M1-12 and M1-17

| Declaration | Disposition | Reason |
|---|---|---|
| M1-12 — explicit scorer and shared machinery | **ACCEPTABLE** | The corrected wording identifies shared input validation, availability and final divisions. Independent neighbour enumeration and integer sums are unchanged. |
| M1-17 — recorder pairing | **ACCEPTABLE** | The check requires equal `n_states` and equal retained intervals after checking completeness. It enforces alignment before array scoring. |

The new pairing guard should remain. It rejects the round-1 example of equal-length retained arrays from different time intervals, and it rejects equal retained intervals drawn from different declared horizons. The supplied test exercises the valid case and both orderings of the invalid pairings. This narrows the helper to the same-horizon, same-observation-times use required by the experiment without removing any valid declared pairing. [R `score_recorded`, lines 161–168; T `test_a_pair_of_recorders_watches_and_retains_the_same_ticks`; C §§3.1, 5.1.]

The guard intentionally leaves spatial-shape checking to the scorer. F6 has matching horizons and retained intervals, so it still reaches its prescribed shape-refusal path. M3 must continue to establish the other identical-setting and replica-independence requirements; equal recorder metadata alone cannot establish those facts. [M `signed_difference`; R `run_fixture`; C §3.1.]

### Q6 — Preservation of accepted behavior and anything else before placement

**No further source repair is required.** The complete diff and syntax-tree comparisons confirm that the accepted computational core is preserved:

| Area | Result of comparison |
|---|---|
| Streams and package initialization | Byte-identical to round 1 |
| Edge sets, accumulator formulas, lag slices, denominators, D2a single division, D3 order | Unchanged |
| Component availability and direct-sum computation | Unchanged |
| Fixture histories and F1–F5 Required-column checks | Unchanged |
| Floor expressions and canonical-JSON recipe | Unchanged |
| Bit order, padding, unpacking and valid-array prefix recording | Unchanged |
| Modified behavior | The declared plain-array refusals, specific F6 handling, complete specification and recorder-alignment check |

The added `F10ShapeMismatch` retains compatibility with callers catching the base `F10InvalidInput`. The plain-array domain restriction is intentional and disclosed. The repaired tests retain the existing valid-input, fixture-answer, stream and recorder evidence while adding the missing negative cases. [DIFF; M and R; T.]

**Documentary correction, nonblocking:** R2 §5 describes the whole difference as 264 lines added and 42 removed. Independent `git apply --numstat` and direct hunk-line counting give:

| File | Added | Removed |
|---|---:|---:|
| `config.py` | 95 | 26 |
| `measures.py` | 17 | 4 |
| `recorder.py` | 25 | 11 |
| `test_f10_m1.py` | 150 | 1 |
| **Total** | **287** | **42** |

The four paths, the diff's 44,808-byte identity, the reverse reconstruction and the forward reproduction all check. The inaccurate added-line count does not conceal an unreviewed hunk or a source mismatch. Record **287/42** in the placement provenance; it does not require another source round or a changed verdict. Appendix A reproduces this correction directly from the packet's diff.

## 4. Declaration dispositions and remaining module obligations

The revised declarations M1-2, M1-9, M1-12, M1-13 and M1-14 are now **ACCEPTABLE**; the new M1-17 is **ACCEPTABLE**. The round-1 acceptable dispositions for M1-1, M1-3 through M1-8, M1-10, M1-11, M1-15 and M1-16 carry forward, with M1-3 using the new verified specification and declaration identities. Thus all 17 declarations have an acceptable L2 technical disposition on this packet. Mike retains ratification authority. [R1 Q7; R2 §4; this return Q1–Q6.]

The following are existing later-module obligations, not unclosed M1 repairs:

- **M2:** implement and test the thirteen constructions, exact analytic answers, ordinary intervals, band rules, adequacy treatment and qualification outcomes.
- **M3:** perform the placed-step recorder comparison; guarantee replica settings and independence; implement the matching and contrast rules, including the same-index secondary contrasts stated in Q4.
- **M4:** supply plain arrays at M1's interfaces, enforce authorization and imported-source identities, and implement durable evidence, stops and reporting-only finalization.

Those responsibilities remain where Contract §9 places them. Neither the passing M1 suite nor the repaired fixture harness establishes the thirteen-case qualification result, step-specific recorder noninterference, activity matching or lattice ordering. [C §§4.4, 4.6, 9–11.]

## 5. Compliance with §6.4 and limits of this clearance

No phase 1–4 SeedSequence or generator was instantiated during this review. The run-key tuples were only enumerated and refused under the existing sentinel-guarded tests. No lattice was advanced and no dependence score was estimated from a coupled lattice. Actual random draws in the supplied suite use phase 0; the scenario driver, configuration comparison, diff reconstruction and additional repair probes use no random stream. No earlier-flight dynamics were imported for execution. [S guard; T phase-0 helper, sentinel tests and import tests; SC.]

The full-size planted-data recorder tests are permitted by §6.4. The cell-independent synthetic recorder replay reads no neighbours and is not the placed-step test. The repaired source and added tests do not cross the pre-run boundary. Source hashes and manifest membership were checked again after review work; the supplied packet bytes remain unchanged.

This clearance is for the reviewed M1 implementation and declarations. The canonical machine's placement log remains required under §9, and only the separately authorized run of record may instantiate phase 1–4 streams. No broader scientific conclusion follows from this module review.

## Appendix A — Reproducer for the documentary line-count correction

This program requires only the Python standard library. Save it as `count_f10_m1_r2_diff.py` and pass the extracted packet's directory as its sole argument. It verifies the diff identity, counts added and removed hunk lines while excluding file headers, and reproduces the corrected **287/42** total. It reads data only, creates no generator and advances no lattice.

```python
from pathlib import Path
import hashlib
import sys

root = Path(sys.argv[1]).resolve()
path = root / "flights/mfa_fidelity/build_records/F10_M1_R1_to_R2.diff"
data = path.read_bytes()
assert hashlib.sha256(data).hexdigest() == (
    "fb95f0cd9b44d1f152c9f93eaab9945034041b5e773c5271daf7d07646a42ac5"
)

counts = {}
current = None
for line in data.decode("utf-8").splitlines():
    if line.startswith("--- a/"):
        current = line[6:]
        counts[current] = [0, 0]
    elif line.startswith("+++ b/"):
        continue
    elif line.startswith("+"):
        counts[current][0] += 1
    elif line.startswith("-"):
        counts[current][1] += 1

for name, (added, removed) in counts.items():
    print(added, removed, name)
total = tuple(sum(v[i] for v in counts.values()) for i in (0, 1))
print("TOTAL", *total)
assert len(counts) == 4
assert total == (287, 42)
```

Observed output:

```text
95 26 flights/mfa_fidelity/instrument/mfa_instrument/f10/config.py
17 4 flights/mfa_fidelity/instrument/mfa_instrument/f10/measures.py
25 11 flights/mfa_fidelity/instrument/mfa_instrument/f10/recorder.py
150 1 flights/mfa_fidelity/instrument/tests/test_f10_m1.py
TOTAL 287 42
```


FINAL VERDICT: SOUND
