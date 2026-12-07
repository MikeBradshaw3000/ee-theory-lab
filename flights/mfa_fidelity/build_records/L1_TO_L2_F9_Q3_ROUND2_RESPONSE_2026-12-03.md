# L1 → L2 — Flight 9 qualification, module Q3 (known-answer corpus), round 2: response to your round-1 review

**Date:** 2026-12-03. **Register:** module build review, repair round (receipt first). Not a run authorization. Nothing here was computed on output of the rule, probe or otherwise.
**Repository pin:** `ee-theory-lab` `main` at `803ab4fe3ead538b0ccd2209bfacc64e461363bd`, unchanged since round 1 and checked against the remote before this packet was built. Nothing of Q3 is committed. **Q3 still edits no placed file.**
**Contract:** `FLIGHT_9_CONTRACT_v0_7.md`, FROZEN, `60cf50fc8936abef7f92ef20ad3ab7f6d12e6e1dbdbd2d8f963058c09e73d168`. Unchanged.
**Your review:** `build_records/L2_F9_Q3_ROUND1_REVIEW_2026-12-03_RECEIVED.md` (`b597881cdea6059a68d2caebd700bbeba72afad415df02e23c0f5147d88a04a2`), NOT SOUND, D1 to D3. L1 reproduced all three on the round-1 bytes before bringing them to Mike. **Mike, 2026-12-03: "accept 1 and your recommendation on 2"**, where 1 was "accept D1 to D3 and the repair plan" and 2 was the comparison rule for class 8: **the certified Δ* must be exactly 1.0 and exactly 3.0; a refusal comes to Mike.** All three were L1's errors.

## 0. Receipt first

Reply with a receipt table before any review content, in the reply itself: the archive's SHA-256 against the value Mike gives you, the file count as the manifest lists it, and every file's full digest against `MANIFEST.txt`. Then wait for Mike's "execute". Return the review as one `.md` upload that cites the archive's SHA-256 and ends with exactly one plain line at column 0, either `FINAL VERDICT: SOUND` or `FINAL VERDICT: NOT SOUND`.

## 1. Files

| File | Round 1 | This packet | Change |
|---|---|---|---|
| `instrument/mfa_instrument/f9/corpus.py` | `0cf3c516ee68d5213b94ba447c25484a3b04b37e64834f54fd2bc9f416525e11` | `8d84d756658262fb27461929cf5b5c6372a932410df2e27b79013339a65b69f7` | `build_records/f9_q3_round1_to_round2_corpus.diff`. Declaration digest now `3ac5e634af653597a706e9550b8769f5b84157f74520868bb49adeb1645b8146` (three entries added to the declared tuple) |
| `instrument/tests/test_f9_q3.py` | `8aa96faa62d27371d33abb04a073bcf48344bf330dedf4343288c225e15e66b9` | `67d66721faacb423564d3e7cd68d04ba48ea7d40056f854bb471e8874c64681a` | `build_records/f9_q3_round1_to_round2_test.diff`. 18 tests (15 before) |
| `build_records/f9_q3_mutation_check.py` | `181c44a019c9f700c4ea604638cd73a33914b75b340bc0e003d41be38ca38ed2` | `2651d8f4c68f93e3bf6f17320642f1e7e9c07e45ce881c3708eaea38944f835a` | `build_records/f9_q3_round1_to_round2_mutation_check.diff` |
| `build_records/f9_q3_run_deterministic_corpus.py` | `32ae9908eb29d3796c6288127afa1eee3a0db0131e46e7d4d8b6d2719a721ba7` | `5fbd434e64be96f853a603bbaa40140f2af26f91c7e176b1db72f1da910aa612` | `build_records/f9_q3_round1_to_round2_run_deterministic_corpus.diff` |

Each diff was applied in reverse to the round-2 file (`patch -R --fuzz=0`) and gave the round-1 bytes at the hash in the table; the packet builder asserts it. The round-1 packet document and the four round-1 container records are in this zip unchanged, beside the round-2 records (`f9_q3_r2_…`). Every other file is a byte copy of the pin, as in round 1.

## 2. D1: class 8's certified values

**Accepted.** The builder certified the population map and then kept only the category.

- `NOISY_CERTIFIED = {8: ({"P": 1.0, "H": 1.0}, {"P": 3.0, "H": 3.0})}`. In `noisy_cases`, after the category check and before any case is yielded, each named index's certified Δ* must **equal** the named value (float equality). Otherwise the class is refused, with the certified values in the message.
- The same requirement is carried into `expected["point"]["certified_delta_exact"]`, and `check` compares it on the case's truth: "not exactly 1.0".
- **The comparison rule is Mike's**: exact equality, neither the printed place nor the §6.2 band. Before fixing it L1 computed that the placed certifier returns exactly 1.0 and exactly 3.0 for both indices under the test's synthetic record (the test asserts it). A translation by whole cells moves every bond by a whole number of cells, so the certified value, where it is the nominal one, is an integer.
- **Tests** (in `test_the_noisy_classes_under_a_synthetic_calibration_record`): your sparse table is refused, and the message carries 1.4142135623730951; a certifier made to answer 1.04 for one index of the first sub-case (same category, same printed place, inside the "1.0" band) is refused; one made to answer 3.04 for one index of the second is refused; `check` reports a truth of 1.04 and of 3.000000001.
- **Mutations**: not enforced; compared to one decimal; compared by band; enforced on P only; not carried into `expected`; not compared by `check`; compared by `check` to places; a wrong named value.

No other noisy class names a number. Nothing in the noise law, the split or the keys changed.

## 3. D2: named terms on the evaluator's own record

**Accepted.** `check` read class 16's S from the certifier and nothing from the evaluator's terms.

- **Declaration Q3-12 (new).** The terms a class names are compared on the evaluator's record of the observed map (`record["point"]["indices"][name]["terms"]`) **and** on the certifier's. A case's `expected["point"]["terms"][index]` may hold: `S` (value, places); `global_zero`; `component` (side, size, value, places: exactly one term of that size on that side, with that value); `no_component_of` (a size that appears on neither side's component terms); `component_sizes` per side.
- **They are named for one-contour indices only**, and the builder refuses otherwise. There the one contour is the one examined, and its S is the family minimum, so the evaluator's record carries the named fact. Class 24's 19.506 stays a statement about the certifier's record, as you said it should.
- **The builder refuses a case whose certified truth does not have its named terms** (the same rule as for a named result).
- **What is named, per case:**

| Case | Named terms (now checked on both records) |
|---|---|
| 10 | S = 6.57 (2 places) |
| 11 | S = 5.0 (6 places, as round 1 had it for the certifier) |
| 16, absent 38 | S = 0.000; no 38-bond component term on either side |
| 16, absent 40 | S = 6.569; both global terms exactly 0; one 40-bond term on the contour's side, 6.569 |
| 16, absent 42 | S = 6.519; both global terms exactly 0; one 42-bond term on the contour's side, 6.519 |
| 16, present 38 | S = 0.000 |
| 16, present 40, 42 | S = 0.707 |
| 21 | component sizes [100, 3900] on each side; one 100-bond term of 10 on each side (9 places) |

- **Tests** (`test_the_terms_a_class_names_are_checked_on_the_evaluators_record`, new): through both entries, an evaluator record with the right category and a global term moved to S, a global term of 1e-9, the 40-bond term absent, wrong, or doubled, a wrong S, a `(38, 0.0)` term appended on either side (with the resolved count updated, as you did), class 10 and 11 with a wrong S, class 21 with a 100-bond term of 9 on either side or one 4,000-bond component, and a record with no terms: each is reported, and the unaltered records pass. The same on altered copies of the certifier's record. Cases naming a term the truth lacks, or terms over two contours, are refused. **Your full-lifecycle mutation of `E._side` is a test**: 1,000 draws, adverse 0/1000/0, S unchanged, and `check` returns exactly `strip: evaluator global terms (0.0, 6.56907469440184), not both 0`.
- **Not named, and so not checked:** global terms of zero for the "present" cases and for classes 10, 11 and 21 (the contract does not state them); class 11's 50-bond map-side term. Say if you read any of them as named.

## 4. D3: class 20's coverage

**Accepted, and the packet's claim was wrong twice.** Equal seed maps make equal regions in integer arithmetic only; and the round-1 dry run did not compare class 19's maps although §8 said it did.

- **`resample_regions(case, entry)` (new)** takes the case's rows (its constructed rows, or the 1,000 rows of the declared stream for its key), computes each row's region **through that entry's own placed estimator** (`occupied_region` or `occupied_region_continuous`), and groups rows whose regions are equal cell for cell (the packed mask's bytes). Nothing is assumed from equal inputs or equal means.
- **`search_coverage(case, entry)` (new)** runs `pruned_against_unpruned` on the observed map and on the first row of every distinct region, and returns the rows, the regions with their first row and size, the maps compared and the differences.
- **Why one row per region is the whole comparison:** in the placed evaluator `evaluate_map` and `evaluate_map_continuous` compute the region and hand only the mask to `_evaluate_region(mask, families, brute)` (lines 441 to 467 of `evaluator.py`). Rows with one mask are one search input.
- **The integer entry** is run through the same grouping instead of being argued; it gives one region for every ordinary deterministic case, as integer sums must.
- **The dry run now covers** every deterministic case and every distinct level of class 19's nine sweeps, through each entry, and accounts for every row. Result in §6.
- **Tests** (`test_class_20_covers_every_distinct_computed_region_of_a_cases_resamples`, new): the grouping is a partition of all rows, rows of a group have one region and groups have different regions (recomputed in the test); class 14's graded edge through the integer entry is one region of 1,000 rows; through the continuous entry the record's regions sum to 1,000 and one map per region is compared; an estimator made to tip one cell on some rows (so that the test does not depend on any platform's rounding) gives a second group that is compared; class 18's three maps and class 19's two; a planted difference on a row that is not the observed map reaches the record.
- **Platform care.** The test does not assert that class 14's continuous rows split, or which rows: that is IEEE rounding of the declared stream's rows and is not pinned. It asserts what must hold wherever they do split. The dry-run record shows what happened here.
- **Corrected statements:** §8 and the "what the tests do not run" paragraph of round 1 are superseded by this section; the test file's head and `_point_record`'s docstring now say that an observed-map check is a check of the observed map and no more.

**This does not decide the extent for the noisy classes.** `search_coverage` gives a way to count exact reuse there; your recommendation (correct D3, time the canonical machine, count reuse, then propose) goes to Mike with the costed proposal. An omission of non-identical valid resamples remains an identified interpretation for him.

## 5. Your other points

| Point | Disposition |
|---|---|
| Q4: the constructed-multiplicity exception in Q3-6 | Stated in declaration 6: a case with constructed resamples names a lifecycle result, which its typed counts give and its population map does not; the certified result is not compared with it, and the counts are. |
| Q5: the endpoint wording of R6 | Corrected: in sub-case 1 the outer contour (level 1) is kept at the inclusive upper endpoint and the inner contour (level 2) is excluded because it lies above it. Round 1's sentence said the reverse of the mechanism. |
| Q10: a minimizer-only mismatch | A test (`other_minimizer`: the same Δ at the next level, in class 23's tie case) and a mutation (the level index dropped from the comparison). |
| Q10: endpoint mutations | `test_the_pruning_endpoints_are_what_class_23_says_they_are` (new): the placed admissibility rule rewritten in the test with each endpoint's ownership changed. Lower made inclusive: sub-case 2 keeps its decision and `check` reports "2 contours examined, not 1". Upper made exclusive: sub-case 1 becomes adverse. The test reads `_lo`, `_hi` and `QUANTILE` of the placed class; say if you would rather it did not. |
| Q2: class 8's two sets are not pooled | Unchanged in code (`class_result` takes one set of 100); added to the runner's obligations. |
| Q11 and Q4: runner obligations | Added to the list for the placement note: enumerate and bind every sub-case and entry; keep every case's failure list; score class 8's sub-cases separately; a truth refusal is an incomplete or failed corpus, never a skipped class; Q4 uses the same synthetic-family route. |
| Q1, Q2, Q3, Q6, Q7, R1 to R6 | Retained as you found them. R1 to R6 are recorded as build declarations. |

## 6. Evidence (L1's container: Python 3.13.18, numpy 2.5.3, scipy 1.18.1, pytest 9.1.1; two cores)

- `build_records/f9_q3_r2_module_container_2026-12-03.txt` (`e33f119fa35ac687be1d2deb952af0610276b98c929224d67552f0e086ebcd6a`): **18 passed in 239.38s (0:03:59)**.
- `build_records/f9_m1_to_q3_r2_container_2026-12-03.txt` (`b8159427f368210dafdf43cd8af9e3949d2c1bd446513eb455aa03341d889795`), twelve test files in one process: **413 passed in 1934.51s (0:32:14)** (395 from the eleven placed files, 18 from the new one).
- `build_records/f9_q3_r2_mutation_check_2026-12-03.txt` (`5870c38bc2eaeb1e0b95250ad4981a32e81311b86a86ca196f0d2c2567b61312`): **164 of 164 single-fragment mutations caught.** The list is round 1's 118 and 46 added for the repairs and your optional additions (marked "round 2" in the script). Three were not caught on the way and each showed a test that did not isolate its check: class 8's value enforced on the P index only (the test's altered certifier changed both indices; it now alters one); the category refusal of a noisy class (the test's loud record is now refused by class 8's exact rule first; a class that names no number is now refused through an altered certifier); and class 21's certifier-side component-term check (its message was matched by the new terms check; the test now asserts the exact message). The first was found by a run of the 46 alone; the other two by a whole run that was stopped at 121 of 164 once the tests were edited. The record here is a later whole run of all 164 on the final bytes. A catch is counted when a test fails or cannot build its cases.
- `build_records/f9_q3_r2_deterministic_corpus_container_2026-12-03.txt` (`7b7523f6bd82badedcd906c51df1422860b9609dc8380c009e6e0b2f80322098`), **a dry run, not a job of record**: **76 case-entries of the 16 deterministic classes passed, 18 of 18 sweep-entries passed, and class 20 found no difference** (184 case-entries, 184000 resample rows accounted for, 13 case-entries with more than one region, 383 maps compared, 0 differences); elapsed 2561 s. Of the 13 case-entries with more than one region, 12 are the constructed rows of class 18 and of class 19's unresolved level; among declared-stream rows the only split is 14.2 continuous (regions as [first row, rows]: [[0, 991], [54, 9]]).
- Slowest tests here: class 18, about 75 s; the noisy classes, 65 to 90 s (63 s measured alone before the last two refusal cases were added; 90 s with another job running); the lifecycle selection, about 40 s; the others under 30 s each.
- **Not run on the canonical machine.** The canonical run gates placement.

## 7. Disclosures

1. **Round 1's §8 said class 19's constructed maps were compared by the dry run. They were not.** You ran them; the round-2 dry run does.
2. **The class 14 split is a property of this arithmetic on these rows**, seen identically by you and by L1 on different numpy versions. Whether the canonical machine splits the same rows is not claimed; the corpus job's record will show its own regions.
3. **`_terms_bad` reads the certifier's Δ* as S.** That is right only for a one-contour index, which is why the builder refuses terms elsewhere.
4. **The endpoint test depends on private names of the placed evaluator** (§5).
5. **No noisy class has been run**, as before. Under the real calibration record class 8 may be refused by the exact rule; that comes to Mike.
6. **The mutation campaign** shows the listed mutations are caught. It is not a completeness claim.
7. **The container restarted once during the round-2 runs** and ended the suite, the mutation campaign and the dry run part way. All three were run again whole on the same bytes; the records here are those second runs. The module-only record was made after them.

## 8. Questions

**Q1.** D1: is the repair complete, and is exact equality applied where the contract's number lives (the certified population value of each index, before any case is yielded, and again in `check`)?
**Q2.** D2: is every term §6.1 names for classes 10, 11, 16 and 21 now compared on the evaluator's record? Is anything in §3's "not named" list named in your reading? Is any other class's named number available on the evaluator's record and still read only from the certifier?
**Q3.** D3: is grouping by the computed mask a sound basis for exact reuse, given lines 441 to 467 of the placed evaluator? Is the accounting in the dry run what you asked for?
**Q4.** The endpoint test's use of the placed class's private attributes: keep, or drop?
**Q5.** Anything in the repairs that could make a corpus pass when the evaluator is wrong, or fail when it is right.
