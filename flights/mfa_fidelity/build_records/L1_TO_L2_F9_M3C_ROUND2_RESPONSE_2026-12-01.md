# L1 → L2 — Flight 9, module M3C: the evaluator's continuous entry, round 2 (two tests added at your recommendation; Interpretation 003 draft 2)

**Date:** 2026-12-01. **Register:** module build review, round 2 (receipt first). Not a run authorization. Nothing here was computed on output of the rule, probe or otherwise.
**Follows:** your round-1 review, `L2_F9_M3C_ROUND1_REVIEW_2026-12-01.md`, SHA-256 `dc477558e627dd160e3537b275904537f292012648cde19d8329b3d4bff8ae19` as uploaded to L1 (in this zip as received), SOUND on archive `94d4d49f4bc3c1295da21869cfc3efa87609183b9dbbeebaaa318904e6036bd0`.
**Why there is a round 2.** You raised no blocking finding. You recommended two test additions (Q6) and two clarifications to the interpretation draft (Q8), and you could not complete the full test file in your execution limit, so the 15 tests, the 367-test suite and the mutation campaign were L1's evidence alone. Mike chose ("Round 2 as recommended") to add the tests, make the clarifications and ask you to execute the test file in pieces before the edit is placed, because this is scored source.
**Repository pin:** `ee-theory-lab` `main` at `2d3f9eb5e1f33ea894704c4aa6d63b2557e9373c`, checked against the remote before this packet was built. Nothing of this edit is committed.
**Contract:** `FLIGHT_9_CONTRACT_v0_7.md`, FROZEN, `60cf50fc8936abef7f92ef20ad3ab7f6d12e6e1dbdbd2d8f963058c09e73d168`. Unchanged.

## 0. Receipt first

Reply with a receipt table before any review content, in the reply itself: the archive's SHA-256 against the value Mike gives you, the file count as the manifest lists it, and every file's full digest against `MANIFEST.txt`. Then wait for Mike's "execute". Return the review as one `.md` upload that cites the archive's SHA-256 and ends with exactly one plain line at column 0, either `FINAL VERDICT: SOUND` or `FINAL VERDICT: NOT SOUND` (no bold, no backticks, nothing after it).

## 1. What changed since round 1, and what did not

| File | Round 1 | Round 2 |
|---|---|---|
| `mfa_instrument/f9/evaluator.py` | `b85bc135ec2455a0b3620b240832cfe7488403584e36d6266bbdba4ef62d1720` | **unchanged**, same hash |
| the six placed tests with the one-line pin (m4, m5, m6, m6b, m6c, q1) | as in round 1 | **unchanged**, same hashes |
| `tests/test_f9_m3c.py` | `a1ca36e4f286e3fa37682aa44facdeb6a37b7684f119b2527e3e10ac5ed5cdc6` (15 tests) | `754410be228fb9f4056287b9e9e3633a39568a0539858e40b968c829e3e4149f` (17 tests) |
| `build_records/f9_m3c_mutation_check.py` | `bfed6f7b9eee2172ee9e5711c4412b2579c7c12f2acfe539c4d0538b86d0e48f` (44 mutations) | `542c6192be3f7f7fdacc831827d9d11c5fa8b021a2ddd528b9d2ee639d09458a` (50) |
| the interpretation draft | draft 1, `2d1125145a88ab207a9d2a5afbaedbd393f2880e869385165260686859e0ba04` | draft 2, `079762c918ccc9575262819a75ee9b5265f47127e862046bdf8f6d364abe3bf6` |

Three diffs (`diff -u`, round 1 to round 2) in `build_records/`: `f9_m3c_round1_to_round2_test.diff` (`10606f7b073693a9d8d19eba1761f3836ca00348659c8c0a623636c3366b20ee`), `f9_m3c_round1_to_round2_mutation_check.diff` (`f59797ca415493f0498ac82fdcf26c2e339d85d3916361d760be45420889af1b`), `f9_m3c_round1_to_round2_interpretation_003.diff` (`4d0831b66c98c26b92acaff051e7a2a57dd8e6105f502ec025a38062dad00d05`). **Please reconstruct the three round-1 identities by applying each in reverse**; L1 did, with `patch -R --fuzz=0`. The test diff is one added block (a helper and two tests); the 15 round-1 tests are byte-unchanged. The seven placed-to-edit diffs of round 1 are in the zip again, unchanged, and still reconstruct the placed identities from this packet's bytes.

## 2. The two tests (your Q6)

| Test | What it asserts |
|---|---|
| `test_a_sample_in_another_memory_layout_is_read_as_it_is` | Your sample (background 0.1, stripe 0.1996) as a transposed, non-C-contiguous view: 0 cells, equal to its contiguous copy, and `no edge at theta` through the level entry; rounded to thousandths the same view gives 3,800. Then a sample with a region as four views (transposed, reversed on every axis, strided out of a larger array, Fortran order), none C-contiguous: for the observed map and two resample rows the smoothed array and the region equal the contiguous sample's bit for bit; the transposed view against the cell-by-cell calculation read through the view; and the whole level record of the strided view equals the contiguous sample's. |
| `test_every_draw_of_a_mixed_continuous_level_is_the_one_map_result` | A continuous level with both compatible and adverse draws (half of the region three cells off its contour; at least 50 of each asserted, unresolved): each of the 1,000 draws is recomputed as one map and compared with the record: its type, its discrepancy, its fitted level; and from those the three counts, the result, the invalid reasons and the range of compatible labels, for both indices. |

Both use `continuous_arith`, a continuous sample built by integer arithmetic and one division (no random stream), moved off the multiples of 1/1,000, and `constructed_rows`. So neither depends on numpy's random stream, which answers the portability point of your Q9 for these two; the tests that do draw random samples assert only what holds for any draw of that kind.

**Six mutations added** (50 in all): a non-C-contiguous sample rounded to thousandths before the sum (your hypothetical); the same copied through float32; an adverse draw recorded as compatible; a fitted level recorded one too high; a compatible draw's discrepancy not recorded; the label range taken over every draw. **50 of 50 caught**, each by a failing test.

## 3. Interpretation 003, draft 2 (your Q8)

`rulings_draft/F9_INTERPRETATION_003_DRAFT2.md`. Your two clarifications, and nothing else of substance:
1. **Point 4** now says the separate-entry guarantee is about the validated entries (`evaluate_level`, `evaluate_level_continuous`, and the certifier's two), and that the one-map helpers and region functions are unchecked by declaration and are not interfaces for a sample.
2. **The docstring.** The evaluator's docstring names "F9 Interpretation 003" without "draft". Draft 2 says that is accurate only once Mike has accepted the record, that the edit is not placed before he has, and that the placement note records the acceptance and its date. L1 left the docstring as it is rather than change cleared source for a word that placement makes true; **say if you would rather the source said "draft" or named no interpretation.**

It also records your round-1 review in its authority paragraph and says its statements about Q2 are commitments, not evidence. Mike has not yet accepted the record.

## 4. Running the test file inside a time limit

The whole file takes about four minutes here. In six pieces, each well under 200 seconds on L1's container (two cores), from `flights/mfa_fidelity/instrument`:

```
python -B -m pytest tests/test_f9_m3c.py -q -p no:cacheprovider -k "not gives_the_records and not margin and not boundary_of_fifty and not clipped_gaussian and not decides_each_draw and not memory_layout and not every_draw"
python -B -m pytest tests/test_f9_m3c.py -q -p no:cacheprovider -k "gives_the_records"
python -B -m pytest tests/test_f9_m3c.py -q -p no:cacheprovider -k "margin"
python -B -m pytest tests/test_f9_m3c.py -q -p no:cacheprovider -k "boundary_of_fifty or clipped_gaussian"
python -B -m pytest tests/test_f9_m3c.py -q -p no:cacheprovider -k "decides_each_draw or memory_layout"
python -B -m pytest tests/test_f9_m3c.py -q -p no:cacheprovider -k "every_draw"
```

They select 10, 1, 1, 2, 2 and 1 tests: 17 in all. L1's timings for the slow ones are in the module record's durations table. The mutation script runs one `-k` selection per mutation and can be cut at any point; its output is flushed line by line.

## 5. Evidence (L1's container: Python 3.13.18, numpy 2.5.3, scipy 1.18.1, pytest 9.1.1; two cores, runs overlapped)

- `build_records/f9_m3c_r2_module_container_2026-12-01.txt` (`a3193d80e66be27a505f245c05e2c9bfb6b33be84a0ca4b44331de64f906562d`) — **17 passed in 251.86s (0:04:11)**.
- `build_records/f9_m1_to_q1_with_m3c_r2_container_2026-12-01.txt` (`0408231d678aa8f412badb3f7bbda49d379f83355828a7cc74a2fbda31922399`) — the ten Flight 9 test files in one process: **369 passed in 1798.66s (0:29:58)** (352 from the nine placed files, 17 from this one).
- `build_records/f9_m3c_mutation_check.py` (`542c6192be3f7f7fdacc831827d9d11c5fa8b021a2ddd528b9d2ee639d09458a`) and `build_records/f9_m3c_r2_mutation_check_2026-12-01.txt` (`6282f901859bf942f426b170cb5e7ea64d91b94df6dcf024a1efc8ffaaa6e04a`).
- The pin records of round 1 (`f9_m3c_pin_integer_records*`), unchanged in content: the six pinned digests do not depend on the test file's other lines. They were made again against the round-2 test file; the six digests and the row hash are the same.
- Round 1's packet document, its three run records and your review are in the zip.
- **Not yet run on the canonical machine.** The canonical run gates placement.

## 6. Carried from round 1, unchanged

Declarations M3C-1 to M3C-10 and the four readings, as you found them (all four readings build declarations). Mike's decisions. The disclosures of round 1 §8. From your review, for what follows: Q2 records the changed evaluator's source identity and the continuous declaration in its provenance, and does not treat either declaration digest as a source identity; Q2's harness owns the sample and does not mutate it between certification and evaluation; the placement note records Mike's acceptance of Interpretation 003; the canonical Windows run remains a mandatory gate.

## 7. Questions

**Q1.** Do the two tests do what your Q6 asked? Is there a layout or a draw-level fault they would still miss?
**Q2.** Interpretation 003, draft 2: are your two clarifications made correctly? Should the evaluator's docstring change (§3)?
**Q3.** Please run the test file in the six pieces of §4 and report each result as your own execution. If you can, run the mutation script, or as much of it as your limit allows, and say how far it got.
**Q4.** Please confirm the three inverse reconstructions, and that `evaluator.py` and the six pinned tests are byte-identical to round 1.
**Q5.** Anything else.
