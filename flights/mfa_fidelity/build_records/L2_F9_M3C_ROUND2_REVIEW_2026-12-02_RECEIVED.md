MANIFEST.txt — computed SHA-256: `b1cb88bf456e6affbd985a5f52f0f108ec36a70874054bd6e4d9ed8c7f1e6211`. This matches L1's stated value.

# L2 — Flight 9 M3C, round 2

**Date:** 2026-12-02. **Register:** changed-source module build review, round 2, and proposed Interpretation 003 draft 2 review. This is not placement, acceptance of the interpretation on Mike's behalf, qualification, or run authorization.

**Archive:** `f9_m3c_build_round2_L2.zip`.

**Archive SHA-256, independently computed:** `925679b234e402f20e1ee50e512959914247edc5ca36424ee64d0088cbd92218`.

**Review basis:** `flights/mfa_fidelity/build_records/L1_TO_L2_F9_M3C_ROUND2_RESPONSE_2026-12-01.md`, questions Q1–Q5. References below use paths relative to `flights/mfa_fidelity/` inside this archive. Function names and document sections identify the passages supporting each finding.

## Receipt and scope

| Check | Independently observed result |
|---|---|
| Archive identity | Matches the SHA-256 supplied by Mike |
| Payload count | 128 files |
| Total count, including `MANIFEST.txt` | 129 files |
| Manifest verification | All 128 computed payload SHA-256 digests match; no missing, unlisted, or duplicate payload paths |
| Separate response and draft attachments | Both are byte-identical to their corresponding archived files |
| Packet integrity after baseline execution | All 128 payload hashes still match the manifest |

**Disposition:** the two added tests fulfill the round-1 recommendations, and draft 2 makes both requested clarifications. No blocking defect was identified in the reviewed round-2 bytes. All 17 M3C tests completed successfully in the six requested processes. The mutation results below are independent executions performed for this review, separately from L1's supplied records.

## Q1 — Do the two tests meet the round-1 recommendations?

**Yes.** Both additions address the specific coverage gaps identified in round-1 Q6. Their assertions discriminate the intended faults; the new mutations provide measured confirmation. They do not make the finite suite exhaustive.

### Memory-layout test

`instrument/tests/test_f9_m3c.py::test_a_sample_in_another_memory_layout_is_read_as_it_is` first reproduces the subthreshold stripe witness through a non-C-contiguous transposed array. The sample has background 0.1 and stripe occupancy 0.1996. The actual region contains zero occupied cells for the view and its contiguous copy, while the explicitly rounded-to-thousandths version contains 3,800. The validated level entry must also retain the zero-cell result and the `no edge at theta` cause. This tests the consequential distinction, rather than merely checking array flags.

The second part uses `continuous_arith` to create a sample with a region and checks four layouts with the same values: a transposed view, negative strides on every axis, a view strided out of a larger array, and Fortran order. Each is asserted to be a plain ndarray, non-C-contiguous, and value-identical to the reference. For the observed weighting and two constructed resample rows, both the smoothed array and the occupied mask must equal the contiguous sample's results.

The test then compares the transposed view to `slow_region`, the separate scalar implementation that reads the view cell by cell and follows the declared seed, shift, and division order. Finally, it compares the strided sample's level record to the contiguous sample's across all 1,000 constructed resamples, including the typed arrays. The scalar check on one strided layout, together with the region and level checks on the other layouts, satisfies the prior recommendation; a separate scalar calculation for every layout is not required for this disposition.

The fixture's base pattern and resample rows use deterministic integer arithmetic, with the continuous values receiving a fixed small perturbation. Neither new test depends on a NumPy random stream. That removes the particular random-stream dependency from these additions; it does not establish cross-platform equivalence for every part of the instrument. **Sources:** the named test; `continuous_arith`, `constructed_rows`, `slow_region`, and `_same_record` in the same file; round-1 review Q6.

### Mixed continuous draw-record test

`instrument/tests/test_f9_m3c.py::test_every_draw_of_a_mixed_continuous_level_is_the_one_map_result` evaluates a continuous sample whose region is expanded on only half of the field. It explicitly requires at least 50 compatible and at least 50 adverse P draws, with an unresolved result. Thus, the fixture cannot pass merely because all scored draws happen to have the same type.

It then recomputes every one of the 1,000 constructed resample rows through `evaluate_map_continuous`, in row order. For both P and H, it compares the complete type vector, compatible discrepancies, fitted level indices, and the NaN/−1 sentinels used for noncompatible draws. From those results it checks the three counts, result and cause, compatible-label range, and accumulated invalid reasons. This directly tests the level's recording and aggregation against the one-map result, including errors that could preserve an aggregate count while corrupting individual rows. **Sources:** the named test; `instrument/mfa_instrument/f9/evaluator.py::_evaluate_level`, `evaluate_map_continuous`, and `result_from_counts`.

### What could still escape these two additions?

There are identifiable limits, which I do not treat as new blocking findings:

1. **Shared scoring faults.** The one-map API and the level path deliberately share the region calculation and `_evaluate_region`. The expected aggregate result also calls the production `result_from_counts`. A common error in those shared functions could agree in both paths. The independent scalar arithmetic check, integer pins, and existing boundary tests supply complementary evidence; the new mixed test is not a second independent implementation of the scoring mathematics.
2. **Unexercised input branches.** These four layouts do not enumerate every accepted ndarray layout. A hypothetical fault restricted to zero-stride or unaligned storage lies outside these fixtures. Likewise, the mixed test uses TA, where P and H share contours, so it does not independently establish all routing behavior for distinct P/H contour families on TB. I found no such layout-specific conversion in the delivered source: `occupied_region_continuous` reads each `maps[s]` directly in the declared arithmetic order.
3. **Invalid draws.** The mixed test correctly compares invalid reasons and I sentinels but does not require a positive invalid count. The existing declared-stream test requires both valid and invalid draws, and the 50/51 boundary test supplies explicit invalid-draw and state-transition cases.
4. **Extra top-level fields.** `_same_record` compares the expected top-level fields and the complete per-index key sets, but it does not compare the complete top-level key sets. An added layout-specific stray top-level field could therefore escape that helper. No such field is present in the source under review.

These are statements about coverage, not measured escapes from the entire 17-test suite or the 50-mutant campaign. No further test-only repair round is required by this review. **Sources:** the two additions and `_same_record`; existing `test_the_declared_stream_for_the_key_decides_each_draw` and `test_constructed_resamples_at_the_boundary_of_fifty_on_continuous_maps`; evaluator `occupied_region_continuous`, `_evaluate_region`, and `index_families`.

## Q2 — Interpretation 003 draft 2 and the evaluator docstring

**Both clarifications are made correctly. I do not require a docstring change in this round.**

Point 4 now expressly limits the representation-separation guarantee to the validated evaluator entries, `evaluate_level` and `evaluate_level_continuous`, and the validated certifier entries, `sample_geometry` and `continuous_sample_geometry`. It names the one-map and region helpers as unchecked implementation helpers and directs the harness through the level entries. This resolves the ambiguity in draft 1 without changing the implementation boundary.

That description agrees with the source. The continuous evaluator checks exact ndarray type, native float64, shape, finiteness, and bounds and returns the same checked object. The integer entry checks integer counts. The region and one-map helpers do not perform those validations; constructed multiplicities are validated by the level lifecycle. **Sources:** `rulings_draft/F9_INTERPRETATION_003_DRAFT2.md`, Point 4; evaluator `check_counts`, `check_occupancies`, the two level entries, the one-map helpers, and `_evaluate_level`; `instrument/mfa_instrument/f9/certification.py`, the two named sample-geometry entries.

The authority paragraph now says unambiguously that Mike has not accepted this text, that it remains a proposal, and that actual acceptance and its date belong in the placement note. The Consequences section states that the evaluator must not be placed before that acceptance; if Mike declines or changes the record, the docstring changes accordingly and the edit returns to review. It also explicitly distinguishes Q2's future commitments from evidence of completed work.

Under that stated condition, retaining the source's citation to “F9 Interpretation 003” is acceptable: it becomes an accurate final citation when the approved record and the reviewed evaluator are placed under the recorded acceptance. Adding “draft” now would create another source identity and pin changes, without resolving a remaining substantive ambiguity. This review recommends the proposed text; it does not supply Mike's acceptance. **Sources:** draft 2, Authority and Consequences; evaluator module docstring, “THE CONTINUOUS REPRESENTATION”; round-1 review Q8; round-2 response §3.

The reverse diff shows no substantive change to Points 1–3's occupancy substitution, same-sample requirement, or arithmetic policy. The qualification-only scope remains intact. Draft 2 adds no quantization, tolerance, near-threshold discard rule, generator change, or different result table. The inherited phrase “Both placed implementations” must be read with the explicit draft status and future placement condition; it is not evidence that the edited evaluator is already placed. **Sources:** `build_records/f9_m3c_round1_to_round2_interpretation_003.diff`; draft 2, Scope, Points 1–3, and Consequences.

## Q3 — Independent execution of the six pieces and mutation campaign

### Environment and method

| Component | This review's execution environment |
|---|---|
| System | Linux x86_64, kernel 6.18.64, glibc 2.41 |
| Python | 3.12.16 |
| NumPy | 2.3.5 |
| SciPy | 1.17.0 |
| pytest | 9.2.0 |

The runtime initially lacked pytest. I supplied pytest and its dependencies in a task-local directory from an existing installed package cache, leaving the received source and tests unchanged. Execution used `PYTHONDONTWRITEBYTECODE=1` and `PYTEST_DISABLE_PLUGIN_AUTOLOAD=1`; `PYTHONPATH` supplied that dependency directory. These are Linux executions in this environment, not executions on L1's container or the canonical Windows machine.

From the received `flights/mfa_fidelity/instrument` directory, I ran each of the following commands as a separate process, sequentially, exactly following the six selections in response §4:

```bash
python -B -m pytest tests/test_f9_m3c.py -q -p no:cacheprovider -k "not gives_the_records and not margin and not boundary_of_fifty and not clipped_gaussian and not decides_each_draw and not memory_layout and not every_draw"
python -B -m pytest tests/test_f9_m3c.py -q -p no:cacheprovider -k "gives_the_records"
python -B -m pytest tests/test_f9_m3c.py -q -p no:cacheprovider -k "margin"
python -B -m pytest tests/test_f9_m3c.py -q -p no:cacheprovider -k "boundary_of_fifty or clipped_gaussian"
python -B -m pytest tests/test_f9_m3c.py -q -p no:cacheprovider -k "decides_each_draw or memory_layout"
python -B -m pytest tests/test_f9_m3c.py -q -p no:cacheprovider -k "every_draw"
```

### My six completed results

| Piece | Selection scope | My pytest result | Exit code |
|---:|---|---|---:|
| 1 | Remaining ten tests | **10 passed**, 7 deselected in **7.43s** | 0 |
| 2 | Integer record pins | **1 passed**, 16 deselected in **56.05s** | 0 |
| 3 | Continuous/integer margin comparison | **1 passed**, 16 deselected in **49.51s** | 0 |
| 4 | 50/51 boundary and clipped Gaussian | **2 passed**, 15 deselected in **47.32s** | 0 |
| 5 | Declared-stream draws and memory layouts | **2 passed**, 15 deselected in **48.78s** | 0 |
| 6 | All mixed continuous draw records | **1 passed**, 16 deselected in **27.26s** | 0 |

**All 17 tests passed in my execution.** The six selections partition the 17 test functions exactly once: 10 + 1 + 1 + 2 + 2 + 1. Their pytest-reported durations total 236.35 seconds; the elapsed time of the six subprocesses totals 238.926 seconds. These totals describe six completed processes, not a separately performed single-process full-module run. Every piece completed without a timeout, collection error, test failure, or skip.

The six integer regression records were therefore exercised in group 2; the continuous/integer margin comparison in group 3; the explicit invalid-draw boundary and Gaussian sample in group 4; the declared-stream and layout checks in group 5; and the complete mixed draw-record check in group 6. Group 1 completed the remaining ten checks, including declarations, arithmetic, refusals, shared lifecycle, states, and unchanged-module identities. The supplied test file's 15 older test-function bodies are byte-unchanged by the added block, as also verified during the reconstruction work.

### My mutation execution

I independently executed the **entire supplied 50-mutation campaign** in an isolated copy of the instrument, using the unmodified `build_records/f9_m3c_mutation_check.py` (SHA-256 `542c6192be3f7f7fdacc831827d9d11c5fa8b021a2ddd528b9d2ee639d09458a`). A logging wrapper executed it through `runpy.run_path`, supplied the copy as its instrument argument, and captured each subprocess's stdout, stderr, return code, and duration without changing its arguments or results. The received packet was never the mutation target.

The supplied script ran this command once per mutation, with its own declared selection:

```bash
python -B -m pytest tests/test_f9_m3c.py -q -x -p no:cacheprovider -k "<supplied selection>"
```

**Observed result: 50 attempted, 50 caught, 0 survivors, 0 collection/import errors, and no timeouts.** The campaign completed with runner exit code 0 in **431.739 seconds**. All 50 pytest subprocesses returned 1 for actual test failures. I inspected their captured failure tracebacks: 49 were `AssertionError`; one was the expected `KeyError` when mutation 42 removed the continuous record's required `representation` field. That missing-field failure occurred inside the test, not during collection or import. Campaign stderr was empty.

The six additions were individually caught as follows; these timings and failures are from this review's execution:

| Mutation | Added fault | Selection | My pytest result | Discriminating assertion |
|---:|---|---|---|---|
| 20 | Non-C-contiguous sample rounded to thousandths | `memory_layout` | 1 failed, 16 deselected in 6.81s | Zero-cell stripe witness |
| 21 | Non-C-contiguous sample copied through float32 | `memory_layout` | 1 failed, 16 deselected in 6.79s | Scalar-oracle equality of the smoothed array |
| 22 | Adverse draw recorded as compatible | `every_draw` | 1 failed, 16 deselected in 27.06s | Complete draw-type vector |
| 23 | Compatible fitted level recorded one too high | `every_draw` | 1 failed, 16 deselected in 26.79s | Complete fitted-index vector |
| 24 | Compatible discrepancy omitted | `every_draw` | 1 failed, 16 deselected in 27.22s | Complete discrepancy vector |
| 25 | Label range includes every draw's level | `every_draw` | 1 failed, 16 deselected in 27.76s | Compatible-only label range |

All six new-mutant failures were `AssertionError`. Together with the passing baseline tests, these results establish that the new checks detect the particular faults they were added to detect. The campaign is evidence for these 50 source substitutions, not a completeness claim over arbitrary errors.

The script restored its isolated evaluator at completion. I rehashed that restored file and the received evaluator: both equal `b85bc135ec2455a0b3620b240832cfe7488403584e36d6266bbdba4ef62d1720`. I also rechecked all 128 received payload digests after the execution work; all still match their manifest entries.

### Evidence not represented as my execution

I did not rerun the ten-file, 369-test combined suite. The `369 passed in 1798.66s` result in `build_records/f9_m1_to_q1_with_m3c_r2_container_2026-12-01.txt` remains L1's supplied evidence. I also did not execute on the canonical Windows machine. Neither the six Linux processes nor the mutation campaign removes the already stated canonical regression gate before placement. The original round-1 review's incomplete full-module attempt is not counted as a completed run here; the six new executions above are the completed evidence requested for this round.

## Q4 — Three inverse reconstructions and seven unchanged identities

### Reverse application of the three round-1-to-round-2 diffs

**I reconstructed all three round-1 files from this packet's round-2 bytes by applying the supplied diffs in reverse.** I copied each target to a separate reconstruction directory and used `patch` with `--reverse --batch --fuzz=0`, then hashed the reconstructed raw bytes. All three commands exited 0. None reported fuzz or an offset, and each computed digest equals the expected round-1 identity in response §1.

| Reconstructed round-1 file | Computed SHA-256 | Result |
|---|---|---|
| `test_f9_m3c.py` | `a1ca36e4f286e3fa37682aa44facdeb6a37b7684f119b2527e3e10ac5ed5cdc6` | MATCH; reverse patch exit 0 |
| `f9_m3c_mutation_check.py` | `bfed6f7b9eee2172ee9e5711c4412b2579c7c12f2acfe539c4d0538b86d0e48f` | MATCH; reverse patch exit 0 |
| `F9_INTERPRETATION_003_DRAFT1.md` | `2d1125145a88ab207a9d2a5afbaedbd393f2880e869385165260686859e0ba04` | MATCH; reverse patch exit 0 |

The diffs applied were, respectively, `build_records/f9_m3c_round1_to_round2_test.diff`, `build_records/f9_m3c_round1_to_round2_mutation_check.diff`, and `build_records/f9_m3c_round1_to_round2_interpretation_003.diff`. The test reconstruction removes the single added block containing `continuous_arith` and the two new tests. The mutation reconstruction removes the six new entries. The interpretation reconstruction restores draft 1. I checked the 15 pre-existing test functions against the reconstructed file: all 15 function bodies remain identical.

### Evaluator and six pinned tests

**Confirmed by raw-byte SHA-256 comparison:** `evaluator.py` and the six pinned test files have the same identities recorded for round 1 in the retained round-1 packet §2. The comparison is to that packet's **“This packet”** column, not its older pre-edit **“Placed at the pin”** column.

| File under `instrument/` | Computed SHA-256, equal to the recorded round-1 identity |
|---|---|
| `mfa_instrument/f9/evaluator.py` | `b85bc135ec2455a0b3620b240832cfe7488403584e36d6266bbdba4ef62d1720` |
| `tests/test_f9_m4.py` | `bbe7033dd6c72e0ce8cc8b35fddd0e32ed71880e405428d67c6b9cd61028d30d` |
| `tests/test_f9_m5.py` | `b19fbd1225fd34862a616cb7c7cd979e15a1a6bba65c08c41aafa8ff1d28ce88` |
| `tests/test_f9_m6.py` | `28c26bd6ba1673f09f7d48a1e9f6eae5e6efd95b08047e539350c5eb51a7c1d4` |
| `tests/test_f9_m6b.py` | `f0c4533a319774e1df235557acae78b0827ed9cf23571d32c78594ee37e8776f` |
| `tests/test_f9_m6c.py` | `fc6ce082fa9afa0feb68b33bae211d39d5476a055466a36ff37b9531b195e5f3` |
| `tests/test_f9_q1.py` | `7dd41059882f236fd2aa2269f34c5960acf03c21d4631da6f170b739c5825d11` |

I also directly checked the raw bytes of the sixteen other F9 modules against the `PLACED` table in `test_f9_m3c.py`; all sixteen match. This supplements group 1's LF-normalizing identity check. The frozen contract's raw digest remains `60cf50fc8936abef7f92ef20ad3ab7f6d12e6e1dbdbd2d8f963058c09e73d168`.

The historical comparison is grounded in the supplied round-1 identity table, the received round-1 review, and the successful inverse reconstructions. I did not fetch the remote Git tree or independently reacquire the original round-1 archive in this execution. Thus, these are confirmations against the recorded historical identities, not a new claim of independent remote-repository provenance.

## Q5 — Other findings, evidence identity, and remaining gates

### Pin-log headers explain the retained historical citations

The retained round-1 packet §6 cites older full-file hashes for the before/after integer-pin logs. The round-2 response says those records were made again against the round-2 test file and that their six record digests and row hash agree. I checked the received logs and resolved the apparent discrepancy exactly.

Each received log identifies `test_f9_m3c.py` by its round-2 digest in its header. Replacing only that one header identity with the reconstructed round-1 test digest produces precisely the older full-log hash cited in the retained packet:

| Log | Received full-file SHA-256 | SHA-256 after restoring only the round-1 test identity in its header |
|---|---|---|
| `f9_m3c_pin_integer_records_before_2026-12-01.txt` | `84659501f816d35912144964966462ded78802af213582e98b51d7118de5cbcb` | `45e1c59cf037360d7bb8a215a077e72d9e97e0c6ce9fee0181b919fbe1f30a1e` |
| `f9_m3c_pin_integer_records_after_2026-12-01.txt` | `8996b150c2a562a5cbbab2815e63d5e4af04d6bba581ac2dd3d1f739a1f2b8fa` | `d2350084bbd3d83e31520b6883033bc1073c523e3b18a32178a020b1f67f2609` |

The row hash and six record lines are unchanged by that substitution. The received before/after logs also carry identical row-hash and six-record bodies, while identifying their respective placed and edited evaluators. “Unchanged in content” should therefore be read as unchanged regression-record content, not unchanged full log bytes. Use the current manifest hashes when citing the received logs. This is a resolved traceability distinction, not an evaluator defect or a reason for another repair round. **Sources:** round-2 response §5; retained round-1 packet §6; the two `f9_m3c_pin_integer_records_*_2026-12-01.txt` files; the header-only reconstruction just described.

### Existing conditions remain in force

The following are carried forward from the packet and round-1 disposition:

1. Complete the canonical-machine regression before placement.
2. Obtain Mike's acceptance of the actual Interpretation 003 text, and record that acceptance and date in the placement note.
3. Pin the actual evaluator and test bytes being placed. Neither the integer declaration digest nor the continuous declaration digest substitutes for a source-file identity.
4. When Q2 is built, review its generators, the same-sample handoff to certification and evaluation, continuous provenance, and near-threshold reporting, with row 25 separately identified as already required.
5. Keep the sample stable and owned by the harness between certification and evaluation. The same-object boundary does not guarantee protection from intentional or concurrent mutation.

These are existing placement and integration conditions, not new blocking findings against this round. No run of the rule, probe-output analysis, scored flight, or qualification is authorized by this review. **Sources:** round-2 response §§5–6; round-1 review Q2, Q5, Q8, and Q11; draft 2, Authority and Consequences; `build_records/F9_Q1_REPAIR_CHARGE_ROUND2_2026-11-30.md`, §6.

## Independent execution record identities

For auditability, these are the computed SHA-256 identities of my captured six-process outputs. The results themselves are reported in Q3; these are new review logs, not files claimed to be present in L1's archive.

| Independent output | Computed SHA-256 |
|---|---|
| Six-piece execution, group 1 | `26ad01f20c480f2ed94dc4a255331de3c09efeab447365be2fec4a8089608949` |
| Six-piece execution, group 2 | `ad2e0eb388d87ca1d0234dfa19660290f559798f70afa586b28dbf43ff56ac1a` |
| Six-piece execution, group 3 | `6c14483cdcce4400ab7b7bf8a22406d55df40b8a4826ff1f75b14f55a06a6da5` |
| Six-piece execution, group 4 | `e757cea45e9092beeacf08b996dd44a5567ba3c128bbb72934ca76d1554b9f89` |
| Six-piece execution, group 5 | `bd6029fe7ec5e908e432dd662cebf02e0bcda4f3ed330ae56712d82400840cd4` |
| Six-piece execution, group 6 | `2cb89a30614d5b0e23291b6a43f74dc18a7f9fc3c398947f3ffced0860f89152` |

The complete independently captured mutation summary has SHA-256 `1ac1a11cc5908e4e178d532e12a79fb9cf43f45047c1553f28743e3560b6456f`. The corresponding 50-command return-code/timing ledger has SHA-256 `692ff54589cd0a92cf43d0d58b3c007c6be48b31b7f42445218289decc35c249`.

FINAL VERDICT: SOUND
