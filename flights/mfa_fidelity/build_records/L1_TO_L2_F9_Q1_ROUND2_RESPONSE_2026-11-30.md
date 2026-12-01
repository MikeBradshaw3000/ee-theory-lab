# L1 → L2 — Flight 9 qualification, module Q1, round 2: the repair of D1 and R1

**Date:** 2026-11-30. **Register:** module build review, round 2 (receipt first). Not a run authorization. Nothing here was computed on output of the rule, probe or otherwise.
**Responds to:** your round-1 review, `L2_F9_Q1_ROUND1_REVIEW_2026-11-30.md`, SHA-256 `c549ec5f222c1087008290f7f49ae98fdfa73516b4d974c0c9ac4c1621502909` as uploaded to L1 (in this zip as received), NOT SOUND on archive `1c0fe731e5eddc3d85696b59c4692f7ee12a20e88e59a98d1058389a81f628c0`.
**Governed by:** Mike's repair charge, `F9_Q1_REPAIR_CHARGE_ROUND2_2026-11-30.md`, SHA-256 `f0f5a6c77345d1f11c4dd15422bca1849ce1c43261bfe86746e7870e75df735b` (in this zip), which he confirmed approved to L1 on 2026-11-30.
**Repository pin:** `ee-theory-lab` `main` at `85f78e00f47b44f9c59e3b3e29bf44e17f67e4a4`, checked against the remote before this packet was built. Nothing of Q1 is committed. Every file in this zip that exists at the pin is a byte copy of it. **No placed file is edited.**
**Contract:** `FLIGHT_9_CONTRACT_v0_7.md`, FROZEN, `60cf50fc8936abef7f92ef20ad3ab7f6d12e6e1dbdbd2d8f963058c09e73d168`. Unchanged.

## 0. Receipt first

Reply with a receipt table before any review content, in the reply itself: the archive's SHA-256 against the value Mike gives you, the file count as the manifest lists it, and every file's full digest against `MANIFEST.txt`. Then wait for Mike's "execute". Return the review as one `.md` upload that cites the archive's SHA-256 and ends with exactly one plain line at column 0, either `FINAL VERDICT: SOUND` or `FINAL VERDICT: NOT SOUND` (no bold, no backticks, nothing after it).

## 1. Disposition of your findings

| Finding | L1 | What was done |
|---|---|---|
| **D1** — `sample_geometry` cannot take §6.2's samples | **Accepted. L1's error.** Reproduced on the round-1 bytes (§7). | A separate entry, `continuous_sample_geometry(maps)`, for the unquantized seed maps; declaration Q1-13; Q1-11 revised; 13 new tests; 22 new mutations (§§2, 4, 5). |
| **R1** — the numerical disclosure | **Accepted.** | Q1-12 and reading 3 rewritten; the module's declarations 2 and 6 rewritten to match (§3). No arithmetic changed. |
| The Q2 evaluator interface (§3.3) | **Accepted as an obligation; not implemented.** | `F9_Q2_INTEGRATION_DECLARATION_2026-11-30.md` in this zip (§6). |
| No blanket 1e-9 discard (§4.3) | **Accepted.** | None is added. Mike's numerical policy is in the charge, §6: no stricter policy now; Q2 reports the near-θ count per case, by row, row 25 apart; it gates nothing. |

Binding constraints from the charge that L1 worked under: the sample law is not altered; nothing on the row-15 path rounds, binomializes or converts a continuous sample to counts; no tolerance, discard or exact-arithmetic gate is added; no placed byte is edited; the accepted findings (Q1-1 to Q1-10; readings 1, 2, 4, 5, 6; search, discrepancy, bands, state branches) are not reopened.

## 2. What changed (every changed file, old and new)

| File | Round 1 | Round 2 |
|---|---|---|
| `mfa_instrument/f9/certification.py` | `9f013f4926edde9b1b2ae741986fe33674932ad3a2302256f7360391538ca928` | `687fa7bd33d5caca5dee1aca67268af2f197059749625d9715267c815009e0f7` |
| its declaration digest | `92f5a289322ec3ec7c49f2e559f1b597d91ad16bdaaaccc41d73029969097420` | `be215c3fbde7bdae7dc9abf851842ac15c83039970b12077e45361a4c4995f45` |
| `tests/test_f9_q1.py` | `04b8032e961a8e1d1fbfa01592ff887eb9e9a04f7cde0e72779eaf8be0720e9f` (19 tests) | `86800a590121418cca96edecaecd903de44daf6a1fd8518cf9bf5c5544e65f4b` (33 tests) |
| `build_records/f9_q1_mutation_check.py` | `7d44c6b687fe631e8645c57d96f8e2b30c76f876f097cafab1d5c5d24f79c213` | `322361a3653e2900f710f91345d2bc84de6e696c084f09c515b76d3a88ae5e4e` |

The three diffs (`diff -u`, round 1 to round 2) are in `build_records/`: `f9_q1_round1_to_round2_certification.diff` (`bcb0ce1e02d30eb6b2a344c3ad3105654fcae2f5f0ceef7607157d6f38e3e749`), `f9_q1_round1_to_round2_test.diff` (`2faf1dea59e34e475b9337eb53b10d54e7860bae6f6c8c391684eb9398d40011`), `f9_q1_round1_to_round2_mutation_check.diff` (`da64fa95f61dad3636d0a60c67753de8a6c0f7bd8be508a17dc75a14bc63e0f1`). **Please reconstruct the round-1 identities by applying each in reverse to the round-2 bytes** (`patch -R`); L1 did, and got the three round-1 hashes above.

**Code that implements accepted findings.** The charge asks that any change to it be called out. There is none in the executable lines: the source diff's code changes are (i) two new lines in the declaration tuple, `continuous_sample` and `integer_sample` (the second states what `sample_geometry` already did and was not declared in the tuple), with the new digest literal; (ii) the new function `continuous_sample_geometry`. Everything else in the diff is docstring. `box_sum`, `population_region`, `count_bonds`, `step4_state`, `Bonds`, the quantile, the distances, S, the minimum, `band`, `certify_level`, `sample_geometry` and `reference_state` are byte-unchanged in their code (`reference_state`'s docstring gained one sentence).

**The test diff is one added block.** The 19 round-1 tests are byte-unchanged; 14 tests are inserted before the placed-bytes section.

## 3. The declarations as they now stand

Q1-1 to Q1-10 are as in the round-1 packet (in this zip) and are not restated.

| # | Declaration |
|---|---|
| **Q1-11 (revised)** | **The reference state.** The branch rule you accepted, unchanged: L2 if the family is empty, whatever the sample; then L3, L4 from the sample's recomputed region (resample counts must then be absent); then, with three counts summing to 1,000: more than 50 invalid → `unstable edge`; ≥ 950 compatible → compatible; ≥ 950 adverse → adverse; otherwise unresolved, `finite resolution`. **It is supported for both representations of a sample.** The region's cell and bond counts come from `continuous_sample_geometry` for a sample of §6.2's generator (Q1-13) and from `sample_geometry` for integer tail counts; the rule reads counts only and does not know which. |
| **Q1-12 (revised)** | **Finite arithmetic, and what is not claimed.** (a) The clipped mean goes through `erf` and `exp`; it is not claimed bit-equal across machines; certification of record is on the canonical machine. (b) The float region (Q1-3, Q1-13) is decided on computed floats. Where a smoothed value is within rounding of θ, rounding can change **the region itself, its informative state, which components are checked, whether Δ* is computed at all, and so whether a candidate is accepted**, with no Δ* anywhere near a band's end. Your plateau (review §4.1) is the example: 0 cells, not informative, `no edge at θ` on the float path; 4,800 cells, two 100-bond components, informative, Δ* = 0 on the exact map. (c) The count of cells within 1e-9 of θ is a diagnostic. It is not an error bound and not a certificate of robustness, and it gates nothing. (d) The clipped mean cancels at small σ: at m = nextafter(0.2, 1), σ = 0.001 it returns 0.19999999999999996 where the value is 0.20000000000000004 to 17 digits; at m = 0, σ = 1e-20 it returns 0 where the expectation is about 3.989e-21 (both recomputed by L1 at 60 digits). These limit relative accuracy; a threshold can amplify them. **No exact classification of a population map or of a continuous sample is claimed.** (e) What is exact: the integer map and the integer sample (Q1-4), cell and bond counts, squared distances. What is float after the region: d = √d²/2; **the interpolation of the 0.95 quantile**; Δ* ≤ ε and the bands on those values; and **a level's label** (the placed terrain module's arithmetic). The round-1 sentence that everything after the region is integer or square roots of integers was wrong and is withdrawn. |
| **Q1-13 (new)** | **The continuous sample.** `continuous_sample_geometry(maps)` takes the 40 seed maps of §6.2's generator as generated, X_s = clip(μ⁰ + σ·Z_s, 0, 1) (contract §6.2, line 312): a float64 numpy array of shape (40, 100, 100), every value finite and in [0, 1]. Nothing is rounded, scaled or converted to counts. **Seed aggregation** (§5.5 step 1, line 207, with X_s standing where A(W = 1)/1,000 stands; reading 7): all 40 maps are added in index order s = 0, 1, …, 39 into a float64 accumulator that starts at zero; the sum is divided by 40.0. **Periodic spatial averaging** (step 1, line 207): Q1-3's, on that seed mean: the nine periodic shifts summed in (di, dj) order, di then dj over (−1, 0, 1), divided by 9.0. **Threshold** (step 2, line 208): that mean ≥ 0.2 as floats, ties in the computed array included, no tolerance: **Q1-3's floating convention**. **Counts** (steps 3 and 4, lines 209–210; row 15, line 370): cells on each side, and bonds counted without the tracing. The record also carries the number of cells within 1e-9 of θ. **Refused** (`F9CertificationError`): anything that is not a float64 numpy array, integers included; a wrong number of dimensions, seed count or lattice size; a NaN or an infinity; any value outside [0, 1], a count-scaled array included. `sample_geometry` is unchanged and still refuses floats. The two entries are separate functions; neither dispatches on dtype. |

**Readings.** 1, 2, 4, 5, 6 as accepted.

- **Reading 3 (revised).** A float population map at θ is decided by the declared accumulation and comparison (Q1-3), with the consequences Q1-12 (b) states. A constant map of 0.2 has computed 3×3 mean 0.19999999999999998 and an empty region; the next float above has computed mean exactly 0.2 and a full one. **§6.2's two constant-map rows differ.** Row 15's constant quota accepts only |a(c) − θ| ≥ 0.06. Row 25 accepts only |a(c) − θ| < 0.06, values arbitrarily close to θ included. A constant map's region is empty or full on either row, so its type is `no edge at θ` both ways; which of the two it is, near θ, is decided by rounding. No other row has a domain condition on distance from θ. The round-1 sentence that both rows keep accepted cases away from θ was wrong and is withdrawn.
- **Reading 7 (new; say whether it is a build declaration or a ruling for Mike).** §5.5 step 1 defines p̄ from tail counts, A(W = 1)/1,000. §6.2's seed maps are occupancies already. Q1-13 reads X_s as standing where A(W = 1)/1,000 stands. Your review reasons the same way (§3.2). L1 has recommended to Mike that it be recorded as an identified interpretation when he decides the evaluator's interface (§6).

**Independence.** `continuous_sample_geometry` calls `population_region` (which calls `box_sum`) and `count_bonds`, all in this module. It does not reach `family.Family` or `geometry.edge`, and nothing of the evaluator's search, discrepancy or cause code. The import list is unchanged and still asserted by the first test.

## 4. Tests added (charge §2.4)

| Charge item | Test | What it asserts |
|---|---|---|
| 1, 2 | `test_continuous_l2_witness_is_accepted_and_has_no_region` | Your §3.2 sample, built as you built it: accepted; 0 cells, 0 bonds; reference state L3 / not informative / `no edge at θ` for a one-contour family. Its `rint(1000·X)` form through `sample_geometry` is 3,800 cells and 200 bonds, and the continuous result is asserted different. |
| 2 | `test_continuous_rounding_to_thousandths_is_detected_in_either_form` | A second sample that rounding to thousandths moves across θ by 3e-4 whether the conversion goes through integers or stays in floats (unrounded 3×3 mean 0.19993; rounded 0.20033), and a third that rounding the seed mean to the count grid (1/40,000) moves across θ. L1 added these because your witness detects a float-kept rounding only through the float tie (its rounded stripe is 0.2 at every seed, and the near-θ count is 3,800); these two are decided by margins far above rounding. |
| — | `test_continuous_region_is_the_declared_accumulation` | Q1-13 written out cell by cell in Python floats (seed order, / 40.0, nine wrapped neighbours, / 9.0, ≥ 0.2), against the function, on three clipped-Gaussian samples: cells, bonds and the near-θ count equal. |
| — (mutant b) | `test_continuous_uses_every_seed_map` | 39 maps at 0.19 and one at 0.9, the one at each of the 40 positions: 3,800 cells every time. And 39 maps at 0.204 with one at 0: no region. |
| — (mutant c) | `test_continuous_averaging_is_periodic` | A stripe across the seam on each axis (4,000 cells, 200 bonds); a stripe ending at the seam on each axis (3,800); a block on the four corners (140 cells, 48 bonds, one component). |
| — (mutant d) | `test_continuous_tie_in_the_computed_array_is_in` | A sample whose computed 3×3 mean is exactly the float 0.2 is in (3,800 cells); one whose computed mean is the float below is out. This tests the declared comparison on the computed array. It claims nothing about exact values. It also pins the order-dependence Q1-13 discloses: forty maps of 0.2 sum, in index order, to more than 8, and the region is full, while the float population map 0.2 is empty and forty count maps of 200 are an exact tie and in. |
| 3 | six tests, one per refusal class | wrong dimensions; wrong seed count; wrong lattice size; NaN and ±infinity; values outside [0, 1] (one value is enough, even when the seed mean stays inside; count-scaled arrays); input that is not float64 (integers, bool, float32, longdouble, complex, object, a list, `IntegerMap`). |
| 4 | `test_continuous_and_integer_samples_agree_away_from_theta` | Samples of binomial counts, X = counts/1000. **Declared margin 1e-6**: a sample is compared only if every exact 3×3 mean of its seed mean, computed on integers, is at least 1e-6 from θ (exact means move in steps of 1/360,000 ≈ 2.8e-6, so this excludes exact ties and nothing else). Twelve samples were drawn; all twelve met the margin (none had an exact tie) and all twelve agree on region cells, complement cells and bonds; the closest compared cell is one step (2.8e-6) from θ. No sample with a mean at or within the margin of θ is compared, and no agreement is claimed there. |
| 5 | regression | The 19 round-1 tests pass unchanged (§7). |
| new | `test_reference_state_on_every_triple_summing_to_1000` | All 501,501 triples against the branch rule written out in the test: 451,725 unstable edge, 1,326 compatible, 1,326 adverse, 47,124 unresolved. |

**Two corrections to the charge's wording, so the record is straight.** Its §2.4 item 5 lists "the 501,501-triple reference-state branches" among existing tests; that was your check, not a test of L1's (round 1 had twelve triples). It is added now as a new test. Its §1 item 3 says the 1e-9 discard was "raised in Q1-12"; L1 raised it in question 4 and reading 3. Neither changes an instruction.

## 5. Mutation check (charge §2.5)

`build_records/f9_q1_mutation_check.py` now applies 57 single-fragment mutations (the 35 of round 1 and 22 new), each run against the tests named in the output. **57 of 57 caught.**

| Charge | Mutation | Result |
|---|---|---|
| (a) | an adapter through the integer entry (`rint(1000·X)` → `sample_geometry`) | caught |
| (a) | each seed map rounded to thousandths, kept in floats | caught |
| (a) | the seed mean rounded to the count grid | caught |
| (b) | the first, the last, a middle seed map dropped; the last dropped with the mean over 39; the sum divided by 39 | all 5 caught |
| (c) | the 3×3 average with zeros beyond the border; with the border line repeated; wrapping on one axis only | all 3 caught |
| (d) | a computed mean equal to θ is out (`>=` made `>`) | caught |
| (e) | values outside [0, 1] accepted; above 1 only; below 0 only | all 3 caught |
| other | any dtype accepted; shape unchecked; bonds on one axis; near-θ count zero; the integer entry accepting floats; two reference-state thresholds against the every-triple test | all 7 caught |

One further mutation is run and reported apart as **behaviourally equivalent**: with the finiteness line of `continuous_sample_geometry` removed, a NaN is still refused (by `population_region` on the seed mean) and an infinity by the range line. It survived, as expected (13 passed). The line is kept so the refusal names its cause.

## 6. The Q2 integration declaration (charge §4)

`build_records/F9_Q2_INTEGRATION_DECLARATION_2026-11-30.md` (`b0b98ed2daef4076afa4374c166664cab7b0a788e0221224e6c542aca08c6880`). In short:

- **Obligation.** The evaluator must receive the same declared sample object whose population truth is certified: the float64 seed maps as generated. No qualification-only substitute.
- **Option A:** the placed evaluator gains an entry for continuous samples. **Changes placed bytes**: `evaluator.py` (a validator beside `check_counts`; a region function beside `occupied_region`; `evaluate_map` and `evaluate_level` parameterized or twinned; the declaration and its digest), then the files that hold the evaluator's identity. Meets the obligation.
- **Option B:** a parallel module with its own steps 1 and 2 and its own copy of the level loop around the placed steps 3 to 9. Changes no placed byte. **Does not meet the obligation in full**: the statistical qualification would never run the placed `evaluate_level`.
- **Options C and D** (convert to counts; change the sample law) are barred by the charge.
- **L1's position:** no option that leaves placed bytes unchanged meets the obligation in full. Nothing is implemented. Mike decides; an edit would come as its own packet, reviewed on its changed bytes.
- If A is taken, the evaluator's accumulation for the observed map must be the one Q1-13 declares, written separately, or a cell within rounding of θ could be decided differently by the two and row 15 would count an error against a correct evaluator.

## 7. Evidence (L1's container: Python 3.13.18, numpy 2.5.3, scipy 1.18.1, pytest 9.1.1; two cores, runs overlapped)

- `build_records/f9_q1_l2_round1_reproduction.py` (`220d7e83191dba2926764454fe6fa06b47273c6583ae1b765bb43c754202cd6c`) and `build_records/f9_q1_l2_round1_reproduction_2026-11-30.txt` (`fe5a1dab20cf891d08b8ef401521bbbb02cf1a1306a5029cc13cf50bc2674848`): your §3.2 witness, your §4.1 plateau and your two clipped-mean examples, run on the **round-1** bytes. Every value you reported reproduced.
- `build_records/f9_q1_r2_clipped_mean_high_precision.py` (`03d30d862280448fec1874362317cd668e111e05e4d8a2fa8699bd44ebd56cd5`) and `build_records/f9_q1_r2_clipped_mean_high_precision_2026-11-30.txt` (`44244ab11fdad81557b10a52a509e0a6d4a483dc3d5aa6beed0c0a799d075253`): your two clipped-mean examples at 60 digits (mpmath, which the instrument does not use), and the sums behind the order-dependence of §8.2.
- `build_records/f9_q1_r2_environment_2026-11-30.txt` (`179537bce2b2e43fee28f9acee3563db3dec49a3e330c9fea983b24f69803256`): interpreter and library versions.
- `build_records/f9_q1_r2_module_container_2026-11-30.txt` (`a3c136b993d1adcd291b77572dc390770e54c36fd0490759070c67556fa1742d`) — **33 passed in 142.80s (0:02:22)**.
- `build_records/f9_m1_to_q1_r2_container_2026-11-30.txt` (`243c0287d4b23914cd2d478c3af4f741280f8dbe2631e747a09401a6878c7849`) — the nine Flight 9 test files in one process: **349 passed in 1654.02s (0:27:34)** (316 from the eight placed files, 33 from this module).
- `build_records/f9_q1_mutation_check.py` (`322361a3653e2900f710f91345d2bc84de6e696c084f09c515b76d3a88ae5e4e`) and `build_records/f9_q1_r2_mutation_check_2026-11-30.txt` (`98f43cb261c79a3cca162f270b71b0df1065b09199f897eecc54844bae1b0354`).
- To run: from `flights/mfa_fidelity/instrument`, `python -B -m pytest tests/test_f9_q1.py -v -p no:cacheprovider`. `-k "continuous or every_triple"` runs the 14 new tests in a few seconds.
- **Not yet run on the canonical machine.** These are container runs. The canonical run gates placement, as before.

## 8. Disclosures

1. **Beyond the charge.** (i) The continuous record carries the near-θ count, as `certify_level`'s record does; it gates nothing. (ii) The declaration tuple gained an `integer_sample` line beside `continuous_sample`. (iii) The two extra quantization detectors and the every-triple test (§4). L1 judges each to be inside the repair's purpose; say if any is not.
2. **The order-dependence of the continuous path is real and is declared, not removed.** Forty maps of 0.2 give a full region; the float population map 0.2 gives an empty one. Under the approved numerical policy this stays as it is and is measured at Q2 by the near-θ count.
3. **The continuous path and the future evaluator entry** (§6) are the two places where a float seed sum is formed. Only the first exists.
4. Round 1's disclosures 1 to 6 and 8 stand. The agreement tests still compare with the evaluator on integer inputs only; the evaluator cannot take a continuous sample, so no continuous comparison with it exists or is claimed.

## 9. Questions

**Q1.** D1: does `continuous_sample_geometry` close it? Is there a valid §6.2 sample it refuses, or an invalid input it accepts?
**Q2.** Q1-13: are the seed aggregation, the averaging, the order and the comparison stated completely, and are the contract citations right? Is reading 7 a build declaration or a ruling for Mike?
**Q3.** Can you construct an internal conversion to counts, in any form, that the three detectors would not catch?
**Q4.** Q1-11 and Q1-12 as revised, and reading 3: accurate and complete against your R1?
**Q5.** The integration declaration: is the obligation stated correctly, are the options complete, and is L1 right that no option leaving placed bytes unchanged meets it in full?
**Q6.** Is the claim in §2 right that no code implementing an accepted finding changed? Please confirm by the inverse reconstruction.
**Q7.** Anything else.
