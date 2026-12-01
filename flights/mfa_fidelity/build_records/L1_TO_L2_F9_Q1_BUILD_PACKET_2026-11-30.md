# L1 → L2 — Flight 9 qualification, module Q1 build review, round 1: the certifier (contract §6.0; §6.2 row 15's reference state)

**Date:** 2026-11-30. **Register:** module build review (receipt first). Not a run authorization. The module holds no master, draws no random number, runs no dynamics, reads no file and was computed against no output of the rule, probe or otherwise.
**Repository pin:** `ee-theory-lab` `main` at `85f78e00f47b44f9c59e3b3e29bf44e17f67e4a4` (the M6 part 3 placement, pushed 2026-11-30), checked against the remote before this packet was built. Nothing of Q1 is committed. Every file in this zip that exists at the pin is a byte copy of it.
**Contract:** `FLIGHT_9_CONTRACT_v0_7.md`, FROZEN, `60cf50fc8936abef7f92ef20ad3ab7f6d12e6e1dbdbd2d8f963058c09e73d168`.
**Decision authority:** Mike. Built at his word "build qualification" (2026-11-30), after he accepted two recommendations of L1's (§2).

## 0. Receipt first

Reply with a receipt table before any review content, in the reply itself: the archive's SHA-256 against the value Mike gives you, the file count as the manifest lists it, and every file's full digest against `MANIFEST.txt`. Then wait for Mike's "execute". Return the review as one `.md` upload that cites the archive's SHA-256 and ends with exactly one plain line at column 0, either `FINAL VERDICT: SOUND` or `FINAL VERDICT: NOT SOUND` (no bold, no backticks, nothing after it).

## 1. Where this sits

Since your last review, M6 part 3 was placed at `85f78e0` after the canonical eight-file run on Mike's machine (316 passed in 1844.22 s on 2026-11-30; `f9_m1_to_m6c_canonical_2026-11-25.txt`, `6a725ff9736c07c81e93cba4cebc8139cbe4b32f693b825397692540f350db77`; the record's name carries the date the kit expected, the run was on 2026-11-30). That was the first independent execution of part 3's slow tests. The placement note is in this zip as committed.

Qualification (§6) is being built as four modules, in this order, each through its own review and placement:

| | Module | Holds |
|---|---|---|
| **Q1** | `f9/certification.py` (this packet) | the truth of §6.0; the clipped mean of the generator's population; the reference state of row 15 |
| Q2 | generators | the noise law and calibration transformations, the level, arm and flight constructions, the strip fixture, the qualification streams |
| Q3 | known-answer corpus | §6.1's 24 classes |
| Q4 | ensembles and result | strata, acceptance by certified truth, budgets, the error table and cap, the join |

One new source file and one test file. **No placed file is edited.**

| File | SHA-256 |
|---|---|
| `mfa_instrument/f9/certification.py` | `9f013f4926edde9b1b2ae741986fe33674932ad3a2302256f7360391538ca928` (declaration digest `92f5a289322ec3ec7c49f2e559f1b597d91ad16bdaaaccc41d73029969097420`) |
| `tests/test_f9_q1.py` (19 tests) | `04b8032e961a8e1d1fbfa01592ff887eb9e9a04f7cde0e72779eaf8be0720e9f` |

## 2. The two decisions Mike took before the build (2026-11-30: "accept both")

1. **Four modules, the certifier first.** The alternative was one module.
2. **How independent the certifier is: option B.** §6.0 ends: "Certification is done by code independent of the evaluator's pruned search." L1 put three readings to Mike.
   - A: call the evaluator's own unpruned path (shares its distances, quantile, component terms and tie rule).
   - **B (taken):** do not import the evaluator. Share only the registered family (`family.Family`: levels and masks) and the edge tracing (`geometry.edge`: bonds and components). Write everything else here: the 3×3 mean, the region, step 4's counts, distances by brute force over every pair of bonds, the quantile, the component terms, S, and the minimum with every contour examined in full.
   - C: also write the tracing and component labelling separately.

   **Say whether B meets §6.0's sentence, and whether sharing the tracing leaves a risk you would not accept** (Q1).

## 3. What the module gives

- `clipped_normal_mean(m, sigma)`: §6.2's population mean of clip(N(m, σ²), 0, 1), cell by cell; m where σ = 0.
- `certify_level(population, families)`: one level case's truth per index. `population` is a float64 (L, L) map of probabilities, or `IntegerMap(total, units)` for an exact map (the deterministic classes of §6.1). Per index, in §7's order: empty family → `no eligible contour`; then the population region's state, `no edge at θ` or `under-resolved`; otherwise Δ*, its minimizing level (the lowest of a tie), both global terms and every resolved component's term at that contour, whether Δ* ≤ ε, and the §6.2 band, if any.
- `sample_geometry(counts)` and `reference_state(family_size, region_cells, bonds, n_invalid, n_compatible, n_adverse)`: §6.2 row 15, condition (3). The reference state of a sample by §7's order from the family (empty or not), the sample region's cell and bond counts recomputed here, and the persisted typed counts. The evaluator's cause field is not an input.
- `band(delta)`: the six level bands with their open and closed ends.
- Supporting pieces, each tested alone: `box_sum`, `population_region`, `count_bonds`, `step4_state`, `Bonds`, `quantile_95`, `nearest_distances`, `joint_discrepancy`, `CertifiedFamily`.

It does **not** generate a case, apply a row's acceptance rule, or form an arm or flight truth from level truths. Those are Q2 and Q4.

## 4. Declarations (for Mike's ratification with the governance record; your disposition on each)

| # | Declaration |
|---|---|
| Q1-1 | **Independence** as in §2: no import of the evaluator; `family.Family` and `geometry.edge` shared; the test file asserts the import list and that no placed module names this one. |
| Q1-2 | **The clipped mean.** μ = m·[Φ(b) − Φ(a)] − σ·[φ(b) − φ(a)] + 1 − Φ(b), a = −m/σ, b = (1 − m)/σ, with `math.erf` and `math.exp` cell by cell; μ = m where σ = 0; inputs outside m ∈ [0, 1], σ ≥ 0 refused. |
| Q1-3 | **The float population map.** Its 3×3 mean is the nine periodic shifts summed in the order (di, dj), di then dj over (−1, 0, 1), divided by 9.0; the region is that mean ≥ 0.2 as floats, ties included, no tolerance. The record carries the number of cells within 1e-9 of θ, which gates nothing. This is the accumulation M6 part 3 declared for the closure's map and you accepted there. |
| Q1-4 | **The exact population map.** `IntegerMap(total, units)`: 3×3 sum · 10⁶ ≥ θ_micro · 9 · units on integers. |
| Q1-5 | **Step 4 on the population map.** Region and complement ≥ 100 cells and ≥ 40 bonds; the bonds are counted here without tracing and must equal the traced edge's, or the call raises. |
| Q1-6 | **Distances and the quantile.** Bond midpoints as doubled integers modulo 2L; squared torus distances as integers over every pair of bonds; d = √d²/2 in float64. Q₀.₉₅ = x[k] + (x[k+1] − x[k])·(r/20), k, r = divmod(19·(n − 1), 20). |
| Q1-7 | **S.** The maximum of the two global terms and of the term of every component of at least 40 bonds on each side, distances to the whole opposite edge. Every term is in the record. |
| Q1-8 | **The minimum.** Every registered contour examined in full: no pruning, no early exit, no distance grid. A tie keeps the lowest level. Δ* ≤ ε decided on the floats, ε = 2.0. |
| Q1-9 | **Order of states per index.** L2 (empty family) before the population map's L3 and L4; otherwise Δ*. The record always carries the map's own state, so "the family is empty and the population map is informative" (row 15's certificate for the constant index) can be read from it. |
| Q1-10 | **The bands.** "0" = [0, 0.5]; "1.0" = [0.9, 1.1]; "between 1 and 2" = (1.1, 1.9); "2.0" = [1.9, 2.0]; "between 2 and 3" = (2.0, 2.9); "3.0" = [2.9, 3.5]; a Δ* in none of them has band None. |
| Q1-11 | **The reference state.** L2 if the family is empty, whatever the sample; then L3, L4 from the sample's recomputed region (resample counts must then be absent); then, with three counts summing to 1,000: more than 50 invalid → `unstable edge`; ≥ 950 compatible → compatible; ≥ 950 adverse → adverse; otherwise unresolved, `finite resolution`. Labels are the contract's (§7). |
| Q1-12 | **Not bit-equal across machines.** The clipped mean goes through `erf` and `exp`. A candidate whose Δ* sits on a band's boundary could be accepted on one machine and discarded on another. Certification of record is on the canonical machine. Exact maps and everything after the region are integer or square roots of integers. |

## 5. Readings L1 made. Say for each whether it is a build declaration or a ruling for Mike

1. **"The complete family of the index's comparison array"** is `family.Family`'s (every level set other than the minimum), the placed registered family, not rebuilt here.
2. **"Traced into components"** uses the placed tracing (option B).
3. **A float population map at θ.** With no tolerance, a constant map of 0.2 has 3×3 mean 0.19999999999999998 and an empty region; the next float above has mean exactly 0.2 and a full one. Both are tested. §6.2's constant-map rows carry their own domain condition (|a(c) − θ| ≥ 0.06 or < 0.06), which keeps their accepted cases away from this; other rows have no such condition. L1 reads §6.0's "thresholded at θ" as this float comparison and reports the near-θ count beside it.
4. **Row 15's reference for the constant index ignores any resample counts it is given** ("for the constant index the cause does not depend on the sample").
5. **The adverse reference has no level code.** §7's L7 is "n_A ≥ 950 for the own index"; whether an index is the own one is the harness's to know. The result is `adverse` either way.
6. **`under-resolved` covers a region or complement under 100 cells or an edge under 40 bonds** (§7 L4), on the population map as on a sample.

## 6. Disclosures

1. **The agreement tests compare with the evaluator; the certifier does not.** `test_f9_q1.py` imports the evaluator and asserts that S and its terms (25 random pairs of regions), the unpruned fit's Δ and level (eleven maps on four terrains), the region of a sample, the quantile and the box sum equal the certifier's. Agreement is evidence for both and proof of neither; the tests that do not depend on the evaluator are the contract's fixture values, the double-loop distances, numpy's quantile, and the hand-built tie.
2. **Known answers from the frozen contract that the tests reproduce:** the clipped mean 0.0567 at m = 0.03, σ = 0.10; the strip fixture's six values of Appendix A.10 (island absent: S = 0 at 38 bonds with no component term, 6.569 at 40, 6.519 at 42, both global terms 0; present: 0, 0.707, 0.707), the island's 3.66%, 3.85%, 4.03% of the perimeter and the four corner cells the estimator removes; class 21's displaced loop (components of 3,900 and 100 bonds on each side, the 100-bond term 10); a map translated d cells along an axis of TB under H certified at d for d = 0, 1, 2, 3.
3. **Not reproduced here:** class 24's TD-1-2 raw cut (19.506) and class 22's TC case need integer count maps built to a prescribed post-estimator region. They belong to the corpus module (Q3), which will certify them with this code.
4. **Speed.** Measured in L1's container on one map per family: under 0.1 s to 2.9 s per certified level once a family's contours are traced (50 contours for TB under H, 2,600 for TB under P), against 0.6 to 32 s for the evaluator's unpruned fit on the same maps. Tracing a family once costs about as much again.
5. **The cause-string difference stays where it is.** The evaluator says `no edge at theta` and `below the informative minimum`; the contract and this module say `no edge at θ` and `under-resolved`. Mike deferred changing the evaluator's strings (2026-11-23). Comparing an evaluator output with a reference state goes through the placed outcome module's translation table, as the last test does; that comparison is Q4's.
6. **No lattice run is made in the tests**; every map is constructed. Nothing here has been computed on output of the rule.
7. **Mutation check.** `build_records/f9_q1_mutation_check.py` applies 35 single-fragment mutations, each run against the tests that bear on it (named in the output): 35 caught. They include a tie keeping the highest level, only the first contour examined, the minimum stopping at the first contour within ε, a 40-bond component not resolved, a component's term replaced by the global term, each side's component terms dropped, distances not wrapped, each threshold of step 4 and of the reference state moved by one, and the map's state placed before the empty family in both `certify_level` and `reference_state`.
8. **The two placed one-way tests** of M6 parts 1 and 2 are still as broad as you saw; this module names neither report module and passes them.

## 7. Evidence (L1's container: Python 3.13.18, numpy 2.5.3; two cores, runs overlapped)

- `build_records/f9_q1_module_container_2026-11-30.txt` (`2924cc7452e32b765088aa8b4a68dd74e6f297317ec7dc356ffbc02303e7bab3`) — **19 passed in 137.91s (0:02:17)**.
- `build_records/f9_m1_to_q1_container_2026-11-30.txt` (`94dac157be9aea864b925cd0938928048cc06c2a6db801ae4f2068389a94fc98`) — the nine Flight 9 test files in one process: **335 passed in 1745.17s (0:29:05)** (316 from the eight placed files, 19 from this module).
- `build_records/f9_q1_mutation_check.py` (`7d44c6b687fe631e8645c57d96f8e2b30c76f876f097cafab1d5c5d24f79c213`) and `build_records/f9_q1_mutation_check_2026-11-30.txt` (`8ad07c9deb8bde21b12253c87baa35165cb27e54c902649999e379c47c79bdd9`).
- To run: from `flights/mfa_fidelity/instrument`, `python -B -m pytest tests/test_f9_q1.py -v -p no:cacheprovider`. `-k "not translations and not against_the_placed_evaluator_on_samples"` leaves out the two slow tests and runs in well under a minute.

## 8. Questions

**Q1.** Independence: does option B meet §6.0? Is anything of the evaluator's search, distances, quantile, component terms or tie rule reachable from `certification.py`? Is the shared tracing an acceptable common dependency?
**Q2.** Is `certify_level` the truth §6.0 defines: population map after clipping, 3×3 mean, θ, components, brute-force minimum over the complete family? Can you construct a map and family for which it returns a Δ*, a minimizer or a state that §5.5 and §7 do not give?
**Q3.** S (Q1-6, Q1-7): every term of step 6, distances to the whole opposite edge, the 40-bond threshold, the quantile rule. Any pair of regions where it differs from step 6 as written?
**Q4.** The float threshold (Q1-3; reading 3): acceptable for certification, given that only the constant-map rows keep a distance from θ? Should another row's candidates within 1e-9 of θ somewhere be discarded by the harness? L1 has not proposed that.
**Q5.** The clipped mean (Q1-2): the formula and its numerical behaviour at small σ and at m = 0 or 1.
**Q6.** The reference state (Q1-11; readings 4 and 5): is it §7's order as row 15 uses it? Is anything it needs from the sample missing from its inputs?
**Q7.** The bands (Q1-10): ends as §6.2 writes them?
**Q8.** Declarations Q1-1 to Q1-12 and the six readings: for each, ACCEPTABLE, REQUIRES CHANGE (say what), or REJECT; and for each reading, build declaration or ruling for Mike.
**Q9.** The four-module plan: does anything of §6.0 belong in this module that is not here, or the reverse?
**Q10.** Anything else.
