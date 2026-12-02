# F9 M3C placement note (prepared 2026-12-02)

**What is placed.** The continuous entry of the Flight 9 evaluator (`f9/evaluator.py`), **an edit to placed, scored source**, with F9 Interpretation 003. Contract F9 v0.7 §6.2 qualifies the evaluator on seed maps that are occupancies already; the evaluator as placed took integer tail counts only. Built at Mike's word ("A", 2026-12-01: option A of `F9_Q2_INTEGRATION_DECLARATION_2026-11-30.md`), against `main` at `2d3f9eb5e1f33ea894704c4aa6d63b2557e9373c` (the Q1 placement), checked against the remote before the kit was built. The placement itself is Mike's act.

**The flight's route is the integer entry, and it is meant to be unchanged.** The continuous entry is reached only by the qualification of §6.

**Placed (instrument):**

| File | At `2d3f9eb` | Now | Change |
|---|---|---|---|
| `mfa_instrument/f9/evaluator.py` | `ddfa49b11955de42d5b6638d892af4c75756ff6b1b5f35ea0884c4de7b2a07a1` | `b85bc135ec2455a0b3620b240832cfe7488403584e36d6266bbdba4ef62d1720` | the edit |
| `tests/test_f9_m3c.py` | — | `754410be228fb9f4056287b9e9e3633a39568a0539858e40b968c829e3e4149f` | NEW, 17 tests |
| `tests/test_f9_m4.py` | `751c808680521a0ac7ae088cd0edd1635a48eda7d5f7fabd15fec179fca1ab61` | `bbe7033dd6c72e0ce8cc8b35fddd0e32ed71880e405428d67c6b9cd61028d30d` | one line: the pinned hash of `evaluator.py` |
| `tests/test_f9_m5.py` | `5843bec1a35be64da87b31fb72eb223d54cbf323b8db02177d218ba716532954` | `b19fbd1225fd34862a616cb7c7cd979e15a1a6bba65c08c41aafa8ff1d28ce88` | the same one line |
| `tests/test_f9_m6.py` | `606b079793b064b646a3c2565486566d00e4464fd90574f57fea4493a4c6e16b` | `28c26bd6ba1673f09f7d48a1e9f6eae5e6efd95b08047e539350c5eb51a7c1d4` | the same one line |
| `tests/test_f9_m6b.py` | `e279ca0647519a3dff990a69d3c0cadc4dfbcbf86df560910c35d639d0875463` | `f0c4533a319774e1df235557acae78b0827ed9cf23571d32c78594ee37e8776f` | the same one line |
| `tests/test_f9_m6c.py` | `8e283c2dec95d92f523b863fa6bfd6f559f18beefc71de285d70af4803097c27` | `fc6ce082fa9afa0feb68b33bae211d39d5476a055466a36ff37b9531b195e5f3` | the same one line |
| `tests/test_f9_q1.py` | `1343c532bb699b89302b326ef23677bd56bb16346e74f1a1d61d874a556cecf6` | `7dd41059882f236fd2aa2269f34c5960acf03c21d4631da6f170b739c5825d11` | the same one line |

These are the bytes of L2's round-2 packet (`f9_m3c_build_round2_L2.zip`, `925679b234e402f20e1ee50e512959914247edc5ca36424ee64d0088cbd92218`), which L2 cleared. The seven `f9_m3c_placed_to_edit_*.diff` applied in reverse to the placed bytes give the seven identities of the middle column; L2 did so in both rounds, L1 before sending.

**Placed (ruling):** `rulings/F9_INTERPRETATION_003_CONTINUOUS_SEED_MAPS.md`, `c463a9c344b5b6126d6e60c05d4304e1ee1d0d00d8745dcafc5391569d854500`. **Mike accepted it on 2026-12-02 ("accept interpretation 003"), before this kit was built.** It is draft 2 as L2 reviewed it (`079762c918ccc9575262819a75ee9b5265f47127e862046bdf8f6d364abe3bf6`, placed as `F9_INTERPRETATION_003_DRAFT_2.md`) with its title, authority statement, status line, three clauses under Consequences and closing line brought to the accepted state; `f9_interpretation_003_draft2_to_final.diff` is the whole difference. Draft 1 is recovered from draft 2 by `f9_m3c_round1_to_round2_interpretation_003.diff` in reverse. The contract's bytes and identity are unchanged.

**Declaration digests in the placed source.** The integer rule: `79e93ccade624ec473c7c60225183458e0ed168e13c4e23fb7dbaa6ed2d2fef7`, **unchanged**. The continuous rule, new: `6fa7438003bc571898e231bef707fc8e452d2be91e847625efc94ef1f0a35bc1`. Neither identifies the source file; the file's hash above does.

**Byte-unchanged, and asserted so by the new test:** the sixteen other modules of `mfa_instrument/f9/` (`certification.py`, `evaluator_reports.py`, `fidelity_reports.py` among them) and the root, `e1`, `f8` and `gates` trees.

**Review history (every L2 return a byte copy, `_RECEIVED`):**

| Round | L1 document | L2 return | Verdict |
|---|---|---|---|
| 1 | `L1_TO_L2_F9_M3C_BUILD_PACKET_2026-12-01.md` `7d09c1a86ec7125e6999de4ef6fb19e7d61bd48a5aa1855ed62236e5a5125e92` (packet `94d4d49f4bc3c1295da21869cfc3efa87609183b9dbbeebaaa318904e6036bd0`) | `L2_F9_M3C_ROUND1_REVIEW_2026-12-01_RECEIVED.md` `dc477558e627dd160e3537b275904537f292012648cde19d8329b3d4bff8ae19` | **SOUND.** No blocking defect. L2 completed ten of the fifteen tests in its time limit; it recommended two tests and two clarifications to the interpretation draft |
| 2 | `L1_TO_L2_F9_M3C_ROUND2_RESPONSE_2026-12-01.md` `fe0ece088ebd95e6067c2ee4bc8f3ebcb062772706e9ac39015ac4b32bc5caba` (packet `925679b2…`) | `L2_F9_M3C_ROUND2_REVIEW_2026-12-02_RECEIVED.md` `750fe8c4c1e26163921c121ae2482741ff5a6858eee244e6c77a29b9eaa3a1af` | **SOUND.** Both tests meet the recommendations; draft 2 correct; no further round required. L2 ran all 17 tests and the 50 mutations itself |

Round 2 changed no source: `evaluator.py` and the six pinned tests are round 1's bytes. It added two tests and six mutations and revised the interpretation draft. The round-1 test file and mutation script are recovered by the `f9_m3c_round1_to_round2_*.diff` in reverse.

**Mike's decisions, for ratification with the governance record.**
1. 2026-12-01, "A": option A. The placed evaluator gains an entry for continuous samples, with one shared lifecycle after the region.
2. 2026-12-01, "accept 1a": the continuous rule has its own declaration and digest in `evaluator.py`; the existing evaluator declaration and its digest are left as they were, so `evaluator_reports.py` and `fidelity_reports.py` are unchanged. L2 found this sound (round 1, Q2).
3. 2026-12-01, "weighted sum as proposed": a resample's seed sum adds multiplicity × map in seed index order.
4. 2026-12-01, "interpretation 003 as drafted": L1 drafts the reading as an identified interpretation and puts it to L2.
5. 2026-12-01, "Round 2 as recommended": after L2's first SOUND, add L2's two recommended tests, make its two clarifications, and have L2 execute the test file in pieces before placement.
6. 2026-12-02, "accept interpretation 003": the record is accepted and binding.

**What the edit is.**
- `evaluate_level_continuous(maps, families, key, brute=False, multiplicities=None)`: the validated entry for 40 float64 seed maps as §6.2's generator makes them. The input is `numpy.ndarray` itself (no subclass), float64, (40, 100, 100), finite, in [0, 1]; returned as given, not copied, rounded, scaled or converted.
- Steps 1 and 2 on continuous maps (`occupied_region_continuous`): the weighted seed sum from zero in seed order, adding `float(w_s) * X_s`; divided by 40.0; the nine periodic shifts summed from zero in (di, dj) order; divided by 9.0; compared ≥ 0.2 as floats, ties in the computed array included, no tolerance. For the observed map this is the certifier's Q1-13 order bit for bit.
- One lifecycle, not a copy: `_evaluate_region` (steps 3 to 7; the former body of `evaluate_map`, moved unchanged) and `_evaluate_level` (the observed map, the declared stream or constructed resamples, the order of states, the typed counts, the result; the former body of `evaluate_level`, with the region function a parameter). Each entry verifies its declaration, checks its own input, and calls `_evaluate_level`.
- A continuous level record carries `"representation": "continuous occupancies"`. An integer level record is what it was, key for key.
- Declarations M3C-1 to M3C-10 and four readings are in the round-1 packet document (§4). L2 classified all four readings as build declarations. They await Mike's ratification with the governance record.

**Evidence that the integer route is unchanged.** L2's source comparison of the reconstructed and edited evaluator (round 1, Q1: "Sound on the declared input domain ... a source-level equivalence argument"); six level records of the integer entry made on the evaluator as placed and on the edited one, identical in every integer and string (all compatible; 437 compatible and 563 adverse draws, unresolved; all adverse; 98 invalid draws, unstable edge; 27 invalid draws, adverse; a constant index), pinned in the new test; the placed M3 tests and every later module's tests passing on the edited file. It is evidence, not a proof over all inputs.

**A correction to L1's round-2 packet, found by L2.** It said the two pin logs were "unchanged in content" from round 1. The six record digests and the hash of the resample rows are unchanged; the log files' own hashes changed, because each names the test file's hash in its header. The placed logs are round 2's: `f9_m3c_pin_integer_records_before_2026-12-01.txt` `84659501f816d35912144964966462ded78802af213582e98b51d7118de5cbcb` and `…_after_2026-12-01.txt` `8996b150c2a562a5cbbab2815e63d5e4af04d6bba581ac2dd3d1f739a1f2b8fa`.

**Standing limits.**
- The continuous entry is decided on computed floats and is not exact near θ. Where a computed mean is within rounding of θ, rounding decides the region and everything after it; the order of accumulation matters there. For a resample, `float(w) * X` rounds once per cell before the sum; adding X w times would round differently. Mike chose this rule; nothing claims it is the only reasonable one. The numerical policy of 2026-11-30 stands: no tolerance, no near-θ discard, no exact-arithmetic gate.
- The evaluator's record carries no near-θ count; the certifier reports it for the same sample, and Q2 carries the report.
- Agreement with the certifier is on the observed map only.
- `evaluate_map_continuous` and `occupied_region_continuous` check neither their maps nor their weights, as their integer twins do not; the validated interfaces are the two level entries (Interpretation 003, Point 4).
- No defensive copy is made: a caller that mutates the sample after validation, or concurrently, is outside the interface (L2 round 1, Q5).
- A float64 array in non-native byte order is refused.
- Coverage limits L2 named in round 2, none blocking: the every-draw test compares the level path with the one-map path, which share `_evaluate_region` and `result_from_counts`, so a fault common to both would agree (the cell-by-cell arithmetic test, the integer pins and the boundary tests are the separate evidence); zero-stride and unaligned arrays are not among the layouts tested; the mixed test uses TA, where P and H share contours; the test helper `_same_record` does not compare the complete set of top-level keys; the mixed test does not require an invalid draw (two other tests do).
- The pinned integer records are made on constructed resample rows, not on the declared stream, because numpy does not promise its random stream across versions. The declared-stream path is covered by the placed M3 tests, the margin test and the test that recomputes each draw's validity from the declared rows.
- The mutation campaign shows that 50 listed mutations are caught, each by a failing test. It is not a completeness claim.

**Obligations on what follows.**
1. Q2 records the changed evaluator's **source identity** and the continuous declaration in its provenance. Neither declaration digest stands in for the source hash (L2 round 1, Q2).
2. Q2's generators hand the certifier and the evaluator the same plain float64 array; the harness owns the sample and does not mutate it between certification and evaluation.
3. Q2 reports the near-θ diagnostic for every generated case, candidates discarded by the ordinary truth-based acceptance included, by row, row 25 apart (Mike's numerical policy).
4. Q2's generators, the same-sample handoff, continuous provenance and the near-θ report are reviewed when built. Interpretation 003's statements about Q2 are commitments, not evidence.
5. The Q1 placement note's obligation 1 (the evaluator's interface, before Q2) is met by this placement; its obligation 4 (the observed accumulation is Q1-13's, written separately; the weighted resample accumulation has its own declaration and tests) is met by M3C-3, M3C-4 and the tests named in the packet documents.

**What was run, and by whom.**
- L2, round 1 (Python 3.13.5, NumPy 2.3.5): the ten quick tests; the seven inverse reconstructions; the sixteen other modules' hashes. Its attempt at the full test file exceeded its time limit and is not counted.
- L2, round 2 (Linux, Python 3.12.16, NumPy 2.3.5): all 17 tests in six processes (10, 1, 1, 2, 2, 1; all passed); the whole 50-mutation campaign (50 caught, 0 surviving, every catch a test failure); the three inverse reconstructions; the seven unchanged identities. L2 did not run the ten-file suite in either round and did not fetch the remote.
- L1's container (Python 3.13.18, numpy 2.5.3; two cores, runs overlapped), round 2: the test file, 17 passed in 251.86 s; the ten Flight 9 test files in one process, 369 passed in 1798.66 s; the mutation check, 50 of 50. Round 1's records are placed beside them (15 passed; 367 passed; 44 of 44). During round 1 the container restarted and ended the ten-file run; it was rerun on the same bytes, and the placed round-1 record is that rerun.
- The canonical machine: the ten Flight 9 test files in one process on the placed bytes, before anything is staged (`f9_m1_to_q1_with_m3c_canonical_2026-12-02.txt`, written by the placement script; its identity of record is measured from a fresh clone after the push). **This is the first execution of `test_f9_m3c.py` and of the continuous entry in the canonical environment.** The record's name carries the date the kit was prepared; if the run happens on another day, the next note records the true date.

**Carried, unchanged by this placement.** Q2, Q3, Q4; the runner with the authorization kit; the governance record (carrying the ratification of M1-1 to M5-11 of 2026-11-19, M6-1 to M6-10 with eight readings, M6B-1 to M6B-9 with seven readings, M6C-1 to M6C-15 with nine readings, Q1-1 to Q1-13 with seven readings, M3C-1 to M3C-10 with four readings, and Mike's decisions, when he ratifies them); the runner obligations of the M6 part 3 note; the narrowing of the two placed one-way tests; M3's two cause strings, deferred by Mike's ruling; L2's three further crossed-state tests for the next touch of `test_f9_m3.py`; L2's two optional parser bounds at the next touch of `dynamics.py`; the two Flight 8 test notes. Held, nothing authorized: Gemini commission v3.1; the third-order lattice-versus-ODE comparison; onset continuity; the PD7-versus-floor correspondence.

**Placement authorizes no run.** No job has been run, no master has been drawn, and nothing here was computed on output of the rule.
