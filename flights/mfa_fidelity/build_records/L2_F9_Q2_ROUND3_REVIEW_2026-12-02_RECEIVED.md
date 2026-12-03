# L2 — Flight 9 qualification, module Q2, round 3 review

Date: 2026-12-02  
Register: module build review; tests-only follow-up to round 2. This is not a run authorization.

## 1. Receipt and review basis

Archive: f9_q2_build_round3_L2.zip

Archive SHA-256, independently computed:

    f5b5532914680ec86b62deaa39568fef0611de9a55f8c76014effb9a8280d73f

MANIFEST.txt SHA-256, independently computed:

    72cab5cbe746082dd5365d6dd6de8f6f30bfacf87dd352a7c4db3c09eb6833d3

The archive contains 118 payload files plus MANIFEST.txt, 119 files total. All 118 payload digests match the manifest; both supplied top-level digests match. There are no missing, extra, duplicate or unsafe archive paths, and ZIP CRC verification passes. The separately attached response document is byte-identical to its archived counterpart. The complete per-file receipt was returned before execution was authorized.

The starting document is flights/mfa_fidelity/build_records/L1_TO_L2_F9_Q2_ROUND3_RESPONSE_2026-12-02.md, SHA-256:

    acbae0d240d89ff2f5dc194c680c7751c8454014ed13740937ea30e06144ced1

The included round-2 return, build_records/L2_F9_Q2_ROUND2_REVIEW_2026-12-02_RECEIVED.md, is byte-identical to the review I delivered, with SHA-256:

    3bfd9fc8944a93a4c40b2f51270c761889fd09b15332444f6f55e477ad342ab9

I compared against the actual round-2 archive, whose SHA-256 was independently reconfirmed:

    cd947ee0072eef1d8ae4e77ae79f5c311c482aed99eba6e9205dcdd224a91a53

All source references below are relative to flights/mfa_fidelity/. “Tests” means instrument/tests/test_f9_q2.py. Line numbers refer to the round-3 archive.

## 2. Disposition and answers

C1 is met and closed. The additions provide the inside-tolerance positive checks, outside-tolerance negative checks, stale-identity checks, and mutation discrimination recommended in round 2. The exact 1e-6 mutant that survived round 2 now fails the intended new assertion.

The changes preserve the previous tests and mutation checks. All 57 runtime Python source files are byte-identical to round 2. Both inverse-diff reconstructions reproduce the actual round-2 bytes. My complete Q2 execution passed all 26 tests, and all five newly added mutations were independently caught by the focused record test.

| Question | Answer |
|---|---|
| Q1 — Is C1 met, and does the campaign include the original surviving mutant? | Yes. Both signs are checked inside and outside the tolerance, stale identities are refused, and the original mutant plus the four additional variants are caught. |
| Q2 — Are calibration.py and generators.py unchanged, and were the two round-2 files reconstructed? | Yes. Direct archive comparison establishes byte identity; both reverse patches recover the expected hashes and exact round-2 file bytes. |
| Q3 — Did the changes weaken or remove earlier checks? | No. All prior executable test statements and all 124 prior mutation entries remain unchanged and in their original order. |
| Q4 — Anything else? | No new blocking finding. The existing canonical-machine, record-provenance and Q3/Q4 integration obligations remain in force. |

The round-2 closure of D1 and D2 stands. This round closes its specific nonblocking C1 recommendation; it does not establish that every imaginable implementation fault is detectable.

## 3. Q1 — The added tolerance tests

### What is now exercised

The new block is at tests lines 271–276, inside test_a_calibration_record_is_its_identity_and_a_pool_element_is_integer_counts. The helper at lines 261–262 makes a fresh dictionary, applies the changed field and recomputes record_sha256. Line 272 establishes the intended usable pool with rho1 = 0.6 and the corresponding correlation length.

The complete test execution confirms the following assertions:

| Multiplier applied to ell_c | With identity recomputed | With original identity retained |
|---|---|---|
| 1 + 5e-13 | Accepted | Refused |
| 1 − 5e-13 | Accepted | Refused |
| 1 + 2e-12 | Refused | Refused |
| 1 − 2e-12 | Refused | Refused |
| 1 + 5e-7 | Refused | Refused |
| 1 − 5e-7 | Refused | Refused |

The positive cases matter: they reject an implementation that replaces the tolerance with exact equality or an unjustifiably tighter tolerance. The outside cases reject the relaxed tolerances demonstrated in this review. Testing both signs avoids checking only one direction of a perturbation.

Line 275 also asserts that the changed ell_c differs from the original float. Thus the accepted cases cannot pass merely because their multiplications rounded back to the starting value. The factors near half and twice the declared tolerance provide comfortable margins from the decision boundary. They do not depend on reproducing a particular logarithm bit pattern across platforms: the test derives the baseline record on the executing platform.

The six stale-identity cases at line 276 preserve the distinction established in round 2. Numerical agreement inside the tolerance does not permit a changed record to retain its old digest. In particular, the two inside-tolerance examples are accepted after recomputing the identity and refused with the original identity; this directly separates the two guards.

The implementation remains at instrument/mfa_instrument/f9/calibration.py lines 220 and 234: the content identity is checked, and ell_c is compared with −1/log(rho1) using rel_tol=1e-12 and abs_tol=0.0.

### Scope of the word “pinned”

The response's “pinned from both sides” wording is adequate as a description of the requested regression coverage. These finite examples test behavior on either side of the declared tolerance and distinguish the named faults. They do not uniquely determine every decimal digit of a tolerance from black-box behavior or prove that every conceivable replacement tolerance would fail.

The exact 1e-12 value is established by the unchanged source. The new tests provide the concrete discrimination requested in C1. No further arbitrary tolerance sweep is necessary to close that recommendation.

### Independent execution of the five added mutations

I statically extracted the five new tuples at build_records/f9_q2_mutation_check.py lines 67–71. I applied each exact replacement to a separate instrument copy, with each original fragment verified to occur once. I did not execute the full campaign script.

For the unchanged focused baseline and each mutated copy, I used:

    python -B -m pytest tests/test_f9_q2.py -k is_its_identity -v -p no:cacheprovider --tb=short

The unchanged focused baseline returned exit code 0:

    1 passed, 25 deselected in 0.63s

Every mutant returned exit code 1, with one failed test and 25 deselected tests. In every case, the failure was an AssertionError at the new assertion, tests line 275. These were the intended behavioral failures; there were no collection, import, fixture or other infrastructure errors.

| Campaign entry | Mutation | First failing factor and incorrect behavior | Pytest result |
|---:|---|---|---|
| 45 | Relative tolerance 1e-6, the round-2 mutant | 1 + 2e-12 is incorrectly accepted | 1 failed, 25 deselected in 0.72s |
| 46 | Relative tolerance 1e-11 | 1 + 2e-12 is incorrectly accepted | 1 failed, 25 deselected in 0.54s |
| 47 | Relative tolerance 1e-13 | 1 + 5e-13 is incorrectly refused | 1 failed, 25 deselected in 0.49s |
| 48 | Strict equality | 1 + 5e-13 is incorrectly refused | 1 failed, 25 deselected in 0.60s |
| 49 | Absolute tolerance 1e-9, relative tolerance zero | 1 + 2e-12 is incorrectly accepted | 1 failed, 25 deselected in 0.50s |

The 1e-6 mutated calibration source has SHA-256:

    3af5980444ad1f42ef5373d042f49efea04913c41a40cfd11b6483b8dd0dbc74

That is the exact mutant identity established in the round-2 review. It survived the complete round-2 Q2 test file; the new round-3 assertion now detects it. This directly resolves the demonstrated C1 gap.

Each isolated source copy was restored after the mutation. The original packet was not modified by the mutation checks.

## 4. Q2 — Source identity and reverse reconstruction

### Direct comparison of runtime source

I compared every Python file beneath instrument/mfa_instrument/ directly between the actual round-2 and round-3 archives. There are 57 runtime source files in each archive. All 57 are byte-for-byte identical; none were added or removed.

The two requested identities are:

| Runtime source | Common raw SHA-256 in rounds 2 and 3 | Result |
|---|---|---|
| instrument/mfa_instrument/f9/calibration.py | c3a1d169bb2b1333c083699cf331dbd2a4fad5d033b96a359b54c75999fbaaff | Byte-identical |
| instrument/mfa_instrument/f9/generators.py | da99edab9dafc66df8d8e68a28433333a4bd84004f738b55dbc4c93030e949ca | Byte-identical |

I also independently called both declaration verifiers in the round-3 packet. They returned the unchanged identities:

| Declaration | Recomputed SHA-256 |
|---|---|
| Calibration | f7d416d65077fd09bef90f448e76e89b31bc0acfe6d1304656ef6ac6acaca5c9 |
| Generator | 4ff30fd60394e9a21e44332a9a722731dba379c4b2b7cb5d3a2824c6ea37dccf |

Across all shared archive members, only the Q2 test, the mutation-check script and MANIFEST.txt changed. Seven response, evidence, review or diff files were added, and no prior member was removed. This supports the stated tests-only scope.

The direct source comparison is between the actual submitted archives. It does not independently retrieve the remote Git objects at repository pin 3c4328183eca1ae8e01e011b977c6355b7d09213.

### Actual inverse-diff reconstruction

I copied the two round-3 files outside the packet and actually applied the supplied diffs in reverse, using:

    patch -R --fuzz=0 --batch <copy-of-round3-file> --input <supplied-diff>

Both patch commands returned exit code 0. Neither reported an offset, fuzz, rejected hunk or stderr. I then hashed the reconstructed files and compared their complete bytes with the corresponding members of the actual round-2 archive.

| Reconstructed file | Supplied diff in build_records/ | Hunks reversed | Computed round-2 SHA-256 | Result |
|---|---|---:|---|---|
| instrument/tests/test_f9_q2.py | f9_q2_round2_to_round3_test.diff | 2 | a2a548bb61204c93ff122e2b455d98f108132d772a3106ca9e98031ec9444c92 | Expected hash and actual round-2 bytes both match |
| build_records/f9_q2_mutation_check.py | f9_q2_round2_to_round3_mutation_check.diff | 1 | 263c89b1022def3090b84c999eb9c67cc46ee3d913be78210b287c26174d26a6 | Expected hash and actual round-2 bytes both match |

The starting round-3 identities were independently checked:

| File | Computed round-3 SHA-256 |
|---|---|
| instrument/tests/test_f9_q2.py | 2c8d6e3e336ace548145708be03f991a1f51f10871dd9fe624944fb6a1734706 |
| build_records/f9_q2_mutation_check.py | 461638848f660ea2a0fd8df9cade05ecfca737e5c4e095a20b04f8663c4c0126 |

These are completed reconstructions, not merely agreement with hash strings printed in the response.

## 5. Q3 — Preservation of prior tests and mutation checks

The test diff has two changes: the corrected comment at line 110 and the added block at lines 271–276. No old assertion, fixture, input or helper is removed.

I compared the parsed ASTs of the complete test files, ignoring source-location attributes. The only two added executable statements are the fixture assertion at line 272 and the six-case loop at lines 273–276. Removing exactly those two statements makes the entire round-3 test AST equal to the reconstructed round-2 AST.

The older statements therefore remain unchanged and in their original order. The changed function has 34 top-level statements instead of 32. Both versions contain 26 test functions; the AST contains 234 assert nodes instead of 231. Keeping 26 collected tests is consistent with adding assertions inside an existing test.

The new helper calls copy the dictionary and change only the scalar ell_c. They do not alter the original pooled fixture or its shared lists before the older checks continue.

The corrected bin-oracle comment now describes a separate count of represented edges, each constructed from rational k/50. That resolves the wording concern from round 2 and does not change executable behavior.

For the mutation script, all 124 round-2 mutation entries remain unchanged and in their original order. Exactly five entries were added. Removing those five makes the entire script AST equal to round 2, so the campaign's execution and restoration machinery is unchanged as well.

Together with the successful complete Q2 run, this establishes that the round-3 changes add the intended checks without weakening prior executable test coverage.

## 6. Independent execution and supplied evidence

### Complete Q2 test file — my execution

From the extracted round-3 instrument directory, I executed:

    python -B -m pytest tests/test_f9_q2.py -v -p no:cacheprovider

Environment:

| Component or setting | Value |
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

The existing separate review dependency directory supplied pytest through PYTHONPATH, alongside the selected instrument directory.

Exact pytest result:

    ======================== 26 passed in 98.04s (0:01:38) =========================

The process returned exit code 0; measured subprocess wall time was 98.486 seconds. All 26 collected tests ran, with no skips or deselections. The subprocess had a 185-second limit and completed within the stated approximately 200-second command budget.

The focused baseline and five selected mutation executions in §3 were additional review executions. Their wall times were, respectively, 0.982, 1.018, 0.827, 0.813, 0.945 and 0.787 seconds.

### L1 evidence inspected

| Supplied evidence | Result recorded by L1 | Verification performed here |
|---|---|---|
| build_records/f9_q2_r3_module_container_2026-12-02.txt | 26 passed in 60.40s | Read and digest-verified; complete Q2 independently executed above |
| build_records/f9_m1_to_q2_r3_container_2026-12-02.txt | 395 passed in 1798.55s | Read and digest-verified; eleven-file suite not rerun |
| build_records/f9_q2_r3_mutation_check_2026-12-02.txt | 129 of 129 mutations caught | Read and digest-verified; the five additions independently executed |

The supplied mutation log has 129 CAUGHT entries, no ERROR or MISSED entries, and records restoration of the submitted calibration and generator hashes. My own execution establishes detection of the five added mutations; it does not reproduce all 129 campaign runs.

The eleven-file suite was not run, as requested. No probe, calibration census, canonical census, design ensemble or held-out ensemble was run or used. The tests and focused checks used synthetic fixtures.

## 7. Q4 — Remaining scope and placement obligations

The additions introduce no new numerical implementation or source declaration. The accepted representable-edge convention, record-integrity checks, and distinction between integrity and authentication remain exactly as reviewed in round 2.

The response properly carries forward the guard's disclosed limits. This round does not add raw-type identity, full physical-realizability checking, or exception normalization, and it makes no claim to do so. Those earlier scope observations do not become new defects merely because this packet addresses C1.

The historical build declaration and round-1 packet still describe the superseded micro-unit rule. The placement note should identify the round-2 declaration digests and current representable-edge rule as operative, as the round-3 response commits to doing.

The existing obligations remain:

- The canonical-machine run gates placement. The Linux executions reported here do not discharge the named Windows/Python 3.14.4 platform check.
- The census job and runner must establish the complete declared pool and the actual provenance of the admitted calibration record, and refuse synthetic records and test masters in jobs of record.
- Q4 must establish comparison-bundle identity, allocate candidate indices and stage masters as declared, generate each sample once, preserve it through the certifier/evaluator handoff, and report near-theta counts for every candidate, including discards.
- Q3/Q4 must demonstrate the actual strip and constant-index families with the required precedence through the continuous evaluator, without borrowed terrain labels.
- Certified truth, acceptance, budgets and qualification outcomes remain the responsibility of the later modules and runs.

C1 is closed. No further repair is required for this tests-only packet on the evidence examined here. The existing placement and integration gates remain unchanged.

FINAL VERDICT: SOUND