# L2 round-2 review — Contract F10 v0.2, draft 2

**To:** Mike Bradshaw, Theory Architect  
**From:** L2  
**Date:** 10 December 2026  
**Scope:** the five questions in Contract F10 v0.2 §15.3; closure of the round-1 findings and freezability.

## 1. Receipt against PACKET_MANIFEST.txt

The receipt was measured and reported before the substantive review.

- **Archive:** `F10_CONTRACT_v0_2_L2_PACKET_2026-12-10.zip`.
- **Archive size:** 129,694 bytes.
- **Computed archive SHA-256:** `2e7e241fcde809b384975a541b0750ae455275d25853986af845d9b54c91437c`.
- **Manifest size:** 1,356 bytes.
- **Computed manifest SHA-256:** `ebcf24a86ccbfc0729739313a00bfe55a735e628eb52d5054eef7b2233e204db`.
- **Contents:** 12 payload files plus `PACKET_MANIFEST.txt`, 13 members total; no missing, duplicate or additional members.

| # | Payload file | Computed bytes | Computed SHA-256 | Manifest comparison |
|---:|---|---:|---|---|
| 1 | `FLIGHT_10_CONTRACT_v0_2.md` | 59,336 | `b544fe8d64aa2cca21b8f12f81156295f1459b41a420280cf3fd8ea8e3764f14` | Match: digest and size |
| 2 | `FLIGHT_10_CONTRACT_v0_1_to_v0_2.diff` | 40,370 | `cd59ac9e1e09cb75ce30d1e4b7d31b4d01c53859cd6d99672aec093df805af07` | Match: digest and size |
| 3 | `FLIGHT_10_CONTRACT_v0_1.md` | 49,527 | `fd20800534e666da3619bc3e90da468908a5c905d7902fe2dd4d40e6f7739342` | Match: digest and size |
| 4 | `L2_F10_CONTRACT_v0_1_DRAFT1_REVIEW_2026-12-10.md` | 52,233 | `47fd27d53c8e134a99bfbea2266f8d61043f8f20e966061d91873074593fea73` | Match: digest and size |
| 5 | `f10_contract_arith_d1.py` | 13,294 | `3bcb78a5c426d39fe22d98e264473645a53b0909df3684c7e737527c0252ea0b` | Match: digest and size |
| 6 | `f10_contract_arith_d1_output.txt` | 8,097 | `3e345878cbbbb2ee1761e5b3772b88e26c0b33f5479cd3e4ee32ebee5bef3f03` | Match: digest and size |
| 7 | `F10_MEASUREMENT_DECLARATION_AND_DESIGN_DRAFT2_2026-12-08.md` | 22,971 | `dabd38ea389d809edd5848967ccc2cd3e2d7851ce8a67e76a7e06084de4f03e6` | Match: digest and size |
| 8 | `RULING_NOTE_TO_L1_F10_AND_Q_DRAFT2_2026-12-09.md` | 4,211 | `f8db4cdfe5be98140be7d74500cf79a1b1b67885a50f5f3edde223bd9ab194da` | Match: digest and size |
| 9 | `RULING_NOTE_TO_L1_F10_AND_Q_DRAFT1_2026-12-08.md` | 4,786 | `69cc0c45d17392e4bf68c67bc28e7ce928a714e6f9c337e76dc5984eb841f7a4` | Match: digest and size |
| 10 | `DIRECTION_TO_L1_FLIGHT10_2026-12-08.md` | 6,566 | `28c609bf99c086d60203404fbdfc5806562b47b5d04cb4035bcd75e5cf7961a4` | Match: digest and size |
| 11 | `L2_F10_QUICK_TEST_CONSULTATION_RETURN_2026-12-08.md` | 39,021 | `8b8a8f6786071f49a9e948d8ae144b42c9c9819fe9992e9bad5313538045d52e` | Match: digest and size |
| 12 | `L2_F10_Q_ROUND2_RETURN_2026-12-08.md` | 29,293 | `6571b7702c57ac24935218c7a37331ffd4069cf83902edbc7da1a3e38bf33a0e` | Match: digest and size |

**Receipt result: all 12 payloads match.** The archive digest is reported as computed; no separately supplied expected archive digest is asserted. The manifest is not self-listed; its identity above was measured directly.

Both separately attached files, `FLIGHT_10_CONTRACT_v0_2_DRAFT2_2026-12-10.md` and `FLIGHT_10_CONTRACT_v0_2.md`, are byte-identical to the packet's v0.2: **59,336 bytes**, SHA-256 **`b544fe8d64aa2cca21b8f12f81156295f1459b41a420280cf3fd8ea8e3764f14`**. There is no attachment-version ambiguity.

**Citation keys:** **C2** means Contract F10 v0.2; **C1** means Contract F10 v0.1; **LC** is the round-1 L2 review; **A2** is the accepted measurement declaration/design draft 2; **RN2** is Mike's ruling note of 9 December. Their exact identities appear above. **F10-C1/F10-C2** name the two round-1 findings, not contract versions. **S1–S5** are the pinned source files below. References to an exact difference audit identify this review's deterministic file verification, whose source is in Appendix B.

## 2. Source receipt, continuity and method

I made a fresh clone of [ee-theory-lab](https://github.com/MikeBradshaw3000/ee-theory-lab) for this round and checked out the requested commit detached.

- **HEAD:** `d8b6f4cc1b02a48cf6cfbdcfedce79bf8e904945`.
- **Tree:** `533d735a5d1efbab9f074191aa07d9cf90dd9b78`.
- **Fetched origin/main:** the same commit.
- **Working tree:** clean. No repository file was changed.

I remeasured the five source files and the M2 placement note. Paths below are relative to `flights/mfa_fidelity/` at the pin.

| ID | Source path | Bytes | Computed SHA-256 | Match |
|---|---|---:|---|---|
| S1 | `governance/f9_stage1/FLIGHT_9_CLOSE_RECORD_v1_0.md` | 22,319 | `a5eee4f8ffb034e18b464be98c998d036736fc252dfde8bfe83a01c0daa11385` | Yes |
| S2 | `instrument/mfa_instrument/f9/dynamics.py` | 30,952 | `34bc6843c9a354746a2cccd4f32c7422456aff9acc17b1cb6df1b48a21d1f82e` | Yes |
| S3 | `instrument/mfa_instrument/f9/config.py` | 11,239 | `5295fef5e21e8350a41d5a57d11f8589272714dc75a179a282043f989f6bf6bb` | Yes |
| S4 | `instrument/mfa_instrument/f9/streams.py` | 10,856 | `5e6bb8afad20530d06a91f2cf6d0c937ac22aa004b207c0c14ce4f00d0981b06` | Yes |
| S5 | `instrument/mfa_instrument/dynamics.py` | 15,781 | `483b8a378ebc6186c49f8627dd5897ef59312ed953b5a33f507cdf5eb12ae7a8` | Yes |
| M2 placement note | `build_records/F9_M2_PLACEMENT_NOTE_2026-11-17.md` | 7,248 | `dcad23e31b50403b52faecd0aa195b0515cbabc5615d7b0ef72186c5b61d072e` | Yes |

Every digest and size matches v0.2 and the round-1 source receipt. All six files have zero carriage returns in this checkout. Static inspection of the imported step, Moore-sum routine, deactivation probability and F9 key validator confirms the same source account as round 1. The successor still imports the unchanged step and does not inherit an F9 qualification result. [C2 §12; S1 §§2, 5, 10; S2 `step`; S3 `q_deact`; S4 `_check_key`; S5 `_moore_sum_a`.]

The packet's copy of my round-1 return is byte-identical to the file I returned: 52,233 bytes, SHA-256 `47fd27d53c8e134a99bfbea2266f8d61043f8f20e966061d91873074593fea73`. All nine payloads shared with the round-1 packet are also byte-identical, including v0.1, A2, the ruling notes and the original arithmetic script/output.

**Review method.** This is a repair and change review. I read v0.2 and its complete difference, checked the revised branches against A2 and the round-1 return, inspected the pinned source, and executed deterministic file/diff verification. The difference was applied forward and backward by an exact-position parser and by GNU patch with zero fuzz; GNU diff independently regenerated the supplied difference. Appendix B includes the exact text-verification program.

**Section 6.4 compliance:** no experiment generator was constructed, no key of any phase was instantiated, no lattice advance was executed, and no D1/D2/D3 estimate was made from a coupled lattice. No instrument module was built, imported for execution, or tested. I did not rerun the numerical arithmetic audit: its inputs and Appendix A calculation text are unchanged, and its round-1 verification remains the relevant evidence. Logical scenarios below are readings of the contract, not executions of a future implementation.

## 3. Disposition and answers to the five questions

**Contract F10 v0.2, draft 2 is freezable. No further contract repair is required by this review.** F10-C1 and F10-C2 are closed. The scope, horizon, source and commit clarifications carry the round-1 requests correctly. The full difference accounts for every changed line, and I find no alteration of an A2 scientific declaration or reversal of an item cleared in round 1.

| C2 §15.3 question | Disposition |
|---|---|
| **Q1. Do §§4.4–4.5 and the expected-outcomes paragraph close F10-C1?** | **SOUND — F10-C1 CLOSED.** Expected negative-test outcomes are fixture passes; required stochastic evidence retains its full pass requirements. |
| **Q2. Do the interruption provisions close F10-C2, and is refusal to start over an earlier journal sound?** | **SOUND — F10-C2 CLOSED.** Handled stops, abrupt termination, durable evidence, reporting-only finalization, unknown progress and supported Row 1 are coherently specified. The journal guard is accepted. |
| **Q3. Are the clarifications the ones requested?** | **SOUND.** R5, D1-arm adequacy, test routes, grid limits, horizons, imported-file hashing and the two commits are accepted as written. |
| **Q4. Does any change alter a declared or previously cleared item; is the difference complete?** | **SOUND.** The difference is complete and exact. Changes implement the disclosed repairs, operational clarifications, recorded rulings and document updates. |
| **Q5. Is v0.2 freezable?** | **YES.** L2 recommends ratification and freeze of the reviewed v0.2 bytes. |

This is technical clearance of the contract. Section 15.1 records Mike's acceptance of P1–P6 and the round-1 repairs; it leaves no proposal in this draft awaiting selection. The contract itself remains a draft until Mike ratifies and freezes it under §10.1. The subsequent module reviews, placements and run authorization remain the sequence already declared. This return is not an execution authorization. [C2 header, §§10.1–10.2, 15.1.]

## 4. Q1 — F10-C1 is closed

Round 1 identified a real conflict: the qualification rule required that nothing be unavailable or invalid, while mandatory fixtures F5 and F6 required precisely those outcomes. Version 0.2 repairs the rule at all the necessary points rather than relying on an implicit exception.

| Revised clause | Effect |
|---|---|
| **§4.4, qualified** | Every fixture must return its prescribed outcome, explicitly including F5's unavailable values and F6's refusal. Availability, validity, adequacy and band containment apply to all 78 stochastic intervals. |
| **§4.5, following the fixture table** | Returning the prescribed unavailable/refused outcomes is explicitly a fixture pass. The actual F5/F6 definitions are unchanged. |
| **§10.4, “Expected outcomes are not failures”** | Expected outcomes caught inside the harness are not apparatus failures and stop nothing. Wrong fixture behavior is disagreement; unexpected errors remain apparatus failures. |
| **§11.2, item 6** | The report displays those prescribed outcomes as passes. |

The gate, fixture requirements, runner behavior and report now agree. This closes F10-C1 without weakening invalid-input rejection or the stochastic qualification standard. [C2 §§4.4–4.5, 10.4, 11.2; LC §8, F10-C1; A2 §§3–4.]

### Branches implied by the repaired text

| Situation | Result required by v0.2 |
|---|---|
| F5 returns unavailable L16/D3 and the other five values; F6 refuses the shape mismatch | Both fixtures pass. |
| F5 returns a defined L16, or F6 accepts the mismatch | The prescribed outcome is not returned: deterministic disagreement, Row 2 cannot tell, and jobs 2–4 do not run. |
| The intended F6 rejection is caught by the harness | It is a pass, not an apparatus stop. |
| An unexpected exception escapes the prescribed handling | The apparatus-failure branch applies. |
| All fixtures pass and all 78 stochastic intervals are valid, adequate and contained | Qualification can be qualified. |
| A stochastic interval is inadequate but contained, with no other disagreement | It cannot qualify; the result remains unresolved. |
| An inadequate stochastic interval is disjoint from its band | Disagreement is recorded with the inadequacy flag retained. |

The last branch is now express in §4.4 and follows the round-1 reading. It does not claim valid Student coverage for a zero-SE interval or establish a conclusive null. F1/F2 remain legitimate deterministic zero-score cases; stochastic inadequacy does not silently turn them into failed fixtures. [C2 §§3.5, 4.4; LC §5, R4/R5 discussion.]

## 5. Q2 — F10-C2 is closed; the journal refusal is sound

The new clauses resolve each part of the original defect.

| Round-1 requirement | v0.2 provision | Disposition |
|---|---|---|
| Distinguish an ordinary stop from a process that no longer exists | §10.4 separates handled apparatus failure from power loss, restart or a killed process. Job 5 is promised only after handled stops. | Closed. |
| Retain durable evidence during execution | §10.3 requires job results written and closed before the next job, and stream-open/completion journal entries. M4 declares formats and durability mechanics. | Closed at contract level. |
| Provide reporting after abrupt termination without more science | §§10.2 and 10.4 provide a fixed reporting-only finalizer covered by the authorization. It creates no generator/key, advances no lattice, replays nothing and fills no missing measurement. | Closed. |
| Represent uncertain consumption honestly | §§10.4 and 11.1 record an opened, uncompleted stream as unknown, at most its declared total. An assumed count cannot be written as observed. | Closed. |
| Preserve a supported Row 1 disposition through later failures | §10.4 defines establishment and preserves a durably recorded value, including after Job 5 fails. Missing or invalid support is disclosed instead of presenting the value as valid. | Closed. |

One scientific process and a later reporting-only command are compatible: the latter consumes surviving evidence and does not continue the experiment. The attempted execution remains closed, and A2's fixed-budget/no-replacement rule remains in force. The specific finalizer clause also covers a failure of Job 5 itself; it does not require recursive rerunning of scientific jobs. [C2 §§1.7, 10.2–10.4, 11.1; A2 §6; LC §8, F10-C2.]

### Row 1 now has the required precedence

The revised text establishes Row 1 when Job 1 ends in disagreement or Job 2 completes. This gives the required results:

- A durably recorded deterministic disagreement survives a later report-writing exception.
- A completed, supported qualification result survives a later interruption in calibration or evaluation, while Row 2 is cannot tell.
- An interrupted stochastic panel is not promoted to a completed qualification result.
- If supporting evidence is missing or fails identity, the historical value cannot be presented as a valid current qualification claim. Support loss is reported, and Row 2 remains cannot tell.

Evidence validity and scientific disposition remain distinguishable; no fourth scientific outcome is introduced. Their exact record representation belongs to M4. [C2 §§5.6, 10.4–11.1.]

### Refusal to start over an existing attempt journal

**Accepted.** The added preflight refusal is a conservative guard against accidentally starting a closed attempt again. It neither selects seeds in response to results nor changes a sample count, threshold or scientific setting. The underlying one-attempt rule continues to apply regardless of record location; moving to another directory would not authorize another execution. [C2 §§1.7, 10.3, 15.1.]

The contract explicitly delegates journal layout and durability mechanics to M4. The following are consequences to verify in that module, **not additional repairs required before freeze**:

1. Create durable attempt/journal identity after successful preflight and before F1. F1–F6 precede the first phase-4 stream, so an early fixture failure or interruption must still leave the evidence that makes another start refuse. A header-only journal is compatible with the new text.
2. Make stream-open/intent evidence durable before stream work. An opening marker must not be reported as an observed exact draw count if interruption occurs before construction or completion.
3. Distinguish the phase-4 on/off execution instances that share a key without changing that key or adding the toggle to it.
4. Keep completed evidence and incomplete artifacts distinguishable, and implement reporting from surviving evidence without simulation recovery.

These implement §§6.1 and 10.3–10.4 as written. They require no new experiment, runtime extension or protected-key test before authorization.

## 6. Q3 — all requested clarifications are acceptable

### R5 and the explicit D1-arm choice

Section 3.5 now identifies the adequacy inputs precisely:

- Qualification: all six scored quantities in each of thirteen cases.
- Lattice application: ten matching quantities, D1 scores of each arm, and four D1 contrasts.
- Reported-only D2, D2a, lag components, D3 and their contrasts: absent variation is flagged and does not independently change Row 2.

This prevents secondary measures from becoming extra lattice gates and agrees with RN2 and §5.7. [C2 §§3.5, 5.7; RN2, “What the contract must hold fixed.”]

**I accept the explicit inclusion of D1 arm scores.** A2 already treated zero SE in a stochastic case as inadequate; v0.1 already referred to a case, arm or contrast; and round 1 asked that the treatment of D1 arm scores be stated explicitly. Section 17 row 8 discloses this as L1's choice and Q3 puts it directly under review. It is a conservative operational reading of the existing adequacy rule, not a concealed new endpoint. [A2 §3; C1 §3.5; LC §5; C2 §§3.5, 15.3 Q3, 17 row 8.]

Its consequence should be understood exactly: if one D1 arm has identical scores across its 24 pairs, its SE is zero and Row 2 cannot resolve even if a contrast involving that arm has nonzero SE. This is the adequacy rule now accepted. It is not a mathematical implication of the contrast interval alone. No gain, floor, case, lag, interval family, tolerance, replication count or stream changes with that choice.

### Module-test routes and coupled limits

The new §6.4 table and the revised M3 row agree: coupled mechanical checks remain at most 8×8 cells and 64 advances; the 32×32 advance comparison is **g=0 only**. Phase 0 covers development. Scoring uses fixtures/planted histories, outcome branches use constructed totals and intervals, and M4 replay tests use phase-0 streams. The later L2 check uses records rather than replaying the experiment. No protected key is authorized for a test by the new wording. [C2 §§6.4, 9, 10.5; LC §9.]

The canonical phase-4 on/off checks still occur in Job 1 with their original keys. The test routes do not replace those checks or alter the four-short-execution budget. [C2 §§4.6, 6.1, 7, 10.3.]

### Horizons

Section 11.1 now assigns counts through tick 5,120 to completed calibration/evaluation trajectories and through tick 64 to the recorder checks. An interrupted trajectory retains its surviving prefix, marked incomplete, with no filling of missing observations. This is the required correction. Packed observation histories remain required for qualification and evaluation; counts still suffice for recomputing occupancy-only calibration totals. [C2 §11.1; LC §§5, 10.]

### Imported files and the two commits

Section 12.1 now requires hashing each module file actually imported by the running interpreter. Section 10.2 distinguishes the last-placement source commit from the later commit containing authorization and correctly avoids requiring current HEAD to equal the earlier source commit. The source hashes, specification identity and environment checks still apply. These changes close the specific round-1 implementation-identity points without weakening source binding. [C2 §§10.2, 12.1; LC §6.]

### Signed differences and per-pair ranges

The new sentence in §3.3 correctly requires signed arithmetic and preserves legitimate per-pair estimates outside population covariance bounds. F4's D1=1/2 and D2=2,016 were already verified. This makes the implementation obligation explicit without altering the estimator or fixture. [C2 §3.3; LC §§6–7.]

## 7. Q4 — the full difference is exact; no declared scientific item changes

### Exact forward, reverse and regeneration checks

The supplied unified difference has **17 hunks, 110 added lines and 54 removed lines**. Version 0.1 has 506 lines; v0.2 has 562. The difference file has 335 lines, 40,370 bytes, and SHA-256 `cd59ac9e1e09cb75ce30d1e4b7d31b4d01c53859cd6d99672aec093df805af07`.

| Check actually performed | Result |
|---|---|
| Strict forward application to the supplied v0.1, matching every source/context line at its declared position | Exact v0.2 bytes; 59,336 bytes; SHA-256 `b544fe8d64aa2cca21b8f12f81156295f1459b41a420280cf3fd8ea8e3764f14`. |
| Strict reverse application to the supplied v0.2 | Exact v0.1 bytes; 49,527 bytes; SHA-256 `fd20800534e666da3619bc3e90da468908a5c905d7902fe2dd4d40e6f7739342`. |
| GNU patch forward and reverse on temporary copies, `--fuzz=0` | Both succeed; no offset or fuzz; both resulting files match exactly. |
| Fresh GNU `diff -u` with the supplied filename labels | All 40,370 bytes match the packet's difference exactly. |

These checks establish that the difference accounts for every changed line, including unchanged context and final line endings. They do not rely on §17's summary being an exhaustive mechanical ledger. The exact audit program and its identity are in Appendix B.

### Changed-line coverage and §17

| Diff hunk | Old range → new range | Change | §17 category |
|---:|---|---|---|
| 1 | 1–22 → 1–26 | Title/date/status, new revision summary, new tags, receipt introduction | 13–14 |
| 2 | 26–35 → 30–42 | LC identity and round-1 summary; remote-main recheck statement | 14 |
| 3 | 41–46 → 48–55 | L1's report of reproducing LC's audit | 14 |
| 4 | 107–113 → 116–122 | Signed differences and per-pair estimates outside population bounds | 12 |
| 5 | 124–130 → 133–139 | Explicit R5 qualification/lattice gate scope | 8 |
| 6 | 161–168 → 170–177 | Expected fixture outcomes and retained inadequacy flags in qualification status | 1 |
| 7 | 180–185 → 189–196 | Explicit F5/F6 successful expected outcomes | 1 |
| 8 | 264–270 → 275–281 | P6 tag recorded as ruled | 13 |
| 9 | 273–285 → 284–310 | Module-test routes and replay limits; P1 tag | 9, 13 |
| 10 | 290–300 → 315–325 | P2 storage choice and P1/P3 ruled tags | 13 |
| 11 | 302–311 → 327–336 | M3 limits, M4 journal/finalization, per-module boundary declaration | 4–5, 9 |
| 12 | 317–323 → 342–348 | Authorization covers reporting finalization; source vs authorization commit | 5, 11, 13 |
| 13 | 330–362 → 355–396 | Durable evidence, stop classes, expected outcomes, Row1 preservation, finalization, replay ban, completion/stream/horizon records | 2–7, 9–10, 13 |
| 14 | 367–373 → 401–407 | Final report identifies F5/F6 outcomes as passes | 1 |
| 15 | 376–382 → 410–416 | Hash the actually imported module files | 11 |
| 16 | 416–456 → 450–512 | Recorded rulings, round-2 questions, change list, Appendix assurance | 13–14, editorial assurance |
| 17 | 503–506 → 559–562 | Closing draft/date update | Editorial version update |

The §17 categories account for the substantive edits: fixture handling, interruption/reporting, adequacy scope, permitted test routes, evidence horizons, imported-source identity, signed arithmetic and the recorded proposal decisions. The remaining changes are document identity, review history, round-2 questions, the unchanged-arithmetic annotation and the closing draft/date line. These editorial changes are present in the verified full difference; none conceals a scientific setting change.

### What is demonstrably unchanged

The following whole sections are byte-identical between v0.1 and v0.2: **§§1, 2, 5, 7, 13, 14 and 16**. Thus the claim grammar and one-attempt rule, estimands, complete lattice application, budget, trace table, notation rows and excluded claims remain unchanged.

Direct subsection comparisons also establish byte identity of **§§3.1, 3.2, 3.4; §§4.1, 4.2, 4.3, 4.6, 4.7; and §§6.1, 6.2, 6.3**, as well as the fixture-definition table. Consequently the replica estimator, critical values, planted cases/laws/tolerances, recorder-check definition, precision caveats, stream mapping and consumption rules have not changed.

The Appendix A calculation body, from the `f10_contract_arith_d1.py` introduction through A.6 and before the closing draft line, is byte-identical:

- **Bytes:** 3,632.
- **SHA-256:** `9368ff02fec130623f6831adb142776e9d122b3ac348f1a3f74d8075a131dbf9`.

The only surrounding Appendix changes are the new statement that it is unchanged and the closing draft/date update. The original arithmetic script and output are also unchanged. I therefore carry forward the round-1 numerical disposition rather than claim a fresh numerical execution. The limits stated in that disposition, including which carried forecasts were not independently recomputed, also remain unchanged. [LC §7; C2 Appendix A; exact difference audit.]

### Two disclosed operational additions

The explicit D1-arm adequacy choice is accepted for the reasons under Q3. The earlier-journal refusal is accepted for the reasons under Q2. Both are visible in the new clauses, called out in §17, and put directly to L2 in §15.3. Neither changes the experimental panel, budget, stream identity or primary scientific question.

P1–P6 move from proposals to recorded accepted decisions under §15.1. The implementation of those decisions matches the recommendations given in round 1; P5 still stops before calibration/evaluation when qualification is not produced. This review accepts that supplied governance record as the contract's account; it does not claim to have independently observed the separate L1 chat. The ratification/freezing step remains expressly separate. [C2 §§10.1, 10.4, 15.1; LC §§8, 10.]

## 8. Q5 — v0.2 is freezable

**Yes.** Both required round-1 defects are closed, the associated clarifications are correct, and the exact difference contains no unaccounted scientific change. I require no v0.3 or further contract repair on the matters reviewed here.

The contract identity cleared by this return is:

| Object | Identity |
|---|---|
| Contract | `FLIGHT_10_CONTRACT_v0_2.md` |
| Status reviewed | v0.2, DRAFT 2, 10 December 2026 |
| Bytes | **59,336** |
| SHA-256 | `b544fe8d64aa2cca21b8f12f81156295f1459b41a420280cf3fd8ea8e3764f14` |
| Source pin | `d8b6f4cc1b02a48cf6cfbdcfedce79bf8e904945` |

**Required contract repairs remaining: none.**

M4's eventual review must establish that its concrete journal, preflight and finalizer implement the obligations already described above. Those later implementation gates are part of the accepted contract; they are not conditions requiring another draft now. Mike may proceed to ratification and freeze. Module construction and execution then follow §10.1 in their stated order.

## Appendix B — exact difference audit evidence

This source is the exact deterministic verification program used in this round. It reads the packet and original round-1 files, writes reconstructed copies only into the scratch audit folder, and uses GNU diff/patch for independent text checks. It executes no experiment code. The paths identify this review's execution environment and can be adjusted for reproduction elsewhere.

| Audit artifact | Bytes | SHA-256 |
|---|---:|---|
| `verify_diff.py` | 8,157 | `0af4a0970f9dcee263206cc1b0a0b0658d5b275a22277feda6a118448eba930d` |
| `diff_audit_results.json` | 5,757 | `cd91b59659aba099e64adeeb71119cbf863dc68863ca1f7d74bb9197cac854b1` |

The JSON's patch-output paths are environment-specific. The contract/difference hashes, hunk counts, exact comparisons and unchanged-section checks are the evidence relevant to this review.

```python
"""Exact text/identity audit for F10 v0.1 -> v0.2. No experiment code is run."""
from pathlib import Path
from hashlib import sha256
import difflib
import json
import re
import subprocess

ROOT = Path('/workspace/scratch/86e18f15953e')
PACKET = ROOT / 'f10_contract_round2_packet'
OUT = ROOT / 'f10_round2_diff_audit'
OUT.mkdir(exist_ok=True)
OLD = PACKET / 'FLIGHT_10_CONTRACT_v0_1.md'
NEW = PACKET / 'FLIGHT_10_CONTRACT_v0_2.md'
DIFF = PACKET / 'FLIGHT_10_CONTRACT_v0_1_to_v0_2.diff'

def identity(data):
    return {'bytes': len(data), 'sha256': sha256(data).hexdigest()}

old_b, new_b, diff_b = OLD.read_bytes(), NEW.read_bytes(), DIFF.read_bytes()
old, new, diff = (b.decode('utf-8') for b in (old_b, new_b, diff_b))
diff_lines = diff.splitlines(keepends=True)
assert diff_lines[:2] == ['--- FLIGHT_10_CONTRACT_v0_1.md\n', '+++ FLIGHT_10_CONTRACT_v0_2.md\n']
header_re = re.compile(r'^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@\n$')
hunks = []
index = 2
while index < len(diff_lines):
    match = header_re.fullmatch(diff_lines[index])
    assert match, (index, diff_lines[index])
    old_start, old_count, new_start, new_count = match.groups()
    index += 1
    body = []
    while index < len(diff_lines) and not diff_lines[index].startswith('@@ '):
        line = diff_lines[index]
        assert line[0] in ' +-'
        body.append(line)
        index += 1
    hunk = {'old_start': int(old_start), 'old_count': int(old_count or 1),
            'new_start': int(new_start), 'new_count': int(new_count or 1),
            'lines': body}
    assert sum(line[0] in ' -' for line in body) == hunk['old_count']
    assert sum(line[0] in ' +' for line in body) == hunk['new_count']
    hunks.append(hunk)

def exact_apply(source, reverse=False):
    lines = source.splitlines(keepends=True)
    cursor = 0
    output = []
    for h in hunks:
        prefix = 'new' if reverse else 'old'
        output_prefix = 'old' if reverse else 'new'
        start = h[prefix + '_start'] - 1
        assert start >= cursor
        output.extend(lines[cursor:start])
        cursor = start
        assert len(output) == h[output_prefix + '_start'] - 1
        consumed = produced = 0
        for diff_line in h['lines']:
            kind, value = diff_line[0], diff_line[1:]
            if reverse and kind in '+-':
                kind = '-' if kind == '+' else '+'
            if kind in ' -':
                assert cursor < len(lines)
                assert lines[cursor] == value, (cursor, lines[cursor], value)
                cursor += 1
                consumed += 1
            if kind in ' +':
                output.append(value)
                produced += 1
        assert consumed == h[prefix + '_count']
        assert produced == h[output_prefix + '_count']
    output.extend(lines[cursor:])
    return ''.join(output).encode('utf-8')

forward = exact_apply(old)
reverse = exact_apply(new, reverse=True)
assert forward == new_b
assert reverse == old_b
(OUT / 'forward_reconstructed_v0_2.md').write_bytes(forward)
(OUT / 'reverse_reconstructed_v0_1.md').write_bytes(reverse)
difflib_generated = ''.join(difflib.unified_diff(old.splitlines(keepends=True),
                                         new.splitlines(keepends=True),
                                         fromfile=OLD.name, tofile=NEW.name)).encode()
(OUT / 'difflib_regenerated.diff').write_bytes(difflib_generated)
# Unified patches need not align duplicate/context lines in the same way.
# GNU diff reproduces the packet's chosen alignment exactly.
diff_run = subprocess.run(['diff', '-u', '--label', OLD.name, '--label', NEW.name,
                           str(OLD), str(NEW)], capture_output=True)
assert diff_run.returncode == 1
regenerated = diff_run.stdout
(OUT / 'gnu_regenerated.diff').write_bytes(regenerated)
assert regenerated == diff_b

# GNU patch is a separate implementation. It touches temporary copies only.
patch_runs = []
for is_reverse, baseline, expected, name in [(False, old_b, new_b, 'gnu_forward.md'),
                                            (True, new_b, old_b, 'gnu_reverse.md')]:
    dest = OUT / name
    dest.write_bytes(baseline)
    args = ['patch', '--batch', '--fuzz=0', '--no-backup-if-mismatch',
            '--reverse' if is_reverse else '--forward', str(dest), str(DIFF)]
    run = subprocess.run(args, capture_output=True, text=True)
    assert run.returncode == 0, (args, run.stdout, run.stderr)
    assert 'offset' not in (run.stdout + run.stderr).lower()
    assert 'fuzz' not in (run.stdout + run.stderr).lower()
    assert dest.read_bytes() == expected
    patch_runs.append({'reverse': is_reverse, 'returncode': run.returncode,
                       'stdout': run.stdout, 'stderr': run.stderr,
                       'result': identity(dest.read_bytes()), 'offsets_or_fuzz': False})

def section(text, number):
    start = re.search(r'^## ' + re.escape(str(number)) + r'\. ', text, re.M).start()
    following = re.search(r'^## ', text[start + 1:], re.M)
    end = len(text) if following is None else start + 1 + following.start()
    return text[start:end]

unchanged_sections = []
for n in range(17):
    if section(old, n) == section(new, n):
        unchanged_sections.append(n)

def subsection(text, number):
    start = re.search(r'^\*\*' + re.escape(number) + r' ', text, re.M).start()
    following = re.search(r'^(?:\*\*\d+\.\d+ |## )', text[start + 1:], re.M)
    end = len(text) if following is None else start + 1 + following.start()
    return text[start:end]

unchanged_subsections = []
for number in ['3.1', '3.2', '3.4', '4.1', '4.2', '4.3', '4.6', '4.7', '6.1', '6.2', '6.3']:
    assert subsection(old, number) == subsection(new, number)
    unchanged_subsections.append(number)
fixture_table_re = re.compile(r'^\| Fixture \| Histories \| Required \|\n.*?(?=\n\n)', re.M | re.S)
assert fixture_table_re.search(old).group() == fixture_table_re.search(new).group()

old_appendix = old[old.index('From `f10_contract_arith_d1.py`', old.index('## Appendix A')):old.rindex('*Draft 1 by L1')]
new_appendix = new[new.index('From `f10_contract_arith_d1.py`', new.index('## Appendix A')):new.rindex('*Draft 2 by L1')]
assert old_appendix == new_appendix

prior_packet = ROOT / 'f10_contract_packet'
shared = []
for p in sorted(PACKET.iterdir()):
    previous = prior_packet / p.name
    if previous.exists() and p.name not in {'PACKET_MANIFEST.txt', 'receipt_computed.json'}:
        same = p.read_bytes() == previous.read_bytes()
        assert same
        shared.append({'name': p.name, 'byte_equal': same, **identity(p.read_bytes())})

review = PACKET / 'L2_F10_CONTRACT_v0_1_DRAFT1_REVIEW_2026-12-10.md'
original_review = ROOT / review.name
assert review.read_bytes() == original_review.read_bytes()

result = {
    'method': 'Strict exact-position unified patch application forward/reverse; independent GNU patch with fuzz=0; GNU diff exact regeneration; no RNG, no keys, no lattice or experiment code.',
    'old': identity(old_b), 'new': identity(new_b), 'diff': identity(diff_b),
    'line_counts': {'v0_1': len(old.splitlines()), 'v0_2': len(new.splitlines()), 'diff': len(diff_lines)},
    'hunk_count': len(hunks),
    'added_lines': sum(line.startswith('+') for h in hunks for line in h['lines']),
    'removed_lines': sum(line.startswith('-') for h in hunks for line in h['lines']),
    'forward_exact': forward == new_b, 'reverse_exact': reverse == old_b,
    'regenerated_gnu_diff_exact': regenerated == diff_b,
    'difflib_alternative_alignment_is_byte_equal': difflib_generated == diff_b,
    'gnu_patch_runs': patch_runs,
    'unchanged_whole_sections': unchanged_sections,
    'explicitly_checked_unchanged_subsections': unchanged_subsections,
    'fixture_definition_table_byte_equal': True,
    'appendix_from_script_intro_through_A6_byte_equal': True,
    'unchanged_appendix_body': identity(old_appendix.encode()),
    'unchanged_common_payloads': shared,
    'round1_review_equal_to_returned_original': True,
    'hunks': [{k:v for k,v in h.items() if k != 'lines'} for h in hunks]
}
(OUT / 'diff_audit_results.json').write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps(result, indent=2))
```

## Final disposition

F10-C1 closed. F10-C2 closed. All five round-2 questions are answered favorably. Contract F10 v0.2 is freezable, with no required contract repair remaining.

FINAL VERDICT: SOUND
