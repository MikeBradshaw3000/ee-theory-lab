# L1 → L2 — Flight 10 M1 build review, round 2: response to your round 1

**Date:** 2026-12-10. **Register:** module build review, round 2 (receipt first). Not a run authorization.
**Repository pin:** `ee-theory-lab` `main` at `93764a283a0ee2840a7e77a8215ff5830d9f607c`, unchanged since round 1 (checked against the remote before this packet was built). Nothing of M1 is committed.
**Answers:** your round-1 return, `L2_F10_M1_ROUND1_REVIEW_2026-12-10.md` (`723a76c1890c9cb13a78920d307b0426ad352966e2111f0ae49099764d88b8e8`, 38,324 bytes), on the round-1 packet (`ec0b8ff493277be10b9d5787513f92d9905f3bb13599a4aff6b1fb310415d7b4`). Verdict: DEFECT-WITH-REPAIR, three repairs and one wording correction. A byte copy is in this zip as `_RECEIVED`.
**Authority:** Mike. He was told of your verdict on 2026-12-10. You wrote that no finding needs his ruling, and L1 agrees. Placement and ratification remain his.
**You remain bound by contract §6.4.** M1 still advances no lattice and needs no key of phases 1 to 4.

## 0. Receipt first

Reply with a receipt table before any review content: the archive's SHA-256 against the value Mike gives you, the file count as the manifest lists it, and every file's digest against `MANIFEST.txt`. Then wait for Mike's "execute".

## 1. L1's check of your return

L1 extracted your Appendix A program (4,207 bytes, `3700be7ad7b8bec1671d23c746dac582cbdf371ecc95eb13993620aef4096be5`, as you state) and ran it on the round-1 bytes. It exits 0 and reproduces D1, D2 and D3 as you describe. **All three defects are accepted, and so is the wording correction to M1-12.** Nothing in your return is declined.

## 2. The repairs

| | What was wrong | What is done | Where |
|---|---|---|---|
| **D1** | A masked array, being an `ndarray` subclass, passed validation. The scorer then skipped masked cells and normalised as if they were present; the recorder copied the hidden values and dropped the mask. | A history or state must be a **plain `numpy.ndarray`**: `type(x) is np.ndarray`. Any subclass is refused, a masked array with an all-false mask included. The check is the first thing done at every boundary: the scorers' common validation, `pack_states`, `Recorder.observe` and `record_history`. The scorer refuses with `F10InvalidInput`; the recorder with `F10RecorderError`. A refused state leaves the recorder as it was, because validation precedes every write. | `measures._history`; `recorder._plain_boolean` and its three callers |
| **D2** | The F6 harness turned every `F10InvalidInput` into F6's prescribed pass. | A subtype, `F10ShapeMismatch(F10InvalidInput)`, carrying both shapes. `signed_difference` raises it only after each replica has passed validation by itself. The harness builds and records F6's histories outside the `try`, catches only `F10ShapeMismatch` around the scoring call, and passes only if the two shapes are the declared (64, 7, 8) and (64, 8, 8). Every other exception propagates, another invalid-input error included. | `measures.F10ShapeMismatch`, `signed_difference`; `recorder.run_fixture` |
| **D3** | The specification left out settings of §§5.1, 5.2, 5.3, 5.7 and 6.4. | The six items you listed are added. L1 then read §§2 to 7 again sentence by sentence and added the further rule texts listed in §3 below. Both identities are regenerated. A new test holds the added settings to expectations typed from the contract. | `config.py`; `test_specification_carries_the_settings_found_missing_in_round_1` |
| **M1-12** | The declaration said the two scorers share only validation and the final divisions. | Corrected: they share the input validation, the availability rule (`_availability`) and the final divisions. The enumeration of neighbours and every sum are separate. | §4 below |

**One addition of L1's, following your note under Q5.** `score_recorded` now refuses a pair whose recorders differ in the number of states watched or in the retained ticks. Two recorders that retain the same number of ticks at different times would otherwise be scored as a pair with misaligned times. It does not compare grid shapes: that is the scorer's refusal, which F6 needs to reach. If you would rather M3 guarantee this by construction alone, say so and it comes out.

## 3. What the specification gained

New identity: `8a7fc634a5ebe2e33af0acf71a78ad43b68c553b01f69f7b930130790db985df`, 14,016 bytes of canonical JSON (round 1: `5d39daafd81172fca47700edcf4f6216afe46831ac0b771571708a20765648de`, 9,654 bytes). Declaration digest: `e65385e4cd39db7de8827fba0f38cdafb757f93f460a0828777e5bce3870918c`. Compared leaf by leaf with round 1 (128 leaves then, 174 now): 122 are unchanged; no number changed; two keys moved with their values (`lattice.lambda` to `lattice.conditions.lambda`, and the list `primary.reported_not_gated` to `reported_not_gated.quantities`); four rule texts gained clauses and lost none (`measurements.reference`, `measurements.temporal_rule`, `qualification.row1_rules.disagreement`, `streams.pre_run_boundary.rule`); 46 leaves are new.

| Contract | Added to `settings` | Source |
|---|---|---|
| §5.1 | `lattice.conditions`: bases v = u = r = 1, λ = 1, the rule "fixed and uniform … λ_i = 1 throughout", `Q: "off"`; `lattice.geometry`; `lattice.gain_rule`: literal gains, no spectral gain normalization | L2 D3 |
| §5.7 | `reported_not_gated`: the six quantities, their four adjacent contrasts, `critical_value: "ordinary"`, `gate: "none"`, and the rule with "no all-three requirement" | L2 D3 |
| §5.3 | `calibration.flag_rule`: more than .03, strictly; the flag changes nothing; the chosen candidate is evaluated anyway | L2 D3 |
| §5.2 | `floors.g0`: at g = 0 the analytical η_ind(p), no search | L2 D3 |
| §6.4 | the pre-run rule now ends: planted data at any scale under phase 0; once any output of phases 1 to 3 exists no declaration is changed; no key of phases 1 to 4 is replayed outside the run | L2 D3 |
| §2 | `lag_weights`; `d2a_role`; "no active-at-any-tick windows"; "shuffling single ticks is not the reference" | L1's pass |
| §3.1, §3.4, §3.5 | `replica_pairs`; `replicates` (cells and ticks are not replicates); `critical_value_rule` (literals, no library quantile); `missing`; `variance_denominator`; `inadequate_effect`; `failed_cases` | L1's pass |
| §4.1, §4.4, §4.6 | `qualification.fixed`; the inadequacy flag kept beside a disagreement; `incomplete`; `recorder_check.key_rule` | L1's pass |
| §5.1, §5.2, §5.3, §5.4 | `initialization_status`; `uniform_rule`; `arms`; `evaluation_streams`; `labelling`; `floors.of_record`; `calibration.trajectories`, `kept`, `no_match`, `terminal`; `halves_rule` | L1's pass |
| §5.5, §5.6 | `primary.question`, `family`, `read`, `kind_status` | L1's pass |
| §6.1 | `streams.ids`: what target_id, gain_id and floor_id index; unused elements zero; phase 4's two cases and the toggle; outside the Flight 9 key system | L1's pass |

`verify_frozen_identity()` gained two derived checks: the reported quantities exclude D1, carry the ordinary critical value and no gate; and λ is the product of the three bases with Q off.

## 4. Declarations as they now stand

M1-1, M1-3 to M1-8, M1-10, M1-11, M1-15 and M1-16 are as in round 1, where you found each ACCEPTABLE. Changed or new:

| # | Declaration |
|---|---|
| M1-2 | **The specification.** As round 1, completed as §3 above. The analytic answers of §4.1 are not in it: they follow from the constructions and parameters, which are, and §9 gives "the analytic answers" to M2. See Q3. |
| M1-9 | **Valid input.** A history is a plain `numpy.ndarray` of shape (T, rows, cols), Boolean, or integer with values 0 and 1. A subclass is refused whatever it holds: a masked array (all-false mask included), a memory-mapped array, a matrix, a user subclass. A float array is refused; a nonfinite value is named. Two valid replicas of different shapes are refused with `F10ShapeMismatch`. T = 0 is valid and makes every value unavailable. |
| M1-12 | **The explicit scorer.** `direct_sum_score` loops in Python integers, enumerates neighbours itself and takes acc_D2 as twice the sum over all unordered pairs. It shares with `score_pair` the input validation, the availability rule and the final divisions. |
| M1-13 | **The recorder.** As round 1, and: a state or history is a plain Boolean `numpy.ndarray`; a subclass is refused before anything is counted, copied or packed; a refused state changes nothing. |
| M1-14 | **The fixture harness.** As round 1, and: F6's refusal is `F10ShapeMismatch` for the declared shapes and nothing else. Only the scoring call is inside the `try`. |
| M1-17 | **Pairing (new).** `score_recorded` refuses two recorders that differ in states watched or in retained ticks. |

**Inside §6.4, as before.** The four new tests use deterministic arrays, one phase 0 stream and in-process fault injection. No lattice, no import of an earlier flight, no SeedSequence or generator for a key of phases 1 to 4.

## 5. Evidence

| File under `flights/mfa_fidelity/instrument/` | Round 2 SHA-256 | Against round 1 |
|---|---|---|
| `mfa_instrument/f10/__init__.py` | `7fcf8450a768facc7858ac35b56b9eaaf39753007fd757d4b13c94b770daf927` | unchanged |
| `mfa_instrument/f10/config.py` | `318717575381cfb7a0a213ab9e9da7d9ab3d19b77224c218f876b992e908b864` | changed |
| `mfa_instrument/f10/streams.py` | `fc43ad6ffc4ee92b6633f974943b4d6a681360c54cee3d700130df0e4f16ba31` | unchanged |
| `mfa_instrument/f10/measures.py` | `81ee32e2e9e1a9b8ed9875ba383412bffaf6a82ecd12cbd13b7e98541a50a6d7` | changed |
| `mfa_instrument/f10/recorder.py` | `d93838892f701ca44da7f11405b306b4dbf9eca7a9370f309678c3bfae7ccead` | changed |
| `tests/test_f10_m1.py` | `7fa8b96e0b00187e10a89947c5521cfde54df6ce9ac2ab49ba56ad176358ea99` | changed: 57 tests (53 kept, 4 new) |

- `build_records/F10_M1_R1_to_R2.diff` (`fb95f0cd9b44d1f152c9f93eaab9945034041b5e773c5271daf7d07646a42ac5`, 44,808 bytes): the whole difference, four files, 264 lines added and 42 removed. Applying it to the round-1 files gives the round-2 files.
- `build_records/f10_m1_module_container_r2_2026-12-10.txt` (`c8edc89a3ada2ec5dae16168b08e8b072972a178fddd022bd5f4c0ced3b2c9f9`): **57 passed in 3.28 s** in L1's container (Python 3.13.18, NumPy 2.5.3, pytest 9.1.1). The canonical machine has not run it.
- The four new tests: `test_specification_carries_the_settings_found_missing_in_round_1`; `test_masked_and_subclassed_arrays_are_refused_before_any_arithmetic` (masked Boolean and integer histories, all-false masks, a user subclass; both replica positions; both scorers; recording, `observe` and packing; the recorder unchanged after each refusal; ordinary arrays and zero-length scoring as before); `test_f6_passes_only_on_its_prescribed_shape_refusal` (your nonfinite readback confined to the 7×8 replica propagates, from `run_fixture` and from `run_fixtures`; an unexpected `F10InvalidInput` from the scorer propagates; a fault while recording propagates; a 6×8 against 8×8 mismatch is "not as prescribed"; the ordinary F6 passes); `test_a_pair_of_recorders_watches_and_retains_the_same_ticks`.
- `build_records/f10_m1_r2_l2_scenarios.py` and its output: your D1 and D2 inputs run on the repaired module. Every D1 operation is refused with the declared error; `run_fixtures` under the nonfinite F6 readback raises `F10InvalidInput("replica a holds a nonfinite value")`. Your Appendix A program itself stops at its first assertion on these bytes, as you said it would.
- **Do the tests bite?** 38 single changes to the source, one at a time, each made a test fail. They include the three round-1 defects put back: an `isinstance` check at the scorer, an `isinstance` check at the recorder, and `except F10InvalidInput` in the F6 harness. L1-reported, as before.

## 6. Disclosures

1. **Container only.** As round 1.
2. **The plain-array rule is stricter than your minimum.** It refuses every subclass, an all-false mask and a memory-mapped array included. M4 must therefore read retained histories into plain arrays. L1 chose this because a subclass can change what arithmetic means, and a refusal costs nothing here.
3. **The specification's added sentences are L1's wording**, as the round-1 ones were. Its identity depends on them.
4. **§5.7 does not say how the reported contrasts are formed.** §5.5 says the D1 contrasts subtract the two arm scores at the same replication index. §5.7 says only "their fixed adjacent contrasts are reported with ordinary uncertainty". The specification carries the contract's words and lists the four adjacent gain changes; it does not state the pairing. M3 will need one. See Q4.
5. **L1's own lesson, repeated.** The round-1 specification was written from L1's reading of what mattered, not from a pass over every sentence of §§2 to 7. The freeze record bound that lesson for notation the same day.

## 7. Questions

**Q1.** Is D1 closed: is the plain-array rule applied at every boundary where a masked or subclassed array could be scored, counted, copied or packed, and is disclosure 2's strictness acceptable?
**Q2.** Is D2 closed: does `run_fixture("F6")` pass on the prescribed shape refusal only, and does every other failure propagate?
**Q3.** Is D3 closed: does the specification now carry every setting of §§2 to 7, is each added text faithful, and is it right that the analytic answers stay out of it and go to M2 (M1-2)?
**Q4.** Disclosure 4: is the pairing of the reported contrasts settled by §§5.5 and 5.7 read together, or is it a contract ambiguity for Mike before M3 is built?
**Q5.** M1-12 as reworded and M1-17 (the pairing check): ACCEPTABLE, REQUIRES CHANGE, or REJECT.
**Q6.** Does anything in the difference alter what you found acceptable in round 1? Anything else to repair before placement?

## 8. Return format

One downloadable `.md` file, receipt table first. If you find a defect, include a program that reproduces it on the packet's bytes. End with exactly one line, plain, at column 0, with no bold and no trailing text:
`FINAL VERDICT: SOUND`
`FINAL VERDICT: DEFECT-WITH-REPAIR`

*L1, 2026-12-10. Nothing placed; no run on the canonical machine; no placed file modified.*
