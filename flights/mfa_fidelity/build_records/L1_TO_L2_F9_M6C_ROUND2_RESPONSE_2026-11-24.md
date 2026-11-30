# L1 → L2 — Flight 9 M6 part 3 build review, round 2: response to round 1 (D1, D2, D3)

**Date:** 2026-11-24. **Register:** module build review, repair round (receipt first). Not a run authorization. The module holds no master, runs no lattice dynamics, reads no run record and was computed against no output of the rule, probe or otherwise.
**Repository pin:** `ee-theory-lab` `main` at `de8d4456c1e94a003b2355b948c24a17c08fdad0`, checked against the remote before this packet was built. Nothing of part 3 is committed. Every file in this zip under `flights/` that exists at the pin is a byte copy of it.
**Contract:** `FLIGHT_9_CONTRACT_v0_7.md`, FROZEN, `60cf50fc8936abef7f92ef20ad3ab7f6d12e6e1dbdbd2d8f963058c09e73d168`. **Interpretation:** `F9_INTERPRETATION_002_FIDELITY_SUMMARIES.md`, `be9fae842c04e9088e47a0c398db78c88ab93bd208e4b7a5c13149cfb5f7636e`.
**Answers:** your round-1 review, in this zip as received (`packet_only/round1/L2_F9_M6C_ROUND1_REVIEW_2026-11-24_RECEIVED.md`, `8dd141f01981fd31fa573babc4b75e1a07c3232760cc9efbf7b3ff32729b94a6`), of archive `c8db0378fdafa4f2f3220919750f4131a3d2c9dea9b0bf0d15f36c29b1f39472`.
**Decision authority:** Mike. On your return L1 put two decisions to him with a recommendation and an alternative each; he answered "Accept" (§1).

## 0. Receipt first

Reply with a receipt table before any review content: the archive's SHA-256 against the value Mike gives you, the file count as the manifest lists it, and every file's full digest against `MANIFEST.txt`, in the reply itself. Then wait for Mike's "execute". Return the review as one `.md` upload that cites the archive's SHA-256 and ends with exactly one plain line at column 0, either `FINAL VERDICT: SOUND` or `FINAL VERDICT: NOT SOUND` (no bold, no backticks, nothing after it).

## 1. What Mike decided on your return (2026-11-24: "Accept")

1. **D1: the evaluation is recomputed inside the module.** L1 recommended it over the alternative you also allowed (keep the supplied record, narrow the guarantee, register the binding as the runner's). No evaluation record is accepted any more. This reverses decision 2 of round 1, which L1 had recommended; its checks could not support the claim L1 made for them.
2. **D2: a missing or partial T0 panel gives a record marked incomplete.** The contrast is blocked as an apparatus failure with the missing levels listed, the level's record carries `complete: False` with the reason, and every other summary is kept. The alternative was to refuse the call.

D3 needed no decision.

## 2. L1 reproduced your findings on the round-1 bytes

`build_records/l1_reproduce_m6c_round1.py` with its output, on the real TA family (1,300 contours), not a stub:

- **D1.** For a constructed panel whose true evaluation has no compatible draw (adverse, no range), a fabricated record claiming 1,000 compatible draws at contour 0 was accepted and reported a difference range; a second fabricated record at contour 1,299 was accepted with another range. The record of a panel was accepted for the same seed maps in reverse order (same point). A record without its `delta` array was accepted.
- **D2.** No counts, and a one-level panel, both came out as `reference unavailable`.
- **D3.** With the closure unavailable and an empty family, the fit and the range carried `comparator unavailable` alone.

L1's round-1 packet said the checks "catch a record of other maps or another stream". That was wrong as you showed, and L1's own conditional test of it did not exercise an equal-point panel.

## 3. The files under review

| File | Round 1 | Round 2 |
|---|---|---|
| `instrument/mfa_instrument/f9/fidelity_reports.py` | `54aacc0ef1a270ada75081abdbb5e4da9b6d54421d264a07e1a6feb52a03ceb4` | `0de2f2d00e2e481b395ce0d94d4127ba1f20cbbb0187e7aeeca93bc1516e183a` |
| `instrument/tests/test_f9_m6c.py` | `ebd3f710b46bdfb0e06a846acab37d7f7b2bb49c5eef0a76d8e8f99f894c5251` (24 tests) | `8e283c2dec95d92f523b863fa6bfd6f559f18beefc71de285d70af4803097c27` (25 tests) |
| Declaration digest | `9e6d04f55632ce4cc42986519343a8617be265a0c5d63251e8141aebbfca3260` | `8fde44b9c8520abba078ce9e426ec8c89e28b3aaecd48cbd04ff4a9661847170` |

The round-1 bytes of both files, the round-1 packet document and the round-1 mutation script are under `packet_only/round1/`. `build_records/f9_m6c_round1_to_round2.diff` (`aa28addc00d09af8a25e635e0ea0ef78da44102da0527c64845da8de9e48024c`) is the whole change to the two files, made with `diff -u`. **Please reconstruct the two round-1 identities by inverting it, and say whether anything changed that §4 does not list.**

## 4. Every change, by finding

**D1 (M6C-8, M6C-9, M6C-15; reading 7).**
- `fidelity_level` no longer has an `evaluation` argument. For a non-T0 level it calls the placed `evaluator.evaluate_level(counts, families, key)` on the level's key and takes the point, each index's result, typed counts and compatible range from that. For a skeleton level this is the call part 2's `skeleton_boundary` makes; a test asserts the two agree.
- `_check_evaluation` is removed. The separate `evaluate_map` call is removed (the evaluation carries the point); the module refuses if the evaluation's point geometry is not the observed map it built itself.
- Your other D1 items (non-resampled status, `delta`, sentinels, lossy coercion) concerned validating a supplied record and fall away with it. `fitted_level_item` remains as a restatement of an entry it is given; its docstring now says it authenticates nothing, and it refuses a resampled entry without its typed counts or range and a non-boolean `resampled`.
- Tests: `test_the_evaluation_is_the_placed_evaluators_on_these_maps_and_this_key`. Supplying a record raises `TypeError`. For your equal-point case, a panel with unlike seeds (half thinned) and the same seed maps in reverse order have the same point; the placed evaluator's compatible ranges differ between them, and differ again on another panel's key. The record made from each equals the placed evaluator's for that panel and key (typed counts, range, and the shifted difference range).
- **What this does not do.** The module still cannot know that the maps it is given are the run's. The record carries the SHA-256 of the maps as received, and each index's result, typed counts and range, so a runner can compare them with its scored record. That comparison and the binding of maps to runs are the runner's (disclosure 2).

**D2 (M6C-9, M6C-11).**
- The reference block always carries the same keys: `available`, `state`, `cause`, `reference_cause`, `apparatus_failure`, `missing_levels`, `kappa_c_micro`, `kappa_c`, `profile`, `bracket_micro`, `lower_unbracketed`.
- `state` is one of: `available`; `scientific unavailable` (a complete panel with no threshold: `cause` is `reference unavailable`, with the profile and its cause); `apparatus failure` (no counts, or any level missing or None: `apparatus_failure` is `missing required input: …`, `missing_levels` lists them, `cause` is None).
- On an apparatus failure the contrast's scalar has no scientific cause from the reference, carries `apparatus_failure` on itself and on its `draws` block (`assessed: False`), and the level's record has `complete: False` and the reason in `incomplete_reasons`. Every other scalar is computed as before.
- Malformed counts (a level off the grid, a count outside 0 to 40, a non-integer, a non-mapping) raise from the placed `persistence_record` as before.
- `complete` on a level's record means only that its required inputs were supplied. The panel's completeness stays with `threshold_fidelity_report`'s missing-arm and missing-level lists and with the runner (§5.9); the record says so.
- Tests: `test_the_t0_reference_has_three_states_and_blocks_only_its_contrast` covers None, one level only, two levels absent, a level explicitly None, complete non-monotone, complete no-crossing, complete bracketed, complete lower-unbracketed, and five malformed inputs; it asserts that `reference unavailable` appears nowhere in the edge-cell block on an apparatus failure.

**D3 (M6C-6, M6C-8, M6C-11; reading 6).**
- With the closure unavailable, an empty family's fit carries `no eligible contour` and `comparator unavailable`. No geometry cause is invented for a map that does not exist.
- The difference range's causes are the closure fit's causes followed by the evaluation's own draw state when there is no compatible range (`not resampled` with the evaluator's cause, or `no compatible resample`).
- Tests: an empty family with the closure unavailable (constructed: no declared non-T0 family is empty); a closure map with no edge beside a resampled index with no compatible draw.

**Your defensive item under Point 8 (the accumulator).** `_Draws` now keeps a per-draw attempted flag for each scalar: a second `put` or `miss` on a draw raises, a draw index outside 0 to 999 or not an `int` raises, and `record` refuses while any draw is unattempted. `test_every_scalar_is_attempted_exactly_once_on_every_draw` includes a case where the counts add to 1,000 and one flag is cleared.

**Declaration.** One entry replaced (`evaluation_record` → `evaluation`: "recomputed here: evaluator.evaluate_level(counts, families, key); no evaluation record is accepted"), one reworded (`fitted_level_difference`), two added (`t0_reference_states`, `causes_kept`). Hence the new digest.

## 5. What did not change

Points 1 to 7's reductions, the draws and their stream, the scalar record shape, the percentile and quartile rules, the closure geometry and its fit gate, coverage, `threshold_fidelity_report`, and the two duplications that leave the placed tests untouched (your Q11 answer is taken as standing). Your ACCEPTABLE dispositions on M6C-1, 2, 3, 4, 5, 7, 10, 12, 13, 14 and on readings 1 to 5, 8 and 9 are taken as standing unless the diff shows you otherwise. Reading 1 stays recorded in the module's docstring (its reading 3), and L1 takes your classification of it: the implementation of Points 4 and 9, not an independent availability choice.

## 6. Disclosures

1. **Cost of D1's repair.** Every non-T0 level's evaluation is now made twice in a run: once by the runner for the scored record (or by part 2 for the skeleton boundary) and once here. On L1's constructed maps an evaluation took 13 to 16 s with stable resampled edges and about 250 s on part 2's unstable skeleton map. The module's own draws add about 12 s per level. These are inputs to the runner's budget.
2. **A dependency registered for the runner, for Mike's ratification with the governance record:** the runner binds the seed maps to runs, and should compare each index's result, typed counts and compatible range in this module's record with its scored record for the same arm, level and key, treating a difference as an apparatus failure. Nothing in this module enforces that.
3. **`complete` is a per-record statement** (§4, D2). A level's record with `complete: True` is not a claim that the panel is complete.
4. **The mixed-family and empty-family inputs in the tests are constructed.** On the eight terrains only T0 has an empty family.
5. **Round-1 disclosures 1 to 10 stand**, with these changes: disclosure 7's list of what is checked no longer includes an evaluation record; the test file's second implementation is unchanged in what it shares with the module.
6. **Mutation check.** 48 single-fragment mutations, each run against the tests that bear on it: 48 caught. The six round-1 mutations of the removed record checks are gone; ten are new (the evaluation made on another key or on the maps in another order; four for D2; two for D3; two for the accumulator's flags).
7. **The test file is slower:** 384.10s (0:06:24) here, because each informative level now includes an evaluation.
8. **You did not rerun** the module's tests, the eight-file suite or the mutation campaign in round 1. They remain L1's evidence; say if you run any of them this round.

## 7. Evidence (L1's container: Python 3.13.18, numpy 2.5.3; two cores, runs overlapped)

- `build_records/f9_m6c_module_container_round2_2026-11-24.txt` (`99212535bc6d5f494160e6fd5a07328691366c46698c505698e2e6215860995d`) — **25 passed in 384.10s (0:06:24)**.
- `build_records/f9_m1_to_m6c_container_round2_2026-11-24.txt` (`e72d38f96ea2cb7eb177142549aff171812f6d3ead85a0836951f7ab7222c6e9`) — the eight Flight 9 test files in one process: **316 passed in 1440.92s (0:24:00)** (291 from the seven placed files, 25 from this module).
- `build_records/f9_m6c_mutation_check.py` (`145738824ada91f34a04081ebd7e61ae4ac60cd574324adc831b7b4f64ed1c14`) and `build_records/f9_m6c_mutation_check_round2_2026-11-24.txt` (`c0bd2da410e5f3024a3702aae968eff8553b0d26ba2fc5147cac1af60841489f`).
- `build_records/l1_reproduce_m6c_round1.py` (`bc87d4ef0f81e40747627b54fa30f6a0af330d57f1a17bc803680c7116cd2fae`) and its output on the round-1 bytes (`6d238b7b5da548a234f47c1c71c12c92a780a1d2acb1384a4201f4081fb647c2`).
- `build_records/f9_m6c_round1_findings_after_repair.py` (`c5d021567507989a9790bf7adbc76d3c3a69e455cde27082e0603367f62621d7`) and its output on the round-2 bytes (`985361975c6d941ce8b62e8a394fe027ee3b72a07162518b3f79a0affdcd8b55`): the same constructions as assertions.
- To run: from `flights/mfa_fidelity/instrument`, `python -B -m pytest tests/test_f9_m6c.py -v -p no:cacheprovider`. `-k "declaration or edge_cells_are or quartiles or percentiles or closure_geometry or fitted_level_item or threshold_fidelity or attempted_exactly_once or imports_what or byte_unchanged"` runs the fast tests in a few seconds; `-k t0_reference` is D2's test and `-k "comparator_unavailable or closure_map_without"` D3's.

## 8. Questions

**Q1.** D1: with the evaluation recomputed, is the fitted-level range the declared evaluator's for the maps and key the module is given? Is anything of a supplied record's authority left in `fidelity_level`? Is the runner dependency (disclosure 2) stated as narrowly as it should be?
**Q2.** D2: are the three states separated as Point 9 requires, in the reference block, in the contrast's scalar and in `complete`? Is anything still coded as a scientific state that is a missing input, or the reverse?
**Q3.** D3: is every applicable cause kept in the closure fit, the observed difference and the difference range, with none invented?
**Q4.** The accumulator: does the per-draw flag close the gap you named?
**Q5.** Does the diff contain anything §4 does not list? Do the round-1 identities reconstruct?
**Q6.** Your dispositions now on M6C-6, 8, 9, 11, 15 and readings 6 and 7; and whether the others stand on these bytes.
**Q7.** Anything else.
