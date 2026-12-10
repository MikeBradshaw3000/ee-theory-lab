# Contract F10 (Flight 10, the indicator test) — **FROZEN at v0.2**

**Frozen:** `FLIGHT_10_CONTRACT_v0_2.md`, SHA-256 `b544fe8d64aa2cca21b8f12f81156295f1459b41a420280cf3fd8ea8e3764f14`, by Mike's ratification of 2026-12-10 recorded in `FLIGHT_10_FREEZE_RECORD.md` (this directory) and in the freeze commit's message. L2's freezability word: `L2_F10_CONTRACT_v0_2_DRAFT2_REVIEW_2026-12-10_RECEIVED.md`. Gemini's pre-freeze audit: run on 2026-12-10 at Mike's word; its return and L1's triage are `protocols/audit/GEMINI_F10_CONTRACT_V0_2_AUDIT_2026-12-10_RECEIVED.txt` and `protocols/audit/GEMINI_F10_CONTRACT_V0_2_AUDIT_TRIAGE_2026-12-10.md`.

**`FLIGHT_10_CONTRACT_v0_1.md` is a superseded draft, retained as history.** Nothing in a draft binds. `FLIGHT_10_CONTRACT_v0_1_to_v0_2.diff` is the full difference between the two. The frozen text is never edited: a change is a new versioned contract under a new review. The frozen file's own header still reads "DRAFT 2" and "Not ratified and not frozen"; the freeze record governs.

Review chain, in order: design record `flights/mfa_fidelity/design/flight10/` (Mike's direction and ruling notes, Part A draft 2, L2's consultation returns; Part B draft 2 and L2's short round on it, held) → contract v0.1 → L2 round 1 (NOT SOUND) → Mike's rulings of 10 December → contract v0.2 → L2 round 2 (SOUND, freezable) → Mike's ratification → Gemini's audit and L1's triage → freeze record → this README. The arithmetic behind the contract is in `arith_v0_1/`.

The contract's §14 notation rows are §2c of `flights/mfa_fidelity/rulings/NOTATION_SCOPE_RULING_v1_3.md`, placed with the freeze.

Next after the freeze (contract §10.1): modules M1 to M4 of `instrument/mfa_instrument/f10/`, built one at a time, each reviewed by L2 before Mike places it → the canonical test log of the whole F10 suite → Mike's one authorization → the run of record. The freeze authorizes none of them. Part B, the Q allocation prospectus, is held and nothing is built for it.
