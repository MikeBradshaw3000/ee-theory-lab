# L2 — Flight 9 qualification, module Q2, round 2 review

Date: 2026-12-02  
Register: module build review. This is not a run authorization.

## 1. Receipt and review basis

Archive: f9_q2_build_round2_L2.zip

Archive SHA-256, independently computed:

    cd947ee0072eef1d8ae4e77ae79f5c311c482aed99eba6e9205dcdd224a91a53

MANIFEST.txt SHA-256, independently computed:

    2851ed1b1c28f390e7748bbef68ff86af19235f2de2154bee1b73ba21aa32e47

The archive contains 111 payload files plus MANIFEST.txt, 112 files total. Every payload digest matches its manifest entry. The archive and manifest digests match the supplied values. There are no missing, extra, or duplicate archive paths. The full per-file receipt was returned in chat before execution was authorized.

The review starts with build_records/L1_TO_L2_F9_Q2_ROUND2_RESPONSE_2026-12-02.md, whose archived SHA-256 is:

    546ef26788f169d63e928fdfd9d2dc5fda27776a658289e7813715293511a438

I also read the included round-1 return, build_records/L2_F9_Q2_ROUND1_REVIEW_2026-12-02_RECEIVED.md, whose archived SHA-256 is:

    b30bd201f1580d1e418d387c0063c035b9ade32b0f88dd09c90e7799e3d8645b

The governing contract is contracts/flight9/FLIGHT_9_CONTRACT_v0_7.md, SHA-256:

    60cf50fc8936abef7f92ef20ad3ab7f6d12e6e1dbdbd2d8f963058c09e73d168

Source references below are archive-relative to flights/mfa_fidelity/. “Calibration” means instrument/mfa_instrument/f9/calibration.py; “tests” means instrument/tests/test_f9_q2.py. Line numbers refer to the supplied round-2 bytes.

## 2. Disposition

D1 and D2 are closed. The submitted bin rule implements the declared representable-edge convention, and the record repair covers all twelve content fields and enforces the enumerated consistency relations. The relative 1e-12 check on the correlation length is acceptable in this register.

I found a concrete surviving fault for Q5: replacing the new relative tolerance with 1e-6 lets an inconsistent record through while all 26 submitted Q2 tests still pass. That is a demonstrated test-coverage gap. The archived implementation uses 1e-12 and correctly refuses the witness, so I classify the gap as a nonblocking recommendation, not a remaining defect in the submitted source.

The conclusions by question are:

| Question | Disposition |
|---|---|
| Q1 — Is D1 closed? | Yes. All 49 edges have upper-bin ownership, the adjacent lower floats stay below, and the integer pool path agrees at every possible total. |
| Q2 — Is D2 closed, including the correlation-length tolerance? | Yes, for the declared numerical-record integrity guarantee. The identity covers every content field; the listed cross-field checks are implemented; 1e-12 is acceptable. |
| Q3 — Did either repair introduce a regression? | No unintended regression identified by source comparison, the complete Q2 test run, or the additional synthetic checks. |
| Q4 — Reconstruct four round-1 identities. | Done by actually reversing the four diffs. All four reconstructed hashes match. |
| Q5 — Can a fault survive the tests? | Yes. The loosened-tolerance mutant survives the full 26-test Q2 file. Reproduction and recommended coverage follow in §7. |
| Q6 — Anything else? | Preserve the existing canonical-machine, provenance, governance and Q3/Q4 integration obligations; the review does not discharge them. |

This disposition concerns the supplied Q2 module build. It does not establish canonical placement, completeness of the future census, qualification success, or compliance of a future runner.

## 3. Q1 — D1: bin boundaries

### Implementation and mathematical reading

Calibration lines 21–30 state the representable-edge convention. Line 70 constructs the 49 float64 edges as k / 50 for k = 1,…,49. Lines 111–116 validate finite float64 inputs in [0,1] and use numpy.searchsorted with side="right".

For a sorted edge table, that insertion index is exactly the number of edges less than or equal to the actual input float. Consequently:

- A represented edge e_k belongs to bin k.
- The immediately preceding representable float belongs to bin k−1.
- The immediately following representable float belongs to bin k.
- Zero belongs to bin 0, and one belongs to bin 49.

No preliminary rounding remains. The old half-micro-unit reassignment interval has been removed. This implements the repair recommended in the round-1 return; no identified interpretation retaining the old reassignment is needed.

This conclusion is specifically about the now-explicit representable-edge convention. It is not a claim that floating-point edges are exact real numbers at every rational k/50. The distinction is declared before any calibration output.

The pool-cell path in calibration line 137 remains min(T // 800, 49). It uses the exact integer total T of the forty tail counts. The corrected floating lookup and this integer rule agree for every possible T in 0,…,40000.

### Independently executed checks

| Check | Observed result |
|---|---|
| Each of the 49 edges, its predecessor and its successor | 147 of 147 correct |
| Every integer total T = 0,…,40000 | 40,001 of 40,001 floating lookups equal min(T // 800, 49) |
| Original D1 witness, 0.0999996 | Bin 4 |
| 0.10 | Bin 5 |
| 0.10 + 0.20 | Bin 15 |
| 0.0 and the smallest positive float64 subnormal | Bin 0 |
| nextafter(1.0, 0.0) and 1.0 | Bin 49 |

The strip's occupied value is the float 0.10 + 0.20, one ULP above the nearest float to 0.30. It therefore remains in bin 15 without a rounding rule. Its base value 0.10 is itself edge 5.

The submitted test at tests lines 98–122 checks the represented edges using float(Fraction(k, 50)), neighboring floats, the original counterexample, other near-edge values, multidimensional input, invalid inputs, and every possible pool total. The sample-law test at lines 345–347 independently counts edges below or equal to the pre-noise value when deriving sigma. These checks passed in my complete Q2 execution.

The comment at test line 110 calls its oracle “exact rational arithmetic on the float's own value.” More precisely, it counts comparisons against rationally constructed represented edges. That wording can be tightened; the implemented test matches the declared convention.

Conclusion: D1 is closed.

## 4. Q2 — D2: record identity and agreement

### Coverage of the record

Calibration lines 156–165 enumerate and hash all twelve non-identity fields:

| Fields | Role in the checked record |
|---|---|
| origin, kind, declaration_sha256 | Record origin and declared context |
| sigma_seed | The fifty noise-table values |
| bin_cells, empty_bins, pool_elements | Pool occupancy metadata |
| rho1_numerator, rho1_sum_squares, rho1 | Pooled correlation statistics and ratio |
| ell_c | Correlation length |
| stops | Stop conditions carried by the record |

The record_sha256 field is excluded from its own digest. The exact-key check at line 215 rejects extra or missing fields. In particular, empty_bins and kind, which caused the round-1 concern, now both enter the identity.

This is an identity over the declared numerical content, with the specified hexadecimal float normalization. It is not an identity over arbitrary JSON text, formatting, or Python serialization.

### Agreement checks

Calibration lines 215–234 implement the stated checks:

1. The record has the exact schema, recognized origin, correct declaration and kind, a valid stop list, and fifty finite nonnegative float sigma values.
2. Its stored identity equals the recomputed identity, and no stop is present in a record admitted to the generator.
3. The correlation length is a finite nonnegative float.
4. A synthetic record carries none of the pool statistics and has zero pool elements.
5. A pool record has fifty nonnegative integer bin counts totaling 10,000 times its positive integer element count.
6. Its empty-bin list equals the zero-count bins, and at least five bins are occupied.
7. Its empty-bin sigma values equal the declared interpolation or nearest-occupied-bin extension.
8. Its numerator and sum of squares are integers, the denominator is positive, the exact integer upper-stop inequality is false, and the stored ratio equals numerator/(2 × sum_squares).
9. Its correlation length is zero for a nonpositive numerator; otherwise it agrees with −1/log(rho1) at the declared relative tolerance and zero absolute tolerance.

The ratio stop continues to use the integers. The tolerance on the correlation length does not loosen the rho1 ≥ 0.99 stop or change the transformation that computes the record.

I reran the original D2 witness: create a synthetic record, change empty_bins from None to [1,2], and retain the original digest. The submitted code refused it with F9CalibrationError and the message “a calibration record that is not its identity's”.

The expanded test at tests lines 237–276 passed. It changes each of the thirteen fields, directly checks identity sensitivity for each of the twelve content fields, changes bin counts without disturbing their consistency, and tests inconsistent records after recomputing their identities. The consistency-preserving count change is useful evidence because its refusal depends on identity rather than a redundant consistency check.

### Relative 1e-12 on ell_c

I accept the tolerance as a declared consistency check for the platform-dependent logarithm. The transformation itself still computes −1.0/math.log(rho1); the record identity still includes the exact normalized hexadecimal value that was supplied. A caller changing ell_c without updating its identity remains rejected even if the change lies inside the numerical tolerance.

For a constructed usable six-bin pool with rho1 = 0.6 and ell_c = 1.9576151889712174, I changed ell_c and recomputed the identity to isolate the agreement check:

| Relative perturbation | Altered ell_c | Submitted validator |
|---:|---:|---|
| +5e-13 | 1.9576151889721964 | Accepted |
| +2e-12 | 1.9576151889751325 | Refused |
| +5e-7 | 1.957616167778812 | Refused |

These observations support the declared tolerance; they do not promise identical logarithm results on every platform.

### Scope of the guarantee

The distinction between integrity and authentication is appropriate. A caller able to recompute the identity can construct different records. The guard checks the listed numerical relationships; it does not prove that those values were produced by the canonical census or by any particular underlying set of maps. Establishing the actual record's origin remains the runner's obligation.

There are optional schema-hardening limits. For example, a pool rho1 of 0.0 can be represented as integer 0 or False without changing the float-normalized digest or numerical quotient comparison. A recomputed record with numerator = −4 × sum_squares, rho1 = −2.0 and ell_c = 0.0 also passes the enumerated checks, although no actual residual pool can produce that correlation. Some malformed scalar fields are refused through TypeError or ValueError rather than F9CalibrationError. These delimit the guard's scope; they are not evidence that transform produces a wrong record or that a changed numerical value passes with its stale identity. I do not add a raw-type identity, a full physical-realizability proof, or a new exception-normalization requirement as a condition of closing the accepted D2 repair.

Conclusion: D2 is closed for the stated numerical integrity guarantee.

## 5. Q3 — Regression review

The reverse-reconstructed calibration source permits a direct comparison with round 1. The function ASTs for _check_element, element_statistics, fill_empty_bins, transform, synthetic_record and sigma_seed are unchanged. The changes are concentrated in the bin lookup, declaration, identity, and record validation. The generator consequently uses corrected bins and validates the repaired record as intended.

For generators.py, I removed docstring nodes from both ASTs and normalized only the assignment to GENERATOR_DECLARATION_SHA256_LITERAL. The resulting ASTs are identical. The source diff changes three docstrings and that declaration-digest literal. No candidate construction, random-key construction, covariance factorization, population formula or sample-generation algorithm has changed directly.

I independently recomputed both current declaration digests:

| Declaration | Computed SHA-256 |
|---|---|
| Calibration | f7d416d65077fd09bef90f448e76e89b31bc0acfe6d1304656ef6ac6acaca5c9 |
| Generator | 4ff30fd60394e9a21e44332a9a722731dba379c4b2b7cb5d3a2824c6ea37dccf |

To check that the stricter validator accepts genuine transform outputs across its correlation branches, I constructed six-occupied-bin pools with block-sign residuals. All three records had no stops and were accepted:

| rho1 | ell_c | check_record |
|---:|---:|---|
| −1.0 | 0.0 | Accepted |
| 0.0 | 0.0 | Accepted |
| 0.6 | 1.9576151889712174 | Accepted |

The complete Q2 file also passed, including its arithmetic, covariance-operator, sampling, construction, stream, continuous-handoff, provenance and placed-identity tests. This provides positive regression evidence within Q2. I did not rerun the eleven-file suite, as instructed.

I found no unintended regression attributable to either repair.

## 6. Q4 — Actual reverse reconstruction of four round-1 identities

I copied the supplied round-2 files to a separate reconstruction directory and actually applied each corresponding round1_to_round2 diff in reverse, using patch -R --fuzz=0 --batch. This was a byte reconstruction, not an inference from the hashes printed in the response.

All four patch commands returned exit code 0. There were no offsets, fuzz messages, rejected hunks, or stderr. The archived round-2 originals retained their starting hashes.

| Reconstructed file | Diff in build_records/ | Hunks reversed | Computed round-1 SHA-256 | Result |
|---|---|---:|---|---|
| instrument/mfa_instrument/f9/calibration.py | f9_q2_round1_to_round2_calibration.diff | 8 | 21269d7a07649108ce0801452630f86d8e2330a8136d3246454b2249e0ab5625 | Match |
| instrument/mfa_instrument/f9/generators.py | f9_q2_round1_to_round2_generators.diff | 4 | 7666a7b3f3bf99a1f32c55e55c39e5a7817fc25a88a9e1306e9ca0b638adaf4e | Match |
| instrument/tests/test_f9_q2.py | f9_q2_round1_to_round2_test.diff | 5 | f3a18300384c2716b5f4ceac6c8a5b9daa0fcca7e0a87e91bf00f4516836e663 | Match |
| build_records/f9_q2_mutation_check.py | f9_q2_round1_to_round2_mutation_check.diff | 2 | bb035b006f16bbce2fc60d3a06c9c445f5e9394f59ce8f54b16c41d320406e96 | Match |

The corresponding round-2 starting identities were also independently checked:

| File | Computed round-2 SHA-256 |
|---|---|
| calibration.py | c3a1d169bb2b1333c083699cf331dbd2a4fad5d033b96a359b54c75999fbaaff |
| generators.py | da99edab9dafc66df8d8e68a28433333a4bd84004f738b55dbc4c93030e949ca |
| test_f9_q2.py | a2a548bb61204c93ff122e2b455d98f108132d772a3106ca9e98031ec9444c92 |
| f9_q2_mutation_check.py | 263c89b1022def3090b84c999eb9c67cc46ee3d913be78210b287c26174d26a6 |

All four reconstructed digests equal the round-1 identities in response §1.

## 7. Q5 — A demonstrated fault the tests do not catch

### C1 — Nonblocking tolerance-coverage recommendation

In a separate instrument copy, I changed exactly one executable fragment at calibration line 234:

    rel_tol=1e-12, abs_tol=0.0

to:

    rel_tol=1e-6, abs_tol=0.0

No declaration, test, or other source was changed in that copy. The resulting calibration.py SHA-256 was:

    3af5980444ad1f42ef5373d042f49efea04913c41a40cfd11b6483b8dd0dbc74

I ran the complete submitted Q2 test file against this actual mutated source copy. Result: 26 passed in 94.53 seconds (0:01:34).

Thus this is a demonstrated surviving mutant, beyond a prediction from reading the tests.

For the usable rho1 = 0.6 record above, change ell_c to 1.957616167778812, a relative increase of 5e-7, and recompute the identity:

| Validator | Result |
|---|---|
| Submitted 1e-12 implementation | Refuses the inconsistent record |
| Isolated 1e-6 mutant | Accepts it |

A self-contained way to construct the witness, with the desired implementation on the Python import path, is:

    import numpy as np
    from mfa_instrument.f9 import calibration as K

    x = np.arange(100)
    seed_sign = np.where(np.arange(40) % 2 == 0, 1, -1)
    spatial_sign = np.where((x % 10) < 5, 1, -1)
    counts = (
        500
        + 100 * seed_sign[:, None, None]
          * spatial_sign[None, :, None]
          * spatial_sign[None, None, :]
        + (x[None, :, None] % 6) * 40
    ).astype(np.int64)

    rec = K.transform([counts])
    assert rec["stops"] == [] and rec["rho1"] == 0.6
    rec["ell_c"] *= 1.0 + 5e-7
    rec["record_sha256"] = K._identity(rec)
    K.check_record(rec)

The final call raises F9CalibrationError in the submitted implementation and returns normally in the mutant.

The existing consistency negative at tests line 268 uses ell_c × 1.001. Both 1e-12 and 1e-6 reject that much larger error. The supplied mutation campaign checks removal of the entire correlation-length agreement guard, at build_records/f9_q2_mutation_check.py line 67, but does not vary its tolerance.

Recommended coverage is to add a recomputed-identity record clearly inside the tolerance, another clearly outside it, and the loosened-tolerance mutation. The +5e-13 and +2e-12 examples in §4 are comfortably separated from the boundary in this fixture. The +5e-7 witness distinguishes the demonstrated mutant particularly clearly. The inside-tolerance positive also guards against replacing the tolerance with strict equality.

This does not contradict the supplied 124-of-124 campaign result: the original build packet expressly limits the campaign to its listed mutations and states that it is not a completeness claim (build_records/L1_TO_L2_F9_Q2_BUILD_PACKET_2026-12-02.md, §7 item 10, line 133). Neither that packet nor the round-2 questions make every newly demonstrated surviving mutation an automatic build rejection.

My disposition is therefore a nonblocking coverage recommendation. I am not claiming that the tests catch every fault. The submitted code correctly implements the declared tolerance and rejects the counterexample; the faulty replacement was introduced only in my isolated review copy.

## 8. Independent execution and supplied evidence

### My own Q2 execution

I executed from the extracted instrument directory:

    python -B -m pytest tests/test_f9_q2.py -v -p no:cacheprovider

The environment used the following settings:

| Component | Value |
|---|---|
| Platform | Linux x86_64, glibc 2.41 |
| Python | 3.12.16 |
| NumPy | 2.3.5 |
| SciPy | 1.17.0 |
| pytest | 9.0.2 |
| OPENBLAS_NUM_THREADS | 1 |
| OMP_NUM_THREADS | 1 |
| MKL_NUM_THREADS | 1 |
| PYTEST_DISABLE_PLUGIN_AUTOLOAD | 1 |

pytest was installed into a separate scratch dependency directory because it was absent from the default interpreter. The review dependency path and the selected instrument directory were supplied through PYTHONPATH. No packet source was changed for the baseline execution.

Exact pytest result:

    ======================== 26 passed in 92.78s (0:01:32) =========================

The process returned exit code 0; measured subprocess wall time was 93.315 seconds. No test was skipped or deselected. The command completed within the stated approximately 200-second limit.

The isolated tolerance-mutant run used the same environment, command and unmodified test file. Its result was 26 passed in 94.53 seconds (0:01:34), with exit code 0 and wall time 95.065 seconds. Each invocation had an independent 185-second subprocess limit.

Additional checks in this review included the edge/count enumeration, the original D2 witness, usable negative/zero/positive-correlation records, the tolerance witnesses, declaration recomputation, reverse patches and source identity comparisons. These were my review executions, not quotations of L1's logs.

### L1 evidence inspected but not rerun

| Supplied log | Result recorded by L1 | Status in this review |
|---|---|---|
| build_records/f9_q2_r2_module_container_2026-12-02.txt | 26 passed in 59.12s | Read and digest-verified; independently rerun as reported above |
| build_records/f9_m1_to_q2_r2_container_2026-12-02.txt | 395 passed in 1796.44s | Read and digest-verified; eleven-file suite not rerun |
| build_records/f9_q2_r2_mutation_check_2026-12-02.txt | 124 of 124 mutations caught | Read and digest-verified; full campaign not rerun |

The mutation log contains 124 CAUGHT entries and no ERROR or MISSED entry; it also reports restoration of the submitted calibration and generator hashes. This verifies what the supplied log records, not an independent reproduction of all 124 mutations.

No probe, calibration census, canonical census, design ensemble or held-out ensemble was run or used. The extra numerical checks used synthetic count arrays.

## 9. Q6 — Placed identities, governance and remaining obligations

### Placed source

I statically extracted the PLACED dictionary from tests lines 727–745 and confirmed that it is identical in the reconstructed round-1 test. All 17 archived placed f9 modules have both raw and LF-normalized SHA-256 values equal to those supplied identities.

Two central identities are:

| Module | Verified SHA-256 |
|---|---|
| evaluator.py | b85bc135ec2455a0b3620b240832cfe7488403584e36d6266bbdba4ef62d1720 |
| certification.py | 6a09ccb4cf80391740198dc371537186f3d0289c90bd35338099164c552843a4 |

I also recomputed the declared path-plus-digest aggregate over the 30 directly enumerated Python files in the package root, e1, f8 and gates directories. It matches UNTOUCHED:

    c80d494aea4e5e452b4a96536f0bc68515918e4ac8c7f37e84d66bad7c7a3289

This establishes agreement with the supplied pin identities and their reconstructed round-1 counterparts. I did not retrieve Git objects independently from remote commit 3c4328183eca1ae8e01e011b977c6355b7d09213.

### Historical declarations and carried obligations

The earlier build declaration and round-1 packet remain historical records. Their old micro-unit description must not be treated as the operative round-2 binning rule. The current source declaration and the round-2 response identify the repair. The placement/governance record should name the current declaration identities and preserve the accepted representable-edge convention.

The response's carried obligations remain appropriate (response §§4 and 6):

| Responsible component | Obligation retained |
|---|---|
| Census job and runner | Establish the complete declared pool, including T0·P on the carried literal reading; establish that the admitted record is the census's. |
| Runner | Refuse synthetic calibration records and test masters in a job of record. |
| Q4 | Generate each sample once and pass the same unchanged object to certifier and evaluator; a write flag is protection against ordinary accidental writes, not authentication. |
| Q4 | Allocate candidate indices monotonically, including rejected candidates, and use distinct stage masters. |
| Q4 | Generate samples and near-theta counts for every candidate, including discards; preserve the count on the smoothed seed mean rather than the individual seed values. |
| Q4 | Establish canonical comparison-bundle identity and determine truth through certification rather than construction names. |
| Q3/Q4 | Demonstrate the actual strip and constant-index families, with the required precedence, through the continuous evaluator without borrowed terrain labels. |
| Placement | Complete the canonical-machine run before placement, as explicitly required by response §5. |

The Linux executions here do not certify the packet's named Windows/Python 3.14.4 canonical environment. The declared numerical operations and random streams still carry the platform limits described in round 1. No cross-machine sample-byte equality is claimed.

No additional blocking implementation defect was identified. The tolerance-coverage recommendation is disclosed in §7 and does not replace or relax any of these existing obligations.

FINAL VERDICT: SOUND