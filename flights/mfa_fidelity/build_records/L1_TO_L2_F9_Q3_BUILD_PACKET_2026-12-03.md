# L1 → L2 — Flight 9 qualification, module Q3: the known-answer corpus of §6.1, round 1

**Date:** 2026-12-03. **Register:** module build review (receipt first). Not a run authorization. Nothing here was computed on output of the rule, probe or otherwise.
**Repository pin:** `ee-theory-lab` `main` at `803ab4fe3ead538b0ccd2209bfacc64e461363bd` (the Q2 placement of 2026-12-03), checked against the remote before this packet was built. Nothing of Q3 is committed. Every file in this zip that exists at the pin is a byte copy of it; **Q3 edits no placed file.**
**Contract:** `FLIGHT_9_CONTRACT_v0_7.md`, FROZEN, `60cf50fc8936abef7f92ef20ad3ab7f6d12e6e1dbdbd2d8f963058c09e73d168`. Unchanged. §6.1 is lines 278 to 307 of that file.
**What this is.** The third of the four qualification modules (Q1 certifier, placed; M3C continuous entry, placed; Q2 generators, placed; Q3 corpus; Q4 ensembles and result). Since your last review Q2 was placed: `main` moved from `3c43281` to the pin; the canonical run was 395 passed (`build_records/f9_m1_to_q2_canonical_2026-12-03.txt`, in this zip). The placement note `build_records/F9_Q2_PLACEMENT_NOTE_2026-12-03.md` carries your round-1 Q12 as an integration gate on Q3 and Q4; Q1 below asks whether Q3 meets it.

## 0. Receipt first

Reply with a receipt table before any review content, in the reply itself: the archive's SHA-256 against the value Mike gives you, the file count as the manifest lists it, and every file's full digest against `MANIFEST.txt`. Then wait for Mike's "execute". Return the review as one `.md` upload that cites the archive's SHA-256 and ends with exactly one plain line at column 0, either `FINAL VERDICT: SOUND` or `FINAL VERDICT: NOT SOUND`.

## 1. Mike's decisions (2026-12-03)

L1 put a build declaration to Mike before any code: `build_records/F9_Q3_BUILD_DECLARATION_2026-12-03.md` (`4844f276f2ec66f125bd232a6f7e626060abbfa974a815464f6b789fb16b558a`). His answer: "Accept to decisions 1, 2, 3 and 5, and to deferring the extent of class 20 as Decision 4 proposes."

1. **A synthetic index's family without a placed edit.** Many classes compare a map with an index that is no terrain's (the strips, a block, nested bands). Q3 makes that family as a subclass of the placed `evaluator.IndexFamily` inside the corpus module. You are asked whether this meets your gate (Q1). If it does not, an evaluator edit comes back to Mike as its own cycle.
2. **Noisy and deterministic classes.** Classes 1, 2, 3, 4, 5 and 8 are noisy: 100 cases, pass at 95. Every other class with cases is deterministic and must be exact.
3. **Entries.** A deterministic case goes through both evaluator entries; classes 22 and 24, which the contract builds as integer counts, through the integer entry only; a noisy case through the continuous entry.
4. **Class 20: built as a function; the extent of a run of record is deferred.** §8 below gives the cost and asks your view. Nothing in this packet decides it.
5. **Constructions.** Where a committed arithmetic script builds a class's case (`arith_v0_4/proto_checks_v4.py`: the island, the patch, the displaced loop, the TC case; `arith_v0_5/fixture_checks_v5.py`: the strip fixture, the TD-1-2 raw cut; `arith/smooth_check.py`: the stripe and the gap; all under `contracts/flight9/`, in this zip), Q3 rebuilds it and must reproduce the contract's number. Where the contract gives a phrase, Q3 writes a concrete construction, states it as a reading (§5), and has the placed certifier certify its truth.

## 2. Every new file

| File (under `flights/mfa_fidelity/instrument/`) | This packet | |
|---|---|---|
| `mfa_instrument/f9/corpus.py` | `0cf3c516ee68d5213b94ba447c25484a3b04b37e64834f54fd2bc9f416525e11` | NEW. Declaration digest `1f4d81ea04db4496be0d067deb040f2cabbae2f37049dcc0a2401cb94ab060c4` |
| `tests/test_f9_q3.py` | `8aa96faa62d27371d33abb04a073bcf48344bf330dedf4343288c225e15e66b9` | NEW, 15 tests |

**Byte-identical to the pin, and asserted so by the new test:** the nineteen modules of `mfa_instrument/f9/` at the pin (`evaluator.py` `b85bc135ec2455a0b3620b240832cfe7488403584e36d6266bbdba4ef62d1720`, `certification.py` `6a09ccb4cf80391740198dc371537186f3d0289c90bd35338099164c552843a4`, `generators.py` `da99edab9dafc66df8d8e68a28433333a4bd84004f738b55dbc4c93030e949ca`, `outcomes.py` `fac54ebd8de0953ce3c87d362b5a2263919af43d44eea85599f22ae73c1898d1` among them), and the root, `e1`, `f8` and `gates` trees. No placed test is edited.

## 3. What the module does

`corpus.py` **builds** the cases of §6.1, **states** what each must return, and **checks** what the placed evaluator returned. It holds no master and runs nothing of record; a master and a calibration record are arguments.

- A `Case` holds 40 seed maps, the families it is compared with, the evaluator entries it goes through, an evaluator key, `expected`, and `truth`.
- `truth` is the placed certifier's record of the case's population map (§6.0), made when the case is built. The corpus module itself traces, prunes and fits nothing (a test checks the source for it).
- `expected` holds, for each index, the result and the cause; on a declared arm, the level record (`outcomes.level_tier` of the named results); and the numbers a class names (region size, component sizes, fitted Δ, fitted level, contours examined, typed counts, and on the certifier's record: Δ*, level, contour component sizes, a component term).
- `evaluate(case)` calls the placed `evaluate_level` or `evaluate_level_continuous`. `check(case, record)` returns the list of differences; empty means the case passed through that entry. **The cause is compared as well as the result (the cross-trigger rule).** On a declared arm the level record is `outcomes.level_from_evaluation` on the evaluator's record, compared whole.
- `class_result(class, failures)`: a deterministic class passes when every case passed through every entry; a noisy class on 95 or more of its 100.
- Class 18: `constructed_level`. Class 19: `SWEEPS`, `sweep_level`, `synthetic_level_record`, `arm_of_sweep` (the placed `outcomes.arm_tier`). Class 20: `pruned_against_unpruned`.

**It does not** run a corpus job, draw a master, make or read a calibration record, write a record of qualification, or decide what a failed class means.

## 4. Declarations Q3-1 to Q3-11

| # | Declaration |
|---|---|
| Q3-1 | **A synthetic index** (decision 1). `SyntheticFamily(omega, name)` is a subclass of the placed `IndexFamily`. It replaces three things: `__init__`, `label` and `shared_with`. Its `__init__` calls the placed constructor, which requires a declared terrain and composition as arguments and does nothing with them but store them (placed `evaluator.py`, lines 358 to 366); it is given `TA`, `P` to pass that check, and the two stored attributes are then set to `None` and to the index's own name. `label(k)` is the comparison value of level k. `shared_with` is refused. `contour`, `admissible`, `_intervals` and `__len__` are the placed ones. A name that is a terrain's or a composition's is refused. **No terrain's name appears in any record of a synthetic index**: the fitted level's label in the evaluator's record (`lambda_star`) is the comparison value, and the certifier's family for the same array is built with no terrain. |
| Q3-2 | **Noisy and deterministic** (decision 2). Noisy: μ⁰ = 0.06 + 0.40·z of the class's array, z by the placed `generators.scaled`; case n of 100 is the same μ⁰ with its own noise under §6.2's law by the placed `generators.sample`, c_σ = 1. Deterministic: each named sub-case is one case; its 40 seed maps are equal; the class is exact when every sub-case is, through every entry. |
| Q3-3 | **Entries** (decision 3). Integer counts go to the integer entry as they are, and to the continuous entry as `counts / 1000.0`. |
| Q3-4 | **A region exactly as drawn.** `exact_counts(mask)`: 200 + rint of the mask's ±1 array divided by the 3×3 box filter in the Fourier domain. The 3×3 sums are then 9·201 inside and 9·199 outside. It refuses a mask whose counts leave [0, 1000] (and one whose sums are not exactly those; no mask at L = 100 trips that second check, since the filter's inverse is an integer array there). This is your construction of the TD-1-2 case. |
| Q3-5 | **A map the estimator acts on.** `two_valued(mask, inside, outside)`, by default 300 and 100; classes 12 to 14 use 300 on 50 as the contract writes them. |
| Q3-6 | **Truth** (§6.0). `certification.certify_level` on the population map: for a deterministic case the exact integer map (the sum of the 40 seed maps over 40,000); for a noisy case the placed generators' population map (the clipped mean). Where §6.1 says "as certified", the expected result is the certified one. Where §6.1 names a result, **the builder refuses to build the case if the certified truth is not the named one**, result or cause. |
| Q3-7 | **The level record.** On a declared arm: `level_from_evaluation`, against `level_tier` of the named results. On a synthetic index: no arm; result and cause only. For class 19's sweeps the level record is `level_tier(result, result, True)`: one family, so the rival's result is the index's own and discrimination is "not adjudicable here". |
| Q3-8 | **Keys.** A deterministic case's evaluator key is (907, class, sub-case). A noisy case's is (master, 907, class, sub-case, case); its seed map s draws from `Generator(PCG64(SeedSequence([2⁶⁴ + 907, master, class, sub-case, case, 0, 0, 1, s])))`: the placed generators' nine-integer key under the corpus's own role (the evaluator's is 2⁶⁴ + 905, the generators' 2⁶⁴ + 906). Classes 1 and 2 share class 1's keys: "the same maps". |
| Q3-9 | **Class 18's resample sets are constructed, not drawn.** Seed 0 is an adverse map (the strips moved 3 cells), seed 1 a flat map with no edge, the other 38 the strips. A row is all ones (compatible), 40 on seed 0 (adverse), or 40 on seed 1 (invalid). The 1,000 rows are n_C of the first, n_A of the second, n_I of the third, handed to the evaluator's `multiplicities`. |
| Q3-10 | **Class 19's sweeps**: 25 levels on the registered grid over one synthetic index of nested bands (ω = 50 − \|i − 50\|). A level is a band on its contour (compatible), the band moved three cells (adverse), a flat map (`no edge at θ`), constructed rows 900 compatible and 100 adverse (unresolved), or absent (a missing record). Nine sweeps (§5, class 19). |
| Q3-11 | **Class 20** is `pruned_against_unpruned(case, rows, entry)`: for the observed map and each listed resample row, `evaluate_map` (or its continuous twin) with and without `brute=True` must give every index the same decision, and the same level and Δ where Δ ≤ ε. A map that is not informative has no search to compare. Which resamples of which cases a run of record covers is not decided here. |

## 5. The classes as built, and the readings

"Reading" marks a construction the contract gives only in a phrase. **Say for each reading: build declaration, or a ruling for Mike.**

| Class | Built as | Expected (and what was computed here) |
|---|---|---|
| 1, 2 | TB; μ⁰ = h(z of ω_P). One sample serves both classes | as the P arm: own compatible, rival adverse ("rival excluded"); as the H arm: own adverse, rival compatible ("follows rival") |
| 3 | TB; μ⁰ = h(z of ω_H) | both arms, indices exchanged |
| 4 | TB; μ⁰ = h(z of the placed `class_4_map` of ω_P) | both arms adverse ("follows neither") |
| 5 | TA; μ⁰ = h(z of ω) | both arms compatible, "not adjudicable here" |
| 6 | counts 100 everywhere; 300 everywhere; TA's indices | `no edge at θ` (2 sub-cases) |
| 7 | a 5×10 block as an exact region; TA's indices | `under-resolved`; region 50 cells |
| **8 (R1)** | **TD-4-2** (the contract names no terrain; appendix A.7 certifies axis translations there); μ⁰ = h(z of ω moved 1 cell, and 3 cells, along axis 0) | compatible, certified band "1.0"; adverse, band "3.0" (2 sub-cases of 100) |
| **9 (R2)** | **TD-4-2**: among the registered levels whose region {ω ≥ ℓ} is four 4-connected components with a contour of four components of 40 bonds or more, the middle one in level order; that region, exact, without its first component (row-major) | adverse on both indices. Here: the cut is at ω ≥ 0.306908259442; without one disc the region is 2,784 cells in three 136-bond components; certified Δ* = 16.586, reached at level 0.300002623955 |
| 10 | index: five strips with a 10×10 island in the first gap; map: the strips, 300 on 100 | adverse; certified S = 6.57 |
| 11 | index: the strips with a 10×20 patch; map: the strips with 10×15 of it, exact | adverse; S = 5.0 |
| 12 | index: five strips; map 300 on the strips and on one row in a gap, 50 elsewhere | compatible, Δ = 0; region 2,500 cells, ten 100-bond components (the stripe is absent) |
| 13 | the strips with one row at 50 down the middle of a strip | compatible, Δ = 0; region 2,500 (the gap is filled) |
| **14 (R3)** | index: a 40×40 block. Maps 300 on 50: the block with a three-row channel through it; with a 3×3 hole at its centre; with a graded edge 300, 250, 200, 150, 100, 50; with a 10×40 plateau at 0.204 beside it; the same at 0.196 | each as certified. Here: 16.857 adverse; 18.0 adverse; 1.0 compatible; 9.0 adverse; 1.0 compatible |
| 15 | exact regions, each its own index: two 10×10 blocks touching at a corner; a 30×30 block with a 10×10 hole; a 10-row strip across the seam | compatible, Δ = 0; component sizes [40, 40], [40, 120], [100, 100] |
| 16 | the placed strip fixture at g = 0, y₀ = 20, heights 10, 11, 12; 300 on the occupied set, 100 elsewhere; island absent, then present (6 sub-cases) | compatible 0; adverse 6.569; adverse 6.519; compatible 0; compatible 0.707; compatible 0.707 |
| **17 (R4)** | T0's two indices on an informative map; the constant array 0.8 as a synthetic index; T0's two indices on a flat map | `no eligible contour` for every index in all three, the flat map included (no eligible contour is decided before the edge); the level record on T0's one declared arm, T0·P, is "not scored" |
| 18 | Q3-9: 950/0/50; 949/1/50; 0/950/50; 949/0/51; 0/949/51 | compatible; unresolved; adverse; `unstable edge`; `unstable edge` |
| **19 (R5)** | Q3-10. Sweeps: (0) levels 12, 13 adverse, the rest flat; (1) levels 12, 13 compatible, the rest flat; (2) 25 compatible; (3) levels 5, 6, 7 compatible, the rest flat; (4) one adverse among compatible; (5) adverse, compatible, adverse among compatible; (6) adverse, flat, adverse among compatible; (7) one unresolved among compatible; (8) one level missing | (0) ADVERSE, A2; (1) NOT DISTINGUISHED, A4, `insufficient informative levels`; (2), (3) COMPATIBLE, A3; (4), (5), (6) NOT DISTINGUISHED, `isolated adverse level`; (7) NOT DISTINGUISHED, `finite resolution`; (8) `no qualified determination`, A1. The cause is compared |
| 20 | Q3-11 | no difference |
| 21 | your displaced loop, exact regions | adverse; components of 100 and 3,900 bonds on each side; the 100-bond component term is 10; Δ* = 10.0 |
| 22 | TC's highest contour moved two cells along axis 0, exact counts, integer entry | both indices compatible, Δ = 2.0; arms TC·P and TC·H the same record |
| **23 (R6)** | (0) the strips against themselves; (1) a two-contour index (levels on rows [30, 70) and [34, 66)), map a band two rows outside the outer contour; (2) a band two rows inside the inner contour; (3) a band across the seam, moved one row; (4) a band three rows outside the outer contour; (5) a band two rows from both contours | (0) compatible, 1 contour examined; (1) Δ = 2.0 = ε compatible, level 1, 1 examined (the other contour is pruned at its inclusive endpoint); (2) Δ = 2.0, level 2, 1 examined (the strict endpoint); (3) Δ = 1.0; (4) adverse, 0 examined, certified Δ* = 3.0; (5) Δ = 2.0 at both, 2 examined, the lower level kept |
| 24 | your TD-1-2 raw cut, exact counts, integer entry | both arms adverse; 9,772 cells, one 88-bond component; certified 19.506 at ω = 0.300000000001 |

Sub-cases in all: 39 deterministic cases (class 18's five and classes 22 and 24 included), 9 sweeps, and 6 noisy sets of 100 cases (classes 1 and 2 share one set; class 8 has two).

## 6. Tests (`tests/test_f9_q3.py`, 15)

| Test | What it establishes |
|---|---|
| `test_declaration_classes_and_imports` | The digest; the 24 classes partitioned; constants; three distinct stream roles; the nine sweeps' shape; the import list; the source names no probe and calls no `fit(`, `joint_discrepancy` or `admissible(`. |
| `test_a_synthetic_family_is_the_evaluators_family_but_for_its_terrain_and_label` | Only `__init__`, `label`, `shared_with` are the subclass's; the same attributes, levels and pruning intervals as a placed family on the same array; the same fit, pruned and unpruned, on six maps; label = level value; refusals; the certifier's family has no terrain; the constant index has an empty family. |
| `test_exact_counts_give_exactly_the_region_drawn_through_both_estimators` | Seven regions: counts in range; 3×3 sums 9·201 and 9·199 in integers; the region through the integer estimator, the continuous estimator and the certifier's equals the mask; two refusals (below 0; above 1000); seed maps and occupancies (dtype, layout, write flag, values); bands, blocks, the two synthetic indices; components on the torus. |
| `test_the_estimator_erases_a_stripe_fills_a_gap_and_takes_the_corners_off_an_island` | Classes 12, 13: the map is not the strips and its region is; class 16: exactly four corner cells lost when the island is present. |
| `test_every_deterministic_case_carries_its_certified_truth_and_the_contracts_numbers` | Sub-case counts; keys; entries; truth recomputed by the certifier; expected = certified; **every number §6.1 states** (6.57, 5.0, the six of class 16 with "both global terms 0" and "not checked as a component", 3,900/100 and the term 10, 2.0 twice, 19.506 at 0.300000000001 with 9,772 cells and 88 bonds, 50 cells); class 14's five maps and certified values; class 15's and class 22's regions; the level records on declared arms. |
| `test_a_named_result_that_is_not_the_certified_truth_is_refused` | Wrong result; wrong unavailable state; right state with the wrong cause; and an unnamed case takes the certified result. |
| `test_the_observed_map_of_every_deterministic_case_gives_its_result_and_cause_through_both_entries` | Every deterministic case but class 18's (66 case-entries): the evaluator's observed map through each entry, put to `check`; the two entries agree on region, bonds, components and fit; class 23's six mechanisms seen in the evaluator's record. |
| `test_the_whole_level_lifecycle_on_a_selection_of_cases` | `evaluate` and `check` on the six cases that are not resampled, on class 23's equality case through both entries (1,000 draws each), and on an adverse class 16 case; entries a case does not have are refused. |
| `test_class_18_typed_counts_through_constructed_resamples` | All five through the integer entry: the typed counts, result and cause; one through the continuous entry; the observed map compatible in each. |
| `test_check_applies_the_cross_trigger_rule_and_every_named_number` | The right record with the wrong cause fails and says so; a wrong result; a missing index; a wrong level record; and each named number, altered in a copy of a passing record or of the truth, is reported. |
| `test_a_class_passes_exactly_or_on_95_of_100` | Deterministic: one failure fails. Noisy: 95 passes, 94 fails; refusals. |
| `test_class_19_sweeps_through_the_placed_arm_rule` | All nine sweeps: every level evaluated at its observed map (the unresolved level through the lifecycle), put to `check`, turned into a level record, and the 25 through `arm_tier`; determination, rule and causes; a wrong cause is a cross-trigger failure; other levels with the same determination are reported. |
| `test_class_20_compares_the_pruned_search_with_the_unpruned_one` | 53 case-entries without difference; listed resamples; and three planted differences (a different Δ within ε; a different decision; a difference on a listed resample only) are each reported. |
| `test_the_noisy_classes_under_a_synthetic_calibration_record` | Every noisy sub-case's case 0 under a synthetic record: μ⁰ against h written out; the sample is the placed `sample` of the level; keys; classes 1 and 2 share a sample and are scored as different arms; each truth certified; one case through the continuous entry; a record under which class 8's truth is not the named one is refused. |
| `test_everything_placed_before_q3_is_byte_unchanged_and_does_not_reach_the_corpus` | Nineteen f9 modules at their placed hashes, none importing the corpus; the other trees untouched. |

**What the tests do not run.** One level's lifecycle (1,000 draws) takes about 13 s here. A deterministic case's 40 seed maps are equal, so every draw of the declared stream is the observed map; the tests check every case at its observed map and the whole lifecycle on a selection. The whole deterministic corpus through the whole lifecycle is the dry-run record below. The noisy classes' 100 cases are not run anywhere: they need the calibration record.

**Platform care.** No test pins a sample's hash or a stream value. Integer fixtures are explicit 64-bit. Certified values are compared to the contract's printed places.

## 7. Evidence (L1's container: Python 3.13.18, numpy 2.5.3, scipy 1.18.1, pytest 9.1.1; two cores)

- `build_records/f9_q3_environment_2026-12-03.txt` (`8ea73679ca60c5deb00a27f0afd87ecfa94c69e1afcbd56bdcd96c35b8157b55`).
- `build_records/f9_q3_module_container_2026-12-03.txt` (`16b414a11a1445958ea8c7d0aec50ee3cae3684fbb9418c20ab726e2f12701bf`): **15 passed in 215.03s (0:03:35)**.
- `build_records/f9_m1_to_q3_container_2026-12-03.txt` (`e60782ddf49ebbb0050b676499009921fb3051683b882030d06ed8c0b63d472e`), the twelve Flight 9 test files in one process: **410 passed in 2077.45s (0:34:37)** (395 from the eleven placed files, 15 from the new one).
- `build_records/f9_q3_mutation_check.py` (`181c44a019c9f700c4ea604638cd73a33914b75b340bc0e003d41be38ca38ed2`) and `build_records/f9_q3_mutation_check_2026-12-03.txt` (`5c13c0d7f501ebfb141bcf445e7e56330a921d498eb1c83e90c7ecda43da55f3`): **118 of 118 single-fragment mutations caught.** A catch is counted when a test fails or cannot build its cases. Mutations of the declared tuple are not listed, because the declaration digest catches every one, which shows nothing about the tests. A first run of this campaign, on the same `corpus.py`, found five of 120 not caught. Two were not mutations of behaviour and were removed from the list, with the reason in the script's head: a float32 array accepted by `SyntheticFamily.__init__` (the placed constructor makes the same refusal), and class 24 cut on the raw P index (the same region, cell for cell). Three showed a test that did not look: class 15's strip not across the seam, class 22 cut at TC's second-highest level (each gives the same numbers), and a deterministic class passing on 95 in 100 (the test had 11 of 12). The test file now asserts class 15's three regions, class 22's region against TC's highest level set, and that 99 of 100 fails a deterministic class. The record placed here is a second, whole run on the final bytes.
- `build_records/f9_q3_run_deterministic_corpus.py` (`32ae9908eb29d3796c6288127afa1eee3a0db0131e46e7d4d8b6d2719a721ba7`) and `build_records/f9_q3_deterministic_corpus_container_2026-12-03.txt` (`28f20d510662b478dca1feca8a2b2ec0188754412c1644180945f1fae11ec695`): **a dry run, not a job of record.** Every deterministic case through each of its entries by the whole lifecycle; class 19's nine sweeps through both entries; class 20 on every deterministic case's observed map and on class 18's distinct rows. **76 case-entries of the 16 deterministic classes passed, 18 of 18 sweep-entries passed, and class 20 found no difference** (98 maps compared, 0 differences); elapsed 1644 s.
- To run: from `flights/mfa_fidelity/instrument`, `python -B -m pytest tests/test_f9_q3.py -v -p no:cacheprovider`. Slowest tests here: class 18, about 80 s; the noisy classes, about 55 s; the others under 30 s each.
- **Not run on the canonical machine.** The canonical run gates placement.

## 8. Class 20: the cost, and the question deferred to Mike

§6.1: "pruned against unpruned search, on every point map and every valid resample of every class".

- **Deterministic classes: the words are met at the observed map.** With 40 equal seed maps every resample is the observed map, cell for cell. Class 18 and class 19's unresolved level have three and two distinct maps; all are compared.
- **Noisy classes.** One map, both indices, in this container: unpruned 2.7 s on TD-4-2, 14.8 s on TA, 31.2 s on TB (pruned 0.4, 0.8, 1.7 s). Six hundred cases of 1,001 maps is on the order of 600,000 unpruned searches, about 1.4 × 10⁷ s on one core. The canonical machine has not been timed.
- **Options L1 can see**, none chosen: (a) the words as written; (b) every case's observed map and a number r of its resamples fixed before the run (the first r rows of the declared stream), stated as an identified interpretation; (c) the words as written on some classes and (b) on others.
- L1 brings Mike a costed proposal with your view. **If it narrows the contract's words it is an identified interpretation for Mike, before any corpus job.**

## 9. Disclosures and limits

1. **The subclass gives the placed constructor `TA`, `P` as arguments**, because that constructor refuses anything else; the constructor only stores them, and the subclass overwrites both before it returns. No label is computed from them. This is stated so that you can judge the gate on what the code does (Q1).
2. **No noisy class has been run.** Whether classes 1 to 5 and 8 have their named truths under the real calibration record is not known: the truth of a noisy class is certified on the population map, which depends on σ_seed. If a class's certified truth is not the named one, `noisy_cases` refuses to build it. What is then done is not Q3's to decide.
3. **Class 8's bands** "1.0" and "3.0" are read from the certifier's record under a synthetic calibration record in the tests.
4. **`check` compares class 16's S to three places, on the certifier's record.** "Through the component term alone; both global terms 0" and "not checked as a component" are asserted in the test file on the certifier's record, not by `check`.
5. **The evaluator's fitted Δ and the certifier's Δ*** are not compared with each other by `check` except where a class names a number for one of them. Q1's tests compare the two searches.
6. **Class 20's comparison says nothing for a map that is not informative** (classes 6, 7 and 17's flat map): there is no search. The function returns no difference there.
7. **The near-θ report** of Mike's numerical policy (2026-11-30) is not made by Q3. For a noisy corpus case it is `generators.near_theta(noisy_level(...), record)`; that the corpus job reports it for every noisy case is added to the runner's obligations.
8. **No bit-for-bit claim across machines** for a noisy case. The deterministic cases are integers; their continuous form is one IEEE division by 1000.0.
9. **Runner obligations added:** run the deterministic corpus before calibration and the noisy corpus after it, as jobs of §8; refuse a synthetic calibration record and a test master; report every case's failures, not only the class result; record the class 20 extent that Mike rules.
10. **The dry run is a container record** of the placed evaluator on the corpus as built here. It is not a qualification result.
11. **The mutation campaign** shows the listed mutations are caught. It is not a completeness claim.
12. **Not built here:** the corpus jobs, the ensembles of §6.2, budgets, the error table, the result of qualification.

## 10. Questions

**Q1. The gate.** Does Q3-1 let the strip fixture's and the constant index's families (and every other synthetic index) "go through the continuous evaluator as themselves", with no borrowed label in any record? Is there any path by which `TA` or `P` reaches a record of a synthetic index, or any method of the placed class that behaves differently for the subclass? If the route does not meet your gate, say what would.
**Q2.** Decision 2: is the split into noisy and deterministic classes the contract's ("≥ 95 of 100"; "A deterministic class has one case and must be exact"), with each named sub-case one case? Is any class on the wrong side?
**Q3.** Decision 3: deterministic cases through both entries, classes 22 and 24 through the integer entry only, noisy cases through the continuous entry. Is anything lost?
**Q4.** Q3-6: is refusing to build a case whose certified truth is not the named one the right behaviour, for deterministic and for noisy classes?
**Q5.** Readings R1 to R6 (§5): for each, is the construction a fair instance of the contract's phrase, and is it a build declaration or a ruling for Mike? In R6, does each sub-case isolate the mechanism it names?
**Q6.** Class 17: is "T0's indices; the level record on T0·P not scored; `no eligible contour` on a flat map as well" the contract's class?
**Q7.** Class 18 (Q3-9) and class 19 (Q3-10, Q3-7): are constructed rows a fair way to give exact typed counts, and do the nine sweeps "exercise each arm rule"? Is `level_tier(result, result, True)` the right level record for a one-family synthetic arm?
**Q8.** `check`: is anything §6.1 names for a class not compared? Should disclosure 4's two statements be in `check`?
**Q9.** Class 20 (§8): your view of the options, and whether (b) is an identified interpretation. Is the comparison itself (same decision; same level and Δ where Δ ≤ ε) the contract's "the same decision in each; the same minimizer where Δ ≤ ε"?
**Q10.** Are the tests and the dry run enough for placement of the module, given what they do not run? Name any mutation you would add.
**Q11.** Anything in `corpus.py` that could make a corpus pass when the evaluator is wrong, or fail when it is right.
