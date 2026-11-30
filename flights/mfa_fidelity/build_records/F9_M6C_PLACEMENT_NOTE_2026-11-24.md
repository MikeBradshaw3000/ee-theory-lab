# F9 M6 part 3 placement note (prepared 2026-11-24)

**Module.** Flight 9 instrument module M6, part 3: the fidelity summaries of Contract F9 v0.7 §1.2′ (ii) and (iii) with their uncertainty (§5.7 row 4), as F9 Interpretation 002 fixes them, and the assembly of items (i) and (iv) (`f9/fidelity_reports.py`). Built at Mike's word "build the third reports module" (2026-11-24), against `main` at `de8d4456c1e94a003b2355b948c24a17c08fdad0` (the M6 part 2 placement), checked against the remote before the kit was built. The kit was prepared on 2026-11-24 after L2's clearance, for placement when Mike is at the repository machine; the placement itself is at his word.

**Everything in it is fidelity only.** Nothing in it is scored, enters B or D, gates an endpoint, or changes a scored tolerance, the estimator, the resample count or a placed module. The module holds no master, runs no lattice dynamics and reads no run record.

**Placed (instrument), both NEW; no placed file is edited:**

| File | SHA-256 |
|---|---|
| `mfa_instrument/f9/fidelity_reports.py` | `0de2f2d00e2e481b395ce0d94d4127ba1f20cbbb0187e7aeeca93bc1516e183a` |
| `tests/test_f9_m6c.py` (25 tests) | `8e283c2dec95d92f523b863fa6bfd6f559f18beefc71de285d70af4803097c27` |

These are the bytes of L2's round-2 packet (`f9_m6c_build_round2_L2.zip`, `1f9ee63ec2f030871f4bd8f7ba7ee8e38bf48c639dc840279ac7c2bfbb28afe2`), which L2 cleared.

**Declaration digest in the placed source:** `8fde44b9c8520abba078ce9e426ec8c89e28b3aaecd48cbd04ff4a9661847170` (round 1 was `9e6d04f55632ce4cc42986519343a8617be265a0c5d63251e8141aebbfca3260`). It identifies the declaration, not the implementation. It carries the digests of Interpretation 002 (`be9fae842c04e9088e47a0c398db78c88ab93bd208e4b7a5c13149cfb5f7636e`), the evaluator's and the closure's declarations, and of M6 parts 1 and 2 as literals tested equal to the placed modules' own. With this, the skeleton's resample stream that Interpretation 002's Consequences left to be bound is bound: it is part 2's (`a9227f81c1b088dfdcd86d625747b3b2c26323cf25c3092cbc4d4e6fe071e979`), and the key written in this module is tested equal to part 2's `skeleton_level_key` on all fifteen arms and 25 levels.

**Review history (every L2 return a byte copy, `_RECEIVED`):**

| Round | L1 document | L2 return | Verdict |
|---|---|---|---|
| 1 | `L1_TO_L2_F9_M6C_BUILD_PACKET_2026-11-24.md` `26cdda7aca45adf31e331654a563d71324c0c97001154fddfe557b4b0f91ee20` (packet `c8db0378fdafa4f2f3220919750f4131a3d2c9dea9b0bf0d15f36c29b1f39472`) | `L2_F9_M6C_ROUND1_REVIEW_2026-11-24_RECEIVED.md` `8dd141f01981fd31fa573babc4b75e1a07c3232760cc9efbf7b3ff32729b94a6` | NOT SOUND on D1, D2, D3. M6C-6, 8, 9, 11, 15 and readings 6, 7 REQUIRES CHANGE; the other ten declarations and seven readings ACCEPTABLE |
| 2 | `L1_TO_L2_F9_M6C_ROUND2_RESPONSE_2026-11-24.md` `8e829b1412af2481356e29269e644a294a4986188e6fdba01d842bbc3f36e0bf` (packet `1f9ee63e…`) | `L2_F9_M6C_ROUND2_REVIEW_2026-11-24_RECEIVED.md` `02bd71f13a120d1f47f43e9498b68763f1cf98f790618359fd1527294660edad` | **SOUND** within the module boundary: D1, D2, D3 closed; all fifteen declarations and nine readings ACCEPTABLE |

The round-1 source (`54aacc0ef1a270ada75081abdbb5e4da9b6d54421d264a07e1a6feb52a03ceb4`), test (`ebd3f710b46bdfb0e06a846acab37d7f7b2bb49c5eef0a76d8e8f99f894c5251`) and mutation script (`fca13b07e9201330fd8ece9f159256974bb2e952bfcbc6859b457608d6885a4e`) are not committed; the source and test are recovered exactly by inverting the committed `f9_m6c_round1_to_round2.diff` (L2 did so with `patch -R -p0` and `cmp`; L1 did so before sending). The committed `f9_m6c_mutation_check.py` is round 2's; the round-1 mutation record was made with the round-1 script.

**Mike's decisions (all 2026-11-24), for ratification with the governance record.**
Before the build ("accept"):
1. One module holds Points 1 to 9 and thin assemblers for Point 10.
2. (Superseded, see 4.) The fitted-level range taken from a supplied evaluation record after consistency checks.
3. On a map or draw with no edge, every edge-cell number, the count included, is unavailable with `no edge at theta`; the count is not reported as zero. L2 classed this as the implementation of Points 4 and 9 of the interpretation, not an independent choice; reporting zero would have needed a ruling.

On L2's round-1 return ("Accept"):
4. **The evaluation is recomputed inside the module** (`evaluator.evaluate_level(counts, families, key)`); no evaluation record is accepted. This reverses decision 2.
5. **A missing or partial T0 panel gives a record marked incomplete:** the T0 contrast is blocked as an apparatus failure with the missing levels listed, the level's record carries `complete: False` with the reason, and every other summary is kept.

**The round-1 findings. All three were L1's.**
- **D1.** L1 recommended decision 2 and told Mike and L2 that its checks "catch a record of other maps or another stream". They do not: they checked that a supplied record agrees with itself. L2 showed a coherent substitution passes. L1 reproduced it on the real TA family (`l1_reproduce_m6c_round1.py`): for a constructed panel whose true evaluation has no compatible draw, a fabricated record claiming 1,000 compatible draws at one contour was accepted and reported a range; so was a second at another contour, the record of the same seed maps in reverse order, and a record without its `delta` array. L1's own test of the claim was conditional and did not exercise a panel with an equal point.
- **D2.** With no T0 counts, or a partial panel, the contrast came out as `reference unavailable`. Interpretation 002 Point 9 says a missing required input is an apparatus failure, never a scientific unavailable state. L1's test asserted the wrong behaviour.
- **D3.** With the closure unavailable, an empty family's fit carried `comparator unavailable` alone, and a missing closure label removed the evaluation's own draw state from the range's causes. Point 9 requires every applicable cause.

**A finding about two placed tests, carried.** L1's first eight-file run failed `test_f9_m6.py::test_the_reports_do_not_touch_scored_modules` and `test_f9_m6b.py::test_the_reports_reach_the_scored_modules_one_way`. Their purpose is that no scored module depends on a report; as L1 wrote them they bind every file of the package (no `import reports` or `from .reports`; no occurrence of the string `evaluator_reports`). L1 did not touch them. This module imports neither report module and does not name part 2's: the quartile rule (six lines) and the skeleton key (two lines) are written in it, the two declarations' digests are literals, and its tests assert all of them equal to the placed modules' own. Its own test of that kind is written over the files placed at the pin, by name. L2 accepted the duplication and said narrowing can wait for the next authorized touch of those two test files, with the scored-to-report prohibition kept and a discriminating forbidden-import negative added then. **Carried for Mike's decision at that touch.**

**Obligations this placement puts on the runner, for Mike's ratification with the governance record** (L1's disclosure 2 as L2 made it explicit in round 2):
1. Bind the actual ordered seed maps, the canonical families, the arm context, the level and object, the evaluator's source and declaration, and the key to the scored artifact. This module cannot know that the maps it is given are the run's; it carries the SHA-256 of the maps as received.
2. Compare, per index, the result and cause, the resampling status, the typed counts and the compatible range in this module's record with the scored record for the same arm, level and key. A difference is an apparatus failure.
3. Keep the complete scored evaluator artifact with its draw arrays: equal summaries do not establish equal draws.
4. Budget the duplicate evaluation (each non-T0 level is evaluated once for the scored record or the skeleton boundary and once here). Coverage is not reduced to pay for it.
5. A level record's `complete: True` is never promoted to a complete panel (§5.9), and an apparatus failure never enters the scientific verdict vocabulary.
6. The persisted encoding of the records, and the identified artifact that persists local m (§2.8; the record names it by the SHA-256 of its serialized array).

**Declarations M6C-1 to M6C-15 and nine readings, found acceptable by L2, await Mike's ratification with the governance record.** They are listed in the round-1 packet document (§3, §4) as amended by the round-2 response (§4).

**Standing limits.**
- `fidelity_level` is one long function. Its helpers are small and tested alone.
- The module calls three private names of placed modules (`evaluator._Traced`, `evaluator._check_families`, `geometry._check_mask`), pinned by the identities in the test file.
- With no tolerance at θ (Point 6) and the declared accumulation, a closure map of exactly 0.2 everywhere has 3×3 mean 0.19999999999999998 and an empty region; the next float above has mean exactly 0.2 and a full one. Both are tested; the near-θ count reports 10,000 cells in the first case. L2 accepted this as within the build's discretion: a decimal tie is not necessarily a floating tie, and no tolerance or integer conversion is to be introduced.
- The comparator-unavailable path is exercised only by replacing `closure.site_closure` in the test process. L1 did not search for a registered level at which the placed closure fails to converge.
- The module's check of the recomputed evaluation's point against its own observed map is a sanity check (region size, bond count, informativeness), not provenance.
- `fitted_level_item` restates an entry it is given and authenticates nothing.
- Float summaries are numpy float64 reductions, reproducible to rounding and not claimed bit-equal across machines.
- A JSON round trip of the item (i) report turns the placed persistence records' integer level keys into strings.
- Measured cost on constructed maps in L1's container: about 12 s per arm, object and level for this module's draws, beside an evaluation of 13 to 16 s with stable resampled edges (about 250 s on part 2's unstable constructed skeleton map). Inputs to the runner's budget, not properties of the rule.

**L1's test boundary.** The tests make no lattice run, and L1 has computed none of these summaries on output of the rule; every seed map is constructed. The second implementation in the test file decides the region by its own integer inequality, takes edge cells from the edge's bond midpoints, computes distances by brute force over bond pairs and uses numpy's quantiles; it shares the placed `geometry.edge`, the placed closure, the placed resample stream and the definition of e. Nothing here checks the path from a run record to a persisted report.

**What was run, and by whom.**
- L2, round 2: the ten fast tests (10 passed in 6.37 s), the inverse diff with byte comparison, and inspection. L2 did **not** run the full 25-test file, the slow end-to-end tests for D1 to D3, the eight-file suite or the mutation campaign, and did not fetch the remote. In round 1 L2 executed its own counterexample against the checker and recomputed the archive hash; it ran none of the tests.
- L1's container (Python 3.13.18, numpy 2.5.3; two cores, runs overlapped), round 2: the module alone, 25 passed in 384.10 s; the eight Flight 9 test files in one process, 316 passed in 1440.92 s; the mutation check, 48 of 48 caught; the round-1 findings as assertions on the round-2 bytes (`f9_m6c_round1_findings_after_repair_2026-11-24.txt`). Round 1's records are placed beside them (24 passed; 315 passed; 44 of 44, after an earlier campaign of 42 on earlier bytes caught 41, whose log was overwritten).
- The canonical machine: the eight Flight 9 test files in one process on the placed bytes, before anything is staged (`f9_m1_to_m6c_canonical_2026-11-25.txt`, written by the placement script; its identity of record is measured from a fresh clone after the push). **This is the first execution of `test_f9_m6c.py` in the canonical environment and the first independent execution of its slow tests.** The record's name carries the date the kit expected; if the run happens on another day, the next note records the true date.

**Carried, unchanged by this placement.** Qualification (§6); the runner with the authorization kit; the governance record (carrying the ratification of M1-1 to M5-11 of 2026-11-19, M6-1 to M6-10 with eight readings, M6B-1 to M6B-9 with seven readings, M6C-1 to M6C-15 with nine readings, and Mike's decisions on all three parts, when he ratifies them); the narrowing of the two placed one-way tests; M3's two cause strings, deferred by Mike's ruling; L2's three further crossed-state tests for the next touch of `test_f9_m3.py`; L2's two optional parser bounds at the next touch of `dynamics.py`; the two Flight 8 test notes; L2's statement that it has not made an exhaustive contract-to-function inventory of §1.3 and §5.7. Held, nothing authorized: Gemini commission v3.1; the third-order lattice-versus-ODE comparison; onset continuity; the PD7-versus-floor correspondence.

**Placement authorizes no run.** No job has been run, no master has been drawn, and no summary has been computed on output of the rule.
