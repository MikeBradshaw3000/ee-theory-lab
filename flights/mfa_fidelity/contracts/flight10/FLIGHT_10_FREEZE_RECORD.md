# Flight 10 — Freeze Record (Contract F10 v0.2)

**Ratified by:** Mike, 2026-12-10: "ratify. I would like to go to Gemini for their opinion. How would you like to proceed." After Gemini's audit and L1's triage he ruled the same day, "1", the first of two numbered choices L1 put to him: freeze v0.2 unchanged (§2). **Drafted by:** L1, the same day, on that ruling. **Effective:** on the commit that places this file, whose message names the contract FROZEN. The contract README in this directory cites this record.

## 1. The frozen object

| Item | Identity |
|---|---|
| `FLIGHT_10_CONTRACT_v0_2.md` — **the frozen contract** | SHA-256 `b544fe8d64aa2cca21b8f12f81156295f1459b41a420280cf3fd8ea8e3764f14`, 59,336 bytes, blob `c0ebf8d52634698183506a1519e308c356765ba0` |
| Committed at | `d9e3f951d051d6c95fefcd64cc878c1c1f771222` (`main` when this record was written; fresh clone) |
| `arith_v0_1/f10_contract_arith_d1.py` and its output — the arithmetic the contract's numbers were written from | identities in the contract's §0 |

The text is frozen as committed, tags included. Its header reads "v0.2, DRAFT 2" and "Not ratified and not frozen", and its last line reads "Not ratified". Those lines describe the text as L2 reviewed it and as Mike ratified it; this record is what freezes it. Contract F9 v0.7 was frozen the same way, under a DRAFT header.

**Letters frozen with the text. They change nothing.** Gemini's audit and L1's own scan found letters that carry two meanings or were not in the notation table: `c` in §4.1, written for the mixture covariance θ·p(1 − p), which is L1's slip against the contract's own reading R11; `m` (the mean of the 24 pair scores in §3.4; the lattice row in §§4.2 and 4.5); `θ` (the mixture probability of planted cases 5 to 8; Contract F9's θ is its occupancy threshold); `u` (the cost-complement base in §5.1, as Contract F9 writes it; the placed step's array of uniform draws in §12.1); `q` and `δ` (not in the table before this freeze); `E`, `t` and `s` (each used with two meanings in §§2 to 3.4); and `h` (the half-width in §3.4, a letter the table's Flight 8 row uses for a hazard term). No number, tolerance, planted answer, fixture answer, budget, stream key, stopping rule or outcome rule depends on any of them. Mike ruled on 2026-12-10 that the text is frozen unchanged. Notation table v1.3, placed with this record, carries the contract's §14 rows and a note on each of these letters (§6).

## 2. Review chain the freeze rests on

- **Design.** Mike's direction of 8 December (`28c609bf99c086d6`); his ruling notes of 8 and 9 December (`69cc0c45d17392e4`, `f8db4cdfe5be9814`); Part A draft 2, the measurement declaration and design he accepted (`dabd38ea389d809e`); and L2's two consultation returns (`8b8a8f6786071f49`, `6571b7702c57ac24`). All are under `flights/mfa_fidelity/design/flight10/`. Part B draft 2, the Q allocation prospectus (`d67dace7dd93d677`), and L2's short round on it (`40e605aedddfcf8d`) are filed there too: accepted by Mike and **held**. The two draft 1 documents and the consultation requests are named by these documents and are not in the repository; L1 does not hold their bytes.
- **L2 (adversarial contract review), two rounds, 9 and 10 December.** Round 1 on v0.1 (`fd20800534e666da`): `FINAL VERDICT: NOT SOUND`, not freezable as submitted. L2 found the declared items of Part A draft 2 preserved, recomputed Appendix A independently with no correction, required two operational repairs (F10-C1, expected fixture outcomes against the failure rules; F10-C2, interruption, retained evidence and finalization) and asked for scope clarifications (`L2_F10_CONTRACT_v0_1_DRAFT1_REVIEW_2026-12-10_RECEIVED.md`, `47fd27d53c8e134a`). **Round 2 on v0.2: `FINAL VERDICT: SOUND`. "Contract F10 v0.2, draft 2 is freezable. No further contract repair is required by this review."** (`L2_F10_CONTRACT_v0_2_DRAFT2_REVIEW_2026-12-10_RECEIVED.md`, `623552105c39e9b1`). L2's clearance is of the contract as a declaration. Its round-1 return states that it is a contract review and arithmetic audit, not a qualification result. L2 reviewed both drafts from zip packets (`04e47bd8964f9e66`, `2e7e241fcde809b3`) before anything was committed. The packets are not in the repository. Each return cites its packet and the contract bytes it reviewed, and those bytes are the committed files (checked by program).
- **Gemini (read-only audit, commission v3).** Invoked at Mike's word on 10 December, after his ratification and before this freeze. A focused run on one bundle of 15 files (`c5ce14e2d15ef3dc`, 335,098 bytes; pinned `d8b6f4c`), seven of them the Flight 10 files not yet committed, a disclosed departure. The seven carry the same blob ids as the committed files (checked by program). Gemini reported five findings, all on notation and all rated minor by Gemini, and no conflict under its quarantine, citation, cross-document or dangling-reference targets. Its theory-tier target was not executed: the Overview was not in the bundle. L1's triage located all 18 quotations in source and added four letters of the same kind from its own scan. Mike ruled: freeze v0.2 unchanged. Return and triage are under `protocols/audit/`: `GEMINI_F10_CONTRACT_V0_2_AUDIT_2026-12-10_RECEIVED.txt` (`b553b2149edb886d`) and `GEMINI_F10_CONTRACT_V0_2_AUDIT_TRIAGE_2026-12-10.md` (`07d5cbcc3fb156bc`).
- **Mike's rulings of record carried into the contract** (its tags and §15.1). 9 December, the ruling note: Part A draft 2 accepted and the contract directed; Part B accepted and held; the description "mostly floor-driven" withdrawn. 10 December: "Accept all" on L2's round-1 repairs and clarifications, and "Accept all six" on the additions P1 to P6. 10 December: this ratification, and "1" after the audit.

## 3. What the ratification covers

The whole text. No value in the contract is marked PROPOSED. The six additions P1 to P6 (locations and names, retained histories outside the repository, four modules, one authorization, the stop after a qualification not produced, phase 0 and the pre-run boundary) were ruled on 10 December before ratification and are tagged in the text. L1's readings R1 to R11, with L2's round-1 dispositions (§15.2), are part of the frozen text. The declared items are those of Part A draft 2. The contract states that where it and Part A draft 2 differ on a declared item, the difference is a defect of the contract and Part A draft 2 stands until Mike rules.

## 4. Derived values at this freeze

None is fixed here. Appendix A's numbers are container values (Python 3.13.18, numpy 2.5.3, scipy 1.18.1). By the contract's §5.2 the expressions govern and the canonical machine's float64 values are of record. The three critical values of §3.4 are literals of the text and are frozen with it.

## 5. What this freeze does not do

It authorizes no build and no run. By the contract's §10.1, modules M1 to M4 are built and placed one at a time, each after L2 returns SOUND on its bytes, and the run needs Mike's one authorization after all four are placed. L1 starts module M1 at Mike's word. No instrument code exists under this contract. L1 has executed no lattice step, drawn no random number and instantiated no stream key of phases 1 to 4. No Flight 9 qualification and no Flight 9 result is inherited (§12). Part B stays held: it authorizes no contract, no implementation and no run, and nothing is built for it.

The frozen text is never edited. A change is a new versioned contract under a new review.

Still held and not authorized, as the Flight 9 close record lists them: Gemini commission v3.1; the third-order lattice-versus-ODE comparison; onset continuity; the PD7-versus-floor correspondence.

**Carried to the build of module M4, from L2's round 2. These are not conditions on this freeze.** L2 named four things to verify in M4's journal and finalizer: a durable identity for the attempt is written after a successful preflight and before fixture F1; evidence that a stream was opened is durable before any work on that stream, and an opening marker is never reported as an observed draw count; the two phase-4 executions that share a key are told apart without changing the key; completed evidence and incomplete files stay distinguishable, and the report is written from surviving evidence with nothing simulated again.

## 6. Notation

The contract's §14 lists seven rows to append. They are §2c of `flights/mfa_fidelity/rulings/NOTATION_SCOPE_RULING_v1_3.md` (`350cf184a9daba61`), placed with this record and ratified by the same commit, as at the Flight 8 freeze. Each row's Object, O, C and Nature entries are the contract's, word for word (checked by program). The S column and the paragraph on letters are L1's and are ratified with v1.3. v1.2 is retained beside it.

## 7. Lessons bound at this freeze (added to the record's running list)

- When a draft renames letters for a stated reason, every remaining use of those letters is searched for before review. v0.1 renamed Part A draft 2's r and c in §4.2 and kept its c one section earlier. Two L2 rounds and L1's own checks passed over it; Gemini found it.
- A contract's notation rows are written from a search of the whole text for letters, those carried from the design document included. §14 was written from the list of measurement names.
- A triage runs its own scan for the kind of finding an audit reports and does not rest on the audit's list. L1's scan found four letters of the same kind that the audit did not report. The committed triage record calls this a lesson of 2026-11-03; the lesson bound that day is worded for identifiers checked against code, and the general form is bound here.
- A placement is made by a route that can be replayed where the kit is built. The contract-stage kit was a patch applied by git, replayed in clones under the canonical machine's line-ending setting, with the resulting tree stated to Mike before he ran it.

*Written by L1 2026-12-10 on Mike's ruling of that day. Mike rules.*
