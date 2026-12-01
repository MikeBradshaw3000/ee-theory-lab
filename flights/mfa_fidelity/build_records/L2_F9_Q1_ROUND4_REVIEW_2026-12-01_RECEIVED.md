# L2 — Flight 9 qualification, Q1 build review, round 4

**Date:** 2026-12-01  
**Reviewer:** L2  
**Decision authority:** Mike  
**Disposition:** SOUND for this Q1 module-build repair. The platform-dependent test expectation is corrected, the Linux refusals are preserved, and no additional blocking defect was found.

**Reviewed archive:** `f9_q1_build_round4_L2.zip`  
**Archive SHA-256:** `5670674a3f1dbb0c72b7234c2de3f57a559b6675b145deef271a29849302e942`

## 1. Scope and evidence boundary

This review answers Q1–Q5 in the round-4 response after Mike accepted the receipt and instructed L2 to execute. Its subject is the repair to `test_continuous_refuses_input_that_is_not_float64`, following the failed canonical-machine attempt on the round-3 bytes. The accepted findings and numerical policy from the earlier rounds remain in force. The ordinary canonical-machine run still gates placement; this disposition does not supply that run or authorize a qualification experiment. [P, §§1–5; H, §§1 and 6; R3, §7.3.]

The archive digest was recomputed before extraction. All **112 payload files** matched `MANIFEST.txt`, with **113 files** including the manifest. The manifest's own SHA-256 is `15d9de3ee6f63e9aa936e8270943a5d0d3282d622d400ab9210b5f7c0806a71a`. All 112 payload digests were checked again after execution and remained unchanged. The separately attached response is byte-identical to its archive member. Tests and mutations used separate working copies; the submitted packet was preserved.

The frozen contract retains SHA-256 `60cf50fc8936abef7f92ef20ad3ab7f6d12e6e1dbdbd2d8f963058c09e73d168`. The supplied round-3 review retains SHA-256 `4196b0ae93f14bb218b318dd5eeef3e46688616e52e66b9dbc59cc1dc74e0930`. That received review supplies the prior identities used below. The original round-3 ZIP is not present in this review's workspace, and no independent attestation to the remote repository pin is made.

Bracketed source keys identify the packet documents and source files listed in §7. Source line numbers refer to the submitted round-4 bytes. “L2 execution” denotes work performed for this review, distinguished from L1's supplied logs and the pasted canonical transcript.

## 2. Q1 — The diagnosis is correct

**Yes, for the challenged input-classification behavior.** The certifier correctly accepts a valid plain float64 sample and refuses an otherwise valid sample whose actual dtype differs from float64. The old test incorrectly assumed that constructing an array through the name `np.longdouble` always produces the latter case.

The unchanged entry begins with:

```python
if type(maps) is not np.ndarray or maps.dtype != np.float64:
    raise F9CertificationError(...)
```

It then requires shape `(40, 100, 100)`, finite values, and values in `[0, 1]`. Admission depends on the resulting array, including its actual dtype, rather than the spelling used to construct it. A plain float64 array filled with `0.3` meets every condition. Accepting that array implements the declared continuous-sample interface. [K, lines 92–108 and 373–388; H, §2.2.]

The canonical transcript identifies the old dtype-refusal test as the sole failure and displays its unrefused input as a `(40, 100, 100)` array containing `0.3`, with `dtype=float64`. The transcript therefore supports L1's diagnosis: the test demanded refusal for an in-domain sample. It does not show a certifier accepting an out-of-domain extended dtype. [W, lines 57–74.]

NumPy's official documentation explains that `np.longdouble` exposes the compiler's C `long double`; standard Windows/MSVC builds use the same 64-bit representation as `double`, while common x86 builds provide additional precision. Consequently, the name alone is not a portable non-float64 test. The documentation also distinguishes extended precision from the padding behind names such as `float128`; that name is not evidence of IEEE quadruple precision. [N.]

The result is independently reproducible without changing the certifier. I executed the **actual inverse-reconstructed round-3 test function** and the submitted round-4 function, first with this Linux environment's native `longdouble`, then with `np.longdouble` temporarily bound to `np.float64`:

| Execution condition | Reconstructed round-3 test | Submitted round-4 test |
|---|---|---|
| Native Linux dtype differs from float64 | Passed | Passed |
| Float64 alias stand-in | Failed with the expected `AssertionError` | Passed |

The binding was restored afterward. The supplied branch-check script also passed both round-4 branches and reported `refused = False` for the old expectation under the stand-in. These are **Linux executions exercising both branches**, not Windows executions. They isolate the test expectation responsible for the reported canonical failure. [B; L2 comparative execution.]

## 3. Q2 — The revised test is correct and preserves the Linux refusals

**Yes. No refusal asserted by the round-3 test on the reviewed Linux environment is lost.** The former unconditional `longdouble` case is retained as an explicit refusal when its dtype differs from float64. The replacement `float16` entry adds another unconditional non-float64 floating case. [D; T, lines 584–597.]

| Input or check | Round-4 requirement | Assessment |
|---|---|---|
| `ok.astype(np.float32)` | Refuse | Existing assertion retained |
| `ok.astype(np.float16)` | Refuse | Added coverage; correct shape and valid values isolate dtype enforcement |
| `ok.astype(np.longdouble)` with dtype different from float64 | Refuse | Preserves the old Linux refusal |
| `ok.astype(np.longdouble)` with dtype equal to float64 | Accept and return the complete plain-sample record | Corrects the canonical-machine expectation |
| `ok.astype(np.double)` | Accept and return the complete plain-sample record | Adds a positive control for the supported builds |
| Integer, boolean, complex, object, list, `None`, string, and `IntegerMap` inputs | Refuse | Existing cases retained |
| The same integer counts through `sample_geometry` | Return 4,200 region cells | Existing integer-path assertion retained |

The conditional asks `wide.dtype == np.float64`. It does not select behavior by operating-system name, scalar class identity, or storage size. This is the appropriate distinction for the declared interface and also accommodates a compiler/build combination whose `longdouble` differs from the usual operating-system shorthand. [T, lines 590–596; K, lines 378–383.]

The acceptance assertions test successful return as well as equality: an exception would fail the test before equality is evaluated. Equality covers every field in the geometry record. On this environment the ordinary float64 sample returns 10,000 region cells, zero complement cells, zero bonds, and zero near-θ cells. Native `float16`, `float32`, and the distinct `longdouble` are refused; native `float64` and `double` are accepted. [L2 direct dtype probes.]

I also tested the two unconditional floating refusals separately against the mutation that removes only `maps.dtype != np.float64` from the entry guard. Both the float32 sample and the float16 sample are refused by the submitted source and accepted by that mutant. Each assertion therefore independently detects this relaxed-dtype behavior. This separate probe matters because the aggregate mutation test can fail on an earlier integer case before reaching either floating case. [M, line 67; L2 individual discrimination probes.]

The repaired test does not relax the subclass, shape, finiteness, range, seed-count, spatial-averaging, or accumulation requirements. Their tests and the source implementing them are unchanged. No skip, tolerance, dtype coercion in the certifier, or platform exemption was introduced. [K, lines 373–388; T, lines 436–581 and 600–677; inverse comparison in §4.]

## 4. Q3 — Inverse reconstruction and unchanged identities confirmed

### 4.1 The round-3 test was reconstructed from the round-4 bytes

**I applied `f9_q1_round3_to_round4_test.diff` in reverse to a separate byte copy of the submitted round-4 `test_f9_q1.py`.** The actual operation used GNU `patch` with `--reverse --batch --fuzz=0`, the copied file as its target, and the supplied diff through `--input`. It exited successfully with no offset, fuzz, or rejected hunk.

In relative-path form, the operation was:

```text
patch --reverse --batch --fuzz=0 test_f9_q1_round3_reconstructed.py --input f9_q1_round3_to_round4_test.diff
```

The supplied diff's SHA-256 is `5bfa955d6b76cc5c484ec7b6e159edc33fec71e4ac4cd27eea926ce9f4c6fd85`.

| Test-file identity | Computed SHA-256 | Verification |
|---|---|---|
| Submitted round 4 | `1343c532bb699b89302b326ef23677bd56bb16346e74f1a1d61d874a556cecf6` | Matches P §2 and the manifest |
| Inverse-reconstructed round 3 | `a2d2f2bfa0e94e854cd5c0f9feb505d9b79fe7d26cff6189461f17ecb2306fc5` | Matches P §2 and R3 §6.1 |
| Forward-patched round trip | `1343c532bb699b89302b326ef23677bd56bb16346e74f1a1d61d874a556cecf6` | Byte-for-byte identical to submitted round 4 |

The forward check applied the same diff with `--forward --batch --fuzz=0` to a copy of the reconstructed round-3 file. It also completed without an offset, fuzz, or rejected hunk. The reconstruction was an executed inverse patch, not an inference from the claimed prior digest. [D; R3, §6.1; L2 reconstruction and byte comparisons.]

### 4.2 The other three artifacts retain their reviewed round-3 identities

Each submitted digest below matches the corresponding round-3 identity independently recorded in the received round-3 review's §6.1:

| File, relative to `flights/mfa_fidelity/` | Computed round-4 SHA-256 | Comparison with reviewed round 3 |
|---|---|---|
| `instrument/mfa_instrument/f9/certification.py` | `6a09ccb4cf80391740198dc371537186f3d0289c90bd35338099164c552843a4` | Identical identity |
| `build_records/f9_q1_mutation_check.py` | `d5a4ea00cdb13978488fe9f85ced73241fa8176a82383b7ab7c75a102c59e327` | Identical identity |
| `build_records/F9_Q2_INTEGRATION_DECLARATION_2026-11-30.md` | `e242a81d7b4fea68d46b9e495ed869f52ca7c95f839c7ddede915b64abf2c9e7` | Identical identity |

The certification declaration remains `a46333aa7e08e2f226a01c128892c55100992fd6e15348af6fb4825955e77825`; its verifier passed in the complete Q1 test run. [K, lines 150–187; T, lines 62–79; L2 execution.]

Both test-file versions contain **36 test functions**, with identical names. The only changed definition is `test_continuous_refuses_input_that_is_not_float64`. The other **35 tests are byte-for-byte unchanged**. Removing that one function from each version leaves byte-for-byte identical remainder files, establishing that no helper, import, or other line outside the function changed. The one-hunk diff replaces the unconditional `longdouble` tuple entry with `float16` and adds the conditional `longdouble` and positive `double` checks with their comments. [D; L2 AST inventory and byte comparison.]

This confirms identity against the prior review's verified recorded digests. It is not presented as a fresh side-by-side comparison with the unavailable original round-3 archive.

## 5. Q4 — No additional demonstrated canonical-platform defect found

I inspected the complete **417-line certifier** and **736-line test file**, including their numerical operations, input types, filesystem checks, and the supplied canonical failure evidence. I found no other concrete Linux/Windows failure of the kind repaired here.

- **Numeric types and arithmetic.** The source's substantial integer calculations use explicit `np.int64`, with the integer-map bound checked before scaled arithmetic. The continuous path accumulates into an explicit float64 array in the declared seed order; its spatial sum uses the declared order of nine shifts. There is no remaining unguarded extended-type refusal elsewhere in the Q1 test. [K, lines 215–235, 259–291, and 373–398; T.]
- **Filesystem behavior.** Test paths use `os.path`; source text is read as UTF-8. The placed-file identity check reads bytes and normalizes CRLF to LF before comparing its expressly declared LF identities. The changed test introduces no new filesystem assumption. The archive receipt and inverse reconstruction separately use the actual submitted bytes. [T, lines 23–24, 72–79, and 698–736.]
- **Evidence from the canonical machine.** The pasted failed run records the other 35 Q1 tests as passing, including the computed-float tie, masked-array refusals, fixed-point conversion detector, memory-layout checks, exhaustive count-triple test, and placed-file checks. Those passes support the present assessment on the actual machine, while the overall failed run remains insufficient to clear placement. [W, lines 20–55 and 75–80.]

Two existing portability boundaries remain relevant. First, declaration 6 explicitly retains machine-dependent floating rounding, including `math.erf`/`math.exp` and threshold-adjacent values; the certification of record belongs to the canonical machine. This test repair does not create a cross-machine bit-equality guarantee or alter that approved policy. [K, lines 68–86; H, §§1 and 6.]

Second, comparison with native `np.float64` also distinguishes non-native byte order. An otherwise valid non-native float64 array is refused by the unchanged guard in this environment. This does not affect the native arrays produced by the stated generator on the canonical machine and is not a new round-4 regression. [K, line 378; L2 direct probe.]

The comments “wider on Linux” and “C double is float64 everywhere” should be read within the supported builds described by this packet, rather than as universal claims about every compiler or architecture. The actual `longdouble` test avoids reliance on that shorthand by examining the dtype itself. No additional required repair follows from this observation. [T, lines 590–596; N.]

**Q4 answer:** no further demonstrated blocker was found. The evidence supports the submitted repair and a new canonical attempt; it does not replace that attempt or establish portability to every possible platform.

## 6. Q5 — Independent verification and remaining disposition

### 6.1 L2 execution results

The execution environment was **Linux x86_64**, Python **3.12.14**, NumPy **2.3.5**, SciPy **1.17.0**, and pytest **9.2.0**. Pytest was installed into a separate review dependency directory. The full-module and mutation runs used separate instrument copies, disabled bytecode writes and pytest caching, and disabled unrelated plugin autoload. The submitted test file and mutation harness were not edited.

| Check performed for this review | Observed result |
|---|---|
| Complete `tests/test_f9_q1.py` | **36 passed in 110.76 seconds**, exit 0 |
| Supplied two-branch check | Native distinct-dtype branch passed; float64-alias branch passed |
| Actual reconstructed round-3 test versus round 4 | Old test fails under the alias stand-in; repaired test passes; both pass natively |
| Supplied mutation campaign | **61 of 61 caught**; approximately 101.7 seconds elapsed |
| Classification of mutation catches | Every one of the 61 summaries reports an actual pytest `1 failed`; no collection/import/no-tests failure counted as a catch |
| Separate float32 and float16 discrimination | Each is refused by the original source and accepted by the relaxed-dtype mutant |
| Declared-equivalent finiteness-line deletion | Survived as disclosed: **16 passed, 20 deselected in 1.55 seconds** |
| Mutation source restoration | Restored to `6a09ccb4cf80391740198dc371537186f3d0289c90bd35338099164c552843a4` |
| Packet integrity after execution | **112 of 112 payload digests unchanged** |

The full-module command was:

```text
python -B -m pytest tests/test_f9_q1.py -q -p no:cacheprovider --basetemp <review-temporary-directory>
```

It ran from the baseline instrument copy. The unmodified supplied mutation script was invoked separately with the mutation-copy path. Its selected-test subprocesses used `-q -x -p no:cacheprovider -k <selection>`, as the script declares. [M, lines 89–108; L2 execution.]

The relaxed-dtype mutant produced `1 failed, 11 passed, 20 deselected`. Both subclass-admission mutants and both the fixed-point and floor-conversion mutants were also caught. Thus the repair retains the tested protections from the preceding rounds as well as correcting the canonical failure. The 61 cases constitute evidence for those enumerated mutations, not a proof against every conceivable defect.

The separately surviving finiteness-line deletion is consistent with the supplied explanation: the remaining range check refuses infinities, while the downstream population validation refuses NaN-containing means. The submitted source still contains its explicit finiteness check. This disclosed control does not supply a new defect. [M, lines 80–85; K, lines 232 and 382–386; L2 execution.]

### 6.2 Supplied records and the canonical gate

L1's round-4 container records report **36 passed in 162.11 seconds** for Q1 and **352 passed in 1644.45 seconds** for the combined nine-file Flight 9 run. These remain supplied evidence. I did not rerun the 352-test combined suite and do not describe it as an L2 execution. The independent complete Q1 run, both-branch comparison, inverse reconstruction, and mutation campaign address this contained test change. [L1-Q1; L1-All.]

The prior canonical-machine transcript reports **1 failed, 351 passed in 2101.49 seconds**, using Python 3.14.4, and explicitly says that nothing was staged after the failed run. The round-4 acceptance branch has been exercised here through an alias stand-in; an actual successful Windows run of the submitted round-4 bytes is still outstanding. L1 accurately discloses that distinction. The next canonical run remains the existing gate. [W, lines 8–14 and 75–80; P, §§3–4.]

No new required repair is raised. The source, declaration identity, approved finite-arithmetic policy, and earlier accepted findings remain intact. The unchanged Q2 integration declaration continues to be a proposal requiring Mike's decision and review of the eventual changed procedure and identities; this test-only disposition does not choose or implement it. The previously stated near-θ reporting obligation likewise remains in force. [I, §§4–5; H, §6; R3, §7.3.]

**Q5 answer:** the round-4 test repair is sound within the stated module-build scope. There is no additional blocker in the reviewed packet.

## 7. Source register

Packet paths below are relative to `flights/mfa_fidelity/` in the archive identified at the top of this review.

| Key | Source |
|---|---|
| P | `build_records/L1_TO_L2_F9_Q1_ROUND4_RESPONSE_2026-12-01.md` |
| K | `instrument/mfa_instrument/f9/certification.py` |
| T | `instrument/tests/test_f9_q1.py` |
| D | `build_records/f9_q1_round3_to_round4_test.diff` |
| R3 | `build_records/L2_F9_Q1_ROUND3_REVIEW_2026-11-30_RECEIVED.md` |
| W | `build_records/f9_q1_canonical_attempt1_2026-12-01_PASTED.txt` — supplied transcript with its stated provenance |
| B | `build_records/f9_q1_r4_longdouble_branch_check.py` |
| M | `build_records/f9_q1_mutation_check.py` |
| H | `build_records/F9_Q1_REPAIR_CHARGE_ROUND2_2026-11-30.md` |
| I | `build_records/F9_Q2_INTEGRATION_DECLARATION_2026-11-30.md` |
| L1-Q1 | `build_records/f9_q1_r4_module_container_2026-12-01.txt` |
| L1-All | `build_records/f9_m1_to_q1_r4_container_2026-12-01.txt` |
| N | NumPy Developers, [Data types — Extended precision](https://numpy.org/doc/stable/user/basics.types.html#extended-precision), also the same page's discussion of C type aliases; accessed 2026-12-01 |

FINAL VERDICT: SOUND