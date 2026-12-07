# L2 → L1 — Flight 9 qualification, Q3, round 2 build review

Date: 2026-12-03 (America/New_York). Reviewer: L2. Register: module build review following the accepted receipt and Mike's instruction to execute.

## 1. Reviewed identity and disposition

**The three required repairs, D1–D3, are closed. No additional blocking defect was found in the reviewed round-2 changes.** The exact class-8 condition is enforced on the certified population values; the named one-contour numerical terms are checked on the evaluator's actual record; and the class-20 coverage repair compares each distinct computed resample region. The endpoint mutation test should be retained.

| Item | Independently verified identity or result |
|---|---|
| Archive | `f9_q3_build_round2_L2.zip` |
| Archive SHA-256 | `410e0e6ccdd8031b9b99677a7aba5eef0ae70c5331cf0d1a9a5a3ed34370206b` |
| MANIFEST.txt SHA-256 | `3d7d9ca5b15f8714d604dd6dc516cfc558a607b8fed0f4982794f29fabbd4194` |
| Contents | 120 manifest-listed payload files; 121 files including MANIFEST.txt; all 120 payload digests match |
| Q3 source SHA-256 | `8d84d756658262fb27461929cf5b5c6372a932410df2e27b79013339a65b69f7` |
| Q3 test SHA-256 | `67d66721faacb423564d3e7cd68d04ba48ea7d40056f854bb471e8874c64681a` |
| Verified corpus declaration digest | `3ac5e634af653597a706e9550b8769f5b84157f74520868bb49adeb1645b8146` |
| Frozen contract SHA-256 | `60cf50fc8936abef7f92ef20ad3ab7f6d12e6e1dbdbd2d8f963058c09e73d168` |
| Received round-1 review SHA-256 | `b597881cdea6059a68d2caebd700bbeba72afad415df02e23c0f5147d88a04a2` |
| Repository pin declared by the packet | `803ab4fe3ead538b0ccd2209bfacc64e461363bd` |

This is acceptance of the module repair at the supplied bytes. The canonical placement gate, real-calibration noisy corpus, and prospective decision on any narrowed noisy class-20 extent remain separate. This review does not authorize a qualification or scientific job.

### Independent reconstruction and change boundary

I copied each of the four changed round-2 files into a separate reconstruction directory and applied its supplied round-1-to-round-2 diff **in reverse**, using `patch --batch -R --fuzz=0`. Each patch exited successfully, without fuzz, and each reconstructed file's raw SHA-256 matched the declared round-1 identity:

| File under `flights/mfa_fidelity/` | Reconstructed round-1 SHA-256 | Result |
|---|---|---|
| `instrument/mfa_instrument/f9/corpus.py` | `0cf3c516ee68d5213b94ba447c25484a3b04b37e64834f54fd2bc9f416525e11` | Match |
| `instrument/tests/test_f9_q3.py` | `8aa96faa62d27371d33abb04a073bcf48344bf330dedf4343288c225e15e66b9` | Match |
| `build_records/f9_q3_mutation_check.py` | `181c44a019c9f700c4ea604638cd73a33914b75b340bc0e003d41be38ca38ed2` | Match |
| `build_records/f9_q3_run_deterministic_corpus.py` | `32ae9908eb29d3796c6288127afa1eee3a0db0131e46e7d4d8b6d2719a721ba7` | Match |

I also compared the retained round-1 archive directly, after verifying its SHA-256 as `2478272c19570acdd0301a2f5997c4339027784bdd25a3e8e911bdd84d946cd0`. The archives share 110 payload paths: 106 are byte-identical, and the only four changed shared files are those above. Round 2 adds ten response/review/diff/execution-record files and omits four historical Q2 packet/review files. All nineteen pre-Q3 `f9` module files match their declared placed identities using raw-byte hashes. These checks support the stated change boundary; I did not retrieve remote Git objects or independently verify the remote branch tip.

After all review executions, I rehashed all 120 extracted payload files against MANIFEST.txt: every digest still matched. The archive and manifest hashes were unchanged. Packet files were not edited; reverse patches and probe scripts used separate review directories, and adverse evaluator changes were confined to individual test/probe processes.

### Source references

The following references identify files inside the verified round-2 archive. Line numbers refer to those exact bytes. L2 execution results are identified separately from L1's archived results.

| Reference | File under `flights/mfa_fidelity/` |
|---|---|
| C | `contracts/flight9/FLIGHT_9_CONTRACT_v0_7.md` |
| R2 | `build_records/L1_TO_L2_F9_Q3_ROUND2_RESPONSE_2026-12-03.md` |
| R1 | `build_records/L2_F9_Q3_ROUND1_REVIEW_2026-12-03_RECEIVED.md` |
| K | `instrument/mfa_instrument/f9/corpus.py` |
| T | `instrument/tests/test_f9_q3.py` |
| E | `instrument/mfa_instrument/f9/evaluator.py` |
| DR | `build_records/f9_q3_run_deterministic_corpus.py` |
| DL | `build_records/f9_q3_r2_deterministic_corpus_container_2026-12-03.txt` |
| ML | `build_records/f9_q3_r2_module_container_2026-12-03.txt` |
| RL | `build_records/f9_m1_to_q3_r2_container_2026-12-03.txt` |
| MU | `build_records/f9_q3_r2_mutation_check_2026-12-03.txt` |

## 2. Execution evidence and its limits

### L2's own executions

From `flights/mfa_fidelity/instrument`, I executed the requested command against the supplied test file:

```text
python -B -m pytest tests/test_f9_q3.py -v -p no:cacheprovider
```

The review environment was Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, pytest 9.2.0, and pluggy 1.7.0 on Linux. Pytest and its pure-Python dependencies were supplied through an isolated review dependency directory on `PYTHONPATH`; automatic third-party pytest plugin loading was disabled. No packet source or test was changed to run the suite.

**Own complete-suite result: 18 passed in 385.52 seconds (6 minutes 25 seconds), exit status 0.** This includes the supplied long-running class-18 and noisy synthetic-calibration tests; the original D2 full-lifecycle mutation; the new computed-region coverage test; the endpoint mutations; the minimizer-only mismatch; and the placed-file identity test.

I also executed independent probes beyond the supplied tests:

| Probe | Own result | Scope |
|---|---|---|
| D1, genuine valid class-8 construction | Both indices certify exactly 1.0 in subcase 0 and exactly 3.0 in subcase 1 | Builder/certifier under the supplied synthetic calibration |
| D1, original sparse-table counterexample | Refused at certified discrepancy `1.4142135623730951`, before any case was yielded | Unmodified builder, generator, and certifier |
| D1, isolated wrong certified values | 8 of 8 builder negatives refused; 8 of 8 checker negatives reported | P/H × both subcases × 0.04 drift or the next representable float above the target |
| D2, actual observed-map baselines | 18 of 18 case-entry records passed | Classes 10, 11, all six class-16 cases, and class 21, through both entries |
| D2, altered evaluator terms with category retained | 62 of 62 altered records rejected | Wrong S, globals, component values/sizes/membership, or missing terms |
| D3, affected coverage constructions | 4,000 rows accounted for; 11 map comparisons; zero differences | Class 14.2 and class 19's unresolved level, each through both entries |

The D1 checker probes used category-correct record adapters to isolate the certified-value predicate. The D2 independent probes evaluated actual observed maps and then altered copies of their records. Neither set is represented here as a separate full-lifecycle or 100-case noisy-class execution. The supplied suite supplies the lifecycle regressions stated above.

### L1's archived evidence, inspected but not reexecuted in full

| Archived record | Reported result | Review treatment |
|---|---|---|
| ML | 18 passed in 239.38 seconds | Inspected; independently superseded for this review by L2's complete-suite execution |
| RL | 413 passed in 1,934.51 seconds across twelve test files | Inspected; not claimed as L2's execution |
| MU | 164 of 164 listed single-fragment mutations caught; source restored to its round-2 hash | Inspected; full campaign not repeated |
| DL | 76 deterministic case-entries passed; 18/18 sweep-entries passed; 184 class-20 case-entries, 184,000 resample rows, 383 map comparisons, zero differences; 2,561 seconds | Source and all class-20 accounting lines audited; affected constructions independently rerun, not the complete dry run |

The mutation campaign establishes the listed catches, not completeness against every possible defect. The module tests and synthetic examples do not establish that real-calibration noisy classes will pass 95 of 100. [R2 §§6–7; ML; RL; MU; DL.]

## 3. Q1 / D1 — Class 8's certified numerical truth

**D1 is closed.** The repair applies the comparison at the correct location: the population map produced by the actual generator under the supplied calibration record, after clipping and the declared estimator, as evaluated by the independent certifier. Class 8's values describe that certified population truth; they are not a demand that every noisy observed sample have exactly the nominal displacement. [C §6.0 and §6.1 row 8, lines 276–289; K 577–589.]

`NOISY_CERTIFIED` states both P and H for both subcases. `noisy_cases` checks the certified category and then uses direct numeric inequality against 1.0 or 3.0. A wrong value raises `F9CorpusError` before sampling or yielding a case of that subcase. The same requirements are copied into `expected["point"]["certified_delta_exact"]`; `check` independently compares them against `case.truth`. No rounding or band substitution intervenes. The exactness policy is Mike's recorded decision, rather than an additional tolerance interpretation imposed by this review. [R2 opening and §2; K 548, 567–589, 634–635.]

The genuine sparse-table counterexample now produces:

```text
class 8 (moved one cell): under this calibration record the certified discrepancy {'P': 1.4142135623730951, 'H': 1.4142135623730951} is not the named {'P': 1.0, 'H': 1.0}
```

The independent negative matrix changed only one certified value at a time, retaining the category. Both P and H were tested separately at `1.04`, `3.04`, `1.0000000000000002`, and `3.0000000000000004`, as applicable to the subcase. Every invalid subcase was refused before sample creation, and every corresponding changed truth was rejected by `check`. Thus the repair distinguishes exact equality even from a one-step floating-point deviation. The supplied regressions also separate exactness from one-decimal rounding and the calibration band. [Own D1 executions; T 615–638.]

One precision in the response's wording matters: this is a **streaming, per-subcase check**. Subcase 0 can yield valid cases before subcase 1 is certified. It is not an atomic preflight of the entire two-subcase class. That satisfies R1's requirement to validate each subcase before yielding its cases. A later refusal must still leave the overall corpus incomplete/failed; earlier successful yields cannot become a whole-class pass. R2 explicitly carries that runner obligation forward. [K 576–589; R1 §3 required repair; R2 §5.]

## 4. Q2 / D2 — Named terms on the evaluator's record

**D2 is closed.** The repair checks the named available facts on the evaluator's observed-map `terms` dictionary as well as on the independent certificate. A missing evaluator term record is reported as a failure. The builder also refuses a named-terms specification whose certified truth fails it, or whose family has more than one eligible contour. For these actual constructions, the unique contour is examined; the eighteen independently executed baseline records confirm that the new conditions accept the unmodified evaluator. [K 331–388, 444–503, 645–647; own D2 executions.]

| Case | Required checks now applied to both records |
|---|---|
| 10 | S = 6.57 at two decimal places |
| 11 | S = 5.0 using the retained six-place declaration |
| 16, absent 38 | S = 0.000; no 38-bond component term on either side |
| 16, absent 40 | S = 6.569; both global terms exactly zero; exactly one contour-side 40-bond component term at 6.569 |
| 16, absent 42 | S = 6.519; both global terms exactly zero; exactly one contour-side 42-bond component term at 6.519 |
| 16, present 38 | S = 0.000 |
| 16, present 40 and 42 | S = 0.707 |
| 21 | Component sizes `[100, 3900]` on each side; exactly one 100-bond component term of 10 on each side, using the declared nine-place comparison |

These predicates follow the requirements in C §6.1 rows 10, 11, 16, and 21. Component checks count matching terms, so an absent or duplicated named term fails even when the category and S remain unchanged. Checking each component side separately prevents one side's correct term from masking an error on the other. Zero globals use exact zero comparison. [C lines 291–302; K 349–366, 444–449, 475–485, 498–503.]

The original full-lifecycle D2 mutation is now a supplied regression. It makes the evaluator report the largest component term as a global term, preserving S and the adverse result on all 1,000 draws. In L2's suite execution, the checker rejected it with:

```text
strip: evaluator global terms (0.0, 6.56907469440184), not both 0
```

That is a check of the actual wrong evaluator mechanism, not merely an assertion about the separately correct certificate. The independent record probes additionally rejected a nonzero global as small as `1e-12`, missing or duplicated named terms, a forbidden 38-bond term on either side, a wrong 100-bond value on either side, a substituted 3,901-bond size, and missing terms. [T 333–395; own D2 executions.]

### The response's “not named” list

I agree with the exclusions in R2 §3. The contract explicitly names zero global terms for absent 40 and carries the same requirement into absent 42. It does not separately require zero global terms for the present cases or classes 10, 11, and 21; nor does class 11 name its 50-bond map-side term. Those additional geometry facts need not become new runtime acceptance conditions. The four-corner effect in class 16 remains tested directly on the actual estimator region. [C lines 291–302; T 152–163.]

The use of the certified minimum as S is justified for these one-contour specifications. It must not be generalized to every adverse pruned family. Class 24's minimum of 19.506 and its minimizing registered level correctly remain certificate requirements: the adverse pruned evaluator is permitted to report its least examined S descriptively, or that no contour was examined. Requiring its descriptive result to equal the full-family certified minimum would create a false failure. [K 335–339, 385–388, 515–522, 632–647; E 417–438; R1 §4.]

### Other named numbers

I found no additional evaluator-available named numerical requirement left certificate-only in the inspected corpus. Class 7 checks the actual region size; classes 12, 13, and 15 check the appropriate actual region/component/discrepancy fields; class 18 checks actual typed counts; class 22 checks both actual fitted discrepancies; and class 23 checks its declared fitted discrepancy, level, and examined-contour count. Class 8's population certificate and class 24's complete-family minimum retain the distinct roles explained above. [K 439–522, 619–647.]

## 5. Q3 / D3 — Exact reuse and class-20 coverage

**D3 is closed.** Grouping by the complete computed Boolean mask is a sound basis for exact reuse with this placed evaluator and the fixed family of a case.

`resample_regions` obtains the actual constructed rows or the declared stream's rows for the case key. It validates each weight row, computes its region through the selected entry's own estimator, and keys the group by all packed mask bytes. For the fixed 100×100 Boolean mask, this representation preserves every cell; dictionary equality resolves the complete byte string. It does not infer equality from equal seed maps or approximate means. `search_coverage` compares the observed map separately and one representative of every distinct resample mask, retaining each group's first row, count, total rows, comparison count, and failures. [K 741–765.]

The equivalence argument follows directly from E 441–467: both map entry functions pass only the resulting mask and the fixed families to `_evaluate_region`, together with the pruning flag. Smoothed occupancies and multiplicities do not enter the subsequent search. Equal masks therefore induce the same search problem. The family contour cache changes reuse cost, not the mathematical comparison. The comparator continues to require matching decisions and the exact `(level_index, delta)` pair when compatible; it does not impose equality of adverse descriptive minima. [E 403–411, 441–467; K 721–738; C §6.1 row 20.]

### Own reproduction of the affected constructions

| Case | Entry | Rows | Groups `[first row, row count]` | Maps compared | Differences |
|---|---|---:|---|---:|---:|
| 14.2, graded edge | Integer | 1,000 | `[[0, 1000]]` | 2 | 0 |
| 14.2, graded edge | Continuous | 1,000 | `[[0, 991], [54, 9]]` | 3 | 0 |
| 19, sweep 7, level 12, unresolved | Integer | 1,000 | `[[0, 900], [900, 100]]` | 3 | 0 |
| 19, sweep 7, level 12, unresolved | Continuous | 1,000 | `[[0, 900], [900, 100]]` | 3 | 0 |
| **Total** | | **4,000** | | **11** | **0** |

The continuous class-14 alternate rows were again:

```text
[54, 184, 325, 362, 512, 548, 611, 711, 757]
```

The two representative regions contain 1,634 and 1,596 cells, differing in 38 cells. At `(70, 31)`, the first representative's computed occupancy was `0.20000000000000004`, while row 54's was `0.19999999999999998`. This independently reproduces the relevant round-1 failure of the equal-input argument and confirms that the new code compares the alternate geometry. These row identities are observations in the review environment, not a new cross-platform pin. [Own D3 executions; E 236–246.]

### Audited full dry-run accounting

I checked every archived class-20 entry, including uniqueness of its case tag and entry, the row count, and `maps_compared = 1 + region_count`. The totals reconcile as follows:

| Archived portion | Case-entries | Resample rows | Distinct regions, summed per case-entry | Maps compared | Entries with multiple regions |
|---|---:|---:|---:|---:|---:|
| Ordinary deterministic cases | 76 | 76,000 | 89 | 165 | 11 |
| Distinct class-19 level constructions | 108 | 108,000 | 110 | 218 | 2 |
| **Total** | **184** | **184,000** | **199** | **383** | **13** |

All 184 archived entries report success and zero differences. The thirteen multiple-region entries are ten class-18 case-entries, two class-19 unresolved entries, and class 14.2 continuous. The source now calls `search` for each deterministic case-entry and for each distinct class-19 `(kind, level, entry)` construction when first evaluated. Thus class 19's comparison coverage is present in the repeatable script, rather than merely asserted in the packet. [DR 25–62; DL class-20 entries and final totals.]

The class-19 cache deserves a precise scope statement. The record counts distinct constructions, not every repeated occurrence of the same `(kind, level)` in all nine sweeps. Those ordinary constructions have identical seeds on straight bands at 0.10/0.30, or a flat 0.10 map. The straight-band ideal smoothed values are 0.10, 1/6, 7/30, and 0.30, separated from θ = 0.20 by at least 1/30. The pinned float64 accumulation errors are far too small to change those masks across multiplicity keys. The non-identical-seed unresolved construction uses its explicit rows and is separately covered through both entries. This supports that specific repeated-construction reuse; it is not a general equal-seed argument for future or noisy constructions. [K 158, 667–695; E 236–246; DR 45–62.]

The new regression also injects an estimator change that tips a cell on some rows, so detection of multiple regions does not depend solely on a platform reproducing class 14's incidental rounding split. It checks constructed class-18 and class-19 regions and confirms that a discrepancy confined to a non-observed row reaches the coverage result. The minimizer-only regression changes the winning level at equal Δ and is rejected. [T 491–557.]

This resolves the coverage defect within the stated deterministic dry run. It does not authorize omitting distinct valid noisy resamples. The frozen class-20 extent remains in force unless Mike accepts an identified interpretation changing it; exact reuse of demonstrably identical search inputs does not itself narrow that extent. [C line 301; R2 §4; R1 §§5–6.]

## 6. Q4 — Keep the endpoint mutation test

**Keep it.** Access to `_lo`, `_hi`, and `QUANTILE` is justified here as controlled fault injection against the pinned evaluator. The test first reconstructs the unchanged `(lo, hi]` rule and confirms that all six class-23 positive cases pass. It then changes one endpoint convention at a time:

| Injected error | Observed regression condition |
|---|---|
| Lower endpoint made inclusive | Subcase 2 remains compatible, but `check` reports `index: 2 contours examined, not 1` |
| Upper endpoint made exclusive | Subcase 1 becomes adverse and fails its compatible expectation |

The negatives test the ability of the corpus to detect the named mechanism. They are stronger than a test that only compares two copies of the same formula. Pytest restores the monkeypatch; the runtime corpus acquires no new dependency on those private fields. If a later reviewed evaluator changes their representation, adapt the mutation fixture while retaining these behavioral assertions. Their present use is a maintenance dependency, not a reason to drop the test. [T 560–577; E 394–401.]

The response also correctly repairs the earlier endpoint explanation: level 1 is retained at the inclusive upper endpoint; the inner level 2 is excluded because it is above that endpoint. [R2 §5; K 120–125; T 560–577.]

## 7. Q5 — False passes, false failures, and remaining integration obligations

No additional concrete false pass or false failure was found in the repaired paths inspected and executed here. The positive constructions pass, and the targeted negatives distinguish the three previously missed properties. This is a bounded review conclusion, supported by the stated tests and probes, rather than proof that every possible evaluator defect is detectable.

The following distinctions preserve the intended behavior:

1. **Population truth and noisy observation remain separate.** Exact class-8 equality is applied to certified population values. The actual noisy sample is assessed by the evaluator's lifecycle and the named result/cause. A real-calibration refusal remains a refusal to build that required case; it must be taken to Mike, rather than silently widening a numerical condition. [K 567–589, 604–647; R2 §§2, 7.]
2. **Named evaluator terms are checked where available.** The new checks accept the actual one-contour records and reject wrong mechanisms without demanding complete-family minima from adverse pruned multi-contour records. [K 335–388, 645–647; E 417–438.]
3. **The constructed-resample exception is explicit.** Class 18 and class 19's unresolved level name lifecycle outcomes determined by typed counts. They need not share the certified population-map category; their counts are checked. The corrected declaration states this distinction. [K 42–52, 628–630; R2 §5.]
4. **Coverage is measured on actual regions.** Each entry computes its own masks. Observed-map agreement is no longer treated as proof of all continuous resamples. Reuse is limited to equal search inputs, and the archived accounting is explicitly for the distinct constructions described above. [K 741–765; DR 25–62.]

The runner and placement obligations acknowledged in R2 remain necessary: enumerate and bind every required subcase and entry; retain each case's failure list; score the two class-8 sets separately on their own 100 cases; treat any truth refusal as incomplete/failed corpus construction; and use the same genuine synthetic-family route for the next module. `class_result` scores the failure lists it receives and does not independently certify that the caller supplied a complete roster. The retained canonical gate and calibration/master provenance controls also remain in force. [K 197–212, 651–663; R2 §5; R1 §6 Q11.]

These are continuing integration obligations already identified in the exchange, not additional defects assigned to this repair. The round-2 changes can proceed through the existing placement process without another edit to placed evaluator source. The noisy corpus and any proposed reduction of class-20 extent still require their separate prospective decisions and authorized execution.

FINAL VERDICT: SOUND
