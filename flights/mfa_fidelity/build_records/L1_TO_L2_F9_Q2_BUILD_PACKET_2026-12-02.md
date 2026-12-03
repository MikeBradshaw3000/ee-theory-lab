# L1 → L2 — Flight 9 qualification, module Q2: the calibration transformations and the generators of §6.2, round 1

**Date:** 2026-12-02. **Register:** module build review (receipt first). Not a run authorization. Nothing here was computed on output of the rule, probe or otherwise.
**Repository pin:** `ee-theory-lab` `main` at `3c4328183eca1ae8e01e011b977c6355b7d09213` (the M3C placement of 2026-12-02), checked against the remote before this packet was built. Nothing of Q2 is committed. Every file in this zip that exists at the pin is a byte copy of it; **Q2 edits no placed file.**
**Contract:** `FLIGHT_9_CONTRACT_v0_7.md`, FROZEN, `60cf50fc8936abef7f92ef20ad3ab7f6d12e6e1dbdbd2d8f963058c09e73d168`. Unchanged. Line numbers below are of that file.
**What this is.** The second of the four qualification modules (Q1 certifier, placed; Q2 generators; Q3 known-answer corpus; Q4 ensembles and result). Since your last review the evaluator's continuous entry (M3C) was placed with Interpretation 003: `main` moved from `2d3f9eb` to the pin; the canonical run was 369 passed (`build_records/f9_m1_to_q1_with_m3c_canonical_2026-12-02.txt`, in this zip).

## 0. Receipt first

Reply with a receipt table before any review content, in the reply itself: the archive's SHA-256 against the value Mike gives you, the file count as the manifest lists it, and every file's full digest against `MANIFEST.txt`. Then wait for Mike's "execute". Return the review as one `.md` upload that cites the archive's SHA-256 and ends with exactly one plain line at column 0, either `FINAL VERDICT: SOUND` or `FINAL VERDICT: NOT SOUND` (no bold, no backticks, nothing after it).

## 1. Mike's decisions (2026-12-02)

L1 put a build declaration to Mike before any code: `build_records/F9_Q2_BUILD_DECLARATION_2026-12-02.md` (`92c8c8d99c09f72cc7b8fbd98f712ef1b5bc86d417bbb8a8586752b680e02803`). He answered "accept" to its four decisions:

1. **Where Q2 stops.** Q2 makes candidate cases. Acceptance by certified truth, the domain condition on a(c), arm and flight truths, budgets and the error table are Q4's.
2. **Two source files, one packet.** `f9/calibration.py` and `f9/generators.py`.
3. **A sample for every candidate, accepted or not**, so that the near-θ report of his numerical policy (2026-11-30) covers discarded candidates. Q2 supplies the functions; the loop is Q4's.
4. **A value on a bin edge takes the bin above:** bins are [0.02k, 0.02(k + 1)), the last closed at 1. This changes numbers: the strip fixture's two pre-noise values, 0.10 and 0.30, sit on edges of the σ_seed table. **You are asked whether this is a build declaration or needs an identified interpretation** (Q2 below).

## 2. Every new file

| File (under `flights/mfa_fidelity/instrument/`) | This packet | |
|---|---|---|
| `mfa_instrument/f9/calibration.py` | `21269d7a07649108ce0801452630f86d8e2330a8136d3246454b2249e0ab5625` | NEW. Declaration digest `aada7601053223dafd4ac2d35b67abc5356888c0a1fadb4390e54e418d20ef01` |
| `mfa_instrument/f9/generators.py` | `7666a7b3f3bf99a1f32c55e55c39e5a7817fc25a88a9e1306e9ca0b638adaf4e` | NEW. Declaration digest `f7a241851880daf0c828ac3d55c8cf8869b8559054fa328d1ad5d9a4e8e98d41` |
| `tests/test_f9_q2.py` | `f3a18300384c2716b5f4ceac6c8a5b9daa0fcca7e0a87e91bf00f4516836e663` | NEW, 26 tests |

**Byte-identical to the pin, and asserted so by the new test:** the seventeen modules of `mfa_instrument/f9/` at the pin (`evaluator.py` `b85bc135ec2455a0b3620b240832cfe7488403584e36d6266bbdba4ef62d1720` and `certification.py` `6a09ccb4cf80391740198dc371537186f3d0289c90bd35338099164c552843a4` among them), and the root, `e1`, `f8` and `gates` trees. No placed test is edited: the placed folder tests are in subset form and pass with the two new files present.

## 3. What the modules do

**`calibration.py`** (§6.2, "Calibration transformations", line 334). `transform(pool)` reads a pool of (arm, level) elements, each 40 integer tail-count maps, once, and returns a calibration record: the 50 σ_seed values, which bins were empty, ρ₁ with its two integer sums, ℓ_c, every stop that applies, and an identity over the content. `sigma_seed(record, p)` is the step function. `synthetic_record(values, ell_c)` makes a record from declared values, marked `origin: synthetic`, for tests and for zero-noise checks; `check_record` refuses a record with a stop, a changed record, or one of another declaration.

**`generators.py`** (§6.2, the generator declaration, lines 312 to 333). `candidate(master, row, quota, index, arrays)` makes candidate `index` of the error table's row, by the row's construction, as a `Candidate`: its draws in order, and `Arm`s of `Level`s. A `Level` holds the pre-noise map μ⁰, c_σ, a recipe, and the keys of its streams. Three functions make the rest from a level and a calibration record: `sigma`, `population` (the certifier's `clipped_normal_mean`), and `sample` (the 40 seed maps). So a flight of 175 levels is never held as 175 samples, and a sample is a function of its keys and the record alone. `near_theta`, `provenance` and `comparison_arrays` supply what a case's record carries.

**It does not** certify a case, evaluate one, apply a band or a domain condition, form an arm or flight truth, count an error, or hold a budget. `generators.py` does not call `certify_level` or either `evaluate_level` (a test checks the source).

## 4. Declarations Q2-1 to Q2-18

| # | Declaration |
|---|---|
| Q2-1 | **Scope** (decision 1). Candidates only. Every candidate of a row is made by the row's construction whatever its truth turns out to be. |
| Q2-2 | **The bin of a value** (decision 4). Bin k is [0.02k, 0.02(k + 1)), k = 0..49, the last closed at 1. Found in integer micro-units: a float p is rounded to the nearest micro-unit (`numpy.rint(p·10⁶)`), then `min(p_micro // 20,000, 49)`. A value within half a micro-unit of an edge is placed by its rounded value. A pool cell's bin is `min(T // 800, 49)` from its integer count total T, exactly. Float division is not used: `floor(0.58 / 0.02)` is 28 and `floor(0.94 / 0.02)` is 46 in float64. |
| Q2-3 | **The cell's standard deviation**, from integers: N = 40·Σc² − (Σc)², sd = `sqrt(N / 1560) / 1000` (divisor 39 on occupancies c/1000). Three IEEE operations on an exact integer. |
| Q2-4 | **The bin's value** is `numpy.median` over the bin's cells in the whole pool. **An empty bin**: linear in bin index between its nearest non-empty neighbours; the nearest non-empty value beyond the occupied range. |
| Q2-5 | **ρ₁ from integers.** R_s = 40·c_s − Σc_s (r_s = R_s/40,000). Numerator Σ R_s(i)·[R_s(i + e_x) + R_s(i + e_y)], denominator 2·Σ R_s², both exact, accumulated over the pool as Python integers; e_x along axis 0, e_y along axis 1, periodic; no spatial mean removed. ρ₁ is one float division. |
| Q2-6 | **ℓ_c and the stops are decided on the integers**: ρ₁ ≤ 0 as numerator ≤ 0 (ℓ_c = 0.0); ρ₁ ≥ 0.99 as 100·numerator ≥ 99·2·ΣR²; a zero denominator. Otherwise ℓ_c = `-1.0 / math.log(ρ₁)`, the one value here that passes through a library logarithm. |
| Q2-7 | **Stops are reported together**, in the contract's order (fewer than 5 non-empty bins; zero pooled residual variance; ρ₁ ≥ 0.99). A record with a stop is returned, for the job to publish, and is refused by `check_record` and so by every generator function. |
| Q2-8 | **The calibration record** is a plain dict with `record_sha256` over its content (floats by their hexadecimal form) and an `origin`, `pool` or `synthetic`. Refusing a synthetic record in a job of record is the runner's. |
| Q2-9 | **The noise.** Wrapped lag min(d, L − d). λ = Re fft(exp(−lag/ℓ_c)); Z = Re ifft2(sqrt(λ_a·λ_b)·fft2(W)), W = `standard_normal((L, L))` from the seed map's own stream. The operator is the symmetric square root of the declared covariance. Every λ must be positive or the module stops. ℓ_c = 0: Z = W. |
| Q2-10 | **The sample law, unaltered.** σ_i = c_σ·σ_seed(μ⁰_i); X_s = `numpy.clip(μ⁰ + σ·Z_s, 0.0, 1.0)`; a plain float64 (40, 100, 100) array, not rounded, scaled or converted, **its write flag off**. ℓ_c is not scaled by c_σ. |
| Q2-11 | **A level holds μ⁰, not its sample.** σ, the population map and the sample are functions of the level and a calibration record. |
| Q2-12 | **Maps.** z = (ω − min ω)/(max ω − min ω); h = c₀ + c₁·z as written; the strip maps are 0.10 + 0.20·(indicator) as written, so the occupied value is the float 0.10 + 0.20; translation by (a, b) is `numpy.roll(ω, (a, b), axis=(0, 1))`; class 4's map is new[i, j] = ω_P[(i + j) mod L, (j − i) mod L]; the sweep has c₀ = 0.03 + 0.07·(k − 1)/24, c₁ = 0.2 + 0.4·(k − 1)/24. |
| Q2-13 | **The rows.** `ROWS` maps each of the 25 rows to a unit and a construction; it is in the declaration digest. Rows 1 to 5 and 7: drawn translation. Row 6: none. Rows 8 to 12: strip fixture with (b, island present) = (11, no), (12, no), (10, no), (11, yes), (12, yes). Row 13: rival-generated. Row 14: neither-family. Row 15: four states by `quota` 0..3. Rows 16 to 19: arms (compatible; compatible at c_σ = 1.5; adverse; low-information). Rows 20, 21: B flights. Rows 22 to 24: D flights. Row 25: constant map. |
| Q2-14 | **Draws.** Every draw of a case is made once, from the case's own stream, in the order `DRAW_ORDER` gives for its construction (also in the digest); a construction that makes other draws raises. Reals: lo + (hi − lo)·`Generator.random()`. Integers: `Generator.integers(lo, hi + 1)`. A canonical arm: composition by `integers(0, 2)` over (P, H), then terrain by `integers(0, 7)` over the seven required terrains in registered order. |
| Q2-15 | **Streams.** `Generator(PCG64(SeedSequence(key)))`, key = [role, master, row, quota, candidate, slot, level, purpose, seed], nine integers always. Role 2⁶⁴ + 906 (the evaluator's is 2⁶⁴ + 905). The case's draws: purpose 0 with slot = level = seed = 0. Seed map s of a level: purpose 1, seed s. A candidate is keyed by its index among the row's candidates. The evaluator's step-9 key for a level is (master, row, quota, candidate, slot, level). The master passes the placed `streams.check_master` (range; not a retired master). |
| Q2-16 | **Slots and levels.** Slot 0 for a level or arm case; 0..6 in a B flight (TA, TB, TC, TD-1-2, TD-1-4, TD-4-2, TD-4-4); 0 = TB·P and 1 = TB·H in a D flight. Level 0 for a level case; 1..25 in an arm. |
| Q2-17 | **The near-θ report** is the certifier's count of cells within 1e-9 of θ on the level's population map and on its sample. It gates nothing and removes no case. |
| Q2-18 | **Provenance** carries the draws, the five declaration digests (generator, calibration, certifier, evaluator integer, evaluator continuous), the calibration record's identity and origin, the **source** identities of `evaluator.py`, `certification.py`, `calibration.py` and `generators.py` as read on the running machine (line ends as LF), and each comparison array's identity. |

**Readings (say for each: build declaration, or a ruling for Mike).** R1 to R10 are the build declaration's; R11 and R12 arose in the build.

| | The contract says | Q2 reads it as |
|---|---|---|
| R1 | "50 bins of width 0.02" | Q2-2 |
| R2 | "correlation exp(−(\|Δx\| + \|Δy\|)/ℓ_c) in wrapped lags" | lag of d on the ring is min(d, 100 − d) |
| R3 | "generated by exact circulant factorization" | Q2-9 |
| R4 | ℓ_c = 0 "(independent cells)" | Z_s is the standard-normal array itself |
| R5 | "a periodic translation by (a, b) cells" | toward higher index, a along axis 0 and b along axis 1; the comparison family stays the untranslated array's |
| R6 | "class 4's map" | new[i, j] = ω_P[(i + j) mod 100, (j − i) mod 100] |
| R7 | "z the array scaled to [0, 1]" | (ω − min)/(max − min) on that one array |
| R8 | c₀ and c₁ "rising linearly ... across the 25 levels" | Q2-12's formula, both ends reached |
| R9 | uniform draws | Q2-14 |
| R10 | σ_seed(p) at p = 1.00 | the last bin |
| **R11** | level cases have four transformation rules: a drawn translation "for the discrepancy strata", none "for the untranslated stratum", class 4's map, the rival's TB array. Row 7 is "Sensitivity, adverse: translated" | **row 7 takes the drawn translation (a, b), like rows 1 to 5.** The alternative reading, a fixed 3 cells along axis 0 as in the ADVERSE arm, is not stated for level cases |
| **R12** | rows 13 and 14 have array "TB, both families"; ω′ is otherwise "drawn from the canonical arms" | **row 13 draws a composition (the arm that is scored, "own") and no terrain; row 14 draws neither.** Both draw c₀ and c₁ |

## 5. Tests (`tests/test_f9_q2.py`, 26)

| Test | What it establishes |
|---|---|
| `test_declarations_registered_values_and_imports` | Both digests; the registered ranges; the row table against the error table (units; which rows translate; rows 8 to 12; c_σ); each module's import list; the generator source names neither `certify_level` nor `evaluate_level`. |
| `test_a_value_on_a_bin_edge_takes_the_bin_above_and_float_division_is_not_used` | Every edge 0.02k takes bin k; 1.0 takes 49; the two float-division failures shown; values half a micro-unit either side of an edge; refusals; a pool cell's bin from its integer total at ten totals around edges, equal to an exact-fraction computation and to the float rule. |
| `test_sigma_seed_is_the_bin_median_of_the_cell_standard_deviations` | A two-element pool of declared count patterns against a separate cell-by-cell computation (`statistics.stdev`, `statistics.median`); one bin holds five different standard deviations from both elements, its mean differs from its median, and its median differs from the first element's alone; two exact cases; `sigma_seed` as a step function. |
| `test_an_empty_bin_is_interpolated_between_its_neighbours_or_takes_the_nearest_beyond_the_range` | The rule on a hand table, and in a record. |
| `test_rho_1_is_the_pooled_ratio_and_ell_c_follows_it` | Constructed residual patterns with exact ρ₁: −1, 0, 0.6, 0.8, 0.92, 1; ℓ_c; the pooled ratio against the mean of ratios; the contract's formula in plain floats with neighbours taken the other way round; no spatial mean removed. |
| `test_the_three_stops_and_the_boundary_at_0_99` | ρ₁ exactly 99/100 stops, 296/300 does not; zero variance; four bins stop, five do not; a stopped record is refused. |
| `test_a_calibration_record_is_its_identity_and_a_pool_element_is_integer_counts` | Identity; exact floats in it; tampering; refusals of records and of pool elements. |
| `test_the_noise_operator_is_a_square_root_of_exactly_the_declared_covariance` | **Not by sampling.** For five ℓ_c: the eigenvalues against a dense eigendecomposition of the ring covariance; the operator's column (its action on a unit impulse) autocorrelates to the declared correlation at every pair of wrapped lags to 1e-10; unit variance; linearity; ℓ_c = 0; the positivity stop at ℓ_c = 1e17. |
| `test_the_noise_drawn_from_streams_has_unit_variance_and_the_declared_neighbour_correlation` | 200 arrays from streams, ℓ_c = 0 and 1.5: variance and both neighbour correlations within 0.01. |
| `test_a_seed_map_is_the_clipped_sum_of_its_own_stream_and_is_not_rounded` | For rows 6, 17, 8 and 15: type, dtype, shape, layout, write flag, range; σ written out; four seed maps recomputed from the key written out, with Z by a **dense** square root (another route), to 1e-10; not on the count grid; forty different maps; repeatable. |
| `test_without_noise_the_sample_is_the_pre_noise_map_and_the_population_is_the_clipped_mean` | σ = 0; the certifier's clipped mean; the contract's 0.0567 at m = 0.03, σ = 0.10, and the sample mean approaching it and not 0.03; a changed or stopped record refused. |
| `test_stream_keys_have_one_length_and_every_stream_of_a_case_is_its_own` | The key written out; eighteen refusals; all 7,001 keys of a B flight distinct and of length nine; 175 distinct evaluator keys, each accepted by the evaluator; a stream changes with each element of its key; samples of different levels and arms differ and are uncorrelated within 0.02. |
| `test_a_candidate_depends_on_its_own_index_and_on_nothing_generated_before_it` | Candidate 7 alone equals candidate 7 after 0 to 6 were generated and sampled; rows, masters and quotas have their own streams; the canonical arrays are left alone; μ⁰ is not writeable and shares no memory with them; a map handed in is copied. |
| `test_every_construction_makes_its_declared_draws_in_order_within_their_ranges` | Every row and quota, several candidates: the draws **made again in the test from the key by the declared rules** equal the candidate's; ranges; all five translations, both compositions and all seven terrains occur; refusals. |
| `test_translated_untranslated_rival_and_neither_family_maps_are_their_recipes` | Rows 1 to 7, 13, 14 recomputed from their draws; the direction of translation; class 4's map by a double loop. |
| `test_at_zero_noise_the_canonical_level_constructions_have_their_certified_truths` | Through the placed certifier: untranslated Δ* = 0; rival-generated own ≥ 2.9 and rival ≤ 1.1; neither-family both above 2; translations of TA by (1, 0), (2, 0), (3, 0), (0, 3) give 1.0, 2.0, 3.0, 3.0. |
| `test_the_strip_fixture_is_the_declared_index_and_its_maps` | Strips; island cells, bonds 38, 40, 42, wrap in y, 3 cells from each strip side; one contour of 1000 + bonds; maps present and absent; the island always in the contour; the fixture's two values take bins 5 and 15. |
| `test_at_zero_noise_the_strip_fixture_has_the_certified_values_of_appendix_a10` | Rows 8 to 12 at three drawn (g, y₀) each: 6.569, 6.519, 0, 0.707, 0.707; rows 8 and 9 through the component term alone. |
| `test_the_four_unavailable_states_and_the_constant_map_near_theta_are_their_recipes` | Constant, saturated, row 25: ranges, flat population at a(c); rows 15 and 25 draw independently; empty region certified `no edge at θ`; constant index: the array 0.8, an empty family, certified `no eligible contour` with an informative map. |
| `test_the_generic_sweep_and_the_three_arm_constructions` | Coefficients at levels 1, 13, 25 and equal steps; rows 16, 17, 18 level by level; low-information levels; both ends of {1, …, 24} reached. |
| `test_at_zero_noise_the_arm_constructions_have_the_level_truths_of_appendix_a10` | Compatible levels 1 and 25: Δ* = 0; adverse: 3.0; low-information: exactly levels j and j + 1 informative. |
| `test_the_flight_constructions_b_and_d` | B: seven slots in order, one composition, the drawn slot alone adverse, every slot reached; D: own-generated, one index, one rival level, every level of both arms recomputed. |
| `test_one_sample_object_goes_to_the_certifier_and_to_the_evaluator_unchanged` | One array object to `continuous_sample_geometry` and to `evaluate_level_continuous`; its bytes before and after; in-place writes raise; the evaluator's observed region and the certifier's agree in cells and bonds on a generated sample; the integer entry refuses it. |
| `test_the_near_theta_report_counts_cells_on_the_population_map_and_on_the_sample` | A flat map at θ without noise: 10,000 and 10,000; with noise: 10,000 on the population map and fewer than half on the sample. |
| `test_a_case_carries_the_identities_of_what_made_it` | Every field; the evaluator's source identity equal to the placed `b85bc135…`; comparison arrays. |
| `test_everything_placed_before_q2_is_byte_unchanged_and_reaches_neither_new_module` | Seventeen f9 modules at their placed hashes, none naming the generators or importing the calibration module; the other trees untouched. |

**Platform care.** No test pins a sample's hash. Tests that draw from numpy's streams assert sampling tolerances or equality within one process. Integer fixtures are explicit 64-bit. Float equalities are between two computations of the same IEEE basic operations in one process. Nothing uses a platform's `long double`.

## 6. Evidence (L1's container: Python 3.13.18, numpy 2.5.3, scipy 1.18.1, pytest 9.1.1; two cores, runs overlapped)

- `build_records/f9_q2_environment_2026-12-02.txt` (`500f71f9831f8147f130d742d29ce97c46ac7bfdf043cf99ce069e896b0927b9`).
- `build_records/f9_q2_module_container_2026-12-02.txt` (`58f5ff07aa0e325c35d1820d665614fc8cfd77ae857bd86a0af1ab33ec023df3`): **26 passed in 61.53s (0:01:01)**.
- `build_records/f9_m1_to_q2_container_2026-12-02.txt` (`a6da92fcc095df4d136cb707ccace30a249b8d487e47a64e6a4becfbb2d96755`), the eleven Flight 9 test files in one process: **395 passed in 1873.28s (0:31:13)** (369 from the ten placed files, 26 from the new one). The container restarted twice while this suite was running and ended it each time (in the tenth file after 344 tests had passed, then in the first file); it was run a third time on the same bytes, and the record placed here is that third run, whole.
- `build_records/f9_q2_mutation_check.py` (`bb035b006f16bbce2fc60d3a06c9c445f5e9394f59ce8f54b16c41d320406e96`) and `build_records/f9_q2_mutation_check_2026-12-02.txt` (`709f52770c4712a353afbe905364aebf456ad1391dde14c021b911cd5147da99`): **109 of 109 single-fragment mutations caught.** A catch is counted only when a test fails. Mutations of a declared table are not listed, because the declaration digest catches every one, which shows nothing about the tests. A first run of this campaign found four not caught: two (mean for median; the first element's median) because the test pool had one standard deviation per bin; one mutation that did not parse; one (a map handed in is not copied) with no test. The test pool was rebuilt, the mutation rewritten and a test line added before the run placed here.
- To run: from `flights/mfa_fidelity/instrument`, `python -B -m pytest tests/test_f9_q2.py -v -p no:cacheprovider` (about a minute here). Two tests take about 13 s each (`one_sample_object`, `arm_constructions_have`); the rest are quick.
- **Not run on the canonical machine.** The canonical run gates placement.
- Costs measured here, for what follows (one case each; not a benchmark): a sample, 0.02 s; a population map, 0.007 s; certifying one level against a canonical terrain's two families, 1.4 to 4.2 s; `evaluate_level_continuous` on one level, about 12 s.

## 7. Disclosures and limits

1. **No bit-for-bit claim across machines.** A sample passes through numpy's normal draws, a Fourier transform and exp; the population map through erf and exp; ℓ_c through log. A design or held-out record is a record of the canonical environment. The σ_seed table and ρ₁ use integer sums and IEEE basic operations only.
2. **No canonical σ_seed or ℓ_c exists.** Every test uses a synthetic record or a pool constructed in the test file. Nothing in Q2 or its tests is taken from probe output.
3. **Which elements are in the pool** is the calibration job's. Read literally, "every realization arm and level of the calibration census" includes T0·P. Q2 transforms the pool it is given.
4. **The positivity stop is not reachable from a calibration**: over ℓ_c from 0.05 to 99.5 the least ring eigenvalue computed is 0.00198. It is reached in the test at ℓ_c = 1e17, where the kernel is 1 at every lag in float64.
5. **Decision 3 is carried by functions, not by a loop.** Q2 gives `sample` and `near_theta` for any candidate; that Q4 calls them for every candidate, discarded ones included, is Q4's to do and yours to check there.
6. **The evaluator's family for the strip fixture is not settled here.** `generators.comparison_arrays` hands the strip index and the constant index as arrays. The placed `evaluator.IndexFamily` requires a declared terrain and composition for its level labels; it constructs on the strip index under a borrowed terrain name (computed here: one level, label 1.0), which would be a misnomer in a record. How Q3 and Q4 build that family, and whether it needs a further evaluator touch, is open and is not decided by this packet.
7. **Runner obligations added:** refuse a synthetic calibration record and a test master in a job of record; establish the pool; establish that the arrays given to `candidate` are the canonical bundle's.
8. **The statistical tests of the noise are weak evidence by themselves**; the operator test carries the claim of exact covariance.
9. **Agreement of the evaluator's and the certifier's regions** on a generated sample is shown on one sample here (M3C's tests show it on ten constructed ones).
10. **The mutation campaign** shows the listed mutations are caught. It is not a completeness claim.
11. **Not built here:** acceptance, bands, the a(c) domain condition, arm and flight truths, budgets, the error table, the corpus of §6.1, the calibration census job.

## 8. Questions

**Q1.** Are the calibration transformations the contract's (line 334): σ_seed, the empty-bin rule, ρ₁, ℓ_c and the three stops? Is there a pool for which `transform` returns something the text does not give?
**Q2.** Decision 4 and R1: is "an edge value takes the bin above, found in micro-units" a build declaration, or does it need an identified interpretation beside the frozen contract? Is rounding to a micro-unit before binning acceptable?
**Q3.** Q2-9: is the noise exactly the declared stationary Gaussian array, unit variance, correlation exp(−(|Δx| + |Δy|)/ℓ_c) in wrapped lags, "generated by exact circulant factorization"? Any ℓ_c in the calibration's range for which it is not?
**Q4.** Q2-10: is the sample law §6.2's, unaltered, with nothing rounded or converted on the way to the evaluator and the certifier? Is the handoff (write flag off; one object) sufficient for the M3C note's obligations 1 and 2 as far as Q2 can meet them?
**Q5.** Row by row: does each construction match its recipe in §6.2? R11 (row 7) and R12 (rows 13, 14) especially.
**Q6.** Streams: do they meet line 333 ("every case, level and seed map has its own stream derived from the ensemble master") and line 330 (independence within a case; shared draws made once)? Any two distinct objects that share a stream, or any dependence on acceptance?
**Q7.** The scope split: is anything left to Q4 that must be in the generator, or the reverse?
**Q8.** Can you construct a fault in either module that the tests would not catch?
**Q9.** Do you see any platform dependence in the tests or the modules that could fail the canonical machine (Windows, Python 3.14.4)?
**Q10.** The twelve readings: build declarations, or rulings for Mike?
**Q11.** Please confirm that the seventeen placed f9 modules in this zip are byte-identical to the pin.
**Q12.** Anything else.
