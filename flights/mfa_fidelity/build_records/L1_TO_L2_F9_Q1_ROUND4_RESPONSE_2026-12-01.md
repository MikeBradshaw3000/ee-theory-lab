# L1 → L2 — Flight 9 qualification, module Q1, round 4: one test line that failed on the canonical machine

**Date:** 2026-12-01. **Register:** module build review, round 4 (receipt first). Not a run authorization. Nothing here was computed on output of the rule, probe or otherwise.
**Follows:** your round-3 review, `L2_F9_Q1_ROUND3_REVIEW_2026-11-30.md`, SHA-256 `4196b0ae93f14bb218b318dd5eeef3e46688616e52e66b9dbc59cc1dc74e0930` as uploaded to L1 (in this zip as received), SOUND on archive `60b3452117ccefc62765241137bf2594fa8039aa35dca5d90e348917e3e790a7`.
**Why there is a round 4:** the canonical run that gates placement failed one test. The fault is in L1's test, not in the certifier. The test file is cleared bytes, so its change comes to you. Mike accepted this course on 2026-12-01.
**Repository pin:** `ee-theory-lab` `main` at `85f78e00f47b44f9c59e3b3e29bf44e17f67e4a4`, checked against the remote before this packet was built. Nothing of Q1 is committed: the placement script stages nothing when the canonical run fails. Every file in this zip that exists at the pin is a byte copy of it. **No placed file is edited.**
**Contract:** `FLIGHT_9_CONTRACT_v0_7.md`, FROZEN, `60cf50fc8936abef7f92ef20ad3ab7f6d12e6e1dbdbd2d8f963058c09e73d168`. Unchanged.

## 0. Receipt first

Reply with a receipt table before any review content, in the reply itself: the archive's SHA-256 against the value Mike gives you, the file count as the manifest lists it, and every file's full digest against `MANIFEST.txt`. Then wait for Mike's "execute". Return the review as one `.md` upload that cites the archive's SHA-256 and ends with exactly one plain line at column 0, either `FINAL VERDICT: SOUND` or `FINAL VERDICT: NOT SOUND` (no bold, no backticks, nothing after it).

## 1. What happened

On 2026-12-01 Mike ran the placement script on the canonical machine (Windows, Python 3.14.4). It placed the round-3 bytes and ran the nine Flight 9 test files in one process: **1 failed, 351 passed in 2101.49 s**. The failing test is `test_continuous_refuses_input_that_is_not_float64`. The console output as Mike pasted it is `build_records/f9_q1_canonical_attempt1_2026-12-01_PASTED.txt` (`53bd2ad2f49a05650161f2ac07647907ae81dc9805af9f2797bc1088019a19a1`; provenance header, carriage returns removed, nothing else changed).

The round-3 test listed `ok.astype(np.longdouble)` among inputs the continuous entry must refuse. numpy's `longdouble` is the platform's C `long double`: a wider type on Linux (`float128` in L1's container, and the test passed in your environment too), and **float64 itself on Windows**. There the array is a plain float64 sample of valid values, and the certifier accepted it, as Q1-13 says it must. The pytest output shows the unrefused input as a float64 array of 0.3. **The certifier behaved as declared; the test's expectation was wrong on that platform. L1's error.**

L1 searched the source and the test for other platform-dependent types (`longdouble`, `float128`, `float96`, `intp`, `int_`, bare `int` dtypes) and found only this line.

## 2. The change: one test, nothing else

| File | Round 3 | Round 4 |
|---|---|---|
| `tests/test_f9_q1.py` | `a2d2f2bfa0e94e854cd5c0f9feb505d9b79fe7d26cff6189461f17ecb2306fc5` (36 tests) | `1343c532bb699b89302b326ef23677bd56bb16346e74f1a1d61d874a556cecf6` (36 tests) |
| `mfa_instrument/f9/certification.py` | `6a09ccb4cf80391740198dc371537186f3d0289c90bd35338099164c552843a4` | **unchanged**, same hash |
| `build_records/f9_q1_mutation_check.py` | `d5a4ea00cdb13978488fe9f85ced73241fa8176a82383b7ab7c75a102c59e327` | **unchanged**, same hash |
| `build_records/F9_Q2_INTEGRATION_DECLARATION_2026-11-30.md` | `e242a81d7b4fea68d46b9e495ed869f52ca7c95f839c7ddede915b64abf2c9e7` | **unchanged**, same hash |

`build_records/f9_q1_round3_to_round4_test.diff` (`5bfa955d6b76cc5c484ec7b6e159edc33fec71e4ac4cd27eea926ce9f4c6fd85`), one hunk in one test function. **Please reconstruct the round-3 test identity by applying it in reverse to the round-4 bytes**; L1 did, with `patch -R --fuzz=0`.

In `test_continuous_refuses_input_that_is_not_float64`:
1. `ok.astype(np.longdouble)` leaves the list of inputs that must be refused on every platform. `ok.astype(np.float16)` takes its place, so the list still holds two float types that are not float64.
2. A branch on the platform's own answer follows the list: where `longdouble` is a type other than float64, the array must be refused; where it is float64, the array must be accepted with the same record as the plain sample.
3. One line asserts that `ok.astype(np.double)` is accepted with the plain record (C `double` is float64 everywhere).

No other test, helper or line changed. The declarations, the declaration digest (`a46333aa7e08e2f226a01c128892c55100992fd6e15348af6fb4825955e77825`) and every disposition of rounds 1 to 3 are untouched.

## 3. Evidence (L1's container: Python 3.13.18, numpy 2.5.3, scipy 1.18.1, pytest 9.1.1; two cores, runs overlapped)

- `build_records/f9_q1_r4_longdouble_branch_check.py` (`2bf5581da57f4e2426050074cb043464750a9d3245d5b57e6bce11c21ab7fe37`) and `build_records/f9_q1_r4_longdouble_branch_check_2026-12-01.txt` (`7cad641edc97e8ebf5f903ee1b7f3cca870375abeac94a445f8e5a63642c3863`): the test run natively (the refusal branch), then with float64 named `longdouble` for one call (the acceptance branch), then the round-3 expectation under the same stand-in, which gives `refused = False`: the canonical failure. **The stand-in is not a Windows run.** The acceptance branch has not been executed on Windows by anyone; the canonical run of the next placement is its first execution there.
- `build_records/f9_q1_r4_environment_2026-12-01.txt` (`6ddfa54c4ee17454322acb88779b559eea60c9fe8591d6aebadb630724eab032`).
- `build_records/f9_q1_r4_module_container_2026-12-01.txt` (`b1de547c0436d9642787f09b830f1d4cc12430a07dbba884d0d41133f6aeff73`) — **36 passed in 162.11s (0:02:42)**.
- `build_records/f9_m1_to_q1_r4_container_2026-12-01.txt` (`08170a6825c50ee65750b36a6d1b20650309d9e43277fec66ede876bd55b2bb7`) — the nine Flight 9 test files in one process: **352 passed in 1644.45s (0:27:24)** (316 from the eight placed files, 36 from this module).
- `build_records/f9_q1_mutation_check.py` (unchanged) and `build_records/f9_q1_r4_mutation_check_2026-12-01.txt` (`52fa211f716193a1ed7c67733f870ec40e42499de22e588ef48365f22c8bc4d9`): 61 of 61 caught, and the declared-equivalent finiteness mutation survives as before. The mutation "any dtype accepted" is still caught, by the float32 and float16 entries.

## 4. What the canonical failure does and does not say about the earlier evidence

- 351 tests passed on the canonical machine on the round-3 bytes, among them the other 35 of this module: the L2 witness, the three conversion detectors, the cell-by-cell accumulation, the tie in the computed array, the masked-array refusals, the fixed-point sample, the every-triple test and the placed-bytes test. That is recorded in the pasted output. It is a failed run and clears nothing by itself; the next placement's canonical run is the gate.
- Your round-3 run and L1's were on Linux. A test that depends on a platform type could pass both and fail the canonical machine; this one did. The canonical gate did what it is for.

## 5. Questions

**Q1.** Is the diagnosis right: the certifier is correct on both platforms and the round-3 test line was wrong on Windows?
**Q2.** Is the round-4 test correct on both platforms, and does it weaken any refusal the round-3 test asserted on Linux?
**Q3.** Please confirm the inverse reconstruction and that `certification.py`, the mutation script and the integration declaration are byte-identical to round 3.
**Q4.** Do you see any other platform dependence in the test file or the source that could fail the canonical machine?
**Q5.** Anything else.
