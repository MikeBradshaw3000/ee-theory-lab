# Flight 9 qualification — Q2 build declaration: the generators of §6.2

**Date:** 2026-12-02. **From:** L1. **For:** Mike's read and decisions, before any code.
**Status:** a declaration of what Q2 will be and of the choices it rests on. **Nothing here is implemented.**
**Pin:** `ee-theory-lab` `main` at `3c4328183eca1ae8e01e011b977c6355b7d09213` (the M3C placement), fresh clone. Contract F9 v0.7, `60cf50fc8936abef7f92ef20ad3ab7f6d12e6e1dbdbd2d8f963058c09e73d168`, read at that pin. Line numbers are of the contract file.
**Authority:** Mike's "begin Q2" (2026-12-02); the four-module plan he accepted on 2026-11-30 (Q1 certifier, Q2 generators, Q3 corpus, Q4 ensembles and result).

## 1. What Q2 is

The Q1 packet gave Q2 this scope: "the noise law and calibration transformations, the level, arm and flight constructions, the strip fixture, the qualification streams". Q2 makes candidate cases. It does not decide which candidates a stratum accepts, count errors, or form a result.

Q2 runs nothing of record. It draws no master. The calibration numbers σ_seed(·) and ℓ_c do not exist until the calibration census of §8 step 4, so every function takes them as an argument, and the tests use declared synthetic values.

## 2. Four decisions for Mike

**Decision 1 — where Q2 stops.** Proposed: Q2 produces, for each candidate, the pre-noise map μ⁰, the σ map, the population map μ (by the certifier's clipped mean), the 40 seed maps, and the record of every draw. Acceptance by certified truth, the domain condition on a(c) for rows 15 and 25, arm and flight truths formed from level truths, budgets, and the error table are Q4's. The alternative is to put acceptance in Q2; it would make this module both the generator and the judge of its own candidates, and I do not recommend it.

**Decision 2 — two source files, one review packet.** Proposed: `f9/calibration.py` (σ_seed, ρ₁, ℓ_c and the three typed stops; the calibration census job will call it later) and `f9/generators.py` (noise, constructions, strip fixture, streams), reviewed together. They are separate because the calibration transformations serve an apparatus job as well as the qualification.

**Decision 3 — the sample is generated for every candidate, accepted or not.** A candidate's truth depends on its population map only, so a discarded candidate's 40 seed maps are never needed for scoring. Your numerical policy of 2026-11-30 has the near-θ count reported for every generated case, and the M3C placement note carries that as "candidates discarded by the ordinary truth-based acceptance included". Proposed: every candidate's sample is generated and its near-θ count taken, so the report covers discards. The cost is 40 small transforms per candidate, small beside the brute-force certification each candidate already needs. (That comparison is a judgement from the sizes of the two computations; I have not timed either on the canonical machine. Step 10 prices it.)

**Decision 4 — the bin a value on a bin edge belongs to (reading R1 below).** This one changes numbers. The strip fixture's two pre-noise values, 0.10 and 0.30, are both exactly on bin edges of the σ_seed table, and the contract does not say which bin an edge value takes. Proposed: bins are closed below and open above, [0.02k, 0.02(k + 1)), the last closed at 1; so 0.10 takes bin 5 and 0.30 takes bin 15. The alternative (open below, closed above) would give them bins 4 and 14, and a different σ on the whole fixture. I recommend the first because it is the ordinary histogram convention and the one that puts 0 in a bin. I ask that L2 say whether this is a build declaration or needs an identified interpretation.

## 3. What will be built

**3.1 Calibration transformations (contract line 334).** From a pool of (arm, level) elements, each 40 integer tail-count maps:
- σ_seed table: cells grouped by seed-mean occupancy into 50 bins; the bin's value is the median over its pool cells of the across-seed standard deviation (divisor 39) of per-seed occupancy; empty bins by linear interpolation between nearest non-empty neighbours, or the nearest non-empty value beyond the occupied range.
- ρ₁: the pooled ratio as written, residuals centred across seeds at each cell, no spatial mean removed, periodic neighbours.
- ℓ_c = −1/ln ρ₁ for 0 < ρ₁ < 0.99; 0 for ρ₁ ≤ 0.
- Typed stops: fewer than 5 non-empty bins; zero pooled residual variance; ρ₁ ≥ 0.99.
- Output: a calibration record (the 50 values, which bins were empty, ρ₁, ℓ_c, or the stop) with a digest. The generators take that record.

Which elements are in the pool is the calibration job's, not this module's. The contract says "every realization arm and level of the calibration census"; read literally that includes T0·P. I note it for the runner and change nothing.

**3.2 The noise law (line 312).** X_s = clip(μ⁰ + σ·Z_s, 0, 1), unaltered. σ_i = c_σ·σ_seed(μ⁰_i). Z_s is a Gaussian array of unit variance with correlation exp(−(|Δx| + |Δy|)/ℓ_c) in wrapped lags, made by factorizing the circulant covariance with a discrete Fourier transform. The output is a plain float64 array of shape (40, 100, 100), not rounded, not converted.

**3.3 Constructions.** Each as its recipe in §6.2 states:
- level cases on canonical arrays: h(ω′) with c₀, c₁ drawn; untranslated; translated by (a, b); rival-generated on TB; neither-family (class 4's map);
- the strip fixture ω_F(g, y₀, b), present and absent;
- the four unavailable states of row 15 and the constant map of row 25;
- arm cases: the generic sweep (COMPATIBLE, ADVERSE at 3 cells along axis 0, each at c_σ = 1 or 1.5) and the low-information construction;
- flight cases B (all compatible; one adverse) and D (one index; one rival level; own-generated).

**3.4 Streams (line 333).** A key scheme of its own in `generators.py`; the placed `streams.py` is not edited. Proposed key, as non-negative integers under a role constant: (role, ensemble master, table row, quota, candidate index, arm slot, level, purpose), where purpose separates the case's own draws from each seed map's noise. Three properties:
- a candidate is keyed by its **candidate index**, not its accepted position, so discarding one candidate never moves another's stream;
- the evaluator's step-9 resample key for a level is derived from the same case identity, under the evaluator's own role;
- within a case, every level, arm slot and seed map has its own stream, and the shared draws (array, translation, position, slot, index, level) are made once from the case's stream, as line 330 requires.

**3.5 The handoff (the M3C note's obligations 1 and 2).**
- The generator returns the sample with its write flag off, so neither the harness nor anything it calls can change it in place.
- A test passes one array object to `certification.continuous_sample_geometry` and to `evaluator.evaluate_level_continuous` and checks the bytes are the same before and after.
- A case's provenance carries the evaluator's source identity (`b85bc135ec2455a0b3620b240832cfe7488403584e36d6266bbdba4ef62d1720`), the continuous declaration digest (`6fa7438003bc571898e231bef707fc8e452d2be91e847625efc94ef1f0a35bc1`), the certifier's declaration digest, the calibration record's digest and the comparison array's digest.

**3.6 The near-θ report.** Per candidate: the certifier's count of cells within 1e-9 of θ on the population map and on the sample, with the row and whether the candidate was later accepted left for Q4 to attach. It is a disclosed measure. It gates nothing and removes no case.

## 4. Readings Q2 would rest on (for L2's review; for ratification with the governance record)

| | The contract says | Q2 would read it as |
|---|---|---|
| R1 | "50 bins of width 0.02" | [0.02k, 0.02(k + 1)), the last closed at 1 (Decision 4). The bin is found in integer micro-units, not by float division: `floor(0.58 / 0.02)` is 28 in float64, not 29, and 0.94 goes the same way (computed here). For pool cells the bin is exact from the integer count total |
| R2 | "correlation exp(−(\|Δx\| + \|Δy\|)/ℓ_c) in wrapped lags" | the wrapped lag of d on a ring of 100 is min(d, 100 − d) |
| R3 | "generated by exact circulant factorization" | one array of 10,000 standard normals per seed map from its own stream; multiplied in the Fourier domain by the square root of the covariance's eigenvalues; the real part taken. The eigenvalues must be positive for this to be exact: over ℓ_c from 0.05 to 99.5 (ρ₁ < 0.99 gives ℓ_c < 99.5) the least one-dimensional eigenvalue computed here is 0.00198, at ℓ_c = 99.5. The module will check positivity for the ℓ_c it is given and stop if it fails |
| R4 | ℓ_c = 0 "(independent cells)" | Z_s is the standard-normal array itself, no transform |
| R5 | "a periodic translation by (a, b) cells" | the array moved a cells toward higher index along axis 0 and b along axis 1; the comparison family stays the untranslated array's |
| R6 | "class 4's map": the TB product array under (x, y) → (x + y, y − x) | new[i, j] = ω_P[(i + j) mod 100, (j − i) mod 100], ω_P the TB comparison array under P |
| R7 | "z the array scaled to [0, 1]" | (ω − min ω)/(max ω − min ω), in float64, on that one array |
| R8 | c₀ "rising linearly from 0.03 to 0.10 and c₁ from 0.2 to 0.6 across the 25 levels" | at level k: c₀ = 0.03 + 0.07·(k − 1)/24, c₁ = 0.2 + 0.4·(k − 1)/24 |
| R9 | uniform draws on intervals and finite sets | a fixed, declared order of draws per construction from the case's stream; reals by the generator's uniform on [0, 1) scaled to the interval; integers by its integer draw |
| R10 | σ_seed(p) for p up to 1.00 (the saturated map) | p = 1 takes the last bin |

## 5. What Q2 will not claim

- **No bit-for-bit claim across machines.** The samples pass through numpy's normal draws, a Fourier transform, exp and erf. Lessons of record already bar a bit claim through exp and log across platforms, and numpy does not promise its random stream across versions. A design or held-out record is a record of the canonical environment and names it. The tests assert properties and declared arithmetic; they pin no sample hash.
- **The band a candidate falls in can depend on the machine at a band's exact end.** The population map goes through erf and exp. This is the standing disclosure of Q1, not new.
- **No canonical σ or ℓ_c.** Tests use synthetic calibration records written in the test file. **Nothing in Q2 or its tests is taken from the probe arrays**, which stay unopened.
- **No statement that any stratum fills.** That is Q4's to report under the budget rule.

## 6. Tests planned

1. Calibration: hand-built pools with known σ per bin, known ρ₁; each empty-bin rule; each typed stop; bin edges at 0.10, 0.30, 0.58, 0.94 and 1.00.
2. Noise: unit variance and the declared lag correlations within stated sampling tolerances on many draws; ℓ_c = 0 gives independent cells; the same key gives the same array; different keys give different arrays; positivity stop.
3. Sample law: X = clip(μ⁰ + σ·Z, 0, 1) cell by cell against a separate plain computation; the population map equals the certifier's clipped mean; σ = 0 returns μ⁰.
4. Each construction against its recipe, including the strip fixture's bond counts (38, 40, 42) and the zero-noise certified values of Appendix A.10 through the placed certifier.
5. Streams: no two streams of a case share a key; a candidate's stream does not depend on other candidates; the shared draws are made once.
6. Handoff: one object to certifier and evaluator, unchanged; the write flag; provenance fields.
7. Everything else on `main` byte-unchanged; a mutation campaign as for Q1 and M3C.

## 7. What I need from you

"Accept" to all four decisions, or say which to change. Then I build, send L2 a round-1 packet in a fresh chat, and bring you the return. No placed file is edited by Q2 as proposed, apart from the tests that list the folder's contents, if any does so in closed form (the lessons of record say they should not; I will check and report).
