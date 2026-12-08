# Flight 9 — close record v1.0

**Disposition:** discontinued at the Q3 placement, before canonical qualification and scientific execution.
**Decided by:** Mike, Theory Architect, **2026-12-07** (direction to L1, Part A, given in the build chat at 22:12 EST: "This is my direction. Flight 9 is discontinued at Q3."). It replaces his hold of the same day.
**Repository:** `github.com/MikeBradshaw3000/ee-theory-lab`, `main` at `d2cd0624568ae4aca61b3cca05676991e909d5cb` (2026-12-07 10:58:41 −0500, "PLACE Flight 9 qualification Q3: the known-answer corpus; L2 SOUND round 2").
**Status of this document:** drafted by L1 at Mike's direction and placed at his word. Draft 1 (`766ecf67b92c09372429cb949bac112c85b91e617ff76bf17a64b4a1429c6625`) was put to him on 2026-12-07 with four items for his ruling; he answered "Build the kit". L1 reads that as his acceptance of the text, of the proposed location and of the proposed accompanying files; the word "ratify" was not used, and his commit of this record is the act that enters it. It differs from draft 1 only in its title, this status line, three sentences that spoke of files as uncommitted or unplaced, its last section and its closing line; `f9_close_record_draft1_to_v1_0.diff` is the whole difference. It changes no placed byte and no frozen text. Every identity in it was measured by L1 from a fresh clone at the commit above on 2026-12-07, unless marked otherwise.

## 1. The decision and its authority

- **Mike's direction:** `DIRECTION_TO_L1_PART_A_FLIGHT9_CLOSE_2026-12-07.md`, `39a6448f04de3249155a02800f6b1f667f44b4b8032eba5da04ad29d0238c810`, 2,828 bytes, as he uploaded it to L1.
- **L2's advisory return**, which the direction follows: `L2_F9_Q3_CLOSE_AND_F10_PLAN_RETURN_2026-12-07.md`, `dfa94cc3222bdbeb3dd17df697f70a94d42e94af29fc9fb33e885bb44b848522`, 39,027 bytes, as uploaded. Its verdict on ending Flight 9 at Q3: ACCEPTABLE. It is an off-protocol consultation: advisory, not a review verdict on any module, and not an act of closure.
- **The consultation L2 answered** was written in a discussion chat, not by L1 in the build chat. L2 reports its identity as `52a8f9fadc60decdee5d5e8b4b3726e2a06a8723d8e88255f0932a46a82c6b39` (6,064 bytes); L1 has not measured that file.
- **The closure is Mike's act.** L2's acceptance is advice. L1 drafted this record at his direction.
- **Earlier the same day** Mike had held the flight at Q3 ("2", in the build chat, about 12:31 EST). No close or hold record, and no Flight 9 authorization registry, exists in the tree at the commit above: `governance/` holds `e1_stage1` and `f8_stage1` only.

## 2. The disposition

Flight 9 is discontinued at the Q3 placement, before post-freeze canonical qualification and scientific execution. Contract F9 v0.7 and the placed implementation are retained unchanged. The component reviews, build tests, canonical test logs, prior noncanonical computations, and their stated limitations remain part of the record.

No canonical stage master has been drawn, no canonical execution job of §8 steps 1 to 16 has been run, and no qualification result or B or D determination exists. Q4, the runner and authorization kit, and the remaining governance work are uncompleted and will not be commissioned as part of this flight under this decision.

**This is a program decision to stop before execution. It is neither a successful completion nor an adverse or unresolved scientific or qualification outcome.** Any later use of the placed work must name its inherited evidence, outstanding obligations, changed scope, and required new qualification.

*(The three paragraphs above follow L2's suggested wording, with "or unresolved" added per Mike's direction, item 2.)*

## 3. The reason, stated narrowly

Obtaining Flight 9's remaining evidence is not worth its prospective cost for the program Mike now intends to pursue.

Flight 9's questions remain legitimate and unanswered: boundary compatibility (B), composition discrimination (D), persistence, fidelity and stability (contract §§1.1 to 1.4). Nothing here says they could never matter. No canonical Flight 9 finding existed to be endangered by stopping; what is forgone is information not yet acquired.

## 4. What was achieved

**The frozen contract and its records**

| Object | SHA-256 |
|---|---|
| `contracts/flight9/FLIGHT_9_CONTRACT_v0_7.md` (FROZEN 2026-11-16 at `595ddc8`; unchanged) | `60cf50fc8936abef7f92ef20ad3ab7f6d12e6e1dbdbd2d8f963058c09e73d168` |
| `FLIGHT_9_FREEZE_RECORD.md` | `66fa3d31263b61dc6a44fe4c8e3eb0b1d8971c273f9d2ccf7c793741add3e19c` |
| `FLIGHT_9_FREEZE_RECORD_ADDENDUM_1.md` | `799030e6c7d95079b9466afbd24dab41bda2b1324c67db562fedc9621121d6c3` |
| `rulings/F9_MASTER_RULING_RECORD.md` | `02b98378057e776769b48150059a2b9323737fd5ab437f907ae4d62c3fc27b75` |
| `rulings/F9_INTERPRETATION_001_…` (T0 hysteresis eligibility and sampled range) | `b38a4ff6eaa3e2118a9ae723cff63a3336fb178a35932071c3dc43c4478c50a6` |
| `rulings/F9_INTERPRETATION_002_FIDELITY_SUMMARIES.md` | `be9fae842c04e9088e47a0c398db78c88ab93bd208e4b7a5c13149cfb5f7636e` |
| `rulings/F9_INTERPRETATION_003_CONTINUOUS_SEED_MAPS.md` | `c463a9c344b5b6126d6e60c05d4304e1ee1d0d00d8745dcafc5391569d854500` |
| `rulings/F9_DISCLOSURE_001_SKELETON_CLOSURE_AT_THE_CROSSING.md` | `bc5fac1d53fd57ac0923fb759e465e8783389d92cb1188e297c185c5b91ac78d` |

**The placed implementation** (`instrument/mfa_instrument/f9/`, twenty files; twelve test files `tests/test_f9_*.py`)

| Module | SHA-256 |
|---|---|
| `__init__.py` | `7bc7272e9c9226abced656ecda88f05f843565ffce52f2ad0730d227c5ed914e` |
| `config.py` | `5295fef5e21e8350a41d5a57d11f8589272714dc75a179a282043f989f6bf6bb` |
| `streams.py` | `5e6bb8afad20530d06a91f2cf6d0c937ac22aa004b207c0c14ce4f00d0981b06` |
| `terrain.py` | `b8328f8acf51e7da67ae5674796c003914ecc6d07ed00c9dc3ad90607af381f9` |
| `dynamics.py` | `34bc6843c9a354746a2cccd4f32c7422456aff9acc17b1cb6df1b48a21d1f82e` |
| `spectral.py` | `b49d04345f3634435bcd670a227357ef7c014740d913b7337fdacf1e61203df3` |
| `closure.py` | `7c20206595b7a518a149fa170a9c9f8b1e28bbfd395582b7859c72b2bfc9aef9` |
| `identities.py` | `0da42ae7baf70084cb072b1d28a0415816588a1f357a9b13ef9f5bca7153d577` |
| `geometry.py` | `122a0f74b52f6714438f02904a136b8e4802fdddce84bb2c69215d6d2d3a7971` |
| `family.py` | `ca24373856eab9079055ed15878a14bf229657b19ae087e25ee9fca374684bd1` |
| `evaluator.py` | `b85bc135ec2455a0b3620b240832cfe7488403584e36d6266bbdba4ef62d1720` |
| `outcomes.py` | `fac54ebd8de0953ce3c87d362b5a2263919af43d44eea85599f22ae73c1898d1` |
| `t0.py` | `a2ce76e8b3e8c5b9319414f5fdfdcf7d3341a69b05f38240ef5bc3320f63a472` |
| `reports.py` | `f42f93c586288ee14ee11dfe8e2430e544e81529a2eaba17e73b0bf4345a92de` |
| `evaluator_reports.py` | `9c60717553a8419fd248f587845499792e79c73b97f5728f662ab1ca58521606` |
| `fidelity_reports.py` | `0de2f2d00e2e481b395ce0d94d4127ba1f20cbbb0187e7aeeca93bc1516e183a` |
| `certification.py` (Q1) | `6a09ccb4cf80391740198dc371537186f3d0289c90bd35338099164c552843a4` |
| `calibration.py` (Q2) | `c3a1d169bb2b1333c083699cf331dbd2a4fad5d033b96a359b54c75999fbaaff` |
| `generators.py` (Q2) | `da99edab9dafc66df8d8e68a28433333a4bd84004f738b55dbc4c93030e949ca` |
| `corpus.py` (Q3) | `8d84d756658262fb27461929cf5b5c6372a932410df2e27b79013339a65b69f7` |

**Placements.** Each placed what L2 had cleared with a SOUND verdict on those bytes; each note carries its review history, Mike's decisions, its limits and its obligations. The commit is the one that added the note.

| Placement | Note (in `build_records/`) | Note SHA-256 | Commit, date |
|---|---|---|---|
| M1 | `F9_M1_PLACEMENT_NOTE_2026-11-17.md` | `2a7955690815cc4cef6b8bbc7d83acfbade50acfff4f8afc6a737487b455c2a2` | `7af5094`, 2026-11-17 |
| M2 | `F9_M2_PLACEMENT_NOTE_2026-11-17.md` | `dcad23e31b50403b52faecd0aa195b0515cbabc5615d7b0ef72186c5b61d072e` | `6e731b8`, 2026-11-17 |
| M3 | `F9_M3_PLACEMENT_NOTE_2026-11-17.md` | `2df87fe689368752f92f5e5bd90f09ccef819255b2e5b44c4b1a6526314898f7` | `80306ab`, 2026-11-17 |
| M4 | `F9_M4_PLACEMENT_NOTE_2026-11-18.md` | `b6004b9281aedc276b37244550baf9775853d5e678f7a1581b79fff754284839` | `6823c41`, 2026-11-18 |
| M5 | `F9_M5_PLACEMENT_NOTE_2026-11-18.md` | `41dfe671983e295f01696a9b1d9c7fb20f0006be6e695b0d5a42ebd647de6e17` | `068b5b3`, 2026-11-18 |
| Test repair | `F9_TEST_REPAIR_PLACEMENT_NOTE_2026-11-18.md` | `ba35214dbb2d1e23d0d7931fb96b571aaf2c05b42f1320a48d6a8b52e9045d6b` | `561230d`, 2026-11-19 |
| Governance records (master ruling, Interpretation 001, Disclosure 001) | `F9_GOVERNANCE_RECORDS_PLACEMENT_NOTE_2026-11-20.md` | `5aecde9c514b12000005169ed889f1daa01c935b377d482b654ee72724df9c20` | `67aa10c`, 2026-11-23 |
| M6 part 1 | `F9_M6_PLACEMENT_NOTE_2026-11-23.md` | `c904a70978f5b32efc0b715c3e474d7e2931f6aab36603b8898f9bc9af20382b` | `c6c21c4`, 2026-11-23 |
| Evaluator precedence repair | `F9_EVALUATOR_PRECEDENCE_REPAIR_PLACEMENT_NOTE_2026-11-23.md` | `51634c4a532e8bcb96fe940e2ee726cec4f37bf5296e0275405ced6be2fa7ee1` | `7a1094a`, 2026-11-24 |
| Interpretation 002 | `F9_INTERPRETATION_002_PLACEMENT_NOTE_2026-11-24.md` | `162146bb6d1a2f48e7e4271195d74f227cb6b7be3e4817c5954a97547e42eb4f` | `ff136d7`, 2026-11-24 |
| M6 part 2 (M6B) | `F9_M6B_PLACEMENT_NOTE_2026-11-24.md` | `43241d52987d43eb3b42ee51a22cdb54d0263870ea71f0ef64199f1cc55ea9ec` | `de8d445`, 2026-11-24 |
| M6 part 3 (M6C) | `F9_M6C_PLACEMENT_NOTE_2026-11-24.md` | `f91dc6ca408da5b469b732c5123aab26493e0465a15e90727d99b91eff01d775` | `85f78e0`, 2026-11-30 |
| Q1 certifier | `F9_Q1_PLACEMENT_NOTE_2026-12-01.md` | `1b43fc48a4edb0ce02f6207e035995cdf6556bb01270f306950fd8fdfedc6e4a` | `2d3f9eb`, 2026-12-01 |
| M3C with Interpretation 003 | `F9_M3C_PLACEMENT_NOTE_2026-12-02.md` | `9774c8e331553499291df396b841ee346a4c2db2f6378e8cbb7afe3707705908` | `3c43281`, 2026-12-02 |
| Q2 calibration and generators | `F9_Q2_PLACEMENT_NOTE_2026-12-03.md` | `263fae1a57cadf1b7e0b79c9db1e9e65ba6dff98ca02a1b0066e25494b7843a0` | `803ab4f`, 2026-12-03 |
| Q3 known-answer corpus | `F9_Q3_PLACEMENT_NOTE_2026-12-03.md` | `b0e67b6a168272158100b85255bc5cdb7e016ac618ff67e3a77a9e7ac9228c93` | `d2cd062`, 2026-12-07 |

**The canonical test logs** (Mike's machine, the canonical environment; the last is win32, Python 3.14.4, pytest 9.0.3)

| Record (in `build_records/`) | SHA-256 | Last line |
|---|---|---|
| `f9_m1_to_m5_canonical_2026-11-18.txt` | `1f79b9aa1160c7cb7f7f96ef6e54f30028409b170a66474459b847e31dd88cba` | 250 passed in 858.01s |
| `f9_m1_to_m6_canonical_2026-11-23.txt` | `4508d91c3f49346d1977fa56b53229875506c4e6788aaade07bfe86c5519b974` | 276 passed in 882.27s |
| `f9_m1_to_m6_canonical_2026-11-24.txt` | `7fa2b96916255d1b5683d5d239e14f1cd9144cf8b89843dbdd70305170bf7edc` | 277 passed in 1060.87s |
| `f9_m1_to_m6b_canonical_2026-11-24.txt` | `bdea5b8c2e48a65e6d55ff73780a325a05125dd67a616101efe8e3da38723974` | 291 passed in 1270.43s |
| `f9_m1_to_m6c_canonical_2026-11-25.txt` | `6a725ff9736c07c81e93cba4cebc8139cbe4b32f693b825397692540f350db77` | 316 passed in 1844.22s |
| `f9_m1_to_q1_canonical_attempt1_failed_2026-12-01.txt` | `eb6981ffda8092bb5a709abc143d1461914ed66e8d1da356ec9a88907d6f0fa8` | 1 failed, 351 passed in 2101.49s |
| `f9_m1_to_q1_canonical_2026-12-01.txt` | `5128d6744329fab56831af530567df203fcee643397d0ac596eb8680f9a64334` | 352 passed in 1840.18s |
| `f9_m1_to_q1_with_m3c_canonical_2026-12-02.txt` | `2e2dfceb8de1d7a4046db0956fd48a1e740bc6a280b18f27882ddcc698a7b8d2` | 369 passed in 2098.28s |
| `f9_m1_to_q2_canonical_2026-12-03.txt` | `b1cab3bdd6fd2ad303db73645390b547301fc17293beebe30b6ec15ec1367655` | 395 passed in 2346.69s |
| `f9_m1_to_q3_canonical_2026-12-03.txt` | `3fa068b9abde1e1aa3a995ff3a0c8d681738bbbaff91ce0a68be80dbced8e3d5` | **413 passed in 2968.56s** |

The one failed attempt (2026-12-01) was a platform-dependent line in a test, not the certifier; the test alone was repaired through an L2 round, and the Q1 note records it. The last log's run was on 2026-12-07; its name carries the date its kit was prepared.

**What these four kinds of evidence are, kept apart:**

| Kind | What it establishes | What it does not |
|---|---|---|
| L2 review, SOUND | The reviewed bytes implement their stated declarations, within the scope each return states | Canonical execution; anything L2 says it did not run |
| Placement | Those bytes are on `main`, with their record | Ratification of their declarations; authority to run |
| Constructed checks (tests, the known-answer corpus's cases, mutation campaigns, container dry runs) | The computation on constructed inputs | Error control or sensitivity under the stochastic worlds |
| Canonical test log | The placed components build and pass their tests together in the canonical environment | **The qualification of §6.2, or any outcome for B or D** |

## 5. What was not performed

- **No canonical execution job of contract §8 steps 1 to 16:** not `build_identities`, `reduction_check`, either known-answer corpus job, the calibration census, the sealing of the qualification declaration, either audit, `evaluator_qualification`, `resource_benchmark`, the T0, skeleton or realization census, `census_stability`, the reports, or `stage1_package`.
- **Step 0, the freeze, was completed** (2026-11-16, `595ddc8`).
- **No authorization was issued** and no Flight 9 authorization registry exists. **No stage master was drawn.**
- **No calibration record, no corpus record, no qualification result, no B or D determination, no stage-1 package.**
- "Unrun" here means canonical execution unrun. Section 7 lists what was computed outside it.

## 6. What remains incomplete, each with its true status

| Item | Status |
|---|---|
| Q4: the ensembles of §6.2 and the result of qualification | Not built. A build declaration exists; Mike accepted its seven decisions on 2026-12-07; nothing was built on them (section 9) |
| The runner and the authorization kit | Not built. Obligations on it are recorded in the governance records note and the M6 part 3, Q1, Q2 and Q3 notes; none is discharged |
| The governance record preceding Authorization 001 | Not written |
| Declarations M1-1 to M1-11, M2-1 to M2-10, M3-1 to M3-10, M4-1 to M4-10, M5-1 to M5-11 | **Ratified** by Mike, 2026-11-19 (governance records note) |
| Interpretations 001, 002, 003; the master ruling | **Accepted** by Mike and placed |
| Declarations M6-1 to M6-10 (eight readings), M6B-1 to M6B-9 (seven), M6C-1 to M6C-15 (nine), Q1-1 to Q1-13 (seven), M3C-1 to M3C-10 (four), Q2-1 to Q2-18 (twelve), Q3-1 to Q3-12 (six), and Mike's decisions recorded in those notes | Placed with their modules; **awaiting ratification**. This record ratifies none of them |
| The extent of class 20 for the noisy corpus classes | Ruled by Mike ("r = 20", 2026-12-07); the record of it, Interpretation 004, is an unreviewed draft and is not placed (section 9) |
| Carried repairs: the narrowing of two placed one-way tests; M3's two cause strings (deferred by Mike's ruling); L2's three further crossed-state tests for `test_f9_m3.py`; L2's two optional parser bounds for `dynamics.py`; the two Flight 8 test notes | Open, as carried |
| Held, nothing authorized: Gemini commission v3.1; the third-order lattice-versus-ODE comparison; onset continuity; the PD7-versus-floor correspondence | Held, as before |

None of these is a discovered failure, and none is treated here as completed.

## 7. Computations made outside canonical execution, with their disclosures

- **The Flight 9 probe** (run once, noncanonical: 896 runs, 4 seeds, master 9920261112, retired). Contract §1.0 records it, what was selected with its output known, and what L1 has and has not seen of it. The three later design changes were ruled on a site-closure estimate, with no lattice run and no probe output. **The probe arrays are held by Mike alone; L1 has not seen the boundary-compatibility endpoint in them, and that restriction stays in force for any later use.**
- **Design arithmetic:** the committed scripts and outputs under `contracts/flight9/arith*`, and the master rule's reference computation (made-up commits and values).
- **Test runs:** the module and suite runs in L1's container and the canonical test logs of section 4. The tests build identity bundles in temporary directories; that is not the `build_identities` job.
- **Mutation campaigns**, where a module's packet records one (Q3's: 164 of 164 listed mutations caught). They are not completeness claims.
- **Container dry runs of the known-answer corpus** (Q3, two rounds): every deterministic class through the whole lifecycle, and class 20 on 184 case-entries with no difference. A container record on synthetic maps; **not a qualification result.**
- **Synthetic timings:** L1's container timings quoted in the Q3 notes; a class-20 timing probe run by Mike on the canonical machine on 2026-12-07 on synthetic cases with a synthetic calibration record and a test master (script `94d51835f73de45e216e3f34555d32f71a3bb9a6b24048968777350321bf04e7`; output as Mike pasted it, transcribed by L1, `a69786e810730b60627d97c7d9f4d1f7a9f10d73f49a38fc729c5ca1581c6029`); and seven levels timed in L1's container for the Q4 cost estimate. The probe's Python source and its transcribed output are placed with this record (section 12); the PowerShell wrapper and the seven container timings are not. None is a benchmark.
- **L2's own executions**, as each return states them.

## 8. Cost of what was not done: estimates only

These come from synthetic timings and are not benchmarks. `resource_benchmark` (§8 step 10), the job that would have priced the stage, was not run.

| Remaining work | Estimate on Mike's machine | Basis |
|---|---|---|
| Class 20 at the ruled extent | about 5 days of one core | the canonical timing probe of 2026-12-07, four maps a set |
| The design and held-out audits | about 67 days of one core, before discarded candidates | seven levels timed in L1's container, scaled by 1.26 from that probe |
| The censuses | 89,000 runs (the contract's count) | the contract's time figures are provisional; the freeze record says its cost item understates the cost, the certification of arm and flight candidates being unpriced |

The Q3 placement note carries an earlier, container-based class-20 figure; it is not replaced here, and both are estimates.

## 9. Decisions left unused

- **Interpretation 004** (class 20, r = 20): Mike's ruling and his acceptance of draft 1 as right (2026-12-07). Draft 1 is `e602acc784104f0372bf7e692b669c46d5ba97bf4079193dd3620f611f2483d6`. **It is not placed as a ruling record and does not go to L2**; its bytes are kept with this record, named as unused. No corpus job exists for it to govern.
- **The Q4 build declaration** (`6c7a132e3d8072968b849c6ff67727ae781cb3a5b49232213aa515368971771a`): Mike accepted decisions 1 to 7 (2026-12-07). Nothing was built. Its bytes are kept with this record, named as unused.
- Neither binds a later flight. A later flight that wants either must adopt it afresh.

## 10. What a later flight may and may not inherit

- **May inherit:** source identity, and each component's evidence exactly as its placement note states it, limits included.
- **May not inherit:** any qualification of the evaluator, any corpus, audit or census result, any B or D determination, or readiness of a stage. None exists.
- **A changed target does not inherit by name.** A different measurement needs its own qualification; a build SOUND is not a certification of a new measure.
- **The whole evidence tree at `d2cd062` is preserved, not only the modules:** tests, fixtures, environment records, review and repair history, every L2 return as received, dry-run records, logs, the frozen definitions, and the outstanding obligations in the placement notes. Nothing is to be deleted or rewritten to mark the close.
- The placed bytes are not a substitute for the canonical environment or for the executions that were not made.

## 11. What L1 will not do

Build Q4, the runner or the kit; draw a master; run a job of §8; or begin a prospectus or design for a next flight, until Mike directs it. The Flight 10 parts of L2's return are for information only.

## 12. Placed with this record

All new, under `flights/mfa_fidelity/`. No tracked file is changed.

| File | SHA-256 | What it is |
|---|---|---|
| `governance/f9_stage1/FLIGHT_9_CLOSE_RECORD_v1_0.md` | this record | |
| `governance/f9_stage1/DIRECTION_TO_L1_PART_A_FLIGHT9_CLOSE_2026-12-07.md` | `39a6448f04de3249155a02800f6b1f667f44b4b8032eba5da04ad29d0238c810` | Mike's direction, a byte copy of his upload |
| `governance/f9_stage1/L2_F9_Q3_CLOSE_AND_F10_PLAN_RETURN_2026-12-07_RECEIVED.md` | `dfa94cc3222bdbeb3dd17df697f70a94d42e94af29fc9fb33e885bb44b848522` | L2's advisory return, a byte copy of the upload. Its Flight 10 parts are for information; nothing here adopts them |
| `governance/f9_stage1/f9_close_record_draft1_to_v1_0.diff` | `617489a675924d7ba377cad0c5e5953aba850ab619a696b3a034910c8a9a4eb5` | draft 1 to this text, made with the token `@DIFF@` standing where this hash now stands in the row |
| `build_records/F9_INTERPRETATION_004_CLASS_20_EXTENT_DRAFT1_UNUSED.md` | `e602acc784104f0372bf7e692b669c46d5ba97bf4079193dd3620f611f2483d6` | the unused draft of section 9; not a ruling record |
| `build_records/F9_Q4_BUILD_DECLARATION_2026-12-07_UNUSED.md` | `6c7a132e3d8072968b849c6ff67727ae781cb3a5b49232213aa515368971771a` | the unused build declaration of section 9 |
| `build_records/f9_class20_timing_probe.py` | `a935b9cff1f459d8908cc5d156ae33fdd08b62dc5d1b3b753b347d5b48059b69` | the timing probe's Python source. The PowerShell wrapper Mike ran (`94d51835f73de45e216e3f34555d32f71a3bb9a6b24048968777350321bf04e7`, as sent) embeds this source verbatim and is not placed |
| `build_records/f9_class20_timing_probe_canonical_2026-12-07_RECEIVED.txt` | `a69786e810730b60627d97c7d9f4d1f7a9f10d73f49a38fc729c5ca1581c6029` | the probe's output as Mike pasted it, transcribed by L1 under a provenance header |

**Not placed:** the consultation L2 answered. It was written in the discussion chat; if it is to be in the repository it comes from there with its measured identity.

**No test was run for this placement.** It adds records only; no instrument or test file is touched, and the canonical test log of record remains the Q3 placement's.

*Drafted by L1, 2026-12-07. Entered by Mike's commit.*
