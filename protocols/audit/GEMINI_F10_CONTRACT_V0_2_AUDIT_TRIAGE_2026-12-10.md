# Triage — Gemini audit of Contract F10 v0.2 (pre-freeze, focused run), 2026-12-10

**Audit.** Commission v3, at Mike's word of 2026-12-10 ("ratify. I would like to go to Gemini for their opinion."), after his ratification of v0.2 and before freeze. Bundle `gemini_F10_contract_v0_2_focused_d8b6f4c_2026-12-10.txt` (sha256 `c5ce14e2d15ef3dc461cc146d0610995b485f63d1f2c6605f23903d47d47c7ab`, 335,098 bytes, 15 files; pinned `d8b6f4cc1b02a48cf6cfbdcfedce79bf8e904945`). Two disclosed departures from the commission: a focused selection in place of the whole of Tier 1, and seven Flight 10 files not yet committed, delivered at their ruled paths with computed blob ids (precedent: the audit of 2026-11-03). Receipt: 15 delimiters against 15 declared; Gemini's receipt list compared mechanically with the bundle's own list, same 15 paths in the same order.

**Return.** Uploaded by Mike as `attachment.txt` and filed beside this triage as `GEMINI_F10_CONTRACT_V0_2_AUDIT_2026-12-10_RECEIVED.txt` with LF line ends: sha256 `b553b2149edb886d1498e29a9b390b09fac402f35c7ba156bae280238ffd7a8b`, 13,784 bytes, the identity of record. As received it had CRLF line ends (sha256 `b1ec53f225e9971c6cd91de1ec06d2b9a3683f3c0a6147a80ed04b7eb98dbc95`, 13,951 bytes, 167 CR); the two differ in line ends only. It carries the commission's §5 header (repository, branch, audited commit, 15 received / 15 declared).

**Triage by L1** against the contract bytes (`FLIGHT_10_CONTRACT_v0_2.md`, sha256 `b544fe8d64aa2cca21b8f12f81156295f1459b41a420280cf3fd8ea8e3764f14`, 59,336 bytes, blob `c0ebf8d52634698183506a1519e308c356765ba0`) and a fresh clone at the pin (remote main rechecked 2026-12-10, unchanged). Method: every quotation located mechanically in the file it is attributed to, after removing markdown emphasis marks and normalizing spaces. **18 of 18 located.** Every identifier Gemini names was checked in source.

## Findings

Gemini reports five, all under Target 2 (notation), all rated minor by Gemini.

| # | Gemini finding | L1 verification | L1 assessment |
|---|---|---|---|
| 1 | `m` is both the mean of the 24 pair scores (§3.4) and the lattice row (§§4.2, 4.5); the table already holds F8's and F9's `m`; `m` is not in §14 | Holds. 6 uses as the mean (§3.4), 7 as the row index (§§4.2, 4.5). Each is defined where it is used and the two never meet in one expression. `NOTATION_SCOPE_RULING_v1_2.md` carries both earlier meanings and the note "Two letters to read with care" | **Letter collision. No computed quantity affected.** Uncovered until the table append |
| 2 | §4.1 writes `c = θ·p(1 − p)`, against base `c` and against §4.2's own reason for renaming | Holds, and it is L1's slip. §4.1 keeps A2's letter (A2 writes `c=\theta p(1-p)`, l. 97) in one sentence, 3 uses, while reading R11 in §4.2 says this contract avoids `r` and `c`. The governing expression θ·p(1 − p) is unchanged by the letter; rows 5 to 8 of the §4.1 table give the exact values | **A slip against the contract's own text. No computed quantity affected.** |
| 3 | `θ` is F10's mixture probability and F9's occupancy threshold; not in §14 | Holds. 7 uses, all in §§4.1 and 4.2, planted cases 5 to 8 only. No Flight 9 threshold is used anywhere in Contract F10 | **Letter collision across two contracts**, of the kind the table's care note exists for. Uncovered until the table append |
| 4 | Bare `u` is the cost-complement base (§5.1) and the uniform draw (§12.1) | Quotations hold; the assessment differs. (a) "v = u = r = 1" is the standing contract form: frozen Contract F9 v0.7 writes "v = u = r = 0.8" (l. 139). (b) The `u` of §12.1 is the placed function's own argument name, `def step(x: np.ndarray, u: np.ndarray, *, …)` in `f9/dynamics.py`, which Contract F10 imports unchanged and cannot rename | **No defect in the contract.** A care note in the table would cover it |
| 5 | `q` is not in the table or §14; the §14 rows, `δ` among them, are not yet appended, and S already uses `δ` | Holds as a statement of what is pending. `q` is defined at §5.2 and is `q_deact` in `f9/config.py` (present). Appending the §14 rows at freeze is the design (rule 1.5); the `δ` row does not mention the S meaning | **Not a defect; work the freeze already requires.** `q` and the S meaning of `δ` should be added to the append |

**L1's own scan of the same class** (lesson of 2026-11-03: a triage does not rest on the audit's list). Four more letters carry two meanings inside v0.2 and are in none of the five findings:

- `E`: the set of neighbour pairs (|E| = 4N) and the expectation E[·] (§§2, 3.1). A2 writes the expectation as a blackboard E; the contract's plain text writes both as E.
- `t`: the tick, and the Student critical value in "m ± t·s/√24" (§3.4).
- `s`: the second time argument in C_ij(t, s) (§2), and the sample standard deviation (§3.4).
- `h`: the half-width (§3.4); the table's Flight 8 hazard is written h + g·λ·d.

Same kind and same assessment: each takes its meaning from the section that uses it, and no number depends on the letter.

**Other statements checked.** `F9_MU = 0.2` in `f9/config.py`: present. `Psi_local` in root `dynamics.py`: present. "Gate-R" in root `dynamics.py`: two comment lines (78, 203), naming uses as Gemini states. Target 1 unexecuted, as disclosed (the Overview was not delivered). Targets 3 to 6: no conflict reported; not re-run by L1 beyond the checks above.

**Classification.** Gemini classes findings 1 to 4 as "mechanical defect". That is its proposal. L1's reading: one slip against the contract's own text (2), one that conforms to frozen precedent (4), and uncovered letters awaiting the table append (1, 3, 5, and L1's four).

## What is not touched

No declared item of Part A draft 2, no tolerance, no planted answer, no fixture answer, no budget, no stream key, no stopping rule and no outcome rule depends on any of these letters. Nothing has been built or run.

## The two choices put to Mike

**A. Freeze v0.2 unchanged.** The ratified bytes are frozen as they stand. The freeze record states that these letters are frozen with the text and change nothing (precedent: Flight 9 freeze record, "One editorial slip is frozen with the text and changes nothing"). The notation table's next version appends the §14 rows and a care note for `m`, `c` in §4.1, `θ`, `u`, `q`, `δ`, `E`, `t`, `s` and `h` (precedent: v1.2 placed the care note for Flight 9's `m` and `ε` in the table, not in the contract). No new round with L2 on the contract.

**B. A notation-only v0.3.** About ten lines change: §4.1 loses the letter `c`; §3.4 takes other letters for the mean, the critical value, the standard deviation and the half-width; the expectation is written apart from the pair set; §14 gains rows for `θ` and `q` and a line on `δ`. L2 checks that the difference is notation only; Mike ratifies the new bytes; Gemini's audit then stands for v0.2 plus a listed difference.

**L1 recommends A.** Each letter takes its meaning from the section that uses it, nothing computed is touched, the table and its care notes are the program's instrument for exactly this, and v0.2 is the text L2 found sound and Mike ratified. B is clean and small, but it reopens ratified bytes and costs a round for letters alone. Against A, stated plainly: finding 2 is L1's own slip, and under A it stays in the frozen text, noted.

## Outcome

**Mike ruled on 2026-12-10 (15:48 EST): A, freeze v0.2 unchanged.** His word was "1", answering the two numbered choices L1 put to him in chat, of which the first was A. No change to the contract arises from this audit. The letters listed above are to be noted in the freeze record. The §14 rows and a care note for those letters go to the notation table's next version, which is Mike's to ratify. Finding 2 stays in the frozen text as L1's slip, noted.

Draft 1 of this triage (sha256 `a85aa7b4372770faa62c9a18582db831fcf16874cb14e1fb2a599023d87c04b8`, 7,531 bytes) put the same verification and the same two choices to Mike. This record is that text with the return's identity of record and his ruling entered.

*L1, 2026-12-10.*
