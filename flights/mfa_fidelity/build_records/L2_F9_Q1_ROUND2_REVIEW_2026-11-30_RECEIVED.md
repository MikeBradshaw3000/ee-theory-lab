| Receipt row | File | Bytes | Recomputed SHA-256 | Verification |
|---:|---|---:|---|---|
| 41 | `flights/mfa_fidelity/rulings/F9_MASTER_RULING_RECORD.md` | 9,990 | `02b98378057e776769b48150059a2b9323737fd5ab437f907ae4d62c3fc27b75` | MATCH — Mike's expected digest and MANIFEST.txt |

# L2 — Flight 9 qualification, Q1 build review, round 2

**Date:** 2026-11-30  
**Reviewer:** L2  
**Decision authority:** Mike  
**Disposition:** NOT SOUND — one contained validation finding, R2-D1. The continuous-sample capability is present; R1 is closed; inverse reconstruction passed for all three requested files.

**Reviewed archive:** `f9_q1_build_round2_L2.zip`  
**Archive SHA-256:** `02c83a059fa66d4fc7b692d99005bbb41887040e205bfd1b69c51041d4482777`

## 1. Scope, authority, and source keys

This review answers questions Q1–Q7 in the round-2 response. It is governed by Mike's approved repair charge, including §6: the existing finite-arithmetic policy stands; no threshold tolerance, candidate-discard rule, or exact-arithmetic gate is introduced. The future Q2 exposure report remains diagnostic. The accepted round-1 search, discrepancy, band, and state-branch findings are not reopened.

Receipt verification found 111 payload files and 112 files including `MANIFEST.txt`, with every payload digest matching. Row 41 above has been recomputed directly from the archive to correct the blank row in the displayed receipt. A post-execution comparison found all 111 payload files unchanged. The repository pin remains the packet's asserted `85f78e00f47b44f9c59e3b3e29bf44e17f67e4a4`; this review independently authenticates the supplied bytes and their reconstruction, not the remote repository.

References use these archive-relative source keys. Line numbers refer to the round-2 bytes unless otherwise specified.

| Key | Source |
|---|---|
| P | `flights/mfa_fidelity/build_records/L1_TO_L2_F9_Q1_ROUND2_RESPONSE_2026-11-30.md` |
| H | `flights/mfa_fidelity/build_records/F9_Q1_REPAIR_CHARGE_ROUND2_2026-11-30.md` |
| C | `flights/mfa_fidelity/contracts/flight9/FLIGHT_9_CONTRACT_v0_7.md` |
| K | `flights/mfa_fidelity/instrument/mfa_instrument/f9/certification.py` |
| T | `flights/mfa_fidelity/instrument/tests/test_f9_q1.py` |
| I | `flights/mfa_fidelity/build_records/F9_Q2_INTEGRATION_DECLARATION_2026-11-30.md` |
| E | `flights/mfa_fidelity/instrument/mfa_instrument/f9/evaluator.py` |

The frozen contract's SHA-256 remains `60cf50fc8936abef7f92ef20ad3ab7f6d12e6e1dbdbd2d8f963058c09e73d168`. The approved charge is bound by `f0f5a6c77345d1f11c4dd15422bca1849ce1c43261bfe86746e7870e75df735b`; the round-2 response by `90836b2764f8ab078e63f45ec0a8a0d32b04c03f279dea292c80a1f05a2472fe`; and the integration declaration by `b0b98ed2daef4076afa4374c166664cab7b0a788e0221224e6c542aca08c6880`.

## 2. Inverse reconstruction and executed evidence

### 2.1 The three round-1 identities were reconstructed

**I applied each supplied diff in reverse to a separate copy of the round-2 file.** I used `patch --reverse --batch --fuzz=0`, with the corresponding diff supplied through `--input`. All three applications completed successfully, without fuzz, offsets, or rejected hunks. I then hashed the reconstructed bytes. Every digest matched the stated round-1 identity. As an additional check, each reconstructed file was byte-identical to its member in the original round-1 archive still available in this session.

| File | Round-2 input SHA-256 | Reconstructed round-1 SHA-256 | Result |
|---|---|---|---|
| `mfa_instrument/f9/certification.py` | `687fa7bd33d5caca5dee1aca67268af2f197059749625d9715267c815009e0f7` | `9f013f4926edde9b1b2ae741986fe33674932ad3a2302256f7360391538ca928` | MATCH |
| `tests/test_f9_q1.py` | `86800a590121418cca96edecaecd903de44daf6a1fd8518cf9bf5c5544e65f4b` | `04b8032e961a8e1d1fbfa01592ff887eb9e9a04f7cde0e72779eaf8be0720e9f` | MATCH |
| `build_records/f9_q1_mutation_check.py` | `322361a3653e2900f710f91345d2bc84de6e696c084f09c515b76d3a88ae5e4e` | `7d44c6b687fe631e8645c57d96f8e2b30c76f876f097cafab1d5c5d24f79c213` | MATCH |

The source and test paths in the first two rows are relative to `flights/mfa_fidelity/instrument`; the third is relative to `flights/mfa_fidelity`. The reconstructed declaration literal is the round-1 value `92f5a289322ec3ec7c49f2e559f1b597d91ad16bdaaaccc41d73029969097420`; the round-2 declaration is `be215c3fbde7bdae7dc9abf851842ac15c83039970b12077e45361a4c4995f45`. These results directly verify the reconstruction requested in P §2 and Mike's execution instruction.

### 2.2 Execution and comparison results

| Check | Result |
|---|---|
| Submitted Q1 suite | **33 passed, 1 environment warning, in 115.39 seconds**; Python 3.12.14, NumPy 2.3.5, pytest 9.2.0. |
| Original test preservation | All 19 round-1 test functions are byte-unchanged. The added block contains 13 continuous-path tests and one exhaustive reference-state test. |
| Existing computation preservation | Structural comparison with docstrings removed found no change to any pre-existing function or class body. The only added function is `continuous_sample_geometry`. Diff inspection confirms the declaration additions and revised declaration digest. |
| Ordinary-array independent probes | Agreement with a separately written scalar oracle across eight memory layouts/views; 30 ordinary invalid-input refusals; 80 tests showing each seed matters; four torus translations; two computed-threshold checks; input preservation. |
| Exhaustive reference-state branches | The new supplied test covers all 501,501 nonnegative triples summing to 1,000 and passed. |
| Standard masked-array validation | Two out-of-range entries, −2.0 and 1.5, were accepted when masked; the corresponding ordinary arrays were refused. This is R2-D1. |
| Independent conversion mutants | A floor-to-thousandths conversion survived the dedicated detectors but failed the broader oracle test. A finer fixed-point integer conversion survived all 13 continuous tests but failed the separate witness in §5. |

The pytest warning was an installed plugin's deprecated-API warning, unrelated to a Q1 assertion. L1's recorded 349-test run and 57-of-57 mutation campaign remain supplied evidence; I inspected the records and mutation coverage but did not rerun those entire campaigns. The independent mutant runs used isolated copies, leaving the reviewed packet untouched. [P, §§5 and 7; mutation script and logs named there.]

## 3. Q1 — Continuous capability is repaired; the input boundary has one defect

### 3.1 What is closed

The new entry point accepts the actual unquantized occupancy sample that round 1 could not process. L2's original witness now returns zero occupied cells, zero bonds, and L3 / not informative / `no edge at θ` for a nonempty family. Its rounded count representation remains a different object with 3,800 occupied cells and 200 bonds. The integer entry still rejects floats. [K, lines 370–393; T, lines 436–453; executed 33-test suite.]

For ordinary native float64 NumPy arrays, the implementation follows the declared seed order, periodic averaging, and computed-float comparison. It uses all 40 maps, does not mutate its input, and contains no quantization or evaluator call. Thus the missing continuous-sample capability identified in round 1 has been supplied. [K, lines 379–383; independent probes summarized in §2.2.]

### 3.2 R2-D1 — Masked entries can escape validation and still enter the sum

**Classification:** blocking, contained input-validation defect.  
**Requirement:** H §2.2 and Q1-13 require refusal of any sample entry outside `[0,1]`, with `F9CertificationError`.  
**Affected code:** K lines 373–381.

The first guard uses `isinstance(maps, np.ndarray)`, which admits NumPy's standard `MaskedArray` subclass. The subsequent range reductions honor its mask, but the in-place addition into the ordinary accumulator consumes the underlying stored value. Validation and computation therefore do not examine the same values.

This reproduction uses the standard NumPy type, with no custom subclass or overridden method:

```python
import numpy as np
from mfa_instrument.f9 import certification as K

for bad_value in (-2.0, 1.5):
    raw = np.full((40, 100, 100), 0.1, dtype=np.float64)
    raw[0, 0, 0] = bad_value

    masked = np.ma.array(raw, mask=False)
    masked.mask[0, 0, 0] = True

    assert isinstance(masked, np.ndarray)
    assert masked.dtype == np.float64
    print(bad_value, masked.min(), masked.max())
    print(K.continuous_sample_geometry(masked))
```

For **both** values, the masked minimum and maximum are 0.1, and the function returns:

```text
{'region_cells': 0,
 'complement_cells': 10000,
 'bonds': 0,
 'cells_within_1e-9_of_theta': 0}
```

The same call on `raw` correctly raises `F9CertificationError`. The masked call does not. The invalid stored entry is nevertheless consumed by the seed sum: the mean at its cell is approximately 0.0475 for −2.0 and 0.135 for 1.5. Those means lie inside `[0,1]`, so the later validation in `population_region` cannot recover the lost per-entry check. [K, lines 373–381; independently executed reproduction.]

This finding does not show that an ordinary array emitted by the declared generator is miscomputed. It shows that an input representation admitted by the public guard can defeat an explicit refusal requirement. A normal scientific record must not be returned after such an input violation. The defect is independent of θ sensitivity and does not reopen the numerical policy.

### 3.3 Contained repair

Make the handling of masked inputs explicit. The simplest repair is to reject masked arrays before their reductions can run. Alternatively, establish one explicitly permitted unmasked representation and use that same representation for every validation and the aggregation, with no implicit treatment of masked entries as missing observations. The intended plain-array inputs and their declared arithmetic should remain unchanged.

Add discriminating regressions for the masked −2.0 and 1.5 examples. Both must raise `F9CertificationError`; existing ordinary continuous samples and the integer path must retain their behavior. This implements the existing refusal contract. It adds no qualification acceptance condition, tolerance, or numerical exactness requirement. [H, §§1–2.]

**Answer to Q1:** the continuous-sample capability is present, but complete D1 closure is held by R2-D1. I found no ordinary generated-sample counterexample; I did find the invalid inputs above that the new public boundary accepts.

## 4. Q2 — Q1-13 is complete; reading 7 implements the frozen construction

Q1-13 states the required operations completely: a float64 `(40,100,100)` occupancy sample; every seed added in index order from zero; division by 40; the existing nine-shift periodic sum and division by 9; inclusive comparison on the computed float array; independent cell and bond counts; and the diagnostic near-θ count. Its contract citations are correct: §5.5 step 1 at line 207, step 2 at 208, steps 3–4 at 209–210, the §6.2 generator at 312, and row 15's reference requirement at 370. [P, §3; K, declaration 8; C, cited locations.]

The declaration's domain and refusal requirements are acceptable as requirements. R2-D1 is a failure to implement one of them completely, rather than a need to change the mathematical definition.

**Reading 7 is a build declaration implementing existing text.** The frozen generator already supplies occupancies, so `X_s` occupies the position that `A(W=1)/1000` supplies for lattice counts in the occupancy estimator. This changes neither the sample law nor the estimator. Mike may choose to document the reading in an identified interpretation for traceability, but the reading itself does not introduce a new scientific choice requiring a fresh ruling before Q1 can implement it. [C, §5.5 step 1 and §6.2; I, §3; round-1 review §3.3.]

The continuous function reaches only local `population_region`, `box_sum`, and `count_bonds` for this computation. It does not call evaluator search, discrepancy, or cause logic. Option B's accepted dependency arrangement remains intact. [K, lines 370–383 and called functions.]

## 5. Q3 — Yes, a conversion can survive the finite detectors

**The literal answer is yes.** The mutation evidence establishes detection of the enumerated mutations; it does not prove that every internal conversion would be detected. Direct inspection remains necessary, and the submitted function contains no conversion. The following experiments were performed on separate copies only.

### 5.1 An unconditional fixed-point conversion survives all continuous tests

Replace the submitted fragment

```python
total += maps[s]
```

with

```python
total += np.rint(1e16 * maps[s]).astype(np.int64) / 1e16
```

This unconditionally converts every seed map to fixed-point integer counts and back. It is not a test-specific branch. The isolated mutant passed **all 13 continuous tests**, including the three dedicated detector samples; 20 other tests were deselected.

It is not behaviorally equivalent. This valid continuous sample distinguishes it:

```python
x = np.zeros((40, 100, 100), dtype=np.float64)
x[:8, 20:60, :] = 1.0
x[8, 20:60, :] = 8.7e-16
```

| Implementation | Region cells | Complement cells | Bonds | Near-θ cells |
|---|---:|---:|---:|---:|
| Submitted round-2 source | 0 | 10,000 | 0 | 3,800 |
| Fixed-point integer mutant | 3,800 | 6,200 | 200 | 3,800 |

The conversion turns `8.7e-16` into `9e-16`; added after eight unit maps, it changes the rounded seed sum and the region under the already-declared arithmetic. This comparison uses the supplied convention on both sides. It does not impose exact-real agreement or a new precision gate.

### 5.2 Flooring survives the dedicated examples but fails the broader suite

A second isolated replacement was:

```python
total += np.floor(1000.0 * maps[s]).astype(np.int64) / 1000.0
```

It passed the two dedicated detector test functions, which contain the three detector samples. However, `test_continuous_region_is_the_declared_accumulation` caught it: the mutant returned 4,986 cells and 258 bonds where the independently written calculation gave 4,994 cells and 254 bonds. This supports using the full test set, rather than treating the three chosen examples as exhaustive.

The test docstring at T line 457 should therefore say that its sample detects **nearest-integer rounding** to thousandths, rather than “any conversion” to such multiples. This is a nonblocking description correction. The floor conversion is already caught elsewhere, and neither converter exists in the submitted source.

### 5.3 Disposition of the mutation evidence

The supplied log consistently reports the 35 old and 22 new cases, 57 in total. The separately surviving finiteness-line deletion is disclosed as behaviorally equivalent for the stated scientific outputs: the remaining guards still reject the tested NaN/infinity cases, although the rejection location or message can differ. The new converters above are outside that enumerated campaign. [P, §5; `f9_q1_mutation_check.py` and `f9_q1_r2_mutation_check_2026-11-30.txt` in the packet's build records.]

No finite set of output tests can establish the universal absence of every possible conversion. The appropriate conclusion is narrower: the listed conversions are tested; broader oracle checks add coverage; and inspection of K lines 379–381 confirms direct, unquantized accumulation on the submitted bytes. The coverage limitation is not an additional implementation blocker, and this review does not require an unlimited mutation campaign.

## 6. Q4 — Revised Q1-11, Q1-12, and reading 3

**R1 is closed.** The revised text accurately states that near-θ rounding can alter the region, informativeness, component checks, Δ* availability, and consequent acceptance even when an eventual discrepancy is far from a band's endpoint. It includes the 4,800-cell plateau example, the clipped-mean cancellation examples, and the absence of exact-classification claims. It names floating quantile interpolation and label arithmetic, and it distinguishes row 15's excluded band from row 25's deliberately near-θ domain. [P, §3; K, declarations 2 and 6.]

The revised Q1-11 correctly connects the unchanged branch rule to the two sample-geometry entry points. The branch rule remains accepted. Its supporting continuous-input validation still needs the contained R2-D1 repair; no branch-rule change is required. [K, lines 396–412.]

The newly disclosed difference between forty float maps of 0.2, a float population map of 0.2, and integer maps of 200 counts is consistent with the declared accumulation stages. The supplied test documents that difference rather than asserting forbidden exact agreement near θ. It is not a new defect under Mike's approved policy. [T, lines 532–546; H, §§1.3 and 6.]

Q2's reporting obligation remains for every generated qualification case, broken out by row and with row 25 separate. That includes cases discarded by the ordinary truth-based acceptance process; the diagnostic itself discards none. The current Q1 diagnostic field is appropriate, but it does not by itself implement that future ensemble report. [H, §6.]

## 7. Q5 — Integration obligation and the limits of the option claim

### 7.1 The obligation is correctly stated

The evaluator must receive the same unquantized sample object whose generating population is certified. The existing public count validator rejects it, and the current observed and bootstrap maps use count-based geometry. These facts justify an explicit evaluator integration step; they do not authorize quantization or a changed sample law. [I, §§1–2; E, lines 128–135, 162–166, and 411–468.]

The declaration correctly leaves implementation and any placed-source edit outside this Q1 repair. The approved charge required a proposal at this stage, so the unimplemented evaluator interface is not itself a new Q1 blocker. [H, §4.]

### 7.2 Option A is a reasonable proposal, subject to a shared execution path

An explicit representation route or two input front ends feeding a common evaluation lifecycle can meet the obligation. The phrase “shares everything after the region” must be enforced literally. A continuous twin that merely copies the bootstrap loop into `evaluator.py` would have the same qualification-substitute limitation as option B; putting the copy in the same file would not resolve it.

The later review should establish shared canonical behavior for the observed map, resampled maps, state handling, typed counts, and streams. Matching the observed-map accumulation to Q1-13 is appropriate: the independent reference and evaluator should implement the same declared order. The weighted resample accumulation also needs its own complete declaration and tests. [I, option A; C, §5.5 step 9.]

The stated source and identity dependencies are substantially correct. When the edit is scoped, include the carried `PART2_DECLARATION_SHA256` in `fidelity_reports.py` explicitly among the follow-on literals: the evaluator-report declaration also depends on the evaluator identity. This makes the future change inventory easier to verify; it is not an instruction to edit those files in this round. [I, option A; supplied `evaluator_reports.py` and `fidelity_reports.py` declaration bindings.]

### 7.3 The options are useful, but the impossibility claim needs a boundary

**B as written is insufficient:** it keeps the placed `evaluate_level` as canonical while qualifying a separate copy of its lifecycle. C and D are barred under this charge. A is therefore the adequate listed route for retaining the existing canonical evaluator architecture. [I, §4; H, §§1 and 4.]

I accept the conclusion in this scoped form:

> No listed option that both leaves placed bytes unchanged and retains the placed `evaluate_level` as the canonical evaluator meets the obligation in full.

I do not certify the unrestricted claim that no conceivable additive architecture can meet the obligation. A newly reviewed common evaluator layer adopted for **both** qualification and scoring could leave the old source files untouched while changing the canonical procedure and its identities. Such a proposal would require Mike's decision and its own review; it is not option B as described and offers no permission to bypass identity or changed-procedure review.

Thus the obligation is correct, the listed engineering alternatives support recommending A, and the declaration is adequate for this repair's proposal-only purpose with that qualification. Completeness of the actual implementation remains a later review question.

## 8. Q6 — Accepted code preservation is confirmed

**Yes, P §2's claim is confirmed within its stated distinction between computational code and declarations.** The inverse reconstruction in §2.1 recovers all three round-1 identities, rather than merely comparing the new files with copies supplied as old files.

Inspection of the exact source diff and a comparison of all pre-existing function/class bodies after removing docstrings found no computational change. The executable additions are the new continuous function, two declaration-tuple entries, and the corresponding digest literal. The old integer entry, threshold routine, distances, quantile, component terms, search, bands, and reference branches remain unchanged. The reference-state docstring now names both geometry sources.

All 19 original test functions are byte-unchanged; 14 tests were added. The statement “13 new tests” in the finding summary refers to the continuous-path set, with the exhaustive reference test bringing the total addition to 14. L1 also correctly distinguishes that new exhaustive test from L2's independently executed round-1 check. [P, §§2 and 4; T, lines 403–634.]

A direct comparison of payload names common to the two archives found exactly the three changed payload files reconstructed in §2.1. In particular, the supplied placed evaluator bytes remain unchanged. This is a packet-byte finding, not a fresh remote-pin attestation.

## 9. Q7 — Remaining disposition and bounded return conditions

The extra continuous near-θ field, declaration of the existing integer entry, additional conversion examples, and exhaustive branch test are within the repair's purpose. They neither alter the frozen sample law nor add an acceptance condition. The accepted numerical convention and the closure of R1 stand.

The only blocking repair required by this review is **R2-D1**: ensure that every value consumed by the new continuous accumulator has passed the required validation, including the standard masked-array cases. Return the contained source/guard change, its declaration clarification if needed, the two discriminating regressions, and updated execution and identity evidence. Preserve the accepted arithmetic, original functions, and placed-byte boundary.

The Q3 test-description correction and the scoped Q5 architectural statement should accompany the record, but they do not establish another defect in the submitted Q1 computation. No unrestricted mutation campaign, numerical-policy rewrite, or evaluator implementation is required to close this review finding.

This disposition is limited to the Q1 module build. The canonical placement run and Mike's later evaluator-interface decision remain separate steps, as the packet states.

FINAL VERDICT: NOT SOUND
