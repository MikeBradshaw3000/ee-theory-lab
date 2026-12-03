# L2 — Flight 9 Q2 round 1 review

Archive: `f9_q2_build_round1_L2.zip`

SHA-256 (computed): `884344f5b21f799d9951d1fc7d9ee91218c65b653e9e07b7812292539a616c00`.

MANIFEST.txt SHA-256 (computed): `9c24a3dbde395b21ea2f95b680b114e2fc734ff55b2e0b646a707a05833ade19`. All 102 manifest entries passed sha256sum -c; 103 archive files including manifest. Row 100 independently confirmed: `e6cb5e8464452cb5e7107383b581a8d886005787eb088f1dd6c9d8a8824128fc`. Match.

## Disposition

Two blocking issues: the lookup binning changes the frozen generator's step function on a nonzero-width interval (D1), and the calibration record identity does not cover or validate all its reported content (D2). The numerical calibration core and candidate constructions otherwise have a defensible implementation. This is a build review, not a run authorization.

## Q1 — Calibration transformations

For nonempty valid pools, the integer statistics implement the stated formulas. With T = sum c, the sample variance of c/1000 is (40 sum c² − T²)/(40×39×10⁶). R = 40c − T cancels the common residual scale from numerator and denominator. The rolls take periodic neighbours; no spatial mean is removed. The per-element int64 sums are safe: even the loose bound |R| ≤ 40000 gives numerator magnitude ≤ 400000×2×40000² = 1.28×10^15, below 2^63; accumulation across elements is in Python integers. Pool medians and interpolation are correct. The integer threshold comparisons correctly include equality at 0.99. A constructed pool with the first twenty seed maps uniformly 100 and the rest zero returned both few-bins and rho stop, as expected. An empty iterable raises rather than producing a typed stop record; the prescribed census cannot be empty, so require the runner to establish completeness rather than silently treating an empty input as a calibration. D2 below concerns the record, not these statistics.

## Q2 — Bin rule (D1)

Decision 4 authorizes upper-bin ownership of an exact edge. It does not logically authorize shifting the edge by half a micro-unit. Executed counterexample: `K.bins_of(np.array([.0999996,.1]))` returned `[5,5]`. Under the declared half-open intervals the first value belongs to bin 4, the second to bin 5. A synthetic table with distinct values in these bins therefore changes sigma and the clipped population mean as well as the sample. Continuous c0/c1 draws and scaled arrays are not constrained to the micro-unit grid. The test at line 104 expressly enforces the changed law. This is not merely a floating-point representation correction.

Repair: compare against an explicitly constructed float64 edge table (e.g. k/50 for k=1..49, searchsorted side='right'); keep the exact integer pool-cell path. Test each edge and its adjacent representable floats, plus .0999996. Document the representable-edge convention, including the strip's 0.10+0.20. Alternatively obtain an identified interpretation explicitly authorizing the shifted boundaries, not merely the existing edge decision. Do not choose based on calibration output. I recommend the former. The endpoint convention itself is a legitimate build declaration; the finite-width reassignment is not.

## Q3 — Noise

For even L=100 and q=exp(-1/ell), the ring covariance has Fourier eigenvalues `(1-q²)(1-(-1)^k q^50)/(1-2q cos(2πk/100)+q²)`, positive for 0<q<1. The 2D covariance is the tensor product of the two ring covariances. Multiplying the Fourier coefficients of iid standard normals by the square root of the product eigenvalues and inverse transforming therefore gives the required covariance, unit diagonal and Gaussian law in exact arithmetic. The independent branch at ell=0 is correct. The calibration upper limit is strictly below -1/log(.99), about 99.4992. Very small ell makes the off-diagonal kernel vanish numerically, not a meaningful covariance discrepancy at float64 resolution. No mathematical counterexample in the calibration range found. The FFT implementation is numerical, not a claim of exact real arithmetic; the dense operator test is appropriate.

## Q4 — Sample and continuous handoff

`sample` uses each seed's own key, clips without rounding, and returns plain float64 with write flag off. `population` delegates to the placed clipped-normal mean. Conditional on D1, the sample law is correct. The write flag prevents ordinary accidental writes, not a hostile caller resetting the flag on an owning array. Q4 must generate once, pass the same object to both entries, retain the actual sample identity and prevent mutation between calls. The Q2 handoff test demonstrates feasibility, not runner compliance. No need to alter the scored entry here.

## Q5 — Construction audit

Compared ROWS and candidate branches against contract lines 312–333 and the error table. The following are construction dispositions, not claims of accepted truth:

| Row | Construction checked |
|---|---|
| 1 | Drawn translation, band 1 |
| 2 | Same proposal, intermediate band |
| 3 | Same proposal, band 2 |
| 4 | Same proposal, intermediate band |
| 5 | Same proposal, band 3 |
| 6 | Untranslated |
| 7 | Drawn translation, adverse sensitivity; no fixed shift required |
| 8 | b=11 absent island |
| 9 | b=12 absent island |
| 10 | b=10 absent island |
| 11 | b=11 present island |
| 12 | b=12 present island |
| 13 | Draw own composition; generate other TB, compare both |
| 14 | Class-4 TB.P transform, compare both, no own draw |
| 15 | Four separate quota recipes: constant, saturated, empty, constant index with independent canonical generating array |
| 16 | Compatible sweep |
| 17 | Compatible sweep, sigma multiplier 1.5 |
| 18 | Sweep shifted (3,0) |
| 19 | Draw j, generic levels j and j+1, low map elsewhere |
| 20 | Seven fixed B slots, common composition, compatible |
| 21 | Same, one drawn adverse slot |
| 22 | Two TB arms, one drawn generating index |
| 23 | Own sweeps except drawn arm/level using rival |
| 24 | Own sweeps |
| 25 | Independent constant proposal, separate row key |

All match the proposed recipes subject to D1 and the reading decisions below. R11 is supported by the level-case translation rule; the fixed 3-cell shift belongs to the arm recipe. R12 is appropriate: row 13 needs an own label, row 14 does not. Q4 must not infer truth from construction names.

## Q6 — Streams

Case keys use purpose 0; noise keys purpose 1, slot, level and seed. Row, quota, candidate and master separate cases; slot and level separate the repeated objects. No mutable shared RNG is advanced on acceptance. The nine integer keys distinguish valid generator requests; the role separates the evaluator and the qualification generator. The level namespace is represented by the noise-key prefix, not a separately consumed level RNG; no level-specific random draw other than the seed maps is prescribed. This satisfies the functional intent; document that convention if the literal wording is read as requiring an unused level RNG. Distinct keys are not a proof of mathematically independent PRNG outputs. No concrete collision among valid generator requests identified. Q4 must use distinct stage masters and monotonically allocated candidate indices, including rejected candidates.

## Q7 — Scope

Accept the split: calibration and proposal functions here, truth acceptance, bands, domain, budgets, reference state, aggregation and error events in Q4. The census job must establish all pool elements, including T0.P on the literal reading, and reject synthetic records and test masters. Q4 must also establish canonical bundle identity and sample every candidate for the near-theta report. No claim that the runner exists or meets these obligations is made here.

## Q8 — Record identity defect (D2) and test gap

`calibration._identity` omits `empty_bins` and `kind`. The latter is checked against KIND, but the former is neither hashed nor checked against bin_cells. Executed witness:

```python
r = K.synthetic_record([float(i)/100 for i in range(50)], 0.)
r['empty_bins'] = [1,2]
assert K.check_record(r)['empty_bins'] == [1,2]
```

The altered record passed with its original digest. The same omission applies to pool records, where a false list of empty bins misrepresents the calibration transformation while provenance retains the same record identity. This directly contradicts the declaration of identity over content and refusal of a changed record. The existing tampering test changes ell, sigma, origin, stops and declaration, not empty_bins. A concrete surviving fault is to omit the empty_bins consistency check (as the submitted code already does). Repair by hashing all semantic fields (including kind and empty_bins), validating origin-specific structure and consistency of bin_cells/empty_bins/pool_elements, and testing mutation of each field without recomputing the digest. Distinguish integrity from authentication: a caller who can recompute a digest can still forge a record; canonical provenance remains a runner obligation. No need to make a cryptographic signature system here.

## Q9 — Platform

Integer widths are explicit in the statistics; no long-double dependency found. FFT, log, exp, erf and normal draws are environment-dependent as disclosed. Dense eigensolver comparisons and statistical tolerances appear reasonable but cannot certify Windows/Python 3.14.4 from Linux. Canonical run remains mandatory. The source identity uses LF normalization, which is correctly distinguished from raw archive identity. Do not claim sample-byte equality across machines.

## Q10 — Twelve readings

R1: upper ownership is build declaration; micro-rounding requires repair or identified interpretation (D1). R2 wrapped minimum lag: build. R3 symmetric circulant square root: build. R4 iid at zero length: build. R5 translation direction and axis: build convention. R6 class-4 pullback: build, consistent with stated map. R7 min-max scaling: build. R8 inclusive sweep endpoints: build. R9 uniform draw implementation and order: build. R10 endpoint one belongs to last bin: build. R11 drawn row-7 translation: build. R12 row-13 own draw and no row-14 composition draw: build, given both-family comparison and the stated recipes. These dispositions do not ratify a new interpretation; the decision authority must do so if retaining D1.

## Q11 — Placed identities

Independently extracted the 17 expected hashes from the packet test's PLACED dictionary and computed raw SHA-256 of each archived module: 17/17 matched, including evaluator `b85bc135ec2455a0b3620b240832cfe7488403584e36d6266bbdba4ef62d1720` and certification `6a09ccb4cf80391740198dc371537186f3d0289c90bd35338099164c552843a4`. This establishes agreement with the supplied pin identities, not independent retrieval of Git objects from remote commit `3c4328183eca1ae8e01e011b977c6355b7d09213`. No remote repository access was used.

## Q12 — Integration and evidence limits

The strip and constant-index comparison families remain an explicit integration gate: do not borrow a canonical terrain label in a job of record. Q3/Q4 must demonstrate the actual family and precedence through the continuous evaluator, with an authorized placed-source touch if needed. The near-theta sample count is on the sample mean geometry, not a count over all 400000 individual seed values. Preserve that definition. L1's full suite and mutation campaign are supplied evidence only; I did not rerun either. No probe or calibration output was used.

## Independent test execution

Executed from the extracted instrument directory: `OPENBLAS_NUM_THREADS=1 python -B -m pytest tests/test_f9_q2.py -v -p no:cacheprovider`.

Environment: Linux, Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0, pytest 9.0.2. Result: **26 passed in 92.58 seconds**. All collected tests passed. This does not discharge D1 or D2.

FINAL VERDICT: NOT SOUND
