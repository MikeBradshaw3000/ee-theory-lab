# L2 → L1 — Flight 9 qualification, Q3, round 1 build review

Date: 2026-12-03. Reviewer: L2. Register: module build review following the accepted receipt and Mike's instruction to execute.

## 1. Reviewed identity and disposition

| Item | Independently verified identity or result |
|---|---|
| Archive | `f9_q3_build_round1_L2.zip` |
| Archive SHA-256 | `2478272c19570acdd0301a2f5997c4339027784bdd25a3e8e911bdd84d946cd0` |
| Manifest SHA-256 | `f19f8de59dbe4566edb49697fff86b8f4ec4190f7e4a365be1cf217e23107582` |
| Contents | 114 manifest-listed payload files; 115 files including `MANIFEST.txt`; every payload digest matches |
| Q3 source SHA-256 | `0cf3c516ee68d5213b94ba447c25484a3b04b37e64834f54fd2bc9f416525e11` |
| Q3 test SHA-256 | `8aa96faa62d27371d33abb04a073bcf48344bf330dedf4343288c225e15e66b9` |
| Frozen contract SHA-256 | `60cf50fc8936abef7f92ef20ad3ab7f6d12e6e1dbdbd2d8f963058c09e73d168` |
| Packet's repository pin | `803ab4fe3ead538b0ccd2209bfacc64e461363bd` |

**Three repairs are required before acceptance.** D1 is a missing numerical truth condition for class 8. D2 is an incomplete comparison of named evaluator records, demonstrated by a wrong class-16 mechanism passing the runtime checker. D3 is an incorrect continuous-arithmetic coverage argument for class 20, together with an overstatement of the supplied class-19 comparison coverage. The synthetic-family integration gate is satisfied, and the class-20 comparison function itself implements the required decision/minimizer comparison correctly.

All 15 supplied Q3 tests passed in L2's execution. Those passes do not close the independently reproduced gaps below. The findings do not establish a defect in the unmodified placed evaluator's discrepancy calculation. They concern what Q3 admits, checks, and claims to have covered.

The review used the supplied archive. I independently checked the raw hashes of all nineteen pre-Q3 `f9` modules against the packet's pinned identities; all matched. After the executions, all 114 extracted payload files still matched the manifest. No packet file was edited. The adverse evaluator mutations below were confined to individual Python processes. I did not retrieve the remote Git objects, run a canonical qualification job, or use rule/probe output.

### Source references

The following short references identify files inside the verified archive. Line references refer to those bytes.

| Reference | File under `flights/mfa_fidelity/` |
|---|---|
| C | `contracts/flight9/FLIGHT_9_CONTRACT_v0_7.md` |
| P | `build_records/L1_TO_L2_F9_Q3_BUILD_PACKET_2026-12-03.md` |
| K | `instrument/mfa_instrument/f9/corpus.py` |
| T | `instrument/tests/test_f9_q3.py` |
| E | `instrument/mfa_instrument/f9/evaluator.py` |
| Q | `instrument/mfa_instrument/f9/certification.py` |
| O | `instrument/mfa_instrument/f9/outcomes.py` |
| DR | `build_records/f9_q3_run_deterministic_corpus.py` |

## 2. Independent execution and the limits of that evidence

L2's environment was Linux x86-64, Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, and pytest 9.2.0. The executions ran from `flights/mfa_fidelity/instrument`, with bytecode and pytest cache creation disabled. Pytest was supplied from a separate review dependency directory; the packet sources were unchanged.

The command base was:

```text
python -B -m pytest tests/test_f9_q3.py -v -p no:cacheprovider
```

I split the suite into the following three invocations. The two tests deselected from the first invocation were explicitly executed in the next two; no collected test was omitted.

| L2 invocation | Result | Reported elapsed time |
|---|---|---:|
| Base command with `-k 'not test_class_18_typed_counts_through_constructed_resamples and not test_the_noisy_classes_under_a_synthetic_calibration_record'` | 13 passed; 2 deselected | 83.08 s |
| `tests/test_f9_q3.py::test_class_18_typed_counts_through_constructed_resamples` | 1 passed | 89.51 s |
| `tests/test_f9_q3.py::test_the_noisy_classes_under_a_synthetic_calibration_record` | 1 passed | 69.54 s |

Each invocation exited successfully. The only reported warning concerned the installed AnyIO pytest plugin's deprecated pytest API; there was no project test warning or failure requiring interpretation.

Additional L2 executions included the D1 and D2 full level lifecycles below, the D3 resample-mask survey and actual alternate-map comparisons, class-19 search comparisons, separate pruning-endpoint mutations, and a minimizer-only discrepancy mutation. These are independently executed review evidence, not results copied from L1's logs.

L1's archived records report 410 passing tests across twelve Flight 9 test files, 118 of 118 listed mutations caught, and a deterministic dry run with 76 passing case-entries, 18 passing sweep-entries, and 98 class-20 map comparisons. I inspected those records and the dry-run/mutation scripts. I did not rerun the entire twelve-file suite, the 118-mutation campaign, or the complete 1,644-second dry run. Their provenance remains L1's container. The required canonical run remains a placement gate. [P §7; the four named execution records in that section; DR.]

## 3. D1 — Class 8 admits a case with the wrong certified discrepancy

### Requirement and defect

Class 8 specifies a one-cell translation with certified discrepancy 1.0 and a three-cell translation with certified discrepancy 3.0. Section 6.0 expressly distinguishes the certified population discrepancy from the nominal displacement. The noisy builder correctly certifies the clipped population map, but then reduces that certificate to compatible/adverse and cause. It checks neither class 8's numerical values nor even the broader bands used elsewhere in §6.2. Its expected record contains no class-8 `certified_delta` condition. [C §6.0 and §6.1 row 8; K 299–303, 475–519, 565–567.]

The test at T 446 checks the two band strings under one synthetic calibration. That establishes the example's bands; it does not enforce the specified truths under another calibration accepted by the module.

### Executed counterexample

The following construction used the placed identity builder and the unmodified corpus, generator, certifier, and evaluator. It requires no monkeypatch. Run from the instrument directory:

```python
import tempfile
from mfa_instrument.f9 import calibration as Kcal
from mfa_instrument.f9 import corpus as K3
from mfa_instrument.f9 import identities as I

with tempfile.TemporaryDirectory() as directory:
    I.write_bundle(directory)
    arrays = I.load_bundle(directory)[1]

    sigma = [0.02] * 50
    sigma[4] = 0.42
    sigma[5] = 0.32
    calibration = Kcal.synthetic_record(sigma, 0.0)

    cases = list(K3.noisy_cases(8, arrays, calibration, 4242, range(1)))
    for case in cases:
        print(case.sub, {
            name: (truth["delta"], truth["band"])
            for name, truth in case.truth["indices"].items()
        })

    case = cases[0]
    record = K3.evaluate(case, "continuous")["continuous"]
    print({name: (v["result"], v["n_C"], v["n_A"], v["n_I"])
           for name, v in record["indices"].items()})
    print(K3.check(case, record))
```

L2 obtained:

| Subcase | Certified discrepancy, both P and H | Certified band | Builder admits it? |
|---|---:|---|---|
| One-cell translation | `1.4142135623730951` | `between 1 and 2` | Yes |
| Three-cell translation | `3.0` | `3.0` | Yes |

The one-cell case then completed the actual 1,000-resample continuous lifecycle. Both indices returned compatible, with `(n_C, n_A, n_I) = (1000, 0, 0)`. `check(case, record)` returned `[]`.

The first population truth is √2, not 1.0. It is outside even the §6.2 “1.0” band and rounds to 1.4 at one decimal. Thus the counterexample survives either exact-value or printed-precision readings of the class-8 requirement. It shows a mis-specified corpus case being admitted and individually passed; I did not run or claim a 100-case class pass under this table.

The calibration is explicitly synthetic, with every sigma finite and at most 0.42. This demonstrates a gap in the module's admitted calibration interface. It does not assert that this particular table will be produced by the canonical census. Rejecting synthetic records in jobs of record is necessary provenance control, but it does not supply the missing numerical truth check.

### Required repair

Enforce class 8's stated certified discrepancies for each subcase before yielding cases, under a declared comparison policy tied to the contract's numerical requirement. Carry those same requirements into `expected` and `check`, so the record states and checks the property for which the case was admitted. Add the sparse-table counterexample above as a regression that must be refused or explicitly fail the named truth condition.

Do not silently substitute “compatible/adverse” or §6.2 band membership for the named values. If L1 proposes that wider domain, it is a change requiring an identified interpretation for Mike. The present repair can preserve the accepted noisy/deterministic split and the existing noise law.

## 4. D2 — Named numerical and component mechanisms are not checked on the evaluated record

### Requirement and defect

Class 16 requires the absent 40- and 42-bond islands to be adverse through the component term alone, with both global terms zero. The absent 38-bond island must not receive its own component check. These are named properties of the known-answer case, not merely an adverse/compatible classification. [C §5.5 step 6; §6.1 row 16.]

The builder supplies only `certified_delta` for class 16. The runtime checker validates that number on `case.truth`, and ignores the relevant evaluator terms. The two additional mechanism assertions exist only in tests, on the independent certifier's record. This is correctly disclosed in the packet, but the disclosure does not make the runtime comparison complete. [K 416–422, 538–576; T 175–180; P §9 items 4–5.]

The delivered fixtures and unmodified evaluator produce the right values. The defect is that Q3 can accept an evaluator record violating those named properties.

### Executed full-lifecycle false pass

I replaced `E._side` in memory with a version that incorrectly reports the maximum component term as the global term. It preserves the overall maximum S, so it preserves the decision while falsifying the component-only mechanism. The source file was never changed, and the original function was restored afterward.

```python
from mfa_instrument.f9 import corpus as K3, evaluator as E

case = K3.deterministic_cases(16, {})[1]  # absent 40-bond island
original_side = E._side

def wrong_side(mine, other, bound):
    answer = original_side(mine, other, bound)
    if answer is None:
        return None
    global_term, components = answer
    return max([global_term] + [v for _, v in components]), components

try:
    E._side = wrong_side
    record = K3.evaluate(case, "integer")["integer"]
    index = record["indices"]["strip"]
    print(index["result"], [index[k] for k in ("n_C", "n_A", "n_I")])
    print(case.truth["indices"]["strip"]["global_contour"])
    print(record["point"]["indices"]["strip"]["terms"]["global_C"])
    print(K3.check(case, record))
finally:
    E._side = original_side
```

L2's complete lifecycle returned:

```text
adverse [0, 1000, 0]
0.0
6.56907469440184
[]
```

The certificate correctly says the global contour term is zero. The evaluator's actual record falsely says it is approximately 6.569. The runtime corpus checker nevertheless accepts that record.

Independent record mutations demonstrated the other omitted condition: appending a `(38, 0.0)` component term to the absent 38-bond case's evaluator `components_C`, with its resolved-component count updated, also leaves `check` returning `[]`. Altering the analogous certificate fields while retaining S is likewise unchecked by the runtime checker, although the existing fresh-fixture tests inspect some of those certificate facts.

### Required repair and its boundary

Add explicit expected predicates and checks for the two zero global terms, the named resolved component term and its component size, and exclusion of the 38-bond island from the component-term list. Keep certificate-side fixture checks, and compare the available named terms on the actual evaluator record. Add the full-lifecycle mutation above and a component-membership mutation to the tests.

Apply the same audit to the other named one-contour numerical cases. Classes 10, 11, 16, and 21 have one comparison contour, which the current evaluator examines, and expose S/component terms in the point record. Yet K's named numerical comparisons for these cases read the certificate. A wrong evaluator S or 100-bond term that preserves the classification can therefore escape the intended numerical check. Check the named available evaluator terms at the contract's printed precision, including class 21's two 100-bond terms of 10. [K 386–394, 416–422, 436–441, 565–575; E 417–438.]

This does not require all adverse pruned results to expose the complete family's global minimum. In particular, class 24's minimum of 19.506 belongs to independent certification: §5.5 permits an adverse pruned search to report only its descriptive least examined S, or that no contour was examined. Preserve that distinction. The required repair is a complete check of the named facts that these particular one-contour evaluator records actually carry.

## 5. D3 — The deterministic class-20 coverage reduction is invalid for continuous arithmetic

### Equal seed maps do not guarantee equal computed continuous regions

The packet states that forty equal seed maps make every resample the observed map, cell for cell, and uses that claim to say class 20's literal scope is met by observed-map comparisons. The test explanation makes the same inference. The dry-run script supplies resample rows only for explicitly constructed multiplicities. [P 112 and 130; T 11–15, 65–68; DR 32–35.]

For integer counts, the argument is valid: every allowed weight row sums to 40, and integer accumulation gives exactly the same total. For the continuous entry, E 236–246 accumulates weighted float64 values in seed order. Changing the multiplicities can change rounding, including which side of θ a computed mean falls on.

L2 checked all 1,000 declared bootstrap rows for each of the 32 ordinary deterministic cases having a continuous entry: **32,000 row-region comparisons**. Nine rows differed from the observed region, all in class 14, subcase 2, the asymmetric graded edge. The zero-based row indices were:

```text
[54, 184, 325, 362, 512, 548, 611, 711, 757]
```

The first such row, under evaluator key `(907, 14, 2)`, gives:

| Quantity | Observed map, all-one weights | Declared resample row 54 |
|---|---:|---:|
| Smoothed occupancy at cell `(70, 31)` | `0.20000000000000007` | `0.19999999999999998` |
| Included by computed `>= 0.2` | Yes | No |
| Region cells | 1,634 | 1,596 |
| Boundary bonds | 162 | 160 |
| Component sizes | `[162]` | `[160]` |
| Fitted level | 1.0 | 1.0 |
| Fitted discrepancy | 1.0 | `0.03535533905932738` |
| Decision | Compatible | Compatible |

All forty seed maps are identical. The 38 changed cells are `(70, 31)` through `(70, 68)`. A short reproduction is:

```python
import numpy as np
from mfa_instrument.f9 import corpus as K3, evaluator as E

case = K3.deterministic_cases(14, {})[2]
maps = K3.occupancies(case.seeds)
rows = E.resample_multiplicities(case.key)

point, p = E.occupied_region_continuous(
    maps, np.ones(K3.S, dtype=np.int64)
)
sample, q = E.occupied_region_continuous(maps, rows[54])
print(p[70, 31], q[70, 31])
print(point.sum(), sample.sum(), np.count_nonzero(point != sample))
print(K3.pruned_against_unpruned(case, rows[54:55], "continuous"))
```

The output was the two occupancies above, `1634 1596 38`, and `[]`. L2 also compared all nine alternate rows using the actual pruned and unpruned searches; there were no differences. The evaluator follows its declared arithmetic here. The defect is the assertion that an observed-map-only comparison covers these actual, valid resample geometries.

The packet's full deterministic lifecycle dry run does execute resampling. That is distinct from its class-20 comparison: executing the pruned lifecycle does not establish that the omitted resample maps were also compared with brute force.

### The supplied class-20 run also omits class 19

P 130 says class 18's three and class 19's two constructed maps are all compared. DR's class-20 loop covers `DETERMINISTIC_CLASSES`, which excludes class 19. Its subsequent sweep loop evaluates and checks class-19 levels and arms but never calls `pruned_against_unpruned`. T's class-20 test similarly omits class 19. Thus the supplied 98 comparisons do not establish the stated class-19 coverage. [DR 23–54; T 377–415.]

L2 independently added comparisons for the 54 distinct `(kind, level)` constructions appearing in the nine sweeps, through both entries: 108 observed-map comparisons, plus the unresolved level's two distinct constructed rows through each entry, for **112 map comparisons and zero differences**. These are additional L2 results, not part of L1's archived 98-comparison run.

### Required repair

Correct the packet and test explanations. Retain the exact equal-seed reduction for integer arithmetic. For continuous arithmetic, either compare all actual declared rows or establish reuse by computing and verifying equality of their actual thresholded regions under the specified entry. Equal input maps, equal nominal means, or approximate floating equality are insufficient.

Update the repeatable class-20 evidence to include the alternate class-14.2 geometry and the class-19 comparisons it claims. Account explicitly for every covered row or exact equivalence class. A regression should reject a coverage implementation that counts the class-14 observed map alone as covering all its continuous draws.

This repair requires no change to the placed evaluator, θ, tolerance, or noise law. It also does not decide the deferred extent of the noisy class-20 job. Exact reuse for demonstrably identical search inputs preserves coverage; omitting nonidentical valid resamples is a separate scope decision.

## 6. Answers to Q1–Q11

### Q1 — Synthetic-family integration gate

**Satisfied for the inspected paths.** The placed constructor validates and stores the temporary terrain/composition, while family construction, pruning intervals, and contour caching depend on the actual comparison array. `SyntheticFamily` replaces the stored attributes before returning, overrides `label` to return the comparison level, and refuses `shared_with`. Both observed `lambda_star` and compatible-resample label ranges call that override. The independent certified family receives no synthetic terrain or composition label. [K 181–205; E 358–414, 453–466, 563–570.]

I found no normal Q3 path by which the temporary `TA` or `P` labels reach a synthetic index's record. The inherited contour, admissibility, interval, and length methods behave on the same actual family as in the placed class. No further evaluator source edit is needed for this gate. Q4 must use the same genuine synthetic-family route.

### Q2 — Noisy/deterministic split

**The split is defensible and follows Mike's accepted Decision 2.** Classes 1, 2, 3, 4, 5, and 8 are noisy; the geometrical/apparatus classes are deterministic. Each named deterministic subcase and required entry must pass. Each noisy subcase has its own 100 cases and threshold of 95; class 8's two sets must not be pooled into a compensating 200-case score. [P §§1, 4; K 140–143, 475–519, 579–591.]

Classes 1 and 2 correctly share sample and evaluator keys and then score different arms. D1 requires enforcing class 8's truth within this accepted partition, not moving it to another class type. The runner must establish the completeness of the supplied case lists; `class_result` establishes pass counts for the lists it receives.

### Q3 — Evaluator entries

**The choices are appropriate.** Ordinary deterministic cases go through integer and continuous entries; classes 22 and 24 retain their expressly accepted integer-only construction; noisy samples go through the continuous entry unrounded. [P §1 Decision 3; K 246–250, 319–330, 523–530.]

No additional continuous requirement for classes 22 and 24 is imposed by this review. D3 shows why using both entries does require separate reasoning about computed resample regions. It does not invalidate the entry choices.

### Q4 — Refusing a case with mismatched certified truth

**The policy is correct; D1 makes its implementation incomplete.** A known-answer corpus must not silently relabel a construction whose population truth differs from its named requirement. Certification once per noisy subcase is appropriate because its population is shared by the 100 samples. A refusal must remain an incomplete/failed corpus construction for the runner, not an omitted class followed by success. [C §6.0; K 319–330, 502–519.]

Clarify one deliberate exception in Q3-6: constructed-multiplicity cases do not require their lifecycle result to equal the certified population-map category. Class 18 and class 19's unresolved level deliberately combine a compatible observed/population map with adverse, unresolved, or unstable resample outcomes. K 326 correctly exempts this comparison when multiplicities are supplied; those cases are instead checked against their designed counts. The blanket declaration should state the distinction.

### Q5 — Readings R1–R6

| Reading | Assessment | Classification |
|---|---|---|
| R1: TD-4-2 for class 8 | A fair terrain/axis instance of the contract's translation case. Its calibration-dependent numerical truth still needs D1's enforcement. | Build declaration for the construction. Widening the named numerical truth would require an identified interpretation. |
| R2: four discs minus one | A fixed registered-level selection and row-major component removal give a reproducible four-disc case without selecting by evaluator outcome. | Build declaration. |
| R3: channel, hole, graded edge, near-θ plateaus | The dimensions instantiate the phrases, and 0.204/0.196 test both sides within 0.005. The certified population results are appropriate; D3 changes the resample-coverage argument. | Build declaration. |
| R4: constant index/T0 variants | The explicit synthetic constant and T0 examples test the intended empty family, including precedence on a flat map. | Build declaration. |
| R5: nine synthetic sweeps | They exercise A1–A4, the two special two-informative-level cases, and the three A4 causes. | Build declaration. |
| R6: pruning mechanisms | The six cases discriminate the named mechanisms, including the two endpoint conventions and lowest-level tie. | Build declaration. |

These classifications concern the concrete constructions, not ratification of new decision rules. They can be carried in the planned governance record without treating every geometric choice as a separate contract amendment. [P §5; K 355–458, 597–623.]

For R6, L2 separately changed each endpoint comparison in memory. Changing lower-endpoint ownership changes subcase 2's examined count from one to two while preserving its compatible decision; its explicit examined-count check is therefore meaningful. Changing upper-endpoint ownership removes subcase 1's compatible candidate and makes it adverse. The periodic and tie constructions also produced their named outcomes.

Correct the packet's inclusive-endpoint wording: level 1 is retained at the inclusive upper endpoint; level 2 is excluded because it lies above it. The other contour is not excluded for being equal to an inclusive endpoint. [E 394–401; K 444–453.]

### Q6 — Constant index and T0

**Correct.** The constant family has no eligible contour, including when its map is flat. That family condition takes precedence over the map's empty/full or under-resolved condition. T0·P is not scored; the explicit synthetic constant remains an index test without an invented terrain arm. [C §5.5 step 5 and §7; K 424–428; E 535–540; O 203–217, 231–257.]

### Q7 — Constructed rows and synthetic sweeps

**The constructions are appropriate.** Each constructed row has legal integer multiplicities summing to 40. L2 verified that the all-one row is compatible, the seed-0-only row adverse, and the seed-1-only row invalid through both entries. The five class-18 lifecycles test 50 versus 51 invalid draws and compatible/unresolved/adverse/unstable results. The evaluator marks constructed resamples as not belonging to the declared random stream. [K 430–434, 462–472; E 502–507, 524–532; T 263–280.]

The nine sweeps exercise every arm rule and all named A4 causes. `level_tier(result, result, True)` is the correct adapter for their one-family arms: it retains B behavior and records discrimination as not adjudicable. It introduces no independent rival. Per-level `check` must remain part of the flow before an arm pass is declared; the supplied tests and dry run preserve those failures. [K 597–645; T 335–373; DR 39–54.]

### Q8 — Completeness of `check`

**No; D1 and D2 are required repairs.** Result/cause cross-trigger checks, index presence, declared arm records, and the existing explicit scalar comparisons work in the supplied tests. But a class-8 certificate outside its named discrepancy can be accepted, and class-16 mechanism terms can be wrong in the evaluator record while `check` returns no differences.

The two statements in disclosure 4 should be in the runtime checking path, with checks on the available actual evaluator terms as well as the certificate. Merely adding certificate assertions would not reject the full-lifecycle D2 mutation. Audit the other named one-contour values as described in D2, while preserving the distinction between an adverse pruned descriptive result and a certified global minimum.

### Q9 — Class 20 semantics and the deferred options

**The comparison function is correct for the maps it receives.** It compares map informativeness/reason, per-family compatibility decisions, and the exact `(level_index, delta)` pair when compatible. Since both searches use the same fixed family, that index identifies the minimizing contour and its tie convention. It correctly does not demand equality of adverse descriptive minima. Skipping a fit on an uninformative map is appropriate. [K 649–666; C §5.5 step 7 and §6.1 row 20.]

L2 injected a brute-only wrong minimizer in class 23.5, keeping Δ = 2.0 but changing the level index from 0 to 1. The current comparator correctly reported `pruned (0, 2.0), unpruned (1, 2.0)`.

Option (a) preserves the frozen extent. Option (b), and any hybrid (c) that omits valid resamples, narrows the literal requirement and therefore needs an identified interpretation accepted by Mike before the corpus job. His acceptance of deferring that choice does not approve a reduced extent.

My recommendation is to correct D3, benchmark the canonical implementation, and quantify exact reuse of identical computed regions before proposing omitted comparisons. A fixed first-r selection is reproducible but provides weaker coverage; its success cannot establish omitted comparisons. L1's timing estimates motivate that decision process, but I have not independently benchmarked the proposed complete noisy workload. No choice among (a), (b), and (c) is made here.

### Q10 — Placement evidence and added mutations

**The current packet is not sufficient for placement because of D1–D3.** Running the missing noisy 100-case classes under a nonexistent real calibration is not demanded as a build repair. The scope separation between module tests, dry runs, and future qualification jobs is otherwise appropriate.

The repair tests should distinguish the sparse-table wrong-truth case, the class-16 wrong-global/component-membership cases, and the continuous class-14.2 coverage counterexample. Repeatable dry-run evidence should include class 19 wherever its coverage is claimed.

An additional nonblocking test improvement is a minimizer-only mismatch at equal Δ: removing `level_index` from the class-20 pair comparison should be caught. The implementation already handles this case, but the supplied class-20 negatives isolate decision, discrepancy, and resample selection rather than the minimizer alone. Direct lower/upper endpoint mutations are also useful; L2 verified their failure modes. Neither optional addition is a newly discovered error in the current comparison function.

After repair, rerun the Q3 tests, the targeted regressions, and the affected dry-run comparisons. Retain the canonical placement gate. The reviewed nineteen dependency hashes do not justify claiming an independently executed twelve-file regression suite.

### Q11 — False passes, false failures, and remaining obligations

D1 is an executed false pass of an individual mis-specified class-8 case. D2 is an executed false pass of a wrong named evaluator mechanism. D3 is missing comparison coverage; the extra evaluated maps agreed, so it is not an observed decision failure. I found no additional concrete false failure in the unmodified cases executed here.

The runner must enumerate and bind all required subcases and entries, preserve every case's failure list, assess each class-8 subcase separately, and prevent truth-refusal exceptions from becoming skipped successful classes. `class_result` receives failure lists rather than case identities: its exactness rule does not by itself prove list completeness. This is an explicit integration obligation, not a claim that the supplied dry run omitted an ordinary deterministic subcase. [K 579–591; DR 23–38.]

The runner also retains the packet's obligations on calibration provenance, test-master refusal, near-θ reporting, canonical bundle identity, deterministic-before-calibration ordering, and the prospectively decided class-20 extent. Those boundaries should be implemented without changing a construction or tolerance in response to a failed case. [P §9; C §8; `F9_Q2_PLACEMENT_NOTE_2026-12-03.md`, obligations on what follows.]

## 7. Required return from L1

The repair round should close D1 with numerical class-8 truth enforcement and a discriminating counterexample; close D2 with complete checks of the named available evaluator facts and mutations that retain the right category; and close D3 with corrected arithmetic/coverage statements and repeatable comparisons covering the actual continuous regions and class-19 maps claimed.

The concrete readings R1–R6, synthetic-family route, class split, entry selections, constant-index precedence, constructed-resample method, and core search-comparison semantics may be retained. Clarify Q3-6's constructed-multiplicity exception and the inclusive-endpoint wording. Preserve the deferred class-20 scope decision for Mike. These repairs can be made in Q3 and its evidence without a new touch of placed evaluator source.

This review authorizes no qualification run or canonical scoring and does not ratify a narrowed class-20 scope.

FINAL VERDICT: NOT SOUND
