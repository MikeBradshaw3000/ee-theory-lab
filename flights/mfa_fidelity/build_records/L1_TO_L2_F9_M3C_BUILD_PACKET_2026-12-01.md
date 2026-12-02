# L1 → L2 — Flight 9, module M3C: the evaluator's continuous entry (an edit to placed, scored source), round 1

**Date:** 2026-12-01. **Register:** module build review of a change to placed bytes (receipt first). Not a run authorization. Nothing here was computed on output of the rule, probe or otherwise.
**Repository pin:** `ee-theory-lab` `main` at `2d3f9eb5e1f33ea894704c4aa6d63b2557e9373c` (the Q1 placement of 2026-12-01), checked against the remote before this packet was built. Nothing of this edit is committed. Every file in this zip that exists at the pin and is not listed in §2 is a byte copy of it.
**Contract:** `FLIGHT_9_CONTRACT_v0_7.md`, FROZEN, `60cf50fc8936abef7f92ef20ad3ab7f6d12e6e1dbdbd2d8f963058c09e73d168`. Unchanged.
**What this is.** Mike chose option A of `F9_Q2_INTEGRATION_DECLARATION_2026-11-30.md` (revision 2, which you reviewed in Q1 round 3): the placed evaluator gains an entry for the continuous seed maps of §6.2. This packet is that edit, on its changed bytes, before Q2's generators are built against it.

## 0. Receipt first

Reply with a receipt table before any review content, in the reply itself: the archive's SHA-256 against the value Mike gives you, the file count as the manifest lists it, and every file's full digest against `MANIFEST.txt`. Then wait for Mike's "execute". Return the review as one `.md` upload that cites the archive's SHA-256 and ends with exactly one plain line at column 0, either `FINAL VERDICT: SOUND` or `FINAL VERDICT: NOT SOUND` (no bold, no backticks, nothing after it).

## 1. Mike's decisions (2026-12-01)

1. **Option A** ("A"): the evaluator gains a continuous entry; one shared lifecycle after the region.
2. **1a** ("accept 1a"): the continuous rule has **its own declaration and digest** in `evaluator.py`; the existing evaluator declaration and its digest are left untouched, so `evaluator_reports.py` and `fidelity_reports.py` stay byte-identical. L1 recommended this over adding lines to the existing declaration (which would change its digest and, through it, both reports modules' digests and literals). **You are asked to rule on whether 1a is sound** (Q2 below): it rests on the integer rule being unchanged.
3. **The weighted sum** ("weighted sum as proposed"): a resample's seed sum adds multiplicity × map in seed index order.
4. **Interpretation 003** ("interpretation 003 as drafted"): L1 drafts the reading as an identified interpretation and puts it to you. The draft is in this zip (§7). Mike has not yet seen or accepted its text.

## 2. Every changed file, old and new

| File (under `flights/mfa_fidelity/instrument/`) | Placed at the pin | This packet | Change |
|---|---|---|---|
| `mfa_instrument/f9/evaluator.py` | `ddfa49b11955de42d5b6638d892af4c75756ff6b1b5f35ea0884c4de7b2a07a1` | `b85bc135ec2455a0b3620b240832cfe7488403584e36d6266bbdba4ef62d1720` | the edit (§3) |
| `tests/test_f9_m3c.py` | — | `a1ca36e4f286e3fa37682aa44facdeb6a37b7684f119b2527e3e10ac5ed5cdc6` | NEW, 15 tests |
| `tests/test_f9_m4.py` | `751c808680521a0ac7ae088cd0edd1635a48eda7d5f7fabd15fec179fca1ab61` | `bbe7033dd6c72e0ce8cc8b35fddd0e32ed71880e405428d67c6b9cd61028d30d` | one line: the pinned hash of `evaluator.py` |
| `tests/test_f9_m5.py` | `5843bec1a35be64da87b31fb72eb223d54cbf323b8db02177d218ba716532954` | `b19fbd1225fd34862a616cb7c7cd979e15a1a6bba65c08c41aafa8ff1d28ce88` | the same one line |
| `tests/test_f9_m6.py` | `606b079793b064b646a3c2565486566d00e4464fd90574f57fea4493a4c6e16b` | `28c26bd6ba1673f09f7d48a1e9f6eae5e6efd95b08047e539350c5eb51a7c1d4` | the same one line |
| `tests/test_f9_m6b.py` | `e279ca0647519a3dff990a69d3c0cadc4dfbcbf86df560910c35d639d0875463` | `f0c4533a319774e1df235557acae78b0827ed9cf23571d32c78594ee37e8776f` | the same one line |
| `tests/test_f9_m6c.py` | `8e283c2dec95d92f523b863fa6bfd6f559f18beefc71de285d70af4803097c27` | `fc6ce082fa9afa0feb68b33bae211d39d5476a055466a36ff37b9531b195e5f3` | the same one line |
| `tests/test_f9_q1.py` | `1343c532bb699b89302b326ef23677bd56bb16346e74f1a1d61d874a556cecf6` | `7dd41059882f236fd2aa2269f34c5960acf03c21d4631da6f170b739c5825d11` | the same one line |

The seven diffs (`diff -u`, placed to this packet) are in `build_records/`: `f9_m3c_placed_to_edit_evaluator.diff` (`b3c5ece7424a6d80bb94094b0003ec7336a2f88f6b905605b73a5c85e54ecab8`) and `f9_m3c_placed_to_edit_test_f9_<m>.diff` for m4 (`0548a7ab4f12e674b0ff124430835a6cbbef99d7a80b4b53f1c59b240aa60457`), m5 (`332ad58cbb643c2b17383d660e92529013bb832e105733d130aedc83c7b1fb63`), m6 (`992790bb39d7d9080f6df5b9660514254f297b06f57ea2c9915fbd2dab7ed2c0`), m6b (`993fb7c0da5630895bcccbe1a7c3d5dcaf2ce2ee60bb0b1d0350fa74d7d45d12`), m6c (`2aa195fe5bfdedcf84ff653ed67ccd4f3fdae5953fcc14c91cffed5f16304ed3`), q1 (`772834244106f9bec2b160959eadd57db240066a9d2105d311acbc59923f3660`). **Please reconstruct the seven placed identities by applying each in reverse to this packet's bytes**; L1 did, with `patch -R --fuzz=0`, and got the seven hashes of the middle column, each equal to the blob at the pin.

In each of the six tests the changed line is the `"f9/evaluator.py"` entry of its `PLACED` table: the new hash and a trailing comment saying which edit it is. Nothing else in those files changes. Those tables exist to detect a change to placed bytes; this is such a change, made openly, and the line is what records it.

**Byte-identical to the pin, and asserted so by the new test:** every other module of `mfa_instrument/f9/` (sixteen files, `certification.py`, `evaluator_reports.py` and `fidelity_reports.py` among them), and the root, `e1`, `f8` and `gates` trees.

## 3. The edit to `evaluator.py`

**Added:** `THETA_FLOAT`, `REPRESENTATION_CONTINUOUS`, `EVALUATOR_CONTINUOUS_DECLARATION` with its digest literal `6fa7438003bc571898e231bef707fc8e452d2be91e847625efc94ef1f0a35bc1`, `verify_continuous_declaration`, `check_occupancies`, `occupied_region_continuous`, `evaluate_map_continuous`, `evaluate_level_continuous`; a section of the module docstring, THE CONTINUOUS REPRESENTATION.

**Restructured, with the integer behaviour meant to be unchanged:**
- `evaluate_map` computed the region and then ran steps 3 to 7 in its own body. That body is now `_evaluate_region(mask, families, brute)`, moved without change; `evaluate_map` computes the integer region and calls it.
- `evaluate_level` checked its input and then ran the level in its own body. That body is now `_evaluate_level(maps, region, representation, families, key, brute, multiplicities)`, where `region(maps, weights)` is the entry's steps 1 and 2. Three lines inside it changed: the observed map and each draw are `_evaluate_region(region(maps, w)[0], …)` where they were `evaluate_map(counts, w, …)`, and one line adds the `representation` key when it is not `None`. `evaluate_level` is now: verify the declaration, check the counts, call `_evaluate_level` with `occupied_region` and `representation=None`.
- The order of checks is what it was: declaration, seed maps, families, key, constructed resamples, then computation.

**Not changed:** `EVALUATOR_DECLARATION` and its literal `79e93ccade624ec473c7c60225183458e0ed168e13c4e23fb7dbaa6ed2d2fef7`; `check_counts`, `check_weights`, `box_sum`, `occupied_region`, `p_tilde`, `step4`; steps 6 and 7 (`doubled`, `distance_grid`, `_Traced`, the quantile, `joint_discrepancy`, `IndexFamily`, `fit`); `stream_key`, `resample_multiplicities`, `result_from_counts`, `_check_families`, `index_families`, `arm_level_key` and everything after.

## 4. Declarations M3C-1 to M3C-10

| # | Declaration |
|---|---|
| M3C-1 | **Two entries, one lifecycle.** `evaluate_level` (tail counts) and `evaluate_level_continuous` (continuous occupancies) each verify, check their own input, and call `_evaluate_level` with their own region function. `_evaluate_level` holds the observed map, the declared stream or constructed resamples, the order of states (§7: constant index first), the typed counts and the result table. `_evaluate_region` holds steps 3 to 7. Neither is copied. This is the literal sharing your Q1 round-2 §7.2 required. |
| M3C-2 | **The continuous input.** `numpy.ndarray` itself (no subclass), dtype float64, shape (40, 100, 100), finite, every value in [0, 1]. Returned as given: not copied, rounded, scaled or converted. Anything else raises `F9EvaluatorError`. The same boundary the certifier has (Q1-13 as amended in Q1 round 3). |
| M3C-3 | **The weighted seed sum.** `total` starts as zeros; for s = 0, …, 39 in index order, `total += float(w_s) * X_s`. A zero multiplicity adds a zero array. For the observed map every w_s is 1 and `1.0 * X_s` is X_s exactly, so the observed sum is Q1-13's, bit for bit. For a resample the product `float(w_s) * X_s` is one rounded multiplication per cell and is part of the declaration. |
| M3C-4 | **Seed mean and 3×3 mean.** `total / 40.0`; then the nine periodic shifts summed from zero in (di, dj) order, di then dj over (−1, 0, 1); then `/ 9.0`. Q1-3's and Q1-13's order. |
| M3C-5 | **The criterion.** The computed mean ≥ `THETA_FLOAT` = 0.2 as floats; ties in the computed array included; no tolerance. `verify_continuous_declaration` requires `C.F9_THETA_MICRO / C.MICRO_UNITS == 0.2`. No exact classification of a continuous sample is claimed (the module docstring says what rounding near θ can change; Mike's numerical policy of 2026-11-30 stands). |
| M3C-6 | **Its own declaration and digest** (Mike's decision 2). `EVALUATOR_CONTINUOUS_DECLARATION`, six entries, digest `6fa7438003bc571898e231bef707fc8e452d2be91e847625efc94ef1f0a35bc1`. `verify_continuous_declaration` verifies the integer declaration first, then its own. `evaluate_level` does not depend on the continuous declaration. |
| M3C-7 | **The record.** A continuous level record has the integer level record's keys and one more, `"representation": "continuous occupancies"`. An integer level record is what it was, key for key: it has no `representation` key. |
| M3C-8 | **`evaluate_map_continuous(maps, weights, families, brute)`** is the one-map function beside `evaluate_map`. Like `evaluate_map` it checks neither its maps nor its weights; the level entries do. |
| M3C-9 | **Constructed resamples** (`multiplicities=`) are accepted by the continuous entry as by the integer one, checked row by row by `check_weights`, and a record made with them says `declared_stream: False` (§6.1's constructed resample sets). |
| M3C-10 | **No near-θ count in the evaluator's record.** The certifier reports it for the same sample (Q1-13) and Q2 carries the report. The evaluator's record is not widened for a diagnostic. |

**Readings (say for each: build declaration, or a ruling for Mike).**
1. X_s stands where A(W = 1)/1,000 stands in step 1 (you classified this in Q1 round 2; Interpretation 003 Point 1).
2. A resample of a continuous sample is the multiset of its seed maps, as for counts: step 9's "resamples of the 40 seed maps with replacement" (contract §5.5 step 9) applied to the X_s. Its seed sum is M3C-3.
3. "Ties included" (step 2) on continuous maps means ties in the computed array (Interpretation 003 Point 3; Q1-3).
4. The integer rule's declaration digest is the identity of the integer rule and is rightly unchanged by an addition that does not alter that rule (decision 2).

## 5. Tests (`tests/test_f9_m3c.py`, 15)

| Test | What it establishes |
|---|---|
| `test_the_two_declarations` | Both digests; the reports modules' digests unchanged; a changed continuous literal stops the continuous entry and not the integer one; a changed integer literal stops both. |
| `test_the_integer_entry_gives_the_records_it_gave_before_this_edit` | Six level records of the integer entry, **pinned from the evaluator as placed before this edit** (§6): all compatible; compatible and adverse draws mixed (437 / 563, unresolved); all adverse; 98 invalid draws (unstable edge); 27 invalid draws (adverse); a constant index. The pin is every integer and string of the record: region, bonds, components, states, causes, the three counts, each draw's type and fitted level index. |
| `test_both_entries_run_one_lifecycle_and_nothing_of_it_is_copied` | From the source's syntax tree: each entry has no loop, branch or comprehension; `resample_multiplicities`, `result_from_counts`, `step4` and `fit` are each called from exactly one function; `_evaluate_level` names neither region function. In execution: both entries hand over to the same `_evaluate_level` with their own region function. |
| `test_the_region_function_is_the_only_difference_in_execution` | On an empty and a full map the two entries' records differ in the one key. |
| `test_the_continuous_region_is_the_declared_arithmetic_for_the_observed_map_and_for_resamples` | M3C-3 to M3C-5 written out cell by cell in Python floats, against the function, **bit for bit on the smoothed array**, for the observed map, two rows of the declared stream and a constructed row with zeros and a 4. |
| `test_weights_enter_as_multiplicities` | Weight 0 removes a map; weight k counts k times; every seed position is read; the average wraps on both axes. All cases at least 0.008 from θ. |
| `test_a_tie_in_the_computed_array_is_in_and_the_arithmetic_is_not_exact` | A computed mean equal to the float 0.2 is in; the float below is out; forty maps of 0.2 give a full region; the integer rule's exact tie is in. |
| `test_the_observed_region_is_the_one_the_reference_computes_separately` | On ten samples, cells, bonds and the near-θ count equal the certifier's (`continuous_sample_geometry`), samples at θ included (more than 11,400 near-θ cells compared). Two separate implementations of one declared order, one machine. |
| `test_on_counts_with_a_margin_from_theta_the_continuous_record_is_the_integer_record` | Counts all ≡ 1 (mod 7): every weighted 3×3 box sum is ≡ 3 and the threshold 72,000 is ≡ 5, so no observed map or resample has an exact mean at θ and the nearest is 2/360,000 away. On those, the continuous entry on counts/1000.0 gives the integer entry's whole record on the declared stream, floats included; one of the two cases has both compatible and adverse draws. **Margin declared: 2/360,000 ≈ 5.6e-6 by construction.** No agreement is claimed nearer θ. |
| `test_states_of_a_continuous_level` | `no edge at theta`, `below the informative minimum`, and a constant index outranking both. |
| `test_constructed_resamples_at_the_boundary_of_fifty_on_continuous_maps` | 50 invalid rows keep the result; 51 make the edge unstable. Means 0.025 or more from θ. |
| `test_a_clipped_gaussian_level_on_the_declared_stream` | A §6.2-like sample is resampled on the declared stream for its key, repeatably; three draws recomputed one by one match the record; the sample is not modified. |
| `test_the_declared_stream_for_the_key_decides_each_draw` | On a region at the informative minimum, which of the 1,000 draws are invalid is recomputed row by row from `resample_multiplicities(key)` and equals the record, for both entries; another key's rows give other draws. |
| `test_the_continuous_entry_refuses_what_is_not_a_plain_float64_sample` | Wrong dtype; masked arrays and other subclasses (your R2-D1 cases); shape; NaN, infinities, values outside [0, 1], count-scaled arrays; and each entry refuses the other's kind. |
| `test_everything_else_placed_is_byte_unchanged_and_the_evaluator_reaches_no_reference` | Sixteen f9 modules at their placed hashes; the import list of `evaluator.py`; the certifier is not named in it; the other trees untouched. |

**Platform care, after the Q1 canonical failure.** The pinned records are built by integer arithmetic alone: the count patterns (`arith_counts`, explicit 64-bit) and the resample rows (`constructed_rows`, a linear congruential sequence in Python integers, its hash asserted). They do not use numpy's random stream, whose values numpy does not promise across versions, and they hold no float. No test uses a platform's `long double`. Float results are compared only within one process. What the pins do rest on across machines: the identity bundle's arrays (hash-verified by M1) and the evaluator's distance arithmetic, which the module states is the same on every conforming platform.

## 6. Evidence (L1's container: Python 3.13.18, numpy 2.5.3, scipy 1.18.1, pytest 9.1.1; two cores, runs overlapped)

- `build_records/f9_m3c_pin_integer_records.py` (`35fc41bcf96b37f7cd5509f241ea25280c35c761656f540336f3686ce321913a`), `…_before_2026-12-01.txt` (`45e1c59cf037360d7bb8a215a077e72d9e97e0c6ce9fee0181b919fbe1f30a1e`) and `…_after_2026-12-01.txt` (`d2350084bbd3d83e31520b6883033bc1073c523e3b18a32178a020b1f67f2609`): the six records made on a fresh clone of the pin (`evaluator.py` `ddfa49b1…`, no continuous entry) and on the edited instrument. The six digests and the hash of the resample rows are the same in both, and are the ones the test holds.
- `build_records/f9_m3c_environment_2026-12-01.txt` (`d48b08a3b49319480a9faec2691c70e5af91b9c3a6ebfb6b86fecf49016c64ef`).
- `build_records/f9_m3c_module_container_2026-12-01.txt` (`73d1a5f73603c2d12f233bf96b15cc9abc5ac7c5347ef2d4638ee7e56994b5e9`) — **15 passed in 185.05s (0:03:05)**.
- `build_records/f9_m1_to_q1_with_m3c_container_2026-12-01.txt` (`36d2485566350e59421e6477d8e06a5504351ffb8ba3b065bc97f73a889d887d`) — the ten Flight 9 test files in one process: **367 passed in 1540.39s (0:25:40)** (352 from the nine placed files, 15 from the new one). The placed M3 tests, and every later module's tests, pass on the edited evaluator.
- `build_records/f9_m3c_mutation_check.py` (`bfed6f7b9eee2172ee9e5711c4412b2579c7c12f2acfe539c4d0538b86d0e48f`) and `build_records/f9_m3c_mutation_check_2026-12-01.txt` (`55a9cce0190605873b9eb5d655d6d1f62ccaf4194e6a9992ce08b170c965f12f`): **44 of 44 single-fragment mutations caught.** A catch is counted only when a test fails, not on a collection or import error. Among the mutations: the weights ignored or used as flags; a seed dropped; the seed order reversed; four conversions (thousandths rounded, floored, 1e16 fixed point, the integer rule on rounded counts) and the seed mean on the count grid; three non-periodic averages; the shift order swapped; the two divisions merged; `>=` made `>`; the threshold one unit lower; every line of the input check; each entry running the other's region; the representation key on the wrong record; every resample evaluated as the observed map; the stream drawn for another key; either entry not verifying its declaration.
- To run: from `flights/mfa_fidelity/instrument`, `python -B -m pytest tests/test_f9_m3c.py -v -p no:cacheprovider` (about three minutes); `-k "not gives_the_records and not margin and not boundary_of_fifty and not clipped_gaussian"` runs the ten quick tests in seconds (add `and not decides_each_draw`).
- **Not yet run on the canonical machine.** The canonical run gates placement.

## 7. Interpretation 003, draft 1

`rulings_draft/F9_INTERPRETATION_003_DRAFT1.md` (`2d1125145a88ab207a9d2a5afbaedbd393f2880e869385165260686859e0ba04`). Four points: a §6.2 seed map stands where A(W = 1)/1,000 stands; the evaluator receives that sample; the arithmetic is declared floating point and is not exact; the representation is part of the interface. It is a draft: Mike directed its drafting and has not accepted its text. It changes no byte of the contract. Please review it as a proposed interpretation record, as you did 002.

## 8. Disclosures and limits

1. **This is an edit to scored source.** The flight's route is the integer entry. The evidence that it is unchanged is: the diff (the moved bodies are unchanged text); the six pinned records; the placed M3 tests and the later modules' tests on the edited file; and the syntax-tree test that the lifecycle exists once. It is not a proof.
2. **The pinned records use constructed resamples, not the declared stream**, for the platform reason in §5. The declared-stream path of the integer entry is covered by the placed M3 tests, by the margin test (in which both entries draw the declared stream) and by the test that recomputes each draw's validity from the declared rows, not by a pin.
3. **The continuous entry is not exact near θ**, by declaration, and the order of accumulation matters there. For a resample, `float(w) * X` rounds once per cell before the sum; a different but equally defensible rule (adding X w times) would round differently. Mike chose this one; nothing claims it is the only reasonable one.
4. **Agreement with the certifier is on the observed map only.** The certifier has no resample arithmetic; row 15's reference takes the evaluator's persisted typed counts as given (Q1's reading, accepted).
5. **`evaluate_map_continuous` and `occupied_region_continuous` do not validate** (M3C-8), as their integer twins do not.
6. **The six test edits change placed test files.** Each is one line; the reconstruction shows it.
7. **Not built here:** Q2's generators, the near-θ report, and the qualification harness.
8. The evaluator's docstring and the draft interpretation avoid the certifier module's name because a placed Q1 test forbids any placed module from containing it; they say "the qualification's reference" or "the certifier".

## 9. Questions

**Q1.** Is the integer route unchanged? Is there an input on which `evaluate_level` or `evaluate_map` now returns something other than it did at the pin?
**Q2.** Decision 1a: is it sound to give the continuous rule its own declaration and digest and leave the evaluator's declaration digest as it was? If not, say what must change and which placed identities would follow.
**Q3.** M3C-1: is the lifecycle shared literally, as your Q1 round-2 §7.2 required? Is anything of it duplicated?
**Q4.** M3C-3 to M3C-5: is the continuous arithmetic stated completely, and is the observed-map arithmetic the certifier's (Q1-13)? Is the weighted resample accumulation declared and tested completely?
**Q5.** M3C-2: is there an input the continuous entry accepts whose checked values are not the values it sums, or a valid §6.2 sample it refuses?
**Q6.** Can you construct a conversion or a lifecycle fault the tests would not catch?
**Q7.** The four readings: build declarations, or rulings for Mike?
**Q8.** Interpretation 003, draft 1: is it sound as a proposed interpretation record? Does any point overreach the contract or Mike's decisions?
**Q9.** Do you see any platform dependence in `test_f9_m3c.py` or the edit that could fail the canonical machine (Windows, Python 3.14.4)?
**Q10.** Please confirm the seven inverse reconstructions and that the sixteen other f9 modules are byte-identical to the pin.
**Q11.** Anything else.
