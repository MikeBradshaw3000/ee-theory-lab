# L2 — Flight 9 M6 part 3 build review, round 1

Archive SHA-256: `c8db0378fdafa4f2f3220919750f4131a3d2c9dea9b0bf0d15f36c29b1f39472` (recomputed, matches receipt). 141 payload files plus MANIFEST.txt. Review object: fidelity_reports.py and test_f9_m6c.py under accepted Interpretation 002. Decision authority remains Mike. No run authorization.

## Disposition

NOT SOUND. The principal defect is the supplied evaluation record boundary: consistency of a claimed range with claimed draw labels does not establish consistency with the declared evaluator on the supplied seed maps. There is also an apparatus/scientific availability conflation at the T0 reference boundary. These are repairable without changing the frozen contract or placed evaluator.

## D1 — Evaluation record validation does not bind the draw results to the maps and stream (Q4)

`_check_evaluation` checks key metadata, the recomputed point, index order, eligibility, typed counts, result, index bounds and range. It does not check that the draw arrays are the evaluator's results for those maps and that key. The point is a lossy summary of the aggregate map, not a seed-panel identity. Permuting seeds preserves the point but generally changes the maps selected by fixed multiplicities. Even changing seed maps without changing their sum preserves the point. Thus the packet's claim that the checks catch a record of other maps is too strong even without malicious alteration.

Independent executed counterexample at the checker boundary: use a two-label family (labels 1.0 and 2.0), an informative point, and the same key and point in both records. Set all 1,000 types to C, all level indices to 0, counts to (1000,0,0), result and cause from `E.result_from_counts`, and range [1.0,1.0]. Repeat with every index set to 1 and range [2.0,2.0]. Both pass the actual `_check_evaluation` and return their different ranges. This was a minimal family stub exercising the real checker, not a full registered-arm run. The same construction applies to any eligible real family with two distinct labels: retain the actual recomputed point and metadata and replace one entry's arrays and summaries consistently. At most one of those two ranges can be the actual evaluator range. The checker even accepts omission of the evaluator's delta array. A non-resampled entry bypasses result/cause validation entirely, so an incorrect final status can also be reported.

The test at `test_an_evaluation_record_of_other_maps_or_another_stream_is_refused` changes one field at a time; its conditional other-map assertion explicitly does not exercise equal-point different panels. A coherent substitution defeats those negatives.

**Required repair:** preserve the accepted supplied-record architecture if desired, but distinguish structural validation from provenance. Bind the actual seed-panel identity, family identities, key, evaluator identity and complete evaluation record at the trusted producer/consumer boundary, and require that binding before reporting a range as the declared evaluator's. A self-reported hash of an arbitrary record is not proof of its origin. Alternatively recompute the evaluator's draw results. If the binding is deferred to the runner, explicitly register that dependency and obtain Mike's approval for the narrower module guarantee; do not claim that the present checks establish map or stream provenance. Validate non-resampled result/cause precedence and all required draw fields (including delta, compatible bounds and non-compatible sentinels), counts and types without lossy coercion. Add coherent-substitution, equal-point different-panel and non-resampled status negatives. The existing point comparison and range arithmetic should remain.

## D2 — Missing T0 input is treated as scientific reference unavailability (Q1, Q2, Q7)

In `fidelity_level`, the `t0_survivors is None` branch returns `reference unavailable` with a missing-input explanation. A partial mapping goes through `O.persistence_record`; that placed function explicitly returns `kind=apparatus`, `profile=None`, and a missing-level cause. The caller then wraps it in the same scientific reference-unavailable block, losing the apparatus classification and missing-level list. Interpretation 002 Point 9 expressly separates missing required input from scientific unavailability. A complete non-monotone or no-crossing panel is legitimately reference unavailable; a missing required panel is not that state. The test `test_the_reference_unavailable_blocks_only_its_contrast` affirmatively expects the conflation for None.

**Required repair:** distinguish missing/partial reference records as apparatus failure, retaining their missing-level information, and keep complete valid panels with no threshold as scientific reference unavailable. If partial reporting is supported, preserve unaffected statistics but explicitly mark incompleteness; otherwise reject the incomplete input. Do not count either as a complete scientific record. Test None, missing registered level, explicit None at a level, complete non-monotone, complete no-crossing, and complete lower-unbracketed panels separately. The reference record should retain the profile, bracket and lower-unbracketed state (including explicit unavailable states), not merely omit those fields on the unavailable branch. The panel assembler already has missing-arm and missing-level bookkeeping; ensure that it remains authoritative for completeness.

## D3 — Simultaneous unavailable causes (Q1, Q6)

Point 9 requires each applicable cause to be kept. In the `p_star is None` branch the closure fit for every family carries only comparator unavailable, even for a known empty family. In the fitted difference range branch, absence of the closure label suppresses the independently known not-resampled/no-compatible-resample state. The separate lattice item preserves the latter, but the difference range's own causes do not. Keep known independent causes together, without inventing geometry causes for a map that does not exist. Add a combined empty-family/comparator-unavailable test and a missing-closure-label plus no-compatible-draw test. This is a contained reporting repair, not a new fit rule.

## Point-by-point and draw review (Q1–Q8)

1. Distinct periodic inside/outside edge endpoints, equal weighting and no component filtering are the right domain.
2. The local-m field uses the placed spectral calculation; the six spatial statistics and interpolation are appropriate. The no-edge count issue is addressed below.
3. Median contrasts use the fixed T0 threshold in micro-units converted to kappa. Correct arithmetic and conditional interpretation; D2 applies to the input and state handling.
4. Under-resolved edges retain their cells; the draw loop does not require the observed edge to exist. This implements the accepted reading.
5. Residuals use unsmoothed occupancy, with independently rebuilt regional masks, zero regional counts, row-major observed maximum locations and fixed closure map. The empty-subset and comparator blocks are separate from the counts.
6. The closure map is computed internally; its float box mean, inclusive comparison, near-threshold diagnostic and step-4 gate are consistent with the accepted floating accumulation discretion. A mathematical decimal tie is not necessarily a floating computed tie. No tolerance or integer conversion should be introduced. The fit uses the placed family and retains least-S diagnostics separately from lambda-star. D3 applies to causes.
7. Direct S calls the placed joint discrepancy without a bound, and keeps the two global terms and observed component terms. No contour fit or final scored label gates it. Both maps must pass step 4. Closure geometry is fixed, so its failure blocks draw assessment rather than producing 1,000 lattice-side failures. Fitted differences are same-index and shifted ranges use the right arithmetic, subject to D1 and D3.
8. One multiplicity matrix drives all applicable scalar draws. The loop visits every index 0 through 999; each scalar is populated or marked missing, and the accumulator checks total counts. No observed-value gate or survivor filter found. The accumulator's `miss` does not actually record its supplied draw index; the total-count check alone cannot prove per-index exclusivity. Strengthen with per-index attempted flags and duplicate/missing-index negatives as a defensive improvement; no concrete duplicate in the present loop was found. Blocked and assessed-none records are distinct. No extra contour fitting on draws. Skeleton and T0 coverage follow the table; T0 only computes whole-lattice occupancy, not region or fit. The fixed reference defect remains D2.
9. Most state separations are present, including under-resolution, no edge, empty subsets, blocked draws and zero defined draws. D1–D3 prevent full acceptance.
10. Item (i) delegates to placed threshold fidelity and retains persistence records; item (iv) separates point, final status, compatible range and typed counts. The complete evaluator draw arrays must remain in the bound evaluator artifact; the summary is not a replacement for them. D1 applies.

Q8: No direct mutation of a scored constant or stream was identified in the inspected report path. Reusing the placed fit and its family caches is acceptable only as result-preserving memoization. The packet's repeatability and scored-path test is relevant evidence; I did not independently execute it or exhaustively verify cache internals. No clearance of runner isolation is implied.

## Q3 and Q9 — Declaration dispositions

| Declaration | Disposition | Reason |
|---|---|---|
| M6C-1 | ACCEPTABLE | Distinct endpoints and periodic geometry |
| M6C-2 | ACCEPTABLE subject to count ruling | Correct spatial summaries; count availability below |
| M6C-3 | ACCEPTABLE | Under-resolved edge cells remain |
| M6C-4 | ACCEPTABLE | Correct residual and regional-count domains |
| M6C-5 | ACCEPTABLE | Internally computed matched closure |
| M6C-6 | REQUIRES CHANGE | D3 cause completeness; geometry and fit gate accepted |
| M6C-7 | ACCEPTABLE | Full unbounded discrepancy, descriptive only |
| M6C-8 | REQUIRES CHANGE | D1 and D3 |
| M6C-9 | REQUIRES CHANGE | D1 evaluator range provenance and D2 reference classification; scalar stream and draw coverage accepted |
| M6C-10 | ACCEPTABLE | Conditional percentiles and blocked distinction |
| M6C-11 | REQUIRES CHANGE | D2 and D3 |
| M6C-12 | ACCEPTABLE | Declared float accumulation, no bit-equality claim |
| M6C-13 | ACCEPTABLE | Object and arm coverage |
| M6C-14 | ACCEPTABLE | Assembly of placed records, explicit incompleteness |
| M6C-15 | REQUIRES CHANGE | D1 binding; runner must supply remaining stage-dependent §5.9 identities |

Nine readings in packet order:

1. ACCEPTABLE as implementation of the existing ruling, not an independent availability choice. Point 4 says the summaries carry no edge at theta; Point 9 explicitly says no Points 1–3 when the region is empty/full. This includes Point 2's edge-cell count. Point 5's zero-count rule explicitly concerns regional counts, not edge-cell summaries. Record the reading explicitly; choosing defined zero instead would change the availability domain and require Mike's ruling. Mike's recorded acceptance of decision 3 is consistent with the existing interpretation.
2. ACCEPTABLE, build declaration implementing Points 4 and 8: assess under-resolution per draw and keep its cells.
3. ACCEPTABLE, build declaration implementing Points 5 and 8: each draw's subset determines its own availability.
4. ACCEPTABLE, build declaration: draw-side step 4 gates S, not m or residuals.
5. ACCEPTABLE, build declaration: closure-side geometry is a fixed dependency.
6. REQUIRES CHANGE, build declaration: cause ordering is discretionary, omission of known independent causes is not (D3).
7. REQUIRES CHANGE, build declaration: the range formula is fixed and correct; D1 provenance and D3 causes remain.
8. ACCEPTABLE, build declaration: the declared accumulation is expressly left open by the Consequences. The near-threshold count is descriptive, not a correction or certificate.
9. ACCEPTABLE, build declaration: skeleton edge-cell items are inapplicable, not failed; reason distinguishes them from T0.

## Q10 — Ownership and integration

The new module provides ownership for fidelity items (i)–(iv), with the placed closure, evaluator and outcomes modules supplying the underlying computations. Parts 1 and 2 expose constancy, margins, flicker, suppression contrast, reported thresholds, skeleton boundary, component coverage, design margins and persistence functions. This is component ownership, not proof that every mandatory contract row is emitted for every required record. I have not completed an exhaustive contract-to-function inventory of §1.3 and §5.7; do not treat this answer as closure of that inventory. The runner still owns run provenance, local-m artifact persistence, complete panel coverage, qualification bindings and persisted encoding. D1 specifically requires a concrete producer/consumer binding before the range can be accepted as the declared evaluator's output.

## Q11 — Placed test constraints

Accept the small duplication as a contained means of leaving cleared bytes untouched, provided equality tests and source pins remain. Narrowing the overly broad import assertions can wait for their next authorized touch. Do not remove or weaken the actual scored-to-report dependency prohibition. A later repair should distinguish scored modules from reporting modules explicitly and include a discriminating forbidden-import negative. No immediate placed-source change is necessary for the defects identified here.

## Q12 — Evidence and limits

I inspected the accepted interpretation, build packet, report source, relevant evaluator and persistence code, and relevant test sections. I independently executed the minimal checker counterexample above and recomputed the archive hash. I did not rerun the 24-test module, 315-test combined suite or 44-mutation campaign; those counts are L1's supplied evidence, not L2 execution results. Nor did I independently verify the remote repository pin, perform a full cache audit, or execute a lattice run. The review is a defect-bearing round, not a complete positive qualification. The reported mutation campaign does not negate a coherent multi-field counterexample; add discriminating tests for the defects above. No new scientific tolerance, stream, or scoring decision is authorized. Return changed bytes and tests in a repair packet, with any narrower provenance guarantee explicitly decided by Mike.

FINAL VERDICT: NOT SOUND
