# F9 Q1 placement note (prepared 2026-12-01; second kit)

**Module.** Flight 9 qualification, module Q1: the certifier (`f9/certification.py`). It holds the certified truth of Contract F9 v0.7 §6.0, the clipped mean of the §6.2 generator's population, and the reference state of §6.2 row 15 for both representations of a sample. Built at Mike's word "build qualification" (2026-11-30), against `main` at `85f78e00f47b44f9c59e3b3e29bf44e17f67e4a4` (the M6 part 3 placement), checked against the remote before the kit was built. A first kit, prepared on 2026-11-30 after L2's round-3 clearance, failed its canonical run on 2026-12-01 on one test (below). This is the second kit, prepared on 2026-12-01 after L2's round-4 clearance. The placement itself is Mike's act.

**Qualification apparatus only.** Nothing in it is scored, is called by the evaluator, or touches a census record. The module holds no master, draws no random number, runs no dynamics and reads no file. It does not import the evaluator (option B).

**Placed (instrument), both NEW; no placed file is edited:**

| File | SHA-256 |
|---|---|
| `mfa_instrument/f9/certification.py` | `6a09ccb4cf80391740198dc371537186f3d0289c90bd35338099164c552843a4` |
| `tests/test_f9_q1.py` (36 tests) | `1343c532bb699b89302b326ef23677bd56bb16346e74f1a1d61d874a556cecf6` |

These are the bytes of L2's round-4 packet (`f9_q1_build_round4_L2.zip`, `5670674a3f1dbb0c72b7234c2de3f57a559b6675b145deef271a29849302e942`), which L2 cleared. The source is byte-identical to round 3's; round 4 changed one test.

**Declaration digest in the placed source:** `a46333aa7e08e2f226a01c128892c55100992fd6e15348af6fb4825955e77825` (round 1 `92f5a289322ec3ec7c49f2e559f1b597d91ad16bdaaaccc41d73029969097420`; round 2 `be215c3fbde7bdae7dc9abf851842ac15c83039970b12077e45361a4c4995f45`). It identifies the declaration, not the implementation.

**Review history (every L2 return a byte copy, `_RECEIVED`):**

| Round | L1 document | L2 return | Verdict |
|---|---|---|---|
| 1 | `L1_TO_L2_F9_Q1_BUILD_PACKET_2026-11-30.md` `393a493adff910e6cbc43b6d85014d48663a20b1e3c72fdfaf2e968951eb2679` (packet `1c0fe731e5eddc3d85696b59c4692f7ee12a20e88e59a98d1058389a81f628c0`) | `L2_F9_Q1_ROUND1_REVIEW_2026-11-30_RECEIVED.md` `c549ec5f222c1087008290f7f49ae98fdfa73516b4d974c0c9ac4c1621502909` | NOT SOUND on D1 (blocking), with R1 (disclosure). Q1-1 to Q1-10 and readings 1, 2, 4, 5, 6 ACCEPTABLE; Q1-11, Q1-12 and reading 3 REQUIRES CHANGE |
| 2 | `L1_TO_L2_F9_Q1_ROUND2_RESPONSE_2026-11-30.md` `90836b2764f8ab078e63f45ec0a8a0d32b04c03f279dea292c80a1f05a2472fe` (packet `02c83a059fa66d4fc7b692d99005bbb41887040e205bfd1b69c51041d4482777`) | `L2_F9_Q1_ROUND2_REVIEW_2026-11-30_RECEIVED.md` `1633b15ac00cae66d010cc094133f0f736745f9859b360feaa360d668e375ae9` | NOT SOUND on R2-D1. The continuous capability present; R1 closed; Q1-13 complete; reading 7 a build declaration |
| 3 | `L1_TO_L2_F9_Q1_ROUND3_RESPONSE_2026-11-30.md` `fb2214d35d92df7798c9f1d5d536c9a9d27d6d6280d49357cdddf8effb805972` (packet `60b34521…`) | `L2_F9_Q1_ROUND3_REVIEW_2026-11-30_RECEIVED.md` `4196b0ae93f14bb218b318dd5eeef3e46688616e52e66b9dbc59cc1dc74e0930` | **SOUND** for this module build: R2-D1 closed; no further finding |
| 4 | `L1_TO_L2_F9_Q1_ROUND4_RESPONSE_2026-12-01.md` `447f7af8a4000c90173bdc3dea527498679e14b65f47d22df23b5b7c8a0d481f` (packet `5670674a…`) | `L2_F9_Q1_ROUND4_REVIEW_2026-12-01_RECEIVED.md` `a33f8a1f0d2fa48ab59bec5055d143abf7220a7ad447d688f2d2f291e747480c` | **SOUND** for this module-build repair: the platform-dependent test expectation corrected; the Linux refusals preserved; no further finding |

Between rounds 1 and 2 the repair was governed by `F9_Q1_REPAIR_CHARGE_ROUND2_2026-11-30.md` (`f0f5a6c77345d1f11c4dd15422bca1849ce1c43261bfe86746e7870e75df735b`), drafted in another session from L2's round-1 return and confirmed approved by Mike to L1 on 2026-11-30. It is placed as received.

The round-1 and round-2 source, test and mutation script, and revision 1 of the integration declaration, are not committed. They are recovered exactly by inverting the committed diffs: `f9_q1_round3_to_round4_test.diff` on the placed test gives round 3's; the four `f9_q1_round2_to_round3_*.diff` on the round-3 bytes give round 2's; the three `f9_q1_round1_to_round2_*.diff` on those give round 1's. L2 did each set with `patch --reverse --fuzz=0`; L1 did each before sending.

| | Round 1 | Round 2 | Round 3 | Round 4 (placed) |
|---|---|---|---|---|
| `certification.py` | `9f013f4926edde9b1b2ae741986fe33674932ad3a2302256f7360391538ca928` | `687fa7bd33d5caca5dee1aca67268af2f197059749625d9715267c815009e0f7` | `6a09ccb4cf80391740198dc371537186f3d0289c90bd35338099164c552843a4` | the same |
| `test_f9_q1.py` | `04b8032e961a8e1d1fbfa01592ff887eb9e9a04f7cde0e72779eaf8be0720e9f` (19) | `86800a590121418cca96edecaecd903de44daf6a1fd8518cf9bf5c5544e65f4b` (33) | `a2d2f2bfa0e94e854cd5c0f9feb505d9b79fe7d26cff6189461f17ecb2306fc5` (36) | `1343c532bb699b89302b326ef23677bd56bb16346e74f1a1d61d874a556cecf6` (36) |
| `f9_q1_mutation_check.py` | `7d44c6b687fe631e8645c57d96f8e2b30c76f876f097cafab1d5c5d24f79c213` | `322361a3653e2900f710f91345d2bc84de6e696c084f09c515b76d3a88ae5e4e` | `d5a4ea00cdb13978488fe9f85ced73241fa8176a82383b7ab7c75a102c59e327` | the same |
| integration declaration | — | `b0b98ed2daef4076afa4374c166664cab7b0a788e0221224e6c542aca08c6880` | `e242a81d7b4fea68d46b9e495ed869f52ca7c95f839c7ddede915b64abf2c9e7` | the same |

The committed mutation script is round 3's, unchanged in round 4; the round-1 and round-2 mutation records were made with those rounds' scripts.

**Mike's decisions (1 to 5 on 2026-11-30, 6 on 2026-12-01), for ratification with the governance record.**
1. Before the build ("accept both"): qualification is built as four modules, the certifier first (Q1 certifier, Q2 generators, Q3 known-answer corpus, Q4 ensembles and result).
2. Before the build ("accept both"): the certifier's independence is option B. The evaluator is not imported; the registered family (`family.Family`) and the edge tracing (`geometry.edge`) are shared; everything else is written in the module.
3. The repair charge ("approved"), including its binding constraints: the §6.2 sample law is not altered; nothing on the row-15 path rounds, binomializes or converts a continuous sample to counts; no tolerance, near-θ discard or exact-arithmetic gate is added; no placed evaluator source is edited in the repair; the accepted findings are not reopened.
4. **Numerical policy** (charge §6, approved): no stricter numerical policy is adopted at this time. Q2 will report the existing near-θ diagnostic count for every generated qualification case, as a disclosed exposure measure, broken out by row and with row 25 reported separately. The diagnostic is not an acceptance condition and removes no cases.
5. On L2's round-2 return ("accept"): the continuous entry takes `numpy.ndarray` itself and refuses every subclass.
6. On the failed canonical run (2026-12-01, "accept"): the test alone is corrected, the change goes to L2 as round 4, and a second kit follows its verdict.

**The findings. All four were L1's.**
- **D1 (round 1).** `sample_geometry` took only integer tail counts. §6.2's seed maps are continuous, X_s = clip(μ⁰ + σ·Z_s, 0, 1), so the row-15 reference could not take the generator's own samples. L2's witness (every entry below θ) has no region as generated and 3,800 cells and 200 bonds once rounded to counts: a conversion is not a neutral adapter. Repair: a separate entry, `continuous_sample_geometry`, on the unrounded maps (declaration Q1-13).
- **R1 (round 1).** L1's disclosure understated what rounding near θ can change, said wrongly that everything after the region is integer or square roots of integers, and said wrongly that both constant-map rows keep accepted cases away from θ. Corrected in Q1-12 and reading 3; no arithmetic changed.
- **R2-D1 (round 2).** L1's guard was `isinstance(maps, np.ndarray)`. A masked array passed it; its range check skipped masked entries and the seed sum read them. A stored −2.0 or 1.5 under a mask returned a normal record. Repair: the exact type.
- **The first canonical run (2026-12-01).** The first kit's script placed the round-3 bytes on the canonical machine (Windows, Python 3.14.4) and ran the nine Flight 9 test files: **1 failed, 351 passed in 2101.49 s**; nothing was staged. `test_continuous_refuses_input_that_is_not_float64` expected `ok.astype(np.longdouble)` to be refused on every platform. numpy's `longdouble` is the platform's C `long double`: a wider type on Linux, where L1 and L2 ran, and float64 itself on Windows. There the array is a plain float64 sample and the certifier accepted it, as Q1-13 says it must. The certifier was right and the test wrong. Repair (round 4): the unconditional case becomes `float16`; `longdouble` is refused where its dtype differs from float64 and accepted with the plain record where it is float64. The console output Mike pasted is `f9_q1_canonical_attempt1_2026-12-01_PASTED.txt`; the record the script wrote is committed as `f9_m1_to_q1_canonical_attempt1_failed_2026-12-01.txt` (renamed by the second kit's script from the name the first kit gave it; its identity of record is measured from a fresh clone after the push).

**Obligations this placement puts on what follows, for Mike's decision or ratification.**
1. **The evaluator's interface, before Q2.** The placed evaluator refuses a §6.2 sample (`check_counts`). The evaluator must receive the same unquantized sample object whose population truth is certified. `F9_Q2_INTEGRATION_DECLARATION_2026-11-30.md` (revision 2) lays out the options. No listed option that both leaves placed bytes unchanged and retains the placed `evaluate_level` as the canonical evaluator meets the obligation in full; option A (an added entry in `evaluator.py`, one shared lifecycle after the region) does, and edits scored source. Nothing is implemented. The decision is Mike's; an edit comes as its own packet, reviewed on its changed bytes.
2. **Q2's generator hands over a plain float64 array.** The continuous entry refuses every array subclass.
3. **Q2's near-θ report** (decision 4): for every generated case, candidates discarded by the ordinary truth-based acceptance included, by row, row 25 apart.
4. **If option A is taken:** the evaluator's accumulation for the observed map is the one Q1-13 declares, written separately; the weighted resample accumulation gets its own declaration and tests.
5. **Reading 7** (a §6.2 seed map X_s stands where A(W = 1)/1,000 stands in §5.5 step 1) is, by L2, a build declaration implementing existing text. Whether to also record it as an identified interpretation is Mike's choice and is open.
6. Q4 keeps what L2's round 1 listed for it: missing or corrupt records, all three row-15 error conditions, own-index L7 labelling, constant-index output.

**Declarations Q1-1 to Q1-13 and seven readings, found acceptable by L2, await Mike's ratification with the governance record.** Q1-1 to Q1-10 and readings 1, 2, 4, 5, 6 are in the round-1 packet document (§4, §5); Q1-11, Q1-12, Q1-13 and readings 3 and 7 in the round-2 response (§3); Q1-13's refusal list as amended in the round-3 response (§2).

**Standing limits.**
- The float region is decided on computed floats, with no tolerance. Where a smoothed value is within rounding of θ, rounding can change the region, its informative state, which components are checked, whether Δ* is computed, and so a candidate's acceptance. The near-θ count is a diagnostic only. No exact classification of a population map or of a continuous sample is claimed.
- The continuous path depends on the declared order of accumulation: forty maps of 0.2 give a full region, the float population map 0.2 an empty one, forty count maps of 200 an exact tie that is in. Tested as declared behaviour.
- The clipped mean goes through `erf` and `exp`, cancels at small σ, and is not claimed bit-equal across machines.
- The tracing is shared with the scored path. An error in it would be in both; the certifier's own bond count checks the number of bonds, not their partition into components.
- The mutation campaign shows that the listed mutations are caught. It does not show the absence of every possible conversion; L2 found one that survived round 2's tests, now a test.
- Agreement tests compare with the evaluator on integer inputs only. No continuous comparison with the evaluator exists.
- The certifier cannot know that a map it is given is the population mean of the generator named.
- The continuous entry compares the dtype with native float64: a float64 array in non-native byte order is refused (L2 round 4, by direct probe). The stated generator on the canonical machine produces native arrays.
- The acceptance branch of the round-4 test line (where `longdouble` is float64) was exercised by L1 and L2 on Linux only through a stand-in that names float64 `longdouble` for one call. The canonical run of this placement is its first execution on Windows.

**What was run, and by whom.**
- L2 (Python 3.12.14, NumPy 2.3.5): round 1, the 19 tests and its own probes; round 2, the 33 tests, the three inverse reconstructions and its own probes; round 3, the 36 tests (36 passed in 117.21 s), the mutation campaign (61 of 61 caught), the four inverse reconstructions and its own probes. Round 4 (2026-12-01): the 36 tests (36 passed in 110.76 s), the mutation campaign (61 of 61 caught), the inverse reconstruction of the round-3 test with a forward round trip, both branches of the changed line (the second through the stand-in), and the actual round-3 test failing under the stand-in. L2 did not run the nine-file suite in any round and did not fetch the remote.
- L1's container (Python 3.13.18, numpy 2.5.3; two cores, runs overlapped), round 4: the module alone, 36 passed in 162.11 s; the nine Flight 9 test files in one process, 352 passed in 1644.45 s; the mutation check, 61 of 61 caught, with one declared-equivalent mutation surviving as expected. Rounds 1 to 3 are placed beside them (19 passed, 335 passed, 35 of 35; 33 passed, 349 passed, 57 of 57; 36 passed, 352 passed, 61 of 61).
- The canonical machine: the failed first run of 2026-12-01 on the round-3 bytes (above), in which the other 35 tests of this module passed; and the nine Flight 9 test files in one process on the placed round-4 bytes, before anything is staged (`f9_m1_to_q1_canonical_2026-12-01.txt`, written by the placement script; its identity of record is measured from a fresh clone after the push). The record's name carries the date the kit was prepared; if the run happens on another day, the next note records the true date.

**A correction to the record of the previous placement.** `f9_m1_to_m6c_canonical_2026-11-25.txt` (`6a725ff9736c07c81e93cba4cebc8139cbe4b32f693b825397692540f350db77`; 316 passed in 1844.22 s) was run on **2026-11-30**, not on the date in its name, and M6 part 3 was committed that day at `85f78e0`.

**Carried, unchanged by this placement.** Q2, Q3, Q4; the runner with the authorization kit; the governance record (carrying the ratification of M1-1 to M5-11 of 2026-11-19, M6-1 to M6-10 with eight readings, M6B-1 to M6B-9 with seven readings, M6C-1 to M6C-15 with nine readings, Q1-1 to Q1-13 with seven readings, and Mike's decisions, when he ratifies them); the runner obligations of the M6 part 3 note; the narrowing of the two placed one-way tests; M3's two cause strings, deferred by Mike's ruling; L2's three further crossed-state tests for the next touch of `test_f9_m3.py`; L2's two optional parser bounds at the next touch of `dynamics.py`; the two Flight 8 test notes. Held, nothing authorized: Gemini commission v3.1; the third-order lattice-versus-ODE comparison; onset continuity; the PD7-versus-floor correspondence.

**Placement authorizes no run.** No job has been run, no master has been drawn, and nothing here was computed on output of the rule.
