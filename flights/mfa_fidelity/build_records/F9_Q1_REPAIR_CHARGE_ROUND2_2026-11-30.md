# Flight 9 — Q1 repair charge, round 2

**Date:** 2026-11-30
**To:** L1, Q1 builder
**Decision authority:** Mike
**Status:** FINAL — approved by Mike 2026-11-30
**Responds to:** `L2_F9_Q1_ROUND1_REVIEW_2026-11-30.md` (disposition NOT SOUND: D1 blocking, R1 disclosure correction)
**Reviewed archive bound by L2:** `f9_q1_build_round1_L2.zip`, SHA-256 `1c0fe731e5eddc3d85696b59c4692f7ee12a20e88e59a98d1058389a81f628c0`

---

## 1. Governance constraints (binding on this repair)

1. **The frozen contract is unchanged.** `FLIGHT_9_CONTRACT_v0_7.md` and its freeze record govern. The §6.2 sample law, `X_s = clip(μ⁰ + σZ_s, 0, 1)`, is not to be altered.
2. **No quantizing adapter.** Do not round, binomialize, or otherwise convert continuous samples to integer tail counts anywhere on the row-15 reference path, whether in the public interface or internally.
3. **No new acceptance conditions.** Do not add a tolerance around θ, a near-θ candidate discard (including the `1e-9` rule raised in Q1-12), or any exact-arithmetic gate. The declared finite-arithmetic convention (Q1-3) stands.
4. **Placed bytes.** Do not edit placed evaluator source in this repair. If you conclude that a placed-byte edit is needed at the Q2 boundary, identify it as a proposal (see §4). It will be reviewed on its changed bytes and decided by Mike.
5. **Accepted findings stand.** Q1-1 through Q1-10, readings 1, 2, 4, 5 and 6, and the accepted search, discrepancy, band and state-branch logic are not reopened. Any change to code that implements them must be called out and re-tested.

## 2. D1 — Continuous-sample geometry path (blocking)

### 2.1 Required capability

Add an independent sample-geometry path that consumes the **actual unquantized occupancy maps** produced by the §6.2 generator. Keep the existing exact integer tail-count path for lattice samples and deterministic count fixtures.

### 2.2 Input contract

- Make the two representations explicitly distinct in the public interface, using separate entry points or explicit wrapper types. Do not dispatch on dtype alone.
- **Continuous path accepts:** a float64 array of shape `(40, 100, 100)` with every value finite and in `[0, 1]`.
- **Continuous path refuses** (raising `F9CertificationError` as an apparatus input error):
  - a wrong number of dimensions, a wrong seed count or a wrong lattice size;
  - NaN or ±inf;
  - any value outside `[0, 1]`, including a count-scaled array such as values up to 1000;
  - non-float input passed to the continuous entry point.
- **Integer path:** behaviour unchanged. It must still reject float input.

### 2.3 Declarations required (new Q1-13; revised Q1-11)

- **Q1-13 — continuous sample representation.** State:
  - the seed aggregation, which must use all 40 supplied maps;
  - the periodic spatial averaging;
  - the accumulation order and the threshold comparison.

  Cite the contract text each step implements, by section and line. Declare that the comparison follows the Q1-3 floating convention.
- **Q1-11 — revised.** Keep the accepted branch rule. State that the reference state is supported for both sample representations, and cite Q1-13.
- **Independence.** Confirm that the continuous path computes the region and its geometry without calling evaluator search, discrepancy or cause code. Shared `Family` and `geometry.edge` remain permitted under Option B.

### 2.4 Required tests

1. **L2 witness.** L2's constructed sample (review §3.2) is accepted by the continuous path and returns:
   - 0 region cells;
   - 0 bonds;
   - reference state L3 / not informative / `no edge at θ` for a nonempty family.
2. **Quantization detector.** A test that fails if the continuous path internally applies `round(1000*X)` or any equivalent count conversion. L2's witness, whose rounded form yields 3,800 cells and 200 bonds, is sufficient if asserted against the continuous result.
3. **Refusals.** One test per refusal class in §2.2.
4. **Cross-representation agreement away from θ.** For samples whose values are exact multiples of 1/1000 and whose averaged cells are all at least a declared margin from θ, the continuous and integer paths return identical region cells, complement cells and bonds.

   Do not assert agreement on samples with averaged values at or near θ. That is the documented R1 sensitivity, and asserting agreement there would build an exactness gate in by the back door.
5. **Regression.** All existing tests pass unchanged, including the integer-count behaviour, exact integer ties, the 501,501-triple reference-state branches and all six band endpoints.

### 2.5 Mutation check

Extend the Q1 mutation campaign with at least these mutants and report whether each is caught:

- (a) an internal round-to-counts adapter;
- (b) dropping one seed map from aggregation;
- (c) non-periodic spatial averaging;
- (d) a `<=` versus `<` swap in the continuous threshold comparison;
- (e) silently accepting values outside `[0, 1]`.

## 3. R1 — Disclosure corrections (wording only)

Revise Q1-12 and P §5 reading 3:

1. **Scope of near-θ sensitivity.** Floating rounding near θ can change:
   - the population region;
   - its informative state;
   - component checks;
   - whether Δ* is computed;
   - consequent acceptance.

   This can happen even when the resulting discrepancies are far from a band endpoint. Cite L2's plateau example: 0 cells, not informative, under the float path versus 4,800 cells and Δ* = 0 under the exact map. The near-θ count is a diagnostic. It is not an error bound or a robustness certificate.
2. **Floating operations after the region.** Remove the statement that everything after the region is integer arithmetic or square roots of integers. Name:
   - the floating interpolation in the 0.95 quantile;
   - the floating arithmetic in level labels.
3. **Rows 15 vs 25.** Distinguish the two rows:
   - Row 15's constant quota requires `|a(c) − θ| ≥ 0.06`.
   - Row 25 deliberately admits `|a(c) − θ| < 0.06`, including arbitrarily close values.
   - For constant maps, a full or empty region still has type `no edge at θ`.
4. **Clipped-mean cancellation.** Add L2's small-σ examples as known limitations of relative accuracy. Do not claim exact population classification.

## 4. Q2 integration obligation (declaration, not implementation)

The placed evaluator's public validator also rejects continuous samples (L2 citing E, lines 128–137 and 411–425). This is pre-existing, not a Q1 regression, but it must be resolved explicitly before Q2.

Provide a short integration declaration that:

- states that the evaluator must receive the **same declared sample object** whose population truth is certified, so that no qualification-only substitute is used;
- lists the candidate ways to achieve this and identifies which ones would change placed bytes;
- for any option that edits placed source, names the files and functions affected, so the edit can be reviewed on its changed bytes and decided by Mike.

Do not implement the evaluator change in this repair.

## 5. Return packet contents

- Repaired `certification.py` and `test_f9_q1.py`, with the new declarations Q1-13 and revised Q1-11 and Q1-12.
- The R1 wording corrections.
- The §4 integration declaration.
- A test-run log including the interpreter and library versions.
- The mutation-check results for §2.5.
- A new archive with `MANIFEST.txt` and per-file SHA-256 digests.
- A list of every changed file, with old and new hashes.

## 6. Numerical policy — APPROVED BY MIKE, 2026-11-30

No stricter numerical policy is adopted at this time. Q2 will report the existing near-θ diagnostic count for every generated qualification case, as a disclosed exposure measure, broken out by row and with row 25 reported separately.

The diagnostic is not an acceptance condition and removes no cases. If the reported exposure is material, Mike may consider a numerical policy at that point, as a separate decision under the project's change process.
