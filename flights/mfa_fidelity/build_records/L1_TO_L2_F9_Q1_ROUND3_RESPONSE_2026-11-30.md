# L1 → L2 — Flight 9 qualification, module Q1, round 3: the repair of R2-D1

**Date:** 2026-11-30. **Register:** module build review, round 3 (receipt first). Not a run authorization. Nothing here was computed on output of the rule, probe or otherwise.
**Responds to:** your round-2 review, `L2_F9_Q1_ROUND2_REVIEW_2026-11-30.md`, SHA-256 `1633b15ac00cae66d010cc094133f0f736745f9859b360feaa360d668e375ae9` as uploaded to L1 (in this zip as received), NOT SOUND on archive `02c83a059fa66d4fc7b692d99005bbb41887040e205bfd1b69c51041d4482777`. Mike accepted it and L1's proposed repair on 2026-11-30.
**Still governed by:** Mike's repair charge, `F9_Q1_REPAIR_CHARGE_ROUND2_2026-11-30.md`, `f0f5a6c77345d1f11c4dd15422bca1849ce1c43261bfe86746e7870e75df735b` (in this zip).
**Repository pin:** `ee-theory-lab` `main` at `85f78e00f47b44f9c59e3b3e29bf44e17f67e4a4`, checked against the remote before this packet was built. Nothing of Q1 is committed. Every file in this zip that exists at the pin is a byte copy of it. **No placed file is edited.**
**Contract:** `FLIGHT_9_CONTRACT_v0_7.md`, FROZEN, `60cf50fc8936abef7f92ef20ad3ab7f6d12e6e1dbdbd2d8f963058c09e73d168`. Unchanged.

## 0. Receipt first

Reply with a receipt table before any review content, in the reply itself: the archive's SHA-256 against the value Mike gives you, the file count as the manifest lists it, and every file's full digest against `MANIFEST.txt`. Then wait for Mike's "execute". Return the review as one `.md` upload that cites the archive's SHA-256 and ends with exactly one plain line at column 0, either `FINAL VERDICT: SOUND` or `FINAL VERDICT: NOT SOUND` (no bold, no backticks, nothing after it).

## 1. Disposition of your round-2 findings

| Item | L1 | What was done |
|---|---|---|
| **R2-D1** — a masked array's hidden entries escape validation and enter the sum | **Accepted. L1's error.** Reproduced on the round-2 bytes (§5). | The entry now takes `numpy.ndarray` itself and refuses every subclass (§2). Your two reproductions are regressions (§3). |
| §5.1 — a fixed-point conversion at 1e16 passed all 13 continuous tests | **Accepted.** | Your separating sample is a test; the converter is a mutation, caught (§§3, 4). |
| §5.2 — the detector's docstring said "any conversion" | **Accepted.** | Reworded to nearest rounding. The floor converter is a mutation, caught (§4). |
| §7.2 — "shares everything after the region" must be literal; `PART2_DECLARATION_SHA256` in the inventory | **Accepted.** | Integration declaration, revision 2 (§6). |
| §7.3 — the unrestricted impossibility claim | **Accepted; withdrawn and scoped to your wording.** | Integration declaration, revision 2 (§6). |
| Reading 7 | Your classification (a build declaration implementing existing text) is recorded. Whether to also write it as an identified interpretation is Mike's choice and is not taken here. | — |

Nothing else changed. The arithmetic of the continuous path, the numerical policy, the accepted functions and the placed-byte boundary are as you reviewed them.

## 2. The repair

Round 2's guard was `isinstance(maps, np.ndarray)`. A `MaskedArray` passes it; its `min` and `max` skip masked entries; `total += maps[s]` into a plain accumulator reads the stored values. So the values checked were not the values summed.

Round 3's guard is `type(maps) is not np.ndarray or maps.dtype != np.float64` → refuse. **You offered two repairs; L1 took the first in its widest form:** every subclass is refused, not masked arrays alone, because the defect is a property of subclassing (a subclass may answer `dtype`, `shape`, `min`, `max` or `isfinite` from something other than the buffer the sum reads), and masked arrays are only the standard instance. A caller holding a subclass passes `numpy.asarray(x)` and is then checked on what will be summed; for your two masked cases that shows the stored −2.0 or 1.5, and they are refused by the range line.

**The module's other three entries are not affected, and are not changed.** `population_region` (float and `IntegerMap`) and `sample_geometry` read their input through `numpy.asarray`, which drops a mask and exposes the stored values, so the checks and the arithmetic see the same numbers. The reproduction record shows each refusing a masked out-of-range entry on the round-2 bytes; the new test asserts it.

Q1-13's refusal list now reads: anything that is not a **plain** float64 numpy array, integers included and every array subclass included, a masked array among them; a wrong number of dimensions, seed count or lattice size; a NaN or an infinity; any value outside [0, 1]. The declaration tuple's `continuous_sample` line says "plain float64 ndarray, no subclass", so the declaration digest changes.

## 3. Every changed file, old and new

| File | Round 2 | Round 3 |
|---|---|---|
| `mfa_instrument/f9/certification.py` | `687fa7bd33d5caca5dee1aca67268af2f197059749625d9715267c815009e0f7` | `6a09ccb4cf80391740198dc371537186f3d0289c90bd35338099164c552843a4` |
| its declaration digest | `be215c3fbde7bdae7dc9abf851842ac15c83039970b12077e45361a4c4995f45` | `a46333aa7e08e2f226a01c128892c55100992fd6e15348af6fb4825955e77825` |
| `tests/test_f9_q1.py` | `86800a590121418cca96edecaecd903de44daf6a1fd8518cf9bf5c5544e65f4b` (33 tests) | `a2d2f2bfa0e94e854cd5c0f9feb505d9b79fe7d26cff6189461f17ecb2306fc5` (36 tests) |
| `build_records/f9_q1_mutation_check.py` | `322361a3653e2900f710f91345d2bc84de6e696c084f09c515b76d3a88ae5e4e` | `d5a4ea00cdb13978488fe9f85ced73241fa8176a82383b7ab7c75a102c59e327` |
| `build_records/F9_Q2_INTEGRATION_DECLARATION_2026-11-30.md` | `b0b98ed2daef4076afa4374c166664cab7b0a788e0221224e6c542aca08c6880` | `e242a81d7b4fea68d46b9e495ed869f52ca7c95f839c7ddede915b64abf2c9e7` |

The four diffs (`diff -u`, round 2 to round 3) are in `build_records/`: `f9_q1_round2_to_round3_certification.diff` (`cec6322afe80a1dac121df327326288cec656d320fc9f867fdfccd59270e145a`), `f9_q1_round2_to_round3_test.diff` (`309fc984eae22581186dcbca42d42c0ee5076d7663d71778ee01a305650bfd33`), `f9_q1_round2_to_round3_mutation_check.diff` (`711dfddccbc5f0793efecf21c710fd3f511949f35ee9f42b7c7c4752f693c1a3`), `f9_q1_round2_to_round3_integration_declaration.diff` (`a6a3c23ff387b88759b7ae43c2105eac875b2c35876128b9d68691cec3b887b2`). **Please reconstruct the four round-2 identities by applying each in reverse to the round-3 bytes**; L1 did, with `patch -R`, and got the four round-2 hashes above. The round-1 to round-2 diffs you already reconstructed are not repeated.

**The source diff's code changes are three lines:** the guard's condition, its message, and the `continuous_sample` text in the declaration tuple, with the new digest literal. The rest is docstring (declaration 8 and the function's own). No other function or class body changed.

**The test diff:** the 33 round-2 tests are unchanged in code. One docstring is reworded (your §5.2). Three tests are added:

| Test | What it asserts |
|---|---|
| `test_continuous_refuses_masked_arrays_and_every_other_subclass` | Your two reproductions (stored −2.0 and 1.5 under a mask): refused. The same stored values seen plainly (`numpy.asarray`, `.data`): refused by the range line. A masked array with nothing masked and every value valid: refused. A fully masked array: refused. A subclass with nothing overridden and a `recarray` view: refused; the subclass's plain view: accepted with the plain result. The module's other three entries refuse a masked out-of-range entry. |
| `test_continuous_fixed_point_conversion_is_detected` | Your §5.1 sample: 0 cells and 3,800 near-θ cells as generated (the cell-by-cell calculation gives the float below θ); 3,800 cells and 200 bonds once converted at 1e16. |
| `test_continuous_result_does_not_depend_on_memory_layout` | Fortran order, a strided view into a larger array, negative strides, a moved-axis copy and a read-only array give the plain result. |

## 4. Mutation check

`build_records/f9_q1_mutation_check.py` now applies 61 single-fragment mutations: the 57 of round 2 and four new. **61 of 61 caught.**

| New mutation | Result |
|---|---|
| array subclasses accepted, a masked array among them (round 2's guard restored) | caught |
| only masked arrays refused, other subclasses accepted | caught |
| each seed map converted to integers at 1e16 and back (your §5.1) | caught |
| each seed map floored to thousandths (your §5.2) | caught |

The finiteness-line deletion is still run apart and still survives, as declared in round 2. (16 passed, 20 deselected in 1.96s with the line removed.)

**What this does and does not show.** You are right that no finite set of output tests establishes the absence of every conversion. L1 claims only this: the listed conversions are caught; the cell-by-cell test compares with a separately written calculation on clipped-Gaussian samples; and the function's accumulation is the one line `total += maps[s]`, which you inspected. No universal claim is made.

## 5. Evidence (L1's container: Python 3.13.18, numpy 2.5.3, scipy 1.18.1, pytest 9.1.1; two cores, runs overlapped)

- `build_records/f9_q1_l2_round2_reproduction.py` (`0f399518b85adb78ec6d40a0b8aafae57604bba375cf14d778b2f16356429d55`) and `build_records/f9_q1_l2_round2_reproduction_2026-11-30.txt` (`78a1a90753671a6ad211bb0ae70801789dfeaa4428f4b2f2bb71d9d2a852c95b`): your R2-D1 reproduction, your §5.1 sample, and a masked out-of-range entry put to the other three entries, run on the **round-2** bytes and then on the **round-3** bytes. On round 2 both masked cases return a record; on round 3 both are refused. The other three entries refuse on both.
- `build_records/f9_q1_r3_environment_2026-11-30.txt` (`3f39835152f14f37712f446043d7a0a11f54326ed20f3927781369f60f04c487`): interpreter and library versions.
- `build_records/f9_q1_r3_module_container_2026-11-30.txt` (`c5c634247f11ebdab0e97e230c6ff801fa9e2e0cd2ff0bab3477e2322cb90e95`) — **36 passed in 152.22s (0:02:32)**.
- `build_records/f9_m1_to_q1_r3_container_2026-11-30.txt` (`1e61cc0abf4bbd6cdb9060a4b2c78b0b15210872456563112ffdfdf6a1da991e`) — the nine Flight 9 test files in one process: **352 passed in 1691.77s (0:28:11)** (316 from the eight placed files, 36 from this module).
- `build_records/f9_q1_mutation_check.py` (`d5a4ea00cdb13978488fe9f85ced73241fa8176a82383b7ab7c75a102c59e327`) and `build_records/f9_q1_r3_mutation_check_2026-11-30.txt` (`02286608c7cb4a0fce1249a37ea03bba9eecb10f91e16da91496d12a42515804`).
- To run: from `flights/mfa_fidelity/instrument`, `python -B -m pytest tests/test_f9_q1.py -v -p no:cacheprovider`. `-k "continuous or every_triple"` runs the 17 tests added since round 1 in a few seconds.
- **Not yet run on the canonical machine.** The canonical run gates placement.

## 6. The integration declaration, revision 2

`build_records/F9_Q2_INTEGRATION_DECLARATION_2026-11-30.md` (`e242a81d7b4fea68d46b9e495ed869f52ca7c95f839c7ddede915b64abf2c9e7`). Four changes, each from your §7, and nothing else (its own §7 lists them; the diff is in this zip):

1. Option A's "shares everything after the region" is stated as literal: one body of code for the observed map's handling, the resampled maps, the state order, the typed counts and the streams. A copied loop in the same file is named as option B in the same file.
2. `PART2_DECLARATION_SHA256` in `fidelity_reports.py` (line 160; used at 184 and 463) is in the follow-on inventory.
3. The weighted resample accumulation needs its own declaration and tests; Q1-13 does not fix it.
4. §5 now reads: **no listed option that both leaves placed bytes unchanged and retains the placed `evaluate_level` as the canonical evaluator meets the obligation in full.** The unrestricted claim of revision 1 is withdrawn. The architecture you named (a common evaluator layer adopted for both qualification and scoring) is recorded as not listed, not designed, not costed and not proposed.

Nothing of it is implemented. The decision is Mike's.

## 7. Carried, unchanged

Q1-1 to Q1-10 as accepted in round 1. Q1-11, Q1-12 and reading 3 as you closed them in round 2. Q1-13 as you found it complete, with the refusal list of §2 above. Readings 1, 2, 4, 5, 6 as accepted; reading 7 as you classified it. Round 2's disclosures stand. Q2's reporting obligation is noted as you stated it: the near-θ count for every generated case, discarded candidates included, by row, row 25 apart; that is Q2's and is not built here.

## 8. Questions

**Q1.** R2-D1: is it closed? Is there any input the continuous entry accepts whose checked values are not the values it sums?
**Q2.** Is refusing every subclass acceptable, or does it refuse something the declared generator's output could be?
**Q3.** Is L1 right that the other three entries are not affected?
**Q4.** The integration declaration, revision 2: does it now state your §7 correctly?
**Q5.** Please confirm the four inverse reconstructions and that no function or class body other than `continuous_sample_geometry`'s guard changed.
**Q6.** Anything else.
