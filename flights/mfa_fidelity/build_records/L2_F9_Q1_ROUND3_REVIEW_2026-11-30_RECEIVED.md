# L2 — Flight 9 qualification, Q1 build review, round 3

**Date:** 2026-11-30  
**Reviewer:** L2  
**Decision authority:** Mike  
**Disposition:** SOUND for this Q1 module build. R2-D1 is closed. All four requested round-2 identities were reconstructed by reversing the supplied diffs. No additional blocking defect was found.

**Reviewed archive:** `f9_q1_build_round3_L2.zip`  
**Archive SHA-256:** `60b3452117ccefc62765241137bf2594fa8039aa35dca5d90e348917e3e790a7`

## 1. Scope, authority, and source references

This review answers Q1–Q6 in the round-3 response, following Mike's acceptance of the receipt and instruction to execute. It reviews the R2-D1 repair, the accompanying test and disclosure changes, and revision 2 of the proposed Q2 integration declaration. The approved repair charge governs: the frozen sample law and finite-arithmetic policy stand; the accepted search, discrepancy, band, and reference-state findings are not reopened. This is a module-build disposition. The canonical-machine run required before placement and Mike's later evaluator-interface decision remain separate. [P, §§1–8; H, §§1, 4, 6; R, §9.]

The archive hash was recomputed from the materialized archive. All **112 payload files** matched `MANIFEST.txt`; the archive contains **113 files** including the manifest. After the review's executions, all 112 payload files still matched their receipt digests. The submitted packet was not modified.

The frozen contract retains SHA-256 `60cf50fc8936abef7f92ef20ad3ab7f6d12e6e1dbdbd2d8f963058c09e73d168`. The approved repair charge retains `f0f5a6c77345d1f11c4dd15422bca1849ce1c43261bfe86746e7870e75df735b`. The received round-2 review is `1633b15ac00cae66d010cc094133f0f736745f9859b360feaa360d668e375ae9`. These identities were verified against the archived bytes.

References below use these keys. Paths are relative to `flights/mfa_fidelity/` in the reviewed archive. Line references identify the submitted round-3 bytes, except that R is the received round-2 review.

| Key | Source |
|---|---|
| P | `build_records/L1_TO_L2_F9_Q1_ROUND3_RESPONSE_2026-11-30.md` |
| R | `build_records/L2_F9_Q1_ROUND2_REVIEW_2026-11-30_RECEIVED.md` |
| H | `build_records/F9_Q1_REPAIR_CHARGE_ROUND2_2026-11-30.md` |
| C | `contracts/flight9/FLIGHT_9_CONTRACT_v0_7.md` |
| K | `instrument/mfa_instrument/f9/certification.py` |
| T | `instrument/tests/test_f9_q1.py` |
| I | `build_records/F9_Q2_INTEGRATION_DECLARATION_2026-11-30.md` |
| M | `build_records/f9_q1_mutation_check.py` |
| E | `instrument/mfa_instrument/f9/evaluator.py` |
| ER | `instrument/mfa_instrument/f9/evaluator_reports.py` |
| FR | `instrument/mfa_instrument/f9/fidelity_reports.py` |

“L2 execution” identifies computations performed for this review, separately from L1's supplied logs. The packet's repository pin is `85f78e00f47b44f9c59e3b3e29bf44e17f67e4a4`. This review authenticates supplied and reconstructed bytes; it does not independently attest to the remote repository state.

## 2. Q1 — R2-D1 is closed

### 2.1 The checked representation is now the summed representation

The new guard is:

```python
if type(maps) is not np.ndarray or maps.dtype != np.float64:
    raise F9CertificationError(...)
```

The exact-type check is evaluated first. A subclass is refused before its potentially overridden `dtype`, dimensions, reductions, or array arithmetic can participate. For an accepted input, the shape, finiteness, and range checks operate on ordinary ndarray elements. Each `maps[s]` then reads those same logical elements into a separately allocated, plain float64 accumulator. All forty seeds contribute in index order. No cast, rounding, or count conversion intervenes. [K, lines 373–388.]

For a fixed input during the call, I found no accepted representation in the declared domain whose validation examines different values from those consumed by the sum. The former mismatch depended on subclass behavior; exact-type admission removes that route. The subsequent population-map and bond calculations retain the previously reviewed arithmetic. [K, lines 215–242 and 378–388; structural comparison in §6; L2 probes in §7.]

### 2.2 Both original counterexamples were reproduced on the reconstructed old source

I loaded the actual inverse-reconstructed round-2 module and the submitted round-3 module separately. For each hidden value, the input was a float64 array of shape `(40, 100, 100)`, initially filled with `0.1`, with `raw[0, 0, 0]` changed to the value shown. A `MaskedArray` masked only that entry. Its visible minimum and maximum were both `0.1`.

| Input | Reconstructed round 2 | Submitted round 3 |
|---|---|---|
| Masked stored value `-2.0` | Returned a geometry record | Raised `F9CertificationError` at the representation guard |
| Masked stored value `1.5` | Returned a geometry record | Raised `F9CertificationError` at the representation guard |
| Plain array containing `-2.0` | Raised `F9CertificationError` at the range check | Raised `F9CertificationError` at the range check |
| Plain array containing `1.5` | Raised `F9CertificationError` at the range check | Raised `F9CertificationError` at the range check |

Each erroneous round-2 masked return contained zero region cells, 10,000 complement cells, zero bonds, and zero near-θ cells. Round 3 returns no scientific record for either invalid masked input. This directly reproduces and closes the finding, using reconstructed old bytes rather than relying only on the old review's description. [R, §3.2; P, §§2 and 5; L2 comparative execution.]

The new regression also checks the plain `numpy.asarray` and `.data` representations of those invalid values. Both remain refused. It covers a valid array with an all-false mask, a fully masked array, a benign subclass with no overrides, and a `recarray` view. An independent additional subclass probe deliberately raised if its dtype or dimension/reduction attributes were touched: the new guard refused it before touching them. [T, lines 593–618; L2 independent probes.]

**Q1 answer:** yes, R2-D1 is closed. I found no remaining checked-value/summed-value mismatch for accepted, unchanged arrays in the declared domain.

## 3. Q2 — Refusing every subclass is acceptable

The frozen generator specifies the sample values and their law: forty maps with cellwise `X_s = clip(μ⁰ + σ·Z_s, 0, 1)`. It does not require a masked array or another NumPy subclass. Plain float64 arrays can represent every required occupancy sample without changing a value. Ordinary arithmetic and clipping of plain arrays produce inputs admitted by the repaired entry; the supplied continuous constructions and independent probes exercise that representation. [C, §6.2, line 312; H, §2.1–§2.2; T, lines 487–493 and 634–644.]

The blanket refusal is deliberately broader than recognizing `MaskedArray` alone. It also excludes harmless subclasses, potentially including an array chosen for memory-mapped storage. That is an explicit apparatus representation boundary, now stated in declaration 8, the function docstring, the declaration tuple, and the exception message. It does not exclude any numeric sample required by the frozen law and does not introduce a new statistical acceptance or discard condition. [K, lines 92–108, 164, and 373–383.]

A caller with a suitable subclass can explicitly provide a plain array containing the same stored values. This is different from the prohibited conversion of continuous occupancies to integer tail counts: no quantization is needed. For masked arrays, `numpy.asarray` exposes the stored values, including any invalid entries; those entries must pass the ordinary finiteness and range checks. It does not turn missing observations into authorized filled observations. [K, lines 378–386; T, lines 599–613; H, §1.2.]

The answer should not be overstated as “the mathematical generator could never return a subclass.” A future Python implementation could choose one. **The future Q2 implementation is not present here**, so its eventual return type has not been tested. It must honor this now-explicit plain-array interface. That is a later implementation obligation, not a reason to withhold closure of this repair.

**Q2 answer:** the exact-type boundary is acceptable and accurately declared. It preserves the frozen sample law and the actual unquantized occupancy values.

## 4. Q3 — The other three input paths are not affected by this defect

L1's claim is correct for the three paths it identifies. Each first normalizes to a plain ndarray and then uses that normalized object for both validation and computation.

| Input path | Normalization | Validation and arithmetic |
|---|---|---|
| Floating population map | `p = np.asarray(population)` | Validates `p`; computes `box_sum(p) / 9.0`. [K, lines 231–235.] |
| Exact integer population map | `tot = np.asarray(population.total)` | Validates `tot`; computes from `tot.astype(np.int64)`. [K, lines 225–230.] |
| Integer sample maps | `c = np.asarray(counts)` | Validates `c`; aggregates `c.astype(np.int64)` before the exact population path. [K, lines 391–398.] |

Consequently, a mask cannot conceal a stored out-of-range value from the range check while allowing that value into later arithmetic. The mask is removed before either operation.

On both reconstructed round 2 and submitted round 3, I tested masked population values `-2.0` and `1.5`, masked integer population values `-2000` and `1500` with units 1000, and masked integer sample values `-2000` and `1500`. All twelve calls were refused with `F9CertificationError`. Separate probes used population values `-1` and `2` and integer values just outside the permitted bounds, `-1` and `1001`; those were also refused. [L2 comparative execution and independent probes.]

Fully masked arrays whose stored values were valid produced the same results as the underlying plain arrays on these three paths. This clarifies the accepted semantics: **all stored values are examined and used; masked observations are not omitted.** That is why the specific R2-D1 inconsistency does not apply. No change to these existing function bodies was needed or made. [L2 independent probes; §6 below.]

**Q3 answer:** yes, L1 is right about these three paths. This finding concerns the identified validation/computation inconsistency, rather than a fresh certification of every possible use of every existing helper.

## 5. Q4 — Integration declaration, revision 2, states the prior §7 correctly

The revised declaration correctly incorporates all four requested clarifications.

| Round-2 requirement | Revision-2 treatment | L2 ruling |
|---|---|---|
| “Shares everything after the region” must be literal | Requires one body of code for observed-map handling, resampled maps, state order, typed counts, and streams, reached by both representations. A copied loop in the same file is explicitly classified as option B. [I, line 50.] | Satisfied |
| Include the carried evaluator-report identity | Adds `PART2_DECLARATION_SHA256` in `fidelity_reports.py`, including the named uses. [I, line 52.] | Satisfied |
| Specify weighted resample accumulation separately | States that Q1-13 does not fix weighted resample accumulation and that its own complete declaration and tests are required. [I, line 57.] | Satisfied |
| Scope the claim about preserving placed bytes | Restricts the conclusion to listed options that also retain placed `evaluate_level` as canonical; withdraws the unrestricted claim and identifies the separate common-evaluator-layer possibility. [I, lines 74–80.] | Satisfied |

The added identity dependency is corroborated by the packaged source. `EVALUATOR_REPORTS_DECLARATION` incorporates the evaluator's declaration digest. `PART2_DECLARATION_SHA256` carries the evaluator-report digest, and the fidelity declaration incorporates both the evaluator and part-2 identities. Thus a future evaluator declaration change propagates through the inventory described in revision 2. [ER, lines 129–145; FR, lines 160 and 180–184, with output bindings at 461–463.]

The underlying integration obligation remains correct: qualification must give the canonical evaluator the same unquantized sample whose population law is certified. The existing placed validator still accepts integer counts, and the existing observed and resampled geometry is count-based. That pre-existing interface gap must be resolved before Q2, but the approved repair charge explicitly requests a proposal and forbids implementing the placed-source change in this repair. [I, §§1–2; E, lines 128–135, 162–166, and 411–468; H, §4.]

Option A is therefore adequately specified as a proposal, subject to later implementation review. Its claimed adequacy depends on the shared lifecycle actually being delivered, the integer route retaining its behavior, the observed accumulation matching Q1-13, and the weighted-resample calculation being declared and tested. Putting two copies in one source file would not satisfy that obligation. [I, lines 47–62; R, §7.2.]

The unlisted common-layer alternative is correctly distinguished from option B: adopting it for both qualification and scoring would change the canonical procedure and its identities even if the old files remained untouched. The current declaration neither implements nor approves that alternative. Mike's choice and a review of the changed procedure would still be required. [I, lines 74–80; R, §7.3.]

**Q4 answer:** yes. Revision 2 now states the prior §7's substantive requirements and the limits of its architectural conclusion correctly. No additional integration implementation is required to close this Q1 round.

## 6. Q5 — Four inverse reconstructions and the exact change boundary

### 6.1 All four round-2 files were reconstructed

**I applied each supplied `round2_to_round3` diff in reverse to a separate copy of its round-3 file**, using `patch --reverse --batch --fuzz=0` with the corresponding diff supplied through `--input`. All four applications completed successfully, with no offsets, fuzz, or rejected hunks. I then hashed the reconstructed file bytes. Every digest matched the round-2 identity declared in P §3.

| File, relative to `flights/mfa_fidelity/` | Submitted round-3 SHA-256 | Reconstructed round-2 SHA-256 | Result |
|---|---|---|---|
| `instrument/mfa_instrument/f9/certification.py` | `6a09ccb4cf80391740198dc371537186f3d0289c90bd35338099164c552843a4` | `687fa7bd33d5caca5dee1aca67268af2f197059749625d9715267c815009e0f7` | MATCH |
| `instrument/tests/test_f9_q1.py` | `a2d2f2bfa0e94e854cd5c0f9feb505d9b79fe7d26cff6189461f17ecb2306fc5` | `86800a590121418cca96edecaecd903de44daf6a1fd8518cf9bf5c5544e65f4b` | MATCH |
| `build_records/f9_q1_mutation_check.py` | `d5a4ea00cdb13978488fe9f85ced73241fa8176a82383b7ab7c75a102c59e327` | `322361a3653e2900f710f91345d2bc84de6e696c084f09c515b76d3a88ae5e4e` | MATCH |
| `build_records/F9_Q2_INTEGRATION_DECLARATION_2026-11-30.md` | `e242a81d7b4fea68d46b9e495ed869f52ca7c95f839c7ddede915b64abf2c9e7` | `b0b98ed2daef4076afa4374c166664cab7b0a788e0221224e6c542aca08c6880` | MATCH |

The matching diffs, all in `build_records/`, were respectively:

1. `f9_q1_round2_to_round3_certification.diff`
2. `f9_q1_round2_to_round3_test.diff`
3. `f9_q1_round2_to_round3_mutation_check.diff`
4. `f9_q1_round2_to_round3_integration_declaration.diff`

As an additional check after reconstruction, I compared each reconstructed result with its member in the original round-2 archive still available in the workspace. All four were byte-identical. That archive's independently recomputed SHA-256 was `02c83a059fa66d4fc7b692d99005bbb41887040e205bfd1b69c51041d4482777`, the identity cited by the received round-2 review. The reconstruction was performed from the new bytes and reverse diffs; it was not replaced by retrieving the old files.

The declaration digests were also recomputed successfully through each module's verifier:

| Version | Verified certification declaration digest |
|---|---|
| Reconstructed round 2 | `be215c3fbde7bdae7dc9abf851842ac15c83039970b12077e45361a4c4995f45` |
| Submitted round 3 | `a46333aa7e08e2f226a01c128892c55100992fd6e15348af6fb4825955e77825` |

### 6.2 No other computational function or class body changed

Inspection of the exact source diff and an abstract-syntax comparison after removing docstrings confirmed the following:

- All 21 top-level function/class definitions remain present. The only changed executable body is `continuous_sample_geometry`.
- Within that function, only the first guard's condition and error-message string changed. Every statement after that guard is structurally identical to round 2.
- The other executable source changes are at module level: the `continuous_sample` declaration-tuple text and its digest literal. The remaining source edits are documentation.
- All 33 existing test functions and existing helper implementations retain their executable code. One existing detector docstring was narrowed; three tests were added, producing 36 tests.

The two archives share 100 payload paths. Exactly four common payload files differ: the four reconstructed above. The other 96 common files are byte-identical. More specifically, a comparison of all 55 packaged files under `instrument/mfa_instrument/` and the eight placed Flight 9 test files found only the unplaced `certification.py` changed. The placed evaluator, surrounding source, frozen contract, and earlier tests remain unchanged between these packets. [L2 archive comparison; supplied diffs; T's placed-byte test, which passed.]

**Q5 answer:** confirmed. All four inverse reconstructions match, and no other computational function or class body changed. The declaration and documentation changes are explicitly accounted for.

## 7. Q6 — Test evidence, coverage, and remaining disposition

### 7.1 Independently executed evidence

The L2 execution environment was Python **3.12.14**, NumPy **2.3.5**, SciPy **1.17.0**, and pytest **9.2.0**, on Linux x86_64. The test runner was loaded from an already available local dependency tree. Baseline testing and mutation testing used separate copies made from the verified packet. The supplied test file and mutation harness were not edited.

| Check | Independently observed result |
|---|---|
| Complete `tests/test_f9_q1.py` | **36 passed in 117.21 seconds** |
| Supplied mutation campaign | **61 of 61 caught** |
| Mutation validity | Every replacement fragment matched exactly once; every mutated source parsed as valid Python |
| Mutation failure classification | Every caught case produced an actual test-failure summary, rather than a syntax or collection failure |
| Separately declared finiteness-line deletion | Survived as disclosed: **16 passed, 20 deselected in 1.56 seconds** |
| Independent validation probes | **17 expected refusals**, including original hidden values, hidden nonfinite values, a subclass whose attributes must not be consulted, and the other three paths |
| Independent scalar-oracle comparisons | **8 passed**, covering C order, Fortran order, strided, negative-stride, unaligned, dtype-metadata, read-only, and zero-stride arrays; input preservation also passed |
| Other-path mask semantics | **3 valid masked/plain comparisons passed** |
| Packet integrity after execution | **112 of 112 payload digests unchanged** |

The full-suite command was `python3 -B -m pytest tests/test_f9_q1.py -v -p no:cacheprovider`, run from the baseline instrument copy with pytest available on `PYTHONPATH`. The mutation command invoked the unmodified M script with a separate instrument-copy path. The harness itself ran selected Q1 tests with `-q -x -p no:cacheprovider -k <selection>` for each mutation and restored the source afterward. The restored certification digest matched the submitted digest. [L2 execution; M's execution loop.]

The suite produced one installed `anyio` pytest-plugin deprecation warning, unrelated to a Q1 assertion. The existing exhaustive test of all 501,501 nonnegative resample-count triples summing to 1000 passed as part of the 36-test run. [T, `test_reference_state_on_every_triple_summing_to_1000`; L2 suite output.]

L1's broader **352-test** M1-through-Q1 container run remains supplied evidence, recorded in `build_records/f9_m1_to_q1_r3_container_2026-11-30.txt`. I did not rerun that combined suite and do not relabel it as an L2 execution. The independent complete Q1 run, the exact unchanged-source comparison, and the independent repair probes cover this contained change. The canonical-machine placement run remains outstanding as P §5 states.

### 7.2 The new tests close the identified gaps

All four new mutations were caught in the independent campaign:

| Mutation | L2 result |
|---|---|
| Restore the round-2 `isinstance` guard | Caught; 1 failed, 12 passed, 20 deselected |
| Reject only masked arrays while accepting other subclasses | Caught; 1 failed, 12 passed, 20 deselected |
| Convert every seed map to integers at `1e16` and back | Caught; 1 failed, 13 passed, 20 deselected |
| Floor every seed map to thousandths | Caught; 1 failed, 2 passed, 20 deselected |

The fixed-point witness directly addresses R §5.1. Eight unit-valued maps and a ninth map with `8.7e-16` on the stripe produce zero occupied cells under the declared direct accumulation. Conversion at `1e16` changes the small value to `9e-16`, yielding 3,800 occupied cells and 200 bonds. I independently obtained both results on reconstructed round 2 and submitted round 3, confirming that the accepted arithmetic stayed unchanged and that the added test separates the known converter. [T, lines 621–631; L2 comparative execution.]

| Witness representation | Region cells | Complement cells | Bonds | Near-θ cells |
|---|---:|---:|---:|---:|
| Actual unconverted sample | 0 | 10,000 | 0 | 3,800 |
| Sample converted at `1e16` | 3,800 | 6,200 | 200 | 3,800 |

The supplied test also checks its expected result against a separately written cell-by-cell computation. The memory-layout test first verifies that its different representations contain exactly the same logical values, then compares outputs. These tests are substantive regressions for the repair and the identified converter, rather than merely assertions of implementation syntax. [T, lines 404–424, 621–644.]

The nearest-thousandth detector now claims nearest rounding, not every possible conversion. The floor converter is caught by the broader continuous tests. The response correctly limits the evidentiary claim: the enumerated converters are detected, independently written arithmetic checks provide additional coverage, and source inspection confirms direct accumulation. A finite mutation suite does not prove the absence of every conceivable conversion. No such universal claim is needed for this disposition. [T, lines 456–460; P, §4; K, lines 384–386.]

The separately surviving finiteness-line deletion is also accurately disclosed. With that line removed, the remaining range check rejects infinities and the downstream population validation rejects NaN-containing means. The accepted/refused domain is preserved for these inputs, even though the exception message or refusal point can differ. It is properly kept separate from the 61 caught mutations, and its survival supplies no additional blocker. The submitted source still contains its explicit finiteness check. [M, `EQUIVALENT`; K, lines 232 and 382–386; L2 mutation execution.]

### 7.3 Closure and remaining gates

No new repair finding is raised. R2-D1 is closed; the known converter now has a discriminating regression; the detector wording is corrected; and revision 2 of the integration declaration accurately carries the prior review's qualifications.

The accepted numerical policy remains intact. The near-θ count is an exposure diagnostic, not a tolerance, an acceptance condition, or a candidate-discard rule. Q2 still owes the report for every generated qualification case, including candidates discarded by the ordinary truth-based acceptance process, broken out by row with row 25 separate. Q1's field supports that later obligation but does not itself implement the ensemble report. [H, §6; P, §7; R, §6.]

Reading 7 remains a build declaration implementing the frozen generator and occupancy estimator. Mike may separately choose to record it as an identified interpretation. The canonical-machine run still gates placement, and the evaluator integration still requires Mike's decision and review of its actual changed procedure and identities. This SOUND disposition closes the present Q1 module-build repair within those already stated boundaries. [P, §§1, 5–7; I, §§3–5; R, §§4 and 7.]

FINAL VERDICT: SOUND
