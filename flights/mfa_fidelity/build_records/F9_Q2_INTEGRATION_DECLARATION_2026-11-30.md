# Flight 9 qualification — Q2 integration declaration: how the evaluator receives a §6.2 sample

**Date:** 2026-11-30. **From:** L1. **For:** Mike's decision; L2's review with the Q1 round-2 packet.
**Status:** a declaration of the obligation and of the candidate ways to meet it; **revision 2**, after L2's Q1 round-2 review (§7), which accepted the obligation as stated and bounded two of this document's statements. **Nothing here is implemented, and no placed byte is changed by the Q1 repair.** Required by the Q1 repair charge, round 2, §4 (approved by Mike 2026-11-30), following L2's Q1 round-1 review §3.3.
**Pin:** `ee-theory-lab` `main` at `85f78e00f47b44f9c59e3b3e29bf44e17f67e4a4`. Line numbers below are of the placed files at that pin.

## 1. The obligation

A level case of §6.2 is 40 seed maps X_s = clip(μ⁰ + σ·Z_s, 0, 1) (contract line 312): continuous occupancies in [0, 1]. Its truth is certified on the clipped population mean of that same law (line 313; §6.0).

**The evaluator must receive the same declared sample object whose population truth is certified:** the float64 (40, 100, 100) array of the X_s as generated, unrounded. No qualification-only substitute stands in for it, and no procedure other than the one that will score the flight is qualified in its place.

Under the charge's constraints the sample law is not altered and nothing on this path rounds, binomializes or otherwise converts the sample to counts.

## 2. What is placed today (measured at the pin)

`mfa_instrument/f9/evaluator.py`, SHA-256 `ddfa49b11955de42d5b6638d892af4c75756ff6b1b5f35ea0884c4de7b2a07a1`, declaration digest `79e93ccade624ec473c7c60225183458e0ed168e13c4e23fb7dbaa6ed2d2fef7`:

| Function | Lines | What it does with the seed maps |
|---|---|---|
| `check_counts` | 128–135 | refuses anything but an integer (40, L, L) array in [0, 1000] |
| `occupied_region` | 162–166 | steps 1 and 2 on integers: `tensordot(weights, counts)`, the 3×3 sum, an integer comparison with θ |
| `evaluate_map` | 361–376 | steps 1 to 7 on one map; calls `occupied_region` |
| `evaluate_level` | 411–468 | calls `check_counts` first; the observed map; the 1,000 resamples of step 9 through `evaluate_map` with integer multiplicities; the typed counts and the result |

So the placed evaluator cannot take a §6.2 sample. That predates Q1. Steps 3 to 9 after the region (`geometry.edge`, `step4`, `_Traced`, `fit`, `resample_multiplicities`, `result_from_counts`) do not read the seed maps and need no change under any option.

## 3. A reading every option rests on

§5.5 step 1 (line 207) defines the occupancy estimate from tail counts: p̄_i = mean over the 40 seeds of A_i(W = 1)/1,000. §6.2 gives the evaluator seed maps that are occupancies already. Every option below, and Q1's continuous path (declaration Q1-13), reads **X_s as standing where A(W = 1)/1,000 stands in step 1**. L2's round-1 review reasons the same way (§3.2) and says the Q1 repair needs no new generator ruling.

L1's recommendation: when Mike decides the option, record this reading as an identified interpretation beside the frozen contract (bytes and identity unchanged), as was done for Interpretations 001 and 002. A module should not be the only place it is written.

## 4. Candidate ways

| | Option | Placed bytes changed? | Meets §1 in full? |
|---|---|---|---|
| **A** | The placed evaluator gains an entry for continuous samples | **Yes** | Yes |
| **B** | A new module beside the evaluator computes steps 1 and 2 on the continuous sample and re-runs the level logic around the placed steps 3 to 9 | No | **No**, see below |
| **C** | Convert the sample to counts in the harness | No | **No; barred** by constraint 2 of the charge |
| **D** | Change the sample law so that it produces counts | The frozen contract | **Barred** by constraint 1; a contract change, not a build choice |

### Option A — an added entry in `evaluator.py` (a placed-byte edit; a proposal, not made)

Files and functions that would change:

- **`mfa_instrument/f9/evaluator.py`**
  - a new validator beside `check_counts` (128–135): float64, (40, L, L), finite, in [0, 1]; integers and count-scaled values refused. `check_counts` itself unchanged.
  - a new region function beside `occupied_region` (162–166): the weighted seed sum of the continuous maps, the 3×3 mean, the comparison with θ on floats. `occupied_region` itself unchanged.
  - `evaluate_map` (361–376) and `evaluate_level` (411–468): either each takes the representation explicitly, or two input front ends feed one common evaluation lifecycle. **"Shares everything after the region" is meant literally** (L2 round 2, §7.2): one body of code for the observed map's handling, the resampled maps, the state order, the typed counts and the streams, reached by both representations. A continuous twin that copied the resample loop inside `evaluator.py` would be option B in the same file and would not meet §1. The integer route's behaviour must be shown unchanged by the placed tests and by the diff.
  - `EVALUATOR_DECLARATION` and its digest literal (line 98): new lines for the continuous representation, so the digest changes.
- **Files that hold the evaluator's identity and would follow:** the placed tests that pin `evaluator.py`'s hash (`test_f9_m4.py`, `test_f9_m5.py`, `test_f9_m6.py`, `test_f9_m6b.py`, `test_f9_m6c.py`, and `test_f9_q1.py` once placed). `evaluator_reports.py` (line 131) and `fidelity_reports.py` (lines 183, 461) read the evaluator's declaration digest by name, so their own declaration digests change with it and their literals and tests follow. That includes the literal `PART2_DECLARATION_SHA256` in `fidelity_reports.py` (line 160; used at 184 and 463), which carries `evaluator_reports.py`'s declaration digest and so changes when the evaluator's does (L2 round 2, §7.2).
- **Not changed:** steps 3 to 9; the flight's integer route; the registered constants.

What the edit would have to declare, because Q1 now declares the same on the certifier's side (Q1-13):

1. The accumulation of the weighted seed sum for the observed map and for each resample, and the order of the 3×3 sum and the divisions. The weighted resample accumulation is not fixed by Q1-13 and needs its own complete declaration and tests.
2. That the comparison is on computed floats, ties in the computed array included, no tolerance: Q1-3's convention.
3. **The observed map's accumulation must be the one Q1-13 declares** (seed maps added in index order from zero, / 40.0; nine shifts in (di, dj) order, / 9.0), written separately in the evaluator. If the two differed, a cell within rounding of θ could be decided differently by the evaluator and by the reference, and row 15 would count an error against a correct evaluator. The declared float arithmetic is deterministic, so two independent implementations of one declared order agree bit for bit on one machine; that should be a test at Q2.
4. Under the approved numerical policy (charge §6) no tolerance, discard or exact-arithmetic gate is added. Q2 reports the near-θ diagnostic count per case, by row, row 25 apart.

Review: on its changed bytes, with the inverse reconstruction of the placed identity, as for the evaluator precedence repair of 2026-11-23. Decision: Mike's.

### Option B — a parallel module, no placed byte changed

A new file would hold its own steps 1 and 2 for continuous maps and its own copy of `evaluate_map` and of `evaluate_level`'s loop (the observed map, the 1,000 resamples, the typed counts), calling the placed `geometry.edge`, `step4`, `_Traced`, `fit`, `resample_multiplicities` and `result_from_counts`. The placed `evaluator_reports.py` is built this way for its θ-sensitivity report, which is never scored.

Why it does not meet §1 in full: the statistical qualification would then run a copy of the level logic and never the placed `evaluate_level`. For steps 1 and 2 and for step 9's loop it would be the qualification-only substitute that L2's review rules out (§3.3: it "cannot silently test a different procedure and then qualify the placed one"). Equality of the two on count-valued samples could be tested, but that is equality on the inputs the flight uses, not on the samples of §6.2. L1 lists it because it is the only option that leaves placed bytes alone, and does not recommend it.

### Options C and D

C is the adapter the charge forbids, and L2's witness shows why: it turned a sample with no region into one with 3,800 cells and 200 bonds. D alters a frozen declaration (freeze record §§1 and 3, items 7 and 19) and would need the project's change process and a population formula for the altered law. Neither is proposed.

### An architecture not listed above

L2 notes (round 2, §7.3) that a newly reviewed common evaluator layer, adopted for **both** qualification and scoring, could leave the old source files untouched while changing the canonical procedure and its identities. That is not option B. It would replace the placed `evaluate_level` as the procedure that scores the flight, and would need Mike's decision and its own review of the changed procedure and identities. L1 has not designed or costed it and does not propose it here.

## 5. L1's position

**No listed option that both leaves placed bytes unchanged and retains the placed `evaluate_level` as the canonical evaluator meets the obligation in full.** (Revision 1 said this without the two conditions; L2 did not certify the unrestricted claim, and L1 withdraws it.) Option A does meet it, at the cost of an edit to scored source and the follow-on identities listed above. L1 will not write it until Mike decides, and then as its own packet before Q2's generators are reviewed against it.

## 6. What Q1 round 2 already supplies toward this

`certification.continuous_sample_geometry(maps)` takes the same object the evaluator must take, and Q1-13 fixes the arithmetic the evaluator's continuous entry would have to match on the observed map. The certifier does not import the evaluator and would not under any option.

## 7. Revision record

Revision 1: SHA-256 `b0b98ed2daef4076afa4374c166664cab7b0a788e0221224e6c542aca08c6880`, in the Q1 round-2 packet. L2's round-2 review (§7): the obligation is correctly stated; B as written is insufficient; C and D are barred; A is a reasonable proposal subject to a literally shared execution path. Revision 2 changes four things and nothing else: the shared-lifecycle condition on option A; `PART2_DECLARATION_SHA256` in the follow-on inventory; the separate declaration of the weighted resample accumulation; and the scoping of §5 with the unlisted architecture named. The diff from revision 1 is in the round-3 packet.
