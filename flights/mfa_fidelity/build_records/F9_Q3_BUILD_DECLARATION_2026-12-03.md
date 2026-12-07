# Flight 9 qualification — Q3 build declaration: the known-answer corpus of §6.1

**Date:** 2026-12-03. **From:** L1. **For:** Mike's read and decisions, before any code.
**Status:** a declaration of what Q3 will be and of the choices it rests on. **Nothing here is implemented.**
**Pin:** `ee-theory-lab` `main` at `803ab4fe3ead538b0ccd2209bfacc64e461363bd` (the Q2 placement), fresh clone. Contract F9 v0.7, `60cf50fc8936abef7f92ef20ad3ab7f6d12e6e1dbdbd2d8f963058c09e73d168`, read at that pin.
**Authority:** Mike's "begin" (2026-12-03); the four-module plan he accepted on 2026-11-30.

## 1. What Q3 is

§6.1 lists 24 classes of case with a known answer. "Every class returns exactly its named record and cause on ≥ 95 of 100; cross-trigger rule: the right record with the wrong cause fails. A deterministic class has one case and must be exact." Q3 builds the cases, states each expected record and cause, runs the placed evaluator on them, and gives a pass or fail per class.

Q3 runs nothing of record and draws no master. Classes that need calibration noise cannot be run of record until the calibration census exists (§6.1's last line; §8); in tests they run on synthetic calibration values written in the test file. Nothing is taken from the probe arrays.

## 2. Five decisions for Mike

**Decision 1 — how a synthetic index reaches the evaluator (the gate L2 set in the Q2 review).** Many classes compare a map with an index that is not a terrain's: the strip fixture, the constant index, L2's island, patch and loop, the one-contour family. The placed `evaluator.IndexFamily` asks for a declared terrain name, which it uses only to label a fitted level in the fidelity report; the placed text says the label "decides nothing". L2 ruled out borrowing a terrain's name in a job of record.

- **Proposed (A):** a small class in the corpus module that *is* an `IndexFamily` (it inherits every line of the evaluator's tracing and pruning) but carries no terrain, and labels a level by the comparison value itself. **No placed file is edited.**
- **Alternative (B):** edit the placed evaluator to accept a family without a terrain. That is a third touch of scored source, its own L2 cycle, and a change to the pinned hash in seven placed tests.

I recommend A, and I ask that L2 say whether A meets its gate. If L2 says it does not, B comes back to you.

**Decision 2 — which classes carry noise.** The contract does not list them. Proposed reading: a class whose map is h of a canonical array (classes 1, 2, 3, 4, 5 and 8) is a noisy class: 100 cases, each the same pre-noise map with its own noise streams under §6.2's law, passing at 95 or more. Every other class (6, 7, 9 to 24) is deterministic: built geometry or apparatus logic, one case per named sub-case, exact.

**Decision 3 — deterministic classes go through both entries.** A deterministic map such as "0.30 on 0.05" is exact as integer tail counts (300 and 50 of 1,000, the same in all 40 seeds) and as occupancies (0.30 and 0.05). Proposed: each deterministic case is put to the integer entry, which is the flight's own route, **and** to the continuous entry, and must give its named record and cause through both. Classes 22 and 24, which the contract says are built as integer counts, go through the integer entry only. Noisy classes go through the continuous entry (Interpretation 003).

**Decision 4 — class 20 as written cannot be afforded, and needs a ruling before the corpus is run of record.** Class 20 compares the pruned search with the unpruned one "on every point map and every valid resample of every class". I timed one map each way in my container: unpruned takes 2.7 s on TD-4-2, 14.8 s on TA and 31.2 s on TB (pruned: 0.4, 0.8, 1.7 s). A noisy class under Decision 2 has 100 cases of 1,001 maps each. Taking classes 1 to 4 on TB and classes 5 and 8 on TA or a TD terrain, that is on the order of 600,000 unpruned searches, about 1.4 × 10⁷ seconds on one core at those timings: months. Deterministic classes are cheap, since their 40 seed maps are equal and every resample is the point map.

Proposed for now: Q3 builds class 20 as a function that can compare any set of maps, and its tests run it on every deterministic case and on a few noisy cases. **How much of the noisy classes' resamples the run of record must cover is not decided here.** I will put the timings and the options to L2 in the Q3 packet and bring you a costed proposal; if it narrows the contract's words it is an identified interpretation for you to accept, before any corpus job is authorized. I do not ask you to choose an extent today.

**Decision 5 — where the constructions come from.** Where a committed arithmetic script already builds a class's case (L2's island, patch, displaced loop and TC case in `arith_v0_4/proto_checks_v4.py`; the strip fixture and the TD-1-2 raw cut in `arith_v0_5/fixture_checks_v5.py`; the stripe and gap in `arith/smooth_check.py`), Q3 rebuilds that case and must reproduce the contract's number (6.57, 5.0, 3,900 and 100 bonds, 2.0, 19.506, 6.569, 6.519, 0.707). Where the contract gives only a phrase ("a region of 50 cells", "an asymmetric profile across an edge", "a plateau within 0.005 of θ", "whole synthetic sweeps exercising each arm rule", the six parts of class 23), I will write a concrete construction, state it as a reading in the packet, and have the placed certifier certify its truth, for L2 to review case by case. Proposed: you accept that method; the individual readings come to you for ratification with the governance record, as Q2's did.

## 3. What will be built

One new module, `f9/corpus.py`, and its tests:
- a builder per class returning its cases (maps or counts, the comparison families, the arm it is scored as) and the expected record and cause;
- the synthetic-index family of Decision 1;
- a per-case check with the cross-trigger rule, and a per-class result (exact for deterministic classes; 95 of 100 for noisy ones);
- class 18's constructed resample sets (the evaluator already takes them); class 19's sweeps through the placed arm rule; class 20's pruned-against-unpruned comparison;
- for noisy classes, the cases come from Q2's `sample` with a calibration record and a master as arguments, and each case's truth is certified by the placed certifier on its population map.

Q3 uses the strip fixture and the constant index from the placed `generators.py`; it does not rebuild them.

## 4. What Q3 will not claim

- No result of record. The deterministic corpus is a job of §8 before calibration; the noisy corpus a job after it. Both are the runner's to run under authorization.
- No bit-for-bit claim across machines for anything that passes through noise.
- That a noisy class passes 95 of 100 under real calibration noise. That is what the run of record finds out.

## 5. Costs measured so far (my container, one case each; not a benchmark)

One pruned evaluation of a level (1,001 maps): about 12 s. A noisy class of 100 cases: about 20 minutes. Six noisy classes: about 2 hours. Unpruned: see Decision 4.

## 6. What I need from you

"Accept" to decisions 1, 2, 3 and 5, and to deferring the extent of class 20 as Decision 4 proposes; or say which to change. Then I build, send L2 a round-1 packet in a fresh chat, and bring you the return.
