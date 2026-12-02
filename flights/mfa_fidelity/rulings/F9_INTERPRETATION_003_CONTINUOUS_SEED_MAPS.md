# Ruling Record — F9 Interpretation 003: the occupancy estimate on the seed maps of §6.2 (Contract F9 v0.7 §5.5 steps 1 and 2, §6.0, §6.2)

**Authority, stated exactly.**
- L2's Q1 round-1 review (`L2_F9_Q1_ROUND1_REVIEW_2026-11-30_RECEIVED.md`, `c549ec5f222c1087008290f7f49ae98fdfa73516b4d974c0c9ac4c1621502909`, D1) found that §6.2's seed maps are continuous occupancies while the certifier, and the placed evaluator, took integer tail counts only, and that converting a sample to counts is not a neutral adapter.
- L2's Q1 round-2 review (`L2_F9_Q1_ROUND2_REVIEW_2026-11-30_RECEIVED.md`, `1633b15ac00cae66d010cc094133f0f736745f9859b360feaa360d668e375ae9`, §4) classified the reading below (Q1's reading 7) as **a build declaration implementing existing text**, and said Mike may choose to document it in an identified interpretation for traceability.
- **Mike, 2026-12-01:** option A of the Q2 integration declaration ("A"); then "accept 1a, weighted sum as proposed, and interpretation 003 as drafted". L1 reads the last as a direction to draft this record and put it to L2.
- L2's M3C round-1 review (`L2_F9_M3C_ROUND1_REVIEW_2026-12-01_RECEIVED.md`, `dc477558e627dd160e3537b275904537f292012648cde19d8329b3d4bff8ae19`, Q8) found draft 1 sound as a proposed record, recommended that Mike accept it, and asked for two clarifications, both made in this draft (Point 4; the note on the evaluator's docstring under Consequences).
- L2 reviewed draft 2 (`079762c918ccc9575262819a75ee9b5265f47127e862046bdf8f6d364abe3bf6`) and returned **FINAL VERDICT: SOUND** (`L2_F9_M3C_ROUND2_REVIEW_2026-12-02_RECEIVED.md`, `750fe8c4c1e26163921c121ae2482741ff5a6858eee244e6c77a29b9eaa3a1af`, Q2): both clarifications made correctly; no change to Points 1 to 3; no change to the evaluator's docstring required; acceptance recommended.
- **Mike accepted the record on 2026-12-02 ("accept interpretation 003").** This is the accepted text. It differs from the draft 2 L2 reviewed only in its title, in the committed name of L2's round-1 return and the last two entries of this authority statement, in the status line beneath it, in three clauses under Consequences that spoke of the acceptance and the placement as still to come, and in its closing line; `f9_interpretation_003_draft2_to_final.diff` is the whole difference.

**Status:** an identified interpretation of the FROZEN contract (`FLIGHT_9_CONTRACT_v0_7.md`, SHA-256 `60cf50fc8936abef7f92ef20ad3ab7f6d12e6e1dbdbd2d8f963058c09e73d168`). The contract's bytes and identity are unchanged.

**Scope.** The qualification of §6 only: how §5.5 steps 1 and 2 are evaluated on a level case of §6.2. Nothing here touches the flight's records, which are tail counts and go through the integer rule as placed; the sample law of §6.2; θ, ε, the resample count, the result table or any scored tolerance; or what counts as an error in §6.2's table.

**Why a record.** L2 holds that the reading needs no ruling. It is recorded because two placed modules now depend on it (the certifier since 2026-12-01; the evaluator once the continuous entry is placed), because the arithmetic that follows from it is not exact, and because a later reader should find in one place what "the evaluator applied to a §6.2 sample" means.

## The sentences

§5.5 step 1: "p̄_i = mean over the 40 seeds of A_i(W = 1)/1,000. p̃ = the 3×3 periodic box mean of p̄."

§5.5 step 2: "The operational occupied region is R = {i : p̃_i ≥ θ}, ties included, **θ = 0.20** for every arm, terrain and level".

§6.2: "**A level case** is 40 seed maps for one comparison array and one pre-noise map. Seed map: X_s = clip(μ⁰ + σ·Z_s, 0, 1) cell by cell".

§6.0: "the truth is the joint discrepancy Δ* of §5.5 for the **population target of the generator as actually defined**".

Step 1 is written for tail counts. §6.2 hands the evaluator seed maps that are occupancies already and says nothing of counts.

## Point 1 — what stands where

**A seed map X_s of §6.2 stands where A(W = 1)/1,000 stands in step 1.** For a level case, p̄_i is the mean over the 40 seeds of X_{s,i}, and p̃ and R follow as written.

The sample is not converted to counts: not rounded to multiples of 1/1,000, not passed through a binomial observation, not scaled. §6.2 defines neither step, the population mean of §6.2 is the mean of the clipped variable and not of a rounded or counted one, and L2's witness shows the conversion changing a sample with no region into one with 3,800 cells and 200 bonds. A different sample law would be a change to the frozen contract, not a reading of it.

## Point 2 — the evaluator receives that sample

**The evaluator qualified under §6 receives the same sample object whose population truth is certified:** the 40 maps X_s as generated. Its steps 3 to 9, its resampling stream, its order of states and its result table are the ones that score the flight, and they are run by the same code for both kinds of input, not by a copy. Only steps 1 and 2 differ in how they are computed (Point 3).

## Point 3 — the arithmetic is declared, and is not exact

On tail counts steps 1 and 2 are decided on integers, exactly, ties included. On the X_s that is not available: they are binary floating-point numbers and θ = 0.2 is not one. So the estimate is computed in **declared floating-point arithmetic**, and the criterion is applied to the computed value:

- the weighted seed sum is accumulated from zero in seed order, s = 0, …, 39, adding the multiplicity times the map (the multiplicity is 1 for every seed on the observed map); it is divided by 40.0;
- the 3×3 periodic mean is the nine shifts summed from zero in (di, dj) order, di then dj over (−1, 0, 1), divided by 9.0;
- a cell is in R when that computed mean is ≥ 0.2 as a float. "Ties included" means ties in the computed array. There is no tolerance.

Both placed implementations declare this arithmetic: the certifier for the observed map (Q1-13), the evaluator for the observed map and for resamples. They are written separately. For the observed map they are the same declared order, so on one machine they give the same region bit for bit.

**What this does not claim.** Where a computed mean is within rounding of θ, rounding decides the region, and with it whether the level is informative, which components are checked, the discrepancy and a draw's type. The order of accumulation matters there: forty maps of 0.2 at every cell sum to more than 8 and the region is full, while a population map of 0.2 has computed 3×3 mean below 0.2 and an empty region, and forty count maps of 200 are an exact tie and in. No exact classification of a continuous sample or of a float population map is claimed. This is the numerical policy Mike approved on 2026-11-30 (repair charge §6): no stricter policy is adopted; Q2 reports the count of cells within 1e-9 of θ for every generated case, by row, row 25 apart; that count is a diagnostic and removes no case.

## Point 4 — the representation is part of the interface

A continuous sample is a plain float64 array (no subclass), shape (40, 100, 100), every value finite and in [0, 1]. Tail counts are an integer array in [0, 1000]. Each kind has its own **validated entry** in the certifier (`continuous_sample_geometry`, `sample_geometry`) and in the evaluator (`evaluate_level_continuous`, `evaluate_level`); neither validated entry accepts the other's kind, and nothing dispatches on type. A continuous level record says so.

This point is about those validated entries. The evaluator's one-map helpers and region functions (`evaluate_map`, `evaluate_map_continuous`, `occupied_region`, `occupied_region_continuous`) check neither their maps nor their weights, by declaration (M3C-8), and are not interfaces for a sample; a harness reaches the evaluator through the level entries.

## Consequences

- The certifier (`f9/certification.py`, placed at `2d3f9eb`) implements Points 1, 3 and 4 for the observed map; its Q1-13 and reading 7 are this record's Points 1 and 3. No byte of it changes.
- The evaluator's continuous entry (placed with this record) implements Points 1 to 4. The integer rule, its declaration and its digest are unchanged.
- The evaluator's module docstring names "F9 Interpretation 003" without the word draft. Mike accepted this record before the edit was placed, and the placement note records the acceptance and its date. If the record is ever changed, the docstring changes with it and the edit returns to review.
- The statements above about Q2 are commitments on work not yet built, not evidence that it exists.
- The flight is not affected: its seed maps are tail counts.
- Q2's generators hand the evaluator and the certifier the same plain float64 array. Q2 carries the near-θ report.
- Adopting a conversion to counts, a tolerance at θ, a discard of near-θ candidates or an exact-arithmetic rule later would be a change to the contract or to the approved numerical policy, through Mike and its own review; none follows from this record.

*Draft 1 by L1, 2026-12-01 (`2d1125145a88ab207a9d2a5afbaedbd393f2880e869385165260686859e0ba04`); draft 2 by L1, 2026-12-01 (`079762c918ccc9575262819a75ee9b5265f47127e862046bdf8f6d364abe3bf6`); both reviewed by L2. Accepted by Mike, 2026-12-02.*
