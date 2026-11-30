# L2 — Flight 9 M6 part 3 build review, round 2

Archive SHA-256: `1f9ee63ec2f030871f4bd8f7ba7ee8e38bf48c639dc840279ac7c2bfbb28afe2` (independently recomputed). All 151 manifest payload digests match; 152 unique archive entries including MANIFEST.txt, no missing or extra payloads. Review object: the two changed module/test files under Interpretation 002. Decision authority remains Mike. This is not run authorization.

## Disposition

SOUND within the module boundary. D1, D2 and D3 are closed on the inspected bytes. The accumulator improvement is accepted. This disposition does not qualify the runner, authenticate the supplied maps or families against actual runs, or ratify the outstanding governance declarations.

## Q1 — D1: evaluation authority

CLOSED. `fidelity_level` no longer accepts an evaluation record. It validates counts, arm/object/level key and family terrain/composition, then calls `E.evaluate_level(counts, families, key)` directly. The placed evaluator uses its declared multiplicities when no override is supplied; the report passes no override. The point, index status, typed counts and compatible range are taken from that result. The observed difference is computed only when both labels exist; the range is the compatible minimum and maximum minus the same-index closure label, with the compatible count unchanged. No observed-label or final-result gate is imposed on that range.

The round-1 coherent-substitution attack has no record argument through which to enter. The equal-point seed permutation and alternate-key tests are discriminating: they require distinct evaluator summaries despite equal points and compare the report to the corresponding evaluator. The old checker and its lossy-coercion/sentinel problems are removed rather than purportedly authenticated. `fitted_level_item` is a projection helper, not a provenance validator. Its module-level documentation expressly says so; its local docstring could repeat that limitation but no repair is required.

The geometry cross-check compares region size, bond count and informativeness, not full geometry identity. It is a sanity check, not proof of provenance; the direct call, not that check, establishes the module's computational guarantee.

Disclosure 2 is acceptable as a dependency, with the following integration boundary explicit: the runner must bind the actual ordered seed maps, canonical families, arm context, level/object, evaluator source and declaration, and key to the scored artifact. Compare result/cause, resampling status, typed counts and compatible range per index, and retain the complete scored evaluator artifact including its draw arrays. Equality of summaries alone cannot establish the identity of the underlying draw arrays or runs. A mismatch is an apparatus failure. This is an integration obligation, not a further module defect. The duplicate evaluation cost must be budgeted, not used to reduce coverage.

## Q2 — D2: reference availability

CLOSED. The reference block now separates three cases:

- Complete valid panel with threshold: available, with profile, threshold, bracket and lower-unbracketed flag. Conversion from micro-units is correct.
- Complete valid panel without threshold: scientific `reference unavailable`, with the placed persistence cause and profile; no invented bracket or threshold. The level record remains complete.
- Missing panel or missing/None registered level: apparatus failure, with missing levels and reason. The reference's scientific cause is None, and the contrast carries the apparatus failure separately on the scalar and blocked draw record. The level is incomplete.

The placed persistence function validates all supplied keys and counts before checking missing levels; malformed values therefore raise rather than being masked by incompleteness. The fixed dependency blocks only the T0 contrast, not the contrast against one, occupancy, edge counts or other applicable summaries. An observed no-edge cause can coexist with the missing-input failure without recasting either. A blocked draw record is distinct from 1,000 assessed draws with zero defined values. The tests explicitly cover these cases, including simultaneous no-edge and missing reference. The available reference branch adds an explanatory note to the common keys; that does not alter the common schema's substantive states.

The per-level `complete` flag is correctly scoped to supplied required inputs. It does not establish scientific availability or panel completeness. The unchanged threshold assembler and runner retain their panel-level obligations. No new threshold interpretation is introduced.

## Q3 — D3: simultaneous causes

CLOSED. In the unavailable-closure branch, the closure fit now retains the known empty-family cause alongside comparator unavailable. It does not invent a closure geometry failure when there is no map. With a closure map, the existing independent empty-family and step-4 causes remain. The observed difference combines lattice and closure causes without duplicating identical strings; the separate side records preserve attribution. The range combines the closure fit causes with the evaluator's independent draw state, including not resampled and its cause or no compatible resample. If the compatible range exists but the closure label does not, the closure cause alone correctly blocks the shifted range. If both exist, the range is defined independently of the observed difference. The combined-failure tests target the two omissions from round 1. No new fit or availability rule is needed.

## Q4 — accumulator

ACCEPTABLE. `_Draws` initializes an attempted flag for each scalar and draw. Both put and miss use the same guard; duplicate indices, out-of-range indices and non-plain-integer indices raise. A nonfinite put is refused before marking the draw. Record construction requires every flag and the count invariant. The test clearing one flag while leaving the aggregate count at 1,000 distinguishes the new invariant from the old one. This closes the defensive gap identified in round 1; no claim is made that the old production loop actually duplicated a draw.

## Q5 — diff and reconstruction

I applied the supplied unified diff in reverse to independent copies of the two round-2 files using `patch -R -p0`. Both reconstructed files compare byte-for-byte with the supplied round-1 copies (`cmp`). Reconstructed SHA-256:

| File | SHA-256 |
|---|---|
| fidelity_reports.py | `54aacc0ef1a270ada75081abdbb5e4da9b6d54421d264a07e1a6feb52a03ceb4` |
| test_f9_m6c.py | `ebd3f710b46bdfb0e06a846acab37d7f7b2bb49c5eef0a76d8e8f99f894c5251` |

The diff's substantive changes are consistent with section 4: removal of supplied evaluation authority, new reference states and completeness fields, combined causes, accumulator guards, declaration and documentation changes, and corresponding fixture/call-site and test changes. No additional scientific reduction, threshold, stream or coverage change identified. The revised declaration is exercised by the independently run declaration test. The repository pin itself was not independently fetched.

## Q6 — dispositions

| Declaration | Round-2 disposition |
|---|---|
| M6C-6 | ACCEPTABLE — D3 closed |
| M6C-8 | ACCEPTABLE — D1 and D3 closed |
| M6C-9 | ACCEPTABLE — D1 and D2 closed |
| M6C-11 | ACCEPTABLE — D2 and D3 closed |
| M6C-15 | ACCEPTABLE at module stage — D1 closed; runner bindings remain |
| Reading 6 | ACCEPTABLE — independent causes retained |
| Reading 7 | ACCEPTABLE — declared evaluator recomputed and range causes retained |

The round-1 ACCEPTABLE dispositions for M6C-1, 2, 3, 4, 5, 7, 10, 12, 13, 14 and readings 1–5, 8, 9 stand. Reading 1 remains an implementation of the existing availability ruling, not an independent choice. The accepted duplication of small helpers to preserve placed bytes stands, with the earlier constraints on future import-test repair.

## Q7 — evidence, limitations and integration

Independent execution from the extracted instrument directory:

`python -m pytest tests/test_f9_m6c.py -q -p no:cacheprovider -k 'declaration or edge_cells_are or quartiles or percentiles or closure_geometry or fitted_level_item or threshold_fidelity or attempted_exactly_once or imports_what or byte_unchanged'`

Result: **10 passed, 15 deselected in 6.37s**. This includes the accumulator regression, declaration and placed-byte assertions. The slower D1–D3 end-to-end regressions were inspected but not independently completed in this review. The reported 25 module tests, 316 combined tests and 48 caught mutations are L1 evidence, not L2 execution results. I did not independently rerun the full module, combined suite or mutation campaign, audit all evaluator cache internals, verify the remote pin, or execute lattice dynamics. No output-based calibration or scientific conclusion is made.

The runner must still demonstrate canonical input provenance, matching scored and fidelity records, persisted encoding and local-m artifacts, qualification bindings and complete required panel coverage under §5.9. In particular a complete level record must not be promoted to a complete panel, and an apparatus failure must not enter the scientific verdict vocabulary. The earlier non-exhaustive contract-to-function inventory limitation stands. Mike's governance ratification and any canonical placement checks remain separate from this module disposition. No further repair of the reviewed module is required on the identified findings.

FINAL VERDICT: SOUND
