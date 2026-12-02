# L2 — Flight 9 M3C, round 1

**Date:** 2026-12-01. **Register:** changed-source module build review and proposed Interpretation 003 review. Not placement, qualification, or run authorization.

**Archive SHA-256:** `94d4d49f4bc3c1295da21869cfc3efa87609183b9dbbeebaaa318904e6036bd0` (independently computed and matched). All 120 manifest payload digests verified. The separately supplied interpretation is identical to the archived draft (`2d1125145a88ab207a9d2a5afbaedbd393f2880e869385165260686859e0ba04`).

## Q1 — Integer route

Sound on the declared input domain. I inspected the reverse-reconstructed evaluator against the edited evaluator. The integer region calculation, integer validation, exact threshold comparison, and declaration remain unchanged. The old `evaluate_map` body after region construction is now `_evaluate_region`; the two call sites in the level lifecycle substitute the same region calculation followed by that body. The observed map still uses forty ones; constructed rows are checked before the point is evaluated; the declared stream is obtained only when applicable indices exist. The constant-index precedence, invalid reasons, C/A/I classification, delta and level-index sentinels, result table and compatible-label range remain unchanged. The conditional representation insertion is inactive for the integer entry. No integer record key is added or removed.

I find no counterexample for stable, ordinary inputs satisfying the placed interface. This is a source-level equivalence argument, not a claim of equivalence under arbitrary monkeypatching or side-effectful Python objects. The six supplied before/after record digests agree, including the mixed C/A case (437/563), unstable edge (98 invalid), stable adverse case (27 invalid), and constant index. Those pins are useful independent regression targets, but are not a proof over all inputs or a pin of the random stream.

## Q2 — Decision 1a

Sound. The existing declaration identifies the integer rule, not the complete source file or every entry exported by it. Preserve its literal and the dependent report declarations. The edited source has a new source identity, explicitly recorded in the six changed test pins. The continuous declaration identifies the added arithmetic and record representation, and its verifier checks the integer declaration first. There is no need to cascade a declaration change into evaluator_reports.py or fidelity_reports.py when their rule has not changed. Conversely, do not treat either declaration digest alone as proof of source identity: Q2 must retain the changed evaluator source pin and identify the continuous declaration in its provenance. The unchanged integer digest is not a substitute for this.

## Q3 — Shared lifecycle

Sound. Both checked level entries call `_evaluate_level` with the respective region function. Both one-map helpers call `_evaluate_region`. The common lifecycle directly calls that same region evaluator for the observed map and for each draw. There is no copied scoring body, alternate state table, alternate random stream, or reference-certifier import. The two separate region implementations are the intended distinction. The representation field is metadata, not a branch selecting a different scoring algorithm. The AST and handoff tests are useful corroboration; the source itself establishes the sharing.

## Q4 — Arithmetic

Sound. The implementation declares and performs the following binary64 operations in order: zero accumulator, forty seed-index-ordered products and additions, division by forty, nine periodic shifts accumulated in nested di/dj order from -1 through 1, division by nine, comparison with float 0.2 including computed ties. A multiplicity in [0,40] converts exactly to float; its product with the map need not be exact. It is not repeated addition, and the chosen arithmetic is explicitly authorized. No fused reduction, count quantization or threshold tolerance is present.

The certifier's observed accumulation adds maps directly in seed order; multiplication by one is exact for these finite values. Its box_sum uses the same nested roll order. Thus the two paths compute the same mask under the same ordinary floating-point environment. This is stronger than the aggregate checks of cells, bonds and near-threshold count in the test, which alone would not establish identical masks. Signed zero has no consequence for this threshold. The scalar Python-float oracle tests the smoothed values themselves for the observed map, two stream rows and a constructed row. The multiplicity and seam fixtures supplement it. This is discriminating finite coverage, not exhaustive testing of all weight vectors.

The modulo-seven fixture is valid: 360 terms congruent to one give residue three, while 72,000 gives residue five. The minimum integer distance is at least two, or 2/360,000 in occupancy units, safely outside rounding error. It is legitimate to compare entire records on that restricted domain; it would not be legitimate to require such agreement at exact integer ties.

## Q5 — Continuous boundary

Sound for the declared stable sample object. Exact ndarray type excludes masked arrays and subclass overrides; native float64, shape, finiteness and bounds are checked, and the same array is returned and read. No contiguity restriction is imposed, appropriately. Ordinary generated samples are accepted. The lower-level helpers are deliberately unchecked, as disclosed in M3C-8; they are not alternative validated level interfaces.

One qualification: this is not a guarantee against concurrent mutation or a caller deliberately mutating the array after validation. For example, a dict subclass supplied as families could mutate an aliased map during its items() call. The placed interface already assumes stable inputs, and the Q2 generator/harness should own the sample and not mutate it between certification and evaluation. I do not require a defensive copy, which would conflict with the declared same-object handoff. The refusal of non-native-endian float64 is consistent with the certifier and with the native output of the declared generator.

## Q6 — Adversarial coverage

No conversion or duplicated lifecycle is present in the delivered source. There is nevertheless a concrete coverage extension worth making. The arithmetic oracle uses ordinary contiguous generated arrays. A hypothetical faulty optimization that rounded only non-C-contiguous inputs to thousandths before accumulation could escape the existing fixtures. I constructed a plain float64 sample of shape (40,100,100), background 0.1, stripe [:,20:60,:] at 0.1996, and transposed its spatial axes. The transposed sample is non-C-contiguous and valid. The actual evaluator gives zero occupied cells for both layouts; rounding the transposed sample to three decimals gives 3,800 occupied cells. I executed these three region calculations. Add a strided-view regression with the scalar oracle and a level-entry check; it is a test-hardening recommendation, not a defect in the current implementation. I did not run the full suite against that hypothetical mutant and therefore do not claim a measured mutation escape.

A further useful strengthening is to compare every continuous draw's complete typed record to a one-map oracle on a deliberately mixed near-threshold case. The current declared-stream validity test checks all invalid positions, and the Gaussian test checks three draws; neither alone exhausts C/A and compatible-label assignment for arbitrary continuous draws. The shared code, integer pins and margin comparison provide substantial additional coverage. The reported 44/44 mutation score is evidence for those particular mutations, not completeness. No blocking test deficiency identified for this edit.

## Q7 — Classification of readings

1. X_s replaces A(W=1)/1000 in the occupancy estimate: build declaration implementing existing text, as in Q1 round 2. Introducing an observation/counting process would instead change the generator law.
2. Resampling the continuous seed maps as a multiset: build declaration implementing step 9. The specific rounded product-and-sum order is an approved numerical implementation choice, not a mathematical consequence of the word multiset.
3. Computed ties: build declaration under Mike's already approved floating-point policy. Exact classification or a tolerance would be a different policy, not an implication of this declaration.
4. Separate declaration identities: build/provenance declaration implementing decision 1a, subject to integer-route equivalence (Q1/Q2). No contract amendment needed.

These classifications do not themselves ratify the proposed identified interpretation; that remains Mike's action.

## Q8 — Interpretation 003 draft 1

Sound as a proposed record, not as an already binding ruling. The authority paragraph correctly distinguishes the prior Q1 findings, Mike's choices and his still-pending acceptance of the actual text. The scope is limited to section 6 qualification and leaves the frozen contract and scored count route untouched.

Point 1 correctly identifies the occupancy estimate and excludes rounding, scaling and an invented binomial observation. Point 2 correctly requires the same generated sample and literal sharing of steps 3–9, including stream and state ordering. Point 3 correctly declares the numerical operations, admits the discontinuity at theta, and distinguishes continuous sample, float population and exact count ties. Point 4 accurately specifies the two checked level interfaces. The near-theta report is diagnostic, not a means of excluding difficult cases. No new tolerance, generator change or authority over the flight is implied.

Two editorial qualifications before ratification: the evaluator docstring currently names F9 Interpretation 003 without saying draft; ensure that the final placement note records actual acceptance and does not imply it occurred already. Also read Point 4's separate-entry guarantee as applying to the validated level interfaces, not the deliberately unchecked one-map helpers. Explicitly saying so would avoid ambiguity. Neither changes the substantive interpretation. I recommend acceptance of the record by Mike, with those clarifications if desired. Q2's near-theta reporting and actual same-object handoff remain to be verified when built; the draft's future-facing statements are commitments, not evidence that Q2 exists.

## Q9 — Platform and execution

No specific Windows failure identified. Explicit int64 fixtures and little-endian row hashing avoid the Windows default integer-width problem. The constructed rows use Python integer arithmetic. No long-double precision assumption is introduced. The scalar oracle uses ordinary binary64 operations in the same order, and the threshold fixtures deliberately exercise rounding. These should be stable under ordinary round-to-nearest binary64 operation. Nevertheless, random-dependent fixture assertions (such as mixed draw types) and identity-bundle generation remain potential portability dependencies, and agreement within one process does not prove cross-platform identity. Canonical Windows execution remains a mandatory placement gate.

Independent execution: Linux, Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0. The quick selection excluding gives_the_records, margin, boundary_of_fifty, clipped_gaussian and decides_each_draw returned **10 passed, 5 deselected in 6.77s**. I attempted the full module suite separately; it exceeded the 200-second execution limit after one reported passing test. I do not count that attempt as a completed suite. I did not independently rerun the 367-test combined suite or the 44 mutations. The 15/15, 367/367 and 44/44 results are L1's supplied evidence, not my own execution results. No canonical-machine execution was available to me.

## Q10 — Inverse reconstructions and unchanged modules

I copied each changed file from the received packet and applied its corresponding `f9_m3c_placed_to_edit_*.diff` in reverse using `patch -R --fuzz=0`, then hashed the reconstructed bytes. All seven patches applied without reported fuzz or offset. The following are computed hashes, each matching the placed identity in section 2:

| File | Reconstructed SHA-256 |
|---|---|
| evaluator.py | `ddfa49b11955de42d5b6638d892af4c75756ff6b1b5f35ea0884c4de7b2a07a1` |
| test_f9_m4.py | `751c808680521a0ac7ae088cd0edd1635a48eda7d5f7fabd15fec179fca1ab61` |
| test_f9_m5.py | `5843bec1a35be64da87b31fb72eb223d54cbf323b8db02177d218ba716532954` |
| test_f9_m6.py | `606b079793b064b646a3c2565486566d00e4464fd90574f57fea4493a4c6e16b` |
| test_f9_m6b.py | `e279ca0647519a3dff990a69d3c0cadc4dfbcbf86df560910c35d639d0875463` |
| test_f9_m6c.py | `8e283c2dec95d92f523b863fa6bfd6f559f18beefc71de285d70af4803097c27` |
| test_f9_q1.py | `1343c532bb699b89302b326ef23677bd56bb16346e74f1a1d61d874a556cecf6` |

I separately computed raw-byte hashes for all sixteen other F9 modules against the PLACED table in test_f9_m3c.py: 16/16 matched. The quick suite also passed the other-tree digest check. These establish identity against the supplied placed digests; I did not access the remote repository to independently establish that the supplied digest table is the Git pin's actual tree. The six test changes are hash-pin updates, not changes to their substantive assertions.

## Q11 — Disposition and remaining gates

The continuous entry is a legitimate implementation of the already defined qualification sample, not a new observation law. The integer route is preserved on its declared domain, the shared lifecycle is literal, and the separate declaration is appropriate. No blocking defect identified in the reviewed bytes. The noncontiguous-input fixture and broader continuous per-draw oracle are recommended hardening. My SOUND disposition is a changed-source review judgment based on source comparison, independent identity checks, limited independent execution and the supplied regression evidence; it is not an assertion that I reproduced every supplied test result.

Before placement: obtain the canonical regression run, record Mike's acceptance of Interpretation 003, and pin the actual changed evaluator and test identities. Before qualification: review Q2's generators, same-sample handoff, continuous provenance and near-theta reporting. Nothing here authorizes scoring or a flight run.

FINAL VERDICT: SOUND
