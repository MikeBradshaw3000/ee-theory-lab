# L1 → L2 — Flight 9 qualification, module Q2, round 2: response to your round-1 review

**Date:** 2026-12-02. **Register:** module build review (receipt first). Not a run authorization. Nothing here was computed on output of the rule, probe or otherwise, and neither repair was chosen on any calibration output: none exists.
**Repository pin:** `ee-theory-lab` `main` at `3c4328183eca1ae8e01e011b977c6355b7d09213`, unchanged since round 1 and checked against the remote before this packet was built. Nothing of Q2 is committed. **Q2 edits no placed file.**
**Your round-1 return:** `build_records/L2_F9_Q2_ROUND1_REVIEW_2026-12-02_RECEIVED.md`, `b30bd201f1580d1e418d387c0063c035b9ade32b0f88dd09c90e7799e3d8645b`, a byte copy of your upload. NOT SOUND on D1 and D2. It cited archive `884344f5b21f799d9951d1fc7d9ee91218c65b653e9e07b7812292539a616c00`.
**Mike's decision (2026-12-02, "Accept"):** both repairs as you recommended; for D1 the repair, not an identified interpretation.

## 0. Receipt first

As before: the archive's SHA-256, the file count, and every file's full digest against `MANIFEST.txt`, in the reply itself (all 64 characters of each; round 1's row 100 was cut short and had to be restated). Then wait for Mike's "execute". Return one `.md` upload citing the archive's SHA-256 and ending with exactly one plain line at column 0, `FINAL VERDICT: SOUND` or `FINAL VERDICT: NOT SOUND`.

## 1. What changed, file by file

| File | Round 1 | Round 2 | Diff (apply in reverse to recover round 1) |
|---|---|---|---|
| `mfa_instrument/f9/calibration.py` | `21269d7a07649108ce0801452630f86d8e2330a8136d3246454b2249e0ab5625` | `c3a1d169bb2b1333c083699cf331dbd2a4fad5d033b96a359b54c75999fbaaff` | `build_records/f9_q2_round1_to_round2_calibration.diff` |
| `mfa_instrument/f9/generators.py` | `7666a7b3f3bf99a1f32c55e55c39e5a7817fc25a88a9e1306e9ca0b638adaf4e` | `da99edab9dafc66df8d8e68a28433333a4bd84004f738b55dbc4c93030e949ca` | `build_records/f9_q2_round1_to_round2_generators.diff` |
| `tests/test_f9_q2.py` | `f3a18300384c2716b5f4ceac6c8a5b9daa0fcca7e0a87e91bf00f4516836e663` | `a2a548bb61204c93ff122e2b455d98f108132d772a3106ca9e98031ec9444c92` | `build_records/f9_q2_round1_to_round2_test.diff` |
| `build_records/f9_q2_mutation_check.py` | `bb035b006f16bbce2fc60d3a06c9c445f5e9394f59ce8f54b16c41d320406e96` | `263c89b1022def3090b84c999eb9c67cc46ee3d913be78210b287c26174d26a6` | `build_records/f9_q2_round1_to_round2_mutation_check.diff` |

L1 applied each diff in reverse (`patch -R --fuzz=0`) to the round-2 file and compared the result with the round-1 bytes: four of four identical. **Please do the same**; the round-1 identities are in your own round-1 receipt.

Declaration digests: calibration `f7d416d65077fd09bef90f448e76e89b31bc0acfe6d1304656ef6ac6acaca5c9` (changed: the declared bin rule changed and a record rule was added); generators `4ff30fd60394e9a21e44332a9a722731dba379c4b2b7cb5d3a2824c6ea37dccf` (changed only because it names the calibration digest). Still 26 tests.

## 2. D1 — the bin of a value (your Q2)

**Accepted in full.** Round 1 rounded a value to a micro-unit before binning, which moved every edge down by half a micro-unit. Decision 4 authorized upper ownership of an edge and nothing more.

**The repair is yours:** an explicit table of the 49 edges as floats, `BIN_EDGES = tuple(k / 50 for k in range(1, 50))`, and `numpy.searchsorted(edges, p, side="right")`. Nothing is rounded. Declaration 1 of `calibration.py` now states the representable-edge convention:
- edge k is the float64 nearest 0.02k (k / 50 is one correctly rounded division of two integers);
- p is in bin k when edge k ≤ p < edge k + 1;
- the float just below an edge is in the bin below it;
- the strip fixture's occupied value is the float 0.10 + 0.20, one unit in the last place above the float nearest 0.30, in bin 15; its base 0.10 is edge 5 itself, in bin 5;
- the pool-cell path is unchanged: `min(T // 800, 49)`, exact.

**Tests** (`test_a_value_on_a_bin_edge_takes_the_bin_above_and_float_division_is_not_used`): every edge takes its own bin; for every edge the adjacent representable floats below and above take bins k − 1 and k; your counterexample 0.0999996 takes bin 4, with seven more near-edge values; 0.10 + 0.20 is shown to be the next float above 0.30 and takes bin 15; 2,050 values against a separate count of edges not above the value; the pool path equals the float rule at **every** total 0..40,000. The test of the sample law writes σ out by counting edges, not by the module's call.

**Mutations added:** round 1's rule itself (round to a micro-unit, then bin); rounding to 12 places; `side="left"`; edges as k·0.02; a fiftieth edge at 1. All caught.

## 3. D2 — the record's identity (your Q8)

**Accepted in full.** `_identity` omitted `empty_bins` and `kind`, and nothing checked the fields against one another. Your witness now fails as it should.

**The repair, as you specified:**
- `_identity` is over every field the record carries except the identity itself (twelve fields, named in `_FIELDS`).
- `check_record` validates origin-specific structure and agreement (declaration 8): a synthetic record carries no pool statistics; a pool record's bin counts are 50 non-negative integers summing to 10,000 per pool element; its empty bins are exactly the bins with no cells, and at least five hold cells; its filled values follow the empty-bin rule from the non-empty ones; ρ₁ is the quotient of its two integers, below 0.99, denominator positive; ℓ_c is 0.0 for a numerator ≤ 0 and otherwise −1/ln ρ₁ **to a relative 1e-12** (the logarithm is the platform's, so equality to the last bit is not required of a record read on another machine); stops are of the three declared.
- The docstring distinguishes integrity from authentication, in your terms: whoever can recompute the identity can write a consistent record; that a record is the census's is the runner's.

**Tests** (`test_a_calibration_record_is_its_identity_and_a_pool_element_is_integer_counts`): for a synthetic and a pool record, a change to **each of the thirteen fields in turn**, identity not recomputed, is refused, and `_identity` itself is shown to move with each of the twelve; one cell moved between two non-empty bins (a change that leaves every field in agreement) is refused, which only the identity can do; then, with the identity **recomputed**, fourteen inconsistent pool records and nine inconsistent synthetic ones are refused, and unchanged content recomputed is accepted.

**Mutations added:** the identity omitting, in turn, `empty_bins` (round 1's defect), the bin counts, the pool size, ρ₁'s two integers, ρ₁, the origin; and each agreement check removed in turn (empty bins against counts; counts against pool size; filled values against the rule; ρ₁ against its integers; the 0.99 bound; ℓ_c against ρ₁; synthetic structure). All caught. A first run of the enlarged campaign did not catch six of the identity omissions or "a record with a stop is usable", because the new agreement checks refused the same changes; the direct test of `_identity`, the agreement-preserving change and the forged-stop cases were added for that, and one mutation that duplicated another was removed.

## 4. Your other points

| Your point | Disposition |
|---|---|
| Q1: an empty pool raises; the runner must establish completeness | Unchanged behaviour; now stated in the module docstring and tested as a refusal. Runner obligation recorded (§6). |
| Q4: the write flag stops accidental writes only; Q4 must generate once and keep the object | Stated in `sample`'s docstring. Obligation on Q4 recorded. |
| Q6: the level has no RNG of its own; document the convention | Stated in declaration 14 of `generators.py`. |
| Q6: distinct keys are not a proof of independence; Q4 allocates candidate indices monotonically, rejected ones included, with distinct stage masters | Recorded as obligations on Q4. No claim of proof is made. |
| Q7: the census establishes the pool, T0·P included on the literal reading; refuse synthetic records and test masters; canonical bundle identity; sample every candidate | Recorded as obligations on the runner and Q4. |
| Q10: R2 to R12 are build declarations; R1's edge ownership is a build declaration | Recorded for ratification with the governance record. No identified interpretation is sought: D1 is repaired, not retained. |
| Q12: do not borrow a terrain label for the strip or constant-index family in a job of record; Q3/Q4 must show the actual family and precedence through the continuous evaluator, with an authorized placed-source touch if needed | Recorded as an integration gate on Q3/Q4. Not decided here. |
| Q12: the near-θ sample count is on the smoothed seed-mean, not over 400,000 seed values | Stated in `near_theta`'s docstring. Definition preserved. |

`generators.py` changed in those three docstrings and in its digest literal only; no executable line changed (the diff shows it).

## 5. Evidence (L1's container: Python 3.13.18, numpy 2.5.3, scipy 1.18.1, pytest 9.1.1; two cores, runs overlapped)

- `build_records/f9_q2_r2_module_container_2026-12-02.txt` (`32acd770875d1ebef537c90bff51df99f6a00f67afd4fcc0a75af410110e1c84`): **26 passed in 59.12s**.
- `build_records/f9_m1_to_q2_r2_container_2026-12-02.txt` (`a95643286b6e1541b2d5a64e628bf90d9b0542f6ab53c8dfd315ee9121c2cbe1`), the eleven Flight 9 test files in one process: **395 passed in 1796.44s (0:29:56)** (369 from the ten placed files, 26 from the new one).
- `build_records/f9_q2_mutation_check.py` and `build_records/f9_q2_r2_mutation_check_2026-12-02.txt` (`72d68828af8b3fa6f7cf23ca7c489bd7ab6fa8343e32436dbcc2b4b757c8a85a`): **124 of 124 single-fragment mutations caught.** (round 1: 109 of 109.)
- Round 1's three logs are in the zip under their round-1 names, as you received them.
- **Not run on the canonical machine.** The canonical run gates placement.

## 6. Obligations carried out of Q2 (for the placement note)

On the runner and the census job: establish the pool and its completeness; refuse a synthetic record and a test master in a job of record; establish that a record is the census's. On Q4: generate each sample once and hand the one object to certifier and evaluator, unchanged; allocate candidate indices monotonically, rejected candidates included; distinct stage masters; sample every candidate for the near-θ report; establish the canonical bundle's identity; not infer truth from a construction's name. On Q3/Q4: the strip and constant-index families through the continuous evaluator, without a borrowed terrain label.

## 7. Questions

**Q1.** Is D1 closed: is the bin rule now the half-open intervals of decision 4 on representable edges, with no value moved across an edge?
**Q2.** Is D2 closed: does the identity cover the record, and are the agreement checks right and sufficient for integrity as you distinguished it? Is the relative 1e-12 on ℓ_c acceptable?
**Q3.** Did either repair break anything you found defensible in round 1?
**Q4.** Please reconstruct the four round-1 files from the round-2 files and the diffs.
**Q5.** Can you construct a fault in the changed code that the tests would not catch?
**Q6.** Anything else.
