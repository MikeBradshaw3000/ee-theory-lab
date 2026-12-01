# L2 — Flight 9 qualification, Q1 build review, round 1

**Date:** 2026-11-30  
**Reviewer:** L2, adversarial module review  
**Decision authority:** Mike  
**Disposition:** NOT SOUND — one blocking implementation finding, D1; one accompanying disclosure correction, R1.

## 1. Reviewed object and evidence boundary

The reviewed archive is **f9_q1_build_round1_L2.zip**.

**Archive SHA-256:** `1c0fe731e5eddc3d85696b59c4692f7ee12a20e88e59a98d1058389a81f628c0`

Receipt verification found 98 payload files and 99 files including `MANIFEST.txt`. Every payload digest matched its manifest entry. The archive digest matched Mike's supplied value; there were no duplicate, missing, or unlisted payload paths, and ZIP CRC verification passed. A second digest check after the review found all 98 payload files unchanged.

| Object | SHA-256 |
|---|---|
| `MANIFEST.txt` | `0f448a4cfc9be93d82f46333d05bca1ac7dce1bfe469b8768597dcceb07f1831` |
| Q1 charge, `L1_TO_L2_F9_Q1_BUILD_PACKET_2026-11-30.md` | `393a493adff910e6cbc43b6d85014d48663a20b1e3c72fdfaf2e968951eb2679` |
| Frozen contract, `FLIGHT_9_CONTRACT_v0_7.md` | `60cf50fc8936abef7f92ef20ad3ab7f6d12e6e1dbdbd2d8f963058c09e73d168` |
| Reviewed `certification.py` | `9f013f4926edde9b1b2ae741986fe33674932ad3a2302256f7360391538ca928` |
| Reviewed `test_f9_q1.py` | `04b8032e961a8e1d1fbfa01592ff887eb9e9a04f7cde0e72779eaf8be0720e9f` |
| Certification declaration literal | `92f5a289322ec3ec7c49f2e559f1b597d91ad16bdaaaccc41d73029969097420` |

The repository pin asserted by the charge is `85f78e00f47b44f9c59e3b3e29bf44e17f67e4a4`. This review binds the supplied archive bytes. The packet's placed-source digest checks passed; I did not independently authenticate that pin against the remote repository.

### Source key

References below identify files inside the reviewed archive. Line numbers refer to those bytes.

| Key | Archive path |
|---|---|
| C | `flights/mfa_fidelity/contracts/flight9/FLIGHT_9_CONTRACT_v0_7.md` |
| F | `flights/mfa_fidelity/contracts/flight9/FLIGHT_9_FREEZE_RECORD.md` |
| P | `flights/mfa_fidelity/build_records/L1_TO_L2_F9_Q1_BUILD_PACKET_2026-11-30.md` |
| K | `flights/mfa_fidelity/instrument/mfa_instrument/f9/certification.py` |
| T | `flights/mfa_fidelity/instrument/tests/test_f9_q1.py` |
| E | `flights/mfa_fidelity/instrument/mfa_instrument/f9/evaluator.py` |
| I002 | `flights/mfa_fidelity/rulings/F9_INTERPRETATION_002_FIDELITY_SUMMARIES.md` |
| M6P | `flights/mfa_fidelity/build_records/F9_M6C_PLACEMENT_NOTE_2026-11-24.md` |

The contract's DRAFT/PROPOSED markers do not make its qualification law discretionary: the freeze record ratifies the generator, population mean, qualification contents, and reference-state rule. [F, §§1 and 3, items 7 and 19.]

## 2. Disposition and execution evidence

**Q1 is incomplete for its stated row-15 responsibility.** Its `sample_geometry` function accepts integer tail counts, but §6.2 generates continuous clipped-Gaussian occupancy maps. A valid sample from that declared domain is rejected. Converting the sample to integer counts can change its occupied region and its reference state, so that conversion cannot be introduced as a neutral interface adapter. This is D1 and is sufficient for the adverse disposition. [C, §6.2, generator declaration and paragraph after the error table; K, lines 327–334; reproduction in §3 below.]

The independent search and discrepancy implementation otherwise passed the inspected checks. In particular, I found no defect in the all-contour minimum, the lowest-level tie, torus distances, component terms, band endpoints, or reference-state branching on the accepted input domain. Option B meets the independence sentence in §6.0. The numerical behavior near θ requires an accurate disclosure, discussed in §4; I do not make exact real-arithmetic agreement an additional, unstated acceptance condition.

### Checks executed for this review

| Check | Result and scope |
|---|---|
| Supplied Q1 suite | **19 passed, 1 environment warning, in 119.81 seconds**, using Python 3.12.14, NumPy 2.3.5, and pytest 9.2.0. The warning concerned an installed pytest plugin's deprecated API, not a Q1 assertion. |
| Reference-state count branches | Independent expected-branch comparison for **all 501,501** nonnegative integer triples `(n_I, n_C, n_A)` summing to 1,000: all matched. |
| Actual continuous-sample domain | The constructed §6.2 sample in §3 was rejected by Q1; its unquantized region was empty, while nearest-integer count conversion produced 3,800 occupied cells and 200 bonds. |
| Float/exact plateau comparison | The two representations in §4 produced, respectively, no edge and an informative 4,800-cell region with Δ* = 0. This establishes numerical sensitivity under the disclosed arithmetic. |
| Clipped-mean numerical examination | Independent high-precision comparisons and endpoint/layout probes found ordinary floating error, including the cancellation example in §4, but no separate substantial formula defect or valid-input crash in the examined range. |
| Source separation and byte integrity | The supplied suite's placed-byte and import checks passed; direct dependency inspection found no evaluator search or discrepancy call reachable from Q1. All payload hashes still matched after review. |

The supplied suite includes the strip fixture's six stated values, the displaced-loop component case, independent double-loop distances, quantile checks, whole-family comparisons with the unpruned evaluator, tie and state-order cases, and integer-sample integration. Passing those tests supports the implemented domain; it does not cover a sample domain the tests explicitly reject. [T, tests for the strip fixture, displaced loop, distances, translations, and sample geometry.]

L1's supplied records report 335 tests passed across M1 through Q1 in 1,745.17 seconds and 35 of 35 mutations caught. I inspected those recorded outcomes but did not rerun the entire historical suite or the mutation campaign. They remain L1's evidence, separate from the 19-test execution above. [P, §7; `build_records/f9_m1_to_q1_container_2026-11-30.txt`; `build_records/f9_q1_mutation_check_2026-11-30.txt`, all under `flights/mfa_fidelity/`.]

All additional examples here are constructed apparatus checks. They use no rule output, calibration census, qualification ensemble, or scientific scoring run.

## 3. D1 — The row-15 sample geometry cannot accept the declared qualification samples

**Classification:** blocking implementation/completeness defect in Q1.  
**Affected interface:** `sample_geometry`, K lines 327–334.  
**Affected claim:** Q1 implements the recomputation needed by §6.2 row 15, condition (3).

### 3.1 The required object and the implemented object differ

The frozen qualification generator defines each seed map by

\[
X_s=\operatorname{clip}(\mu^0+\sigma Z_s,0,1).
\]

These are occupancy values in `[0,1]`. The generator specifies neither rounding to multiples of 1/1,000 nor an additional binomial observation step. Its population mean is the clipped-normal expectation that Q1 already implements. Row 15 then requires the certifying code to recompute the actual sample's region counts and bond count. [C, §6.2, lines 312–313 and 370.]

Q1 instead requires an integer array of shape `(40,100,100)` with entries in `[0,1000]`. It sums those integers and divides implicitly by `40*1000` through `IntegerMap`. That is appropriate for lattice tail-count samples and deterministic count fixtures, but it excludes the continuous samples of §6.2. The test expressly rejects a float array rather than exercising the generator's sample type. [K, lines 327–334; T, `test_sample_geometry_is_the_evaluators_region`, lines 347–359.]

This is a current Q1 obligation, not a demand that Q1 generate cases. P §3 names sample-region recomputation as one of Q1's outputs. Q2 may own sample generation, but a complete Q1 reference interface must be able to consume what the frozen generator produces.

### 3.2 Reproduction on a row-15 constant-map construction

The following code runs from the packet's `flights/mfa_fidelity/instrument` directory. The values of σ and ℓ are illustrative admissible calibration outputs, not claims about a calibration census.

```python
import numpy as np
from mfa_instrument.f9 import certification as K

c, sigma = 0.13, 0.05
population_value = float(
    K.clipped_normal_mean(np.array([c]), np.array([sigma]))[0]
)
assert abs(population_value - K.THETA) >= 0.06

sample = np.full((40, 100, 100), 0.1, dtype=np.float64)
sample[:, 20:60, :] = 0.1996
sample += ((np.arange(40, dtype=np.float64) - 19.5) * 1e-6)[:, None, None]

z = (sample - c) / sigma
assert np.array_equal(sample, np.clip(c + sigma * z, 0.0, 1.0))
assert float(sample.max()) < K.THETA

try:
    K.sample_geometry(sample)
except K.F9CertificationError as exc:
    print(type(exc).__name__ + ': ' + str(exc))

rounded = np.rint(1000 * sample).astype(np.int64)
print(K.sample_geometry(rounded))
```

Observed values:

| Quantity | Value |
|---|---:|
| Pre-noise constant `c` | 0.13 |
| `sigma_seed(c)` for this construction | 0.05 |
| Clipped population value `a(c)` | 0.13007319401860085 |
| `abs(a(c) - θ)` | 0.06992680598139916 |
| Minimum sample entry | 0.0999805 |
| Maximum sample entry | 0.1996195 |
| Minimum constructed `z` | approximately −0.60039 |
| Maximum constructed `z` | 1.39239 |

The population map is constant and satisfies the row-15 constant quota's distance condition. With ℓ_c = 0 and positive σ, the Gaussian law has positive density in a sufficiently small open neighborhood of the constructed finite vector `z`. Thus this is a sample-domain witness for the frozen law, rather than a different proposed noise law. Its exact numerical vector need not have positive point probability; the same geometric distinction persists in an open neighborhood. [C, §6.2, generator and constant-map recipe; executed reproduction above.]

Every sample entry is below θ. Therefore every seed average and every spatial box average is below θ. The actual sample has zero occupied cells, zero bonds, and reference state **L3 / not informative / `no edge at θ`** for a nonempty family.

Q1 returns instead:

```text
F9CertificationError: a sample is (n_seeds, L, L) integer tail counts
```

After nearest-integer count conversion, the same helper returns:

```text
{'region_cells': 3800, 'complement_cells': 6200, 'bonds': 200}
```

That geometry passes step 4. The conversion has made the stripe's interior exactly θ and included it. An unavailable sample has become informative before any contour fit or bootstrap decision. This difference is much larger than binary floating roundoff: the highest raw value is still approximately 0.00038 below θ. [C, §5.5 steps 1–4; executed reproduction.]

### 3.3 Required repair and closure evidence

Provide an independent sample-geometry path for the **actual unquantized occupancy maps** of §6.2. Retain the exact integer-count path for lattice samples and deterministic count fixtures. The public input contract must distinguish the two representations clearly; admitting float probabilities must not make out-of-range floating count arrays look like valid occupancy maps.

Declare and test the seed aggregation and periodic spatial averaging used for the continuous path. It must use all 40 supplied seed maps and compute the region and its geometry independently of the evaluator's returned cause. A repair should demonstrate:

1. Valid float64 occupancy samples in `[0,1]` are accepted, including the sample above, which must have an empty region.
2. Invalid dimensions, nonfinite values, and values outside the occupancy range are refused as apparatus inputs.
3. A test distinguishes the continuous sample from a quantized substitute and would catch an internal `round(1000*X)` adapter.
4. The existing integer-count behavior, exact integer ties, and reference-state branch tests still pass.

The placed evaluator's public input validator also rejects continuous samples. That is a pre-existing interface limitation, not a newly introduced Q1 edit. It nevertheless has to be resolved explicitly at the Q2 integration boundary: the evaluator must receive the same declared sample object whose population truth is certified. A qualification-only substitute cannot silently test a different procedure and then qualify the placed one. [E, lines 128–137 and 411–425; C, §§6.0–6.2.]

This review does not prescribe an unreviewed edit to placed evaluator bytes. It requires Q1's missing reference path now and an explicit integration obligation for Q2. If L1 instead proposes rounding, binomialization, or another change to the frozen sample law, that is a proposal for Mike under the project's change process; it is not a build adapter licensed by this review. The population formula would also have to describe the altered generator. [F, §5; C, §6.0.]

## 4. R1 — Correct the numerical disclosure; retain the declared arithmetic

**Classification:** disclosure correction, not a second independent implementation blocker.  
**Affected material:** P, Q1-12 and reading 3; corresponding numerical limitations in the build record.

### 4.1 A θ-sensitive population can change state, not merely band

I reproduced the following comparison:

```python
import numpy as np
from mfa_instrument.f9 import certification as K

p = np.full((100, 100), 0.1, dtype=np.float64)
p[:50, :] = 0.2

total = np.ones((100, 100), dtype=np.int64)
total[:50, :] = 2

omega = np.zeros((100, 100), dtype=np.float64)
omega[1:49, :] = 1.0
families = {'Y': K.CertifiedFamily(omega)}

floating = K.certify_level(p, families)
exact = K.certify_level(K.IntegerMap(total, 10), families)
```

| Certificate field | Declared float path | Exact decimal-rational map |
|---|---:|---:|
| Region cells | 0 | 4,800 |
| Bonds | 0 | 200 |
| Component sizes | unavailable | 100, 100 |
| Informative | false | true |
| Cause | `no edge at θ` | none |
| Δ* | unavailable | 0.0 |
| Band | unavailable | `0` |
| Near-θ diagnostic count | 4,800 | 0 under the exact-map convention |

The plateau's interior has an ordered floating mean of `0.19999999999999998`; its mathematical mean is 0.2. The example establishes that a minute numerical change can alter geometry, component structure, informativeness, and whether a discrepancy is computed at all. This is a stronger limitation than only saying that a candidate whose Δ* is at a band's endpoint can change acceptance. [K, lines 169–189 and 289–323; executed reproduction.]

The clipped-mean formula also incurs ordinary cancellation. For example, with `m = np.nextafter(0.2, 1.0)` and `sigma = 0.001`, the implementation returns `0.19999999999999996`; a high-precision evaluation rounds to `0.20000000000000004`. At `m = 0`, `sigma = 1e-20`, it returns zero rather than the approximately `3.989422804e-21` positive expectation. These are small absolute errors, but a threshold can amplify them. Improving only the nine-term sum would not establish exact population classification throughout the pipeline. [K, lines 145–164; independent numerical probes.]

### 4.2 Why this is not an added exactness gate

I accept Q1-3 as the explicitly declared finite-arithmetic implementation. The comparison includes ties **in the computed smoothed array**, and neither §6.0 nor the present declaration specifies a rigorous error bound or an exact-real threshold oracle. The analogous floating accumulation was already accepted for §5.5 geometry on the closure map: I002 leaves its accumulation order to build declarations, and M6P explicitly records acceptance of the constant-0.2 behavior. I002 is a fidelity ruling, not an automatic extension of authority to all qualification choices; nevertheless, the documented arithmetic and the absence of a stronger Q1 precision requirement do not support imposing exact rational agreement as a new implicit gate here. [I002, Point 6 and “Consequences”; M6P, §3, line 57; P, Q1-3 and Q1-12.]

A stronger requirement would have to cover the clipped mean, averaging, threshold comparison, and the treatment of numerically unresolved cases together. It should be specified openly if wanted. The present finding does not require that new numerical policy, a threshold tolerance, or an exact-arithmetic rewrite.

### 4.3 Required wording corrections

Revise the disclosure to state that rounding near θ can change the **population region, its informative state, component checks, Δ*, and consequent acceptance**, even when the resulting discrepancies would not be close to a band endpoint. The near-θ count is a diagnostic, not an error bound or a certificate of robustness.

Correct the statement that everything after the region is integer arithmetic or square roots of integers: the 0.95 quantile also performs floating interpolation, and level labels use floating arithmetic. These operations are visible in the declared implementation and are acceptable; the description should name them accurately. [K, lines 224–230 and 279–280; P, Q1-6 and Q1-12.]

Finally, the two constant-map rows do **not** both keep accepted cases away from θ. Row 15's constant quota requires `abs(a(c)-θ) >= 0.06`; row 25 deliberately accepts `abs(a(c)-θ) < 0.06`, including arbitrarily close values. For a constant map, either a full or empty region still has the `no edge at θ` type, but the domain explanation in reading 3 must distinguish these rows. [C, §6.2, constant-map recipe and row 25; P, §5, reading 3.]

**Do not introduce a blanket discard of candidates having any cell within `1e-9` of θ.** That would add an acceptance condition and change the frozen ensembles, budgets, and potentially stratum attainability. It is not implied by recording the diagnostic. Such a change would require a separate decision and applicable governance treatment. [C, §6.2, assignment and candidate-budget rules.]

## 5. Answers to the ten review questions

### Q1 — Independence and shared tracing

**Option B is acceptable.** Section 6.0 requires independence from the evaluator's pruned search. Q1 has no route into the evaluator's search, distance grid, quantile, component discrepancy calculation, or tie selection. It builds the pairwise distances and all required terms independently and traverses every family member. Sharing the registered `Family` and `geometry.edge` implements Mike's selected B architecture. The additional imports of configuration and terrain supply constants, declaration checks, and labels; “shares only two” should be read as the shared family/tracing machinery, not a literal count of imported modules. [C, §6.0; P, §2; K, imports and lines 233–323.]

Shared tracing remains a common dependency: a wrong component partition could affect both implementations. Q1's independent bond count checks the number of bonds, not the correctness of their partition. I accept that risk under B. The corner, hole, wrapping-strip, and component-size known answers remain necessary corpus coverage; evaluator agreement alone cannot establish their correctness. No move to option C is required. [C, §6.1 classes 15–16 and 21; K, `Bonds`; T, geometry and component fixtures.]

### Q2 — Does `certify_level` implement the truth pipeline?

Within its declared numerical input convention, yes: it thresholds the smoothed supplied population map, applies the population step-4 state, gives an empty family per-index precedence, and otherwise computes the complete-family minimum and its terms. The exact integer representation preserves its rational threshold comparison. I found no distinct search, minimizer, or valid-domain state-order counterexample. The numerical plateau difference is the limitation in §4, not an undisclosed search shortcut. [K, lines 177–189 and 289–323.]

The function cannot establish that an arbitrary supplied array actually is the population mean of a named generator. Q2 must bind that provenance and use the clipped population mean, not a nominal displacement or the pre-noise map. D1 concerns the separate sample-reference part of Q1. [C, §6.0; P, §§3 and 6.]

### Q3 — S, distances, components, and quantile

**Acceptable.** Doubled midpoint coordinates keep torus squared distances integer; all bond pairs are examined. Each direction's nearest distance is to the entire opposite edge. The maximum includes both global terms and every component term with at least 40 bonds. Smaller components remain in the global terms. The rational `divmod(19*(n-1),20)` positions implement the stated linear 0.95 quantile. The inspected code and executed fixtures revealed no discrepancy from step 6 within that arithmetic. [C, §5.5 step 6; K, lines 210–257; T, distance, S, strip, and displaced-loop tests.]

### Q4 — Float threshold and near-θ discards

**Accept the declared float threshold; require the R1 disclosure correction.** It is not an exact-real certificate near a numerical boundary. Do not add the proposed `1e-9` rejection rule. Row 15's constant-domain exclusion does not protect all other rows, and row 25 explicitly studies the near band. [§4 above; C, §6.2.]

### Q5 — Clipped normal mean

**The formula and σ = 0 branch are correct.** They match the frozen population-mean declaration. The implementation behaves sensibly at m = 0 and m = 1 at ordinary noise scales, and the supplied numerical-integration and symmetry tests passed. The small-σ cancellation examples in §4 limit claims of relative accuracy and threshold robustness; they do not establish a separate large-error formula defect. A more stable numerical form is possible, but no unannounced precision standard is imposed by this review. [C, §6.2; K, lines 145–164; T, `test_clipped_normal_mean`.]

### Q6 — Reference state and missing inputs

**The reference decision logic is correct on its admitted domain; its sample input path is incomplete.** Region size determines complement size because N = 10,000. Family size, region cells, bonds, and the three persisted counts suffice for the requested state reference after apparatus validity is handled. All 501,501 valid informative count triples matched the independently written branch rule. Empty-family precedence, empty/full L3, under-resolved L4, more-than-50-invalid L5, and the 950 thresholds agree with §7. [C, §7; K, lines 337–353; execution evidence in §2.]

The absent capability is recomputation from continuous §6.2 samples, established by D1. Separately, this helper is not a complete validator of an evaluator record. Q4 must catch missing or corrupt records and implement all three row-15 error conditions. Ignoring irrelevant resample counts for an empty family cannot bypass apparatus checks. [C, §6.2, paragraph after the error table.]

### Q7 — Bands

**Acceptable without changes.** All six intervals match the contract, including their open and closed endpoints: `[0,0.5]`, `[0.9,1.1]`, `(1.1,1.9)`, `[1.9,2.0]`, `(2.0,2.9)`, and `[2.9,3.5]`. Values in the gaps or above 3.5 correctly have no band. The band and the `Δ* <= 2.0` decision remain separate. [C, §6.2; K, `BANDS` and `band`; T, endpoint test.]

### Q8 — Declarations and six readings

The itemized dispositions are in §§6–7 below. They distinguish the correct reference-state branch rule from its incomplete sample-domain implementation and preserve the explicitly declared numerical convention.

### Q9 — Four-module plan

**Acceptable, with D1 repaired inside Q1.** Q1 should supply the independent sample geometry needed by its advertised row-15 reference. It need not generate samples, construct all 24 corpus classes, apply row acceptance, assemble arm/flight truth, manage budgets, or join qualification results. Those remain Q2, Q3, and Q4 as proposed. The sample representation and evaluator interface must be explicit integration contracts, so the module split does not leave a gap between the frozen generator and the scored procedure. [P, §§1 and 3; C, §§6.0–6.2.]

### Q10 — Further observations

The missing Q3 TC and TD-1-2 known answers are appropriately disclosed as future corpus work; they are not additional Q1 blockers. A complete-family minimizer and label reported by the certifier are truth diagnostics, not authority to promote an adverse evaluator's descriptive value into scored λ*. Q4 also must retain the row-15 rules that any decisive map-state result is an error, wrong causes are errors, multiple triggering conditions count once per case, and constant-index cases require their specified output. [P, §6.3; C, §5.5 step 7 and §6.2.]

## 6. Declaration dispositions Q1-1 through Q1-12

| Declaration | Disposition | Reason / obligation |
|---|---|---|
| Q1-1 — independence | **ACCEPTABLE** | B meets §6.0. Keep the shared-tracing limitation explicit; agreement does not independently validate that shared dependency. |
| Q1-2 — clipped mean | **ACCEPTABLE** | Correct formula, domain, and σ = 0 branch. Numerical limitations are covered by R1, not a new exactness gate. |
| Q1-3 — float population map | **ACCEPTABLE** | The stated accumulation and comparison are implemented and consistent with the disclosed finite-arithmetic convention. R1 must accurately state its consequences. |
| Q1-4 — exact population map | **ACCEPTABLE** | Integer comparison includes rational ties. The admitted units bound keeps the nine-term sum and scaled comparison within signed 64-bit capacity. |
| Q1-5 — population step 4 | **ACCEPTABLE** | Both cell minima and the bond minimum are correct; counted bonds must equal traced bonds. This does not independently validate component labels. |
| Q1-6 — distances and quantile | **ACCEPTABLE** | Every pair, periodic doubled coordinates, square-root conversion, and declared interpolation agree with step 6. |
| Q1-7 — S | **ACCEPTABLE** | Both global terms and all resolved component terms are present; distances use the whole opposite edge. |
| Q1-8 — minimum | **ACCEPTABLE** | Every registered contour is examined; strict improvement keeps the lowest tied level; no ε-based stop is used. |
| Q1-9 — state order | **ACCEPTABLE** | Empty family precedes the population map's scientific state per index. The map's own state remains separately visible. |
| Q1-10 — bands | **ACCEPTABLE** | The six intervals and their endpoint inclusions match §6.2 exactly. |
| Q1-11 — reference state | **REQUIRES CHANGE for the claimed row-15 implementation** | The branch rule itself is accepted. Its supporting sample recomputation must admit the actual continuous sample law; D1. |
| Q1-12 — machine/numerical disclosure | **REQUIRES CHANGE in wording; not an independent implementation blocker** | Extend the disclosure to geometry and state changes, include floating interpolation/labels, and accurately distinguish rows 15 and 25; R1. |

These dispositions concern the reviewed build. They do not themselves perform Mike's outstanding governance ratification. [P, §4.]

## 7. Dispositions of the six readings

| Reading | Disposition | Build declaration or ruling for Mike? |
|---|---|---|
| 1. “Complete family” is the placed family on the comparison array | **ACCEPTABLE** | **Build declaration implementing existing text.** Completeness is for the registered comparison array, not the raw index. [C, §5.5 step 5.] |
| 2. “Traced into components” uses the placed tracing | **ACCEPTABLE** | **Build declaration implementing Mike's already-selected B.** No new ruling to impose C. [P, §2.] |
| 3. Float accumulation and comparison determine the region | **ACCEPTABLE as the numerical convention; explanation REQUIRES CHANGE under R1** | **Build declaration**, not a newly required exactness ruling. Adding a tolerance, a candidate-discard condition, or a stronger numerical truth policy would be a separate choice requiring appropriate authority. |
| 4. Constant-index reference ignores resample counts | **ACCEPTABLE** | **Build declaration implementing row 15.** The cause does not depend on a valid sample; Q4 separately checks apparatus validity and output correctness. [C, §6.2, paragraph after table.] |
| 5. Adverse reference has no level code | **ACCEPTABLE at this boundary** | **Build declaration with an integration obligation.** Either index can be adverse under step 9; own-index L7 labeling needs harness context. The helper still returns the adverse status. [C, §5.5 step 9 and §7.] |
| 6. Under-resolved covers either side under 100 cells or edge under 40 bonds | **ACCEPTABLE** | **Build declaration implementing existing text.** Empty/full remains L3 before L4. [C, §5.5 step 4 and §7.] |

The D1 repair preserves the frozen continuous sample law and does not require a new generator ruling. Choosing a different sample law would.

## 8. Return conditions

Return a repair packet with the independent continuous-sample geometry path, explicit representation/aggregation declarations, and discriminating tests that close D1 while preserving the integer path. Include the R1 disclosure corrections and identify how the Q2 evaluator interface will consume the same unquantized sample object. Any proposed edit to placed source should be identified as such and reviewed on its changed bytes.

The accepted Q1 search, discrepancy, band, and state-branch findings stand unless the repair changes them. This disposition is a module build review; it neither closes qualification nor authorizes a scientific run.

FINAL VERDICT: NOT SOUND
