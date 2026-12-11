# L1 → L2 — Flight 10 M1 build review, round 1: declarations, keys, estimators, recorder, fixtures

**Date:** 2026-12-10. **Register:** module build review (receipt first). Not a run authorization.
**Repository pin:** `ee-theory-lab` `main` at `93764a283a0ee2840a7e77a8215ff5830d9f607c` (the freeze commit, checked from a fresh clone before this packet was built). Nothing of M1 is committed. Every file in this zip that exists at the pin is a byte copy of it.
**Governing text:** Contract F10 v0.2, frozen (`b544fe8d64aa2cca21b8f12f81156295f1459b41a420280cf3fd8ea8e3764f14`), with its freeze record (`b7f99a8fb055a8fa10b3007040e8bae13b41c7eef26d8bac14e0489fab15521f`). Both are in this zip.
**Authority:** Mike. He said "build m1" on 2026-12-10, after the freeze.
**You remain bound by contract §6.4:** no key of phases 1 to 4 is instantiated, no coupled lattice is run beyond 8×8 cells and 64 advances, and no one estimates D1, D2 or D3 on a coupled lattice. M1 needs none of these: it advances no lattice.

## 0. Receipt first

Reply with a receipt table before any review content: the archive's SHA-256 against the value Mike gives you, the file count as the manifest lists it, and every file's digest against `MANIFEST.txt`. Then wait for Mike's "execute".

## 1. What M1 is

The first of the contract's four modules (§9): "the frozen declarations under a declaration digest; the specification and its identity; keys for phases 0 to 4; the three critical values; the floor expressions; the estimators with integer accumulators; an explicit direct-sum scorer; unavailable and invalid branches; the recorder; fixtures F1 to F6". Six new files. No placed file is edited.

| File under `flights/mfa_fidelity/instrument/` | SHA-256 | Contents |
|---|---|---|
| `mfa_instrument/f10/__init__.py` | `7fcf8450a768facc7858ac35b56b9eaaf39753007fd757d4b13c94b770daf927` | a docstring (M1-1) |
| `mfa_instrument/f10/config.py` | `0cffebc52d7115a169bc25b1ecd16b55c2ba1730f19bcc18fe3bd62af9629b0b` | every setting of §§2–7 as a literal; `F10DependenceSpec` v1 and its identity; the declaration digest; the critical values; `q_deact`, `eta_ind`, `candidate_floor`; `verify_frozen_identity` |
| `mfa_instrument/f10/streams.py` | `fc43ad6ffc4ee92b6633f974943b4d6a681360c54cee3d700130df0e4f16ba31` | `check_key`, `make_key`, `declared_keys`, `generator_from_key`, `F10Stream` |
| `mfa_instrument/f10/measures.py` | `79ba280733a9d5e099edf6e9cdecc695a425534afda228d8bd31c1af8518a02e` | `edge_pairs`, `signed_difference`, `score_pair`, `direct_sums`, `direct_sum_score`, `PairScore`, `fixture_histories` |
| `mfa_instrument/f10/recorder.py` | `fe931667c8beb962249857a5f6eb378b1aa9bfba09615f75acb072e7e484729b` | `Recorder`, `pack_states`, `unpack_states`, `record_history`, `score_recorded`, `run_fixture`, `run_fixtures` |
| `tests/test_f10_m1.py` | `62a2f3752d00f3564b42debd6b68672c9cddc2d9f020b83e5fcf61b6046d4e46` | 53 tests |

Specification identity: `5d39daafd81172fca47700edcf4f6216afe46831ac0b771571708a20765648de` (9,654 bytes of canonical JSON). Declaration digest: `fd4117cd4803e235510900c2268abf19630a59d8e2c1cfcbe37c726a3f7d2628`.

Not in M1, left to the modules the contract names: the thirteen constructions, the analytic answers and the qualification rule (M2); the wrapper on the imported step, the recorder on and off check on that step, calibration, matching, the contrasts and the terminal outcome (M3); the execution record, the runner, the journal and the report (M4).

## 2. Declarations (for your review; Mike ratifies them)

| # | Declaration | Where |
|---|---|---|
| M1-1 | **A fifth file.** `f10/__init__.py` holds a docstring and nothing else. §9 lists four files for M1; §8.1 calls `f10/` a package beside `f9/`, and a regular package needs this file, as the placed `f9/__init__.py` shows. | `__init__.py` |
| M1-2 | **The specification.** `F10DependenceSpec` v1 is the canonical JSON of `{"type", "version", "settings"}`, where `settings` holds every setting of §§2–7, assembled from the module's literals. Canonical JSON: sorted keys, no spaces, ASCII, no NaN or infinity. A rule the contract states as a sentence is carried as a short text. The instrument version string, the contract's identity and the imported source identities are outside §§2–7 and are not in the specification; the declaration digest binds them (M1-3). | `config.py` |
| M1-3 | **The declaration digest.** SHA-256 of `repr` of one tuple, as Flight 9 does it: the version string, the contract and freeze record identities, the three imported source identities of §0 (S2, S3, S5), the specification's type, version and identity, and the record type and version. `verify_frozen_identity()` recomputes every derived count from its rule (stream counts from the phase ranges, cell-tick totals, the retained segment, the budget), then the specification identity, then the digest. A placeholder literal is refused. | `config.py` |
| M1-4 | **Three floats are not literals.** q and the two η_ind(p) pass through libm. They are functions with exactly the expressions `1.0 - math.exp(-mu*dt)`, `-math.log(1.0 - q*p/(1.0 - p))` and `j*eta_ind(p)/8`; the specification carries the expressions as text. In L1's container they reproduce Appendix A.1. The tests hold them to a relative 1e-14, not bit for bit. | `config.py` |
| M1-5 | **Keys.** A key is nine integers beginning (10, 20261208). Phases 1 to 4 accept exactly the ranges of §6.1, which gives the 1,058 tuples. A phase 0 element is any integer in [0, 2³²). `declared_keys(phase)` lists a phase's tuples in ascending order of (case, target, gain, floor, replication, copy) and builds no SeedSequence. | `streams.py` |
| M1-6 | **The §6.4 guard.** A generator for a key of phases 1 to 4 is refused unless the caller passes the literal `run_of_record=True`. Only M4's runner will pass it. The guard stops accidents; it is not a security boundary. | `streams.py` |
| M1-7 | **The stream object.** `F10Stream` holds a key, its generator and a count of the float64 uniforms drawn. It offers one sampler, `random(shape)`, and `state()`, a copy of the bit generator's state. The generator is `Generator(PCG64(SeedSequence(list(key))))`. | `streams.py` |
| M1-8 | **The edge set on small grids.** E is built from the rule. Where a dimension is below 3 the wrap makes neighbours coincide; such a pair is held once, so |E| < 4N there. The two declared grids give 256 and 4,096. | `measures.py` |
| M1-9 | **Valid input.** A history is a numpy array of shape (T, rows, cols), Boolean, or integer with values 0 and 1. A float array is refused even when every value is 0.0 or 1.0; a nonfinite value is named as such. The two replicas must have one shape. T = 0 is valid input and makes every value unavailable. | `measures.py` |
| M1-10 | **D2a is one division.** D2a = acc_D2 / (2·T·N·(N − 1)), by §3.3: "Each score is one float64 division of an integer by an integer". §3.2 writes D̂2a = D̂2 / [N(N − 1)]. The two are the same number; dividing the float D̂2 could differ in the last bit. See Q2. | `measures.py` |
| M1-11 | **Unavailable values** are `None`, each with its cause, by component (reading R2). The accumulator of an unavailable lag is `None` too. | `measures.py` |
| M1-12 | **The explicit scorer.** `direct_sum_score` loops over ticks, cells and pairs in Python integers. It enumerates neighbours itself (eight offsets, unordered pairs as sets) and takes acc_D2 as twice the sum over all unordered pairs, not from the square formula. It shares with `score_pair` the input validation and the final divisions, and nothing else. | `measures.py` |
| M1-13 | **The recorder.** It keeps the active count at every tick it is given and its own copy of the retained ticks. Packed form: ticks in order, cells row-major, most significant bit first, zero bits to the end of the last byte. `unpack_states` refuses a wrong length or a nonzero padding bit. A score "through the recorder" is computed from the packed bytes read back. A recorder holds no generator and only reads the array it is given. An incomplete recorder keeps its prefix. | `recorder.py` |
| M1-14 | **The fixture harness.** `run_fixtures()` compares each fixture with the "Required" column of §4.5 and nothing more. F5's unavailable values and F6's refusal are passes. An exception other than F6's refusal is not caught: that is an apparatus failure, and handling it is M4's (§10.4). The exact answers of Appendix A.4 are in the tests, not in the module (§4.5: "That is a build test"). | `recorder.py`, tests |
| M1-15 | **F6's histories.** 64 ticks of zeros, in shapes 7×8 and 8×8. The contract gives the shapes only. | `measures.py` |
| M1-16 | **What M1 states and does not implement.** The Student interval, the band rules of reading R3 and the inadequacy rule of R5 are in the specification as text. Their code comes with their first user, M2, and M3 shares it. | `config.py` |

**How the tests keep inside §6.4** (§9 asks each build declaration to say). No lattice is advanced: M1 imports nothing from `e1`, `f8` or `f9`, and a test asserts that importing M1 loads none of them. Every generator in the tests is built from a phase 0 key. Keys of phases 1 to 4 appear as tuples only. One test asks for a generator from each of the 1,058, with `SeedSequence` replaced by a function that fails if called, and asserts 2,116 refusals. Another reads the syntax trees of M1's files and of the test file and asserts that none passes `run_of_record=True`. Planted data is used at full size once (5,121 grids of 32×32 through a recorder) and in one smoke test of the estimators; both are under phase 0.

## 3. Evidence

- `build_records/f10_m1_module_container_2026-12-10.txt` (`2db4404b85ecbafd7408303f515fe1dbac93ed753bea47ce875253612c05f670`): **53 passed in 3.06 s** in L1's container (Python 3.13.18, NumPy 2.5.3, pytest 9.1.1). The canonical machine has not run it; that run comes at placement.
- What the tests establish, by group. **Declarations:** the identities are those of the committed contract, freeze record, S2, S3 and S5; the specification is canonical and carries the settings; five changed literals are each refused; the thirteen cases equal a table typed from §4.1; the counts of Appendix A.5; the three critical values against a 200-point quadrature written in the test; the floor expressions against Appendix A.1 and A.6. **Streams:** the declared keys equal lists written out in the test; 40 undeclared keys refused; the guard; the stream equals the contract's expression and the 53-bit uniforms of PCG64's raw words; the draw count. **Measures:** E against a brute-force enumeration on eleven grids; the fixture histories against their formulas; every fixture value against Appendix A.4 by both scorers and through the recorder, exactly for the six single divisions and within 1e-12 for D3; the two scorers equal in every integer on eleven random shapes, with the finite-record identities; hand cases for sign and scale; no wrap in the lag sums; availability by component; sixteen kinds of invalid input refused. **Recorder:** counts, retention, packing layout by hand, the sizes 32,768 and 524,288 bytes, a read-only live state, no reference kept, refusals, a surviving prefix, and on against off on a state-dependent synthetic history (identical states at every tick, identical final generator states). **Absent from M1:** imports, generators, samplers and the step, by syntax tree.
- **Do the tests bite?** L1 made 29 single changes to M1's source, one at a time, and ran the tests on each. Each made at least one test fail.

| # | File | Change |
|---:|---|---|
| 1 | `measures.py` | lag denominator T instead of T - l |
| 2 | `measures.py` | one of the two lag orders dropped |
| 3 | `measures.py` | one Moore offset missing |
| 4 | `measures.py` | D1 denominator halved |
| 5 | `measures.py` | own-variance subtraction dropped from acc_D2 |
| 6 | `measures.py` | Boolean subtraction: the sign is lost |
| 7 | `measures.py` | availability T >= l instead of T > l |
| 8 | `measures.py` | D3 divisor |
| 9 | `measures.py` | a lag sum that wraps from the end to the beginning |
| 10 | `measures.py` | explicit scorer: all-pairs sum not doubled |
| 11 | `measures.py` | D2a over N*N |
| 12 | `measures.py` | fixture F3 formula |
| 13 | `recorder.py` | packing bit order |
| 14 | `recorder.py` | first retained tick not kept |
| 15 | `recorder.py` | counts are not the active cells |
| 16 | `recorder.py` | recorder writes to the live state |
| 17 | `recorder.py` | nonzero padding accepted |
| 18 | `recorder.py` | F3 identity not compared |
| 19 | `recorder.py` | F1 and F2 always pass |
| 20 | `recorder.py` | the harness swallows any exception as F6's refusal |
| 21 | `streams.py` | the guard accepts any truthy value |
| 22 | `streams.py` | key ranges one too wide |
| 23 | `streams.py` | draw count per call, not per uniform |
| 24 | `streams.py` | the label left out of the seed |
| 25 | `streams.py` | declared keys with elements reversed |
| 26 | `config.py` | a critical value mistyped |
| 27 | `config.py` | floor expression |
| 28 | `config.py` | a tolerance changed |
| 29 | `config.py` | candidate floors over 9 |

## 4. Disclosures

1. **Container only.** Everything here ran in L1's container. The canonical environment is Python 3.14.4 and NumPy 2.4.4 on Windows; it has not run M1.
2. **What L1 ran.** Phase 0 streams and deterministic fixtures. No lattice step, no import of `f9`, and no SeedSequence or generator for any key of phases 1 to 4.
3. **The specification's sentences are L1's wording.** Where the contract states a rule in prose, the specification carries a short text of it, and the identity depends on that text. Q3 asks you to read each against the contract. Rewording one after placement would change the identity.
4. **The smoke test saw two numbers.** One planted pair with every cell sharing a fair signal, one with independent cells, each 8×8 for 4,096 ticks, asserted against margins of ±.03 and ±.005. L1 read whether they passed and nothing else. The thirteen cases and their intervals are M2's.
5. **`Generator.random` is a numpy algorithm.** PCG64's raw stream is stable; numpy does not promise that methods built on it never change between versions. A test ties `random` to the raw words. The canonical environment pins numpy.
6. **Memory.** At 32×32 and T = 4096, `score_pair` holds two gathered int8 arrays of 16.8 MB each and temporaries of the same size. Not priced on the canonical machine.
7. **The guard can be passed by anyone who writes `run_of_record=True`** (M1-6). Restricting who does is review and M4's authorization check, not this module.
8. **Letters.** In the code and the specification the parts of a key are called elements. Fixture coordinates are (m, n) as in the contract's §4.5.
9. **One slip found while building, not a contract matter.** L1's first test of the harness changed one cell of fixture F1 and expected a failure. One changed cell leaves all seven values at zero, because every term is a product over two different cells. The test now changes two neighbours.

## 5. Questions

**Q1.** Does `score_pair` compute §3.2 and §3.3 exactly: the edge set, the signed difference, the three accumulators, lags without wrap, the denominators, D3's order? Is `direct_sum_score` independent enough of it to be the explicit scorer of §4.5?
**Q2.** M1-10. Is D2a as one division of an integer by an integer the reading of §3.3, or should this go to Mike as a contract ambiguity?
**Q3.** Does the specification carry every setting of §§2–7, correctly, and nothing that is not one? Is each rule text faithful to the contract's sentence?
**Q4.** Keys and streams against §6: are the 1,058 tuples the contract's, is phase 0 as declared in M1-5 acceptable, and is the guard of M1-6 adequate at module level for §6.4?
**Q5.** The recorder against §9 ("consumes no dynamics randomness and cannot write to live states") and §11.1 (retained histories, counts at every tick, a surviving prefix): is anything missing, and is the packed layout of M1-13 acceptable to fix now?
**Q6.** The fixture harness against the "Required" column of §4.5 and "Expected outcomes are not failures" in §10.4: does it return exactly the prescribed outcomes, and is leaving other exceptions uncaught right for M1?
**Q7.** Declarations M1-1 to M1-16: for each, ACCEPTABLE, REQUIRES CHANGE (say what), or REJECT. In particular M1-1 (a fifth file) and M1-16 (interval code left to M2).
**Q8.** Do the tests stay inside §6.4? Anything else to repair before placement, and any contract ambiguity that should go to Mike as a ruling and not be settled in the module.

## 6. Return format

One downloadable `.md` file, receipt table first. If you find a defect, include a program that reproduces it on the packet's bytes. End with exactly one line, plain, at column 0, with no bold and no trailing text:
`FINAL VERDICT: SOUND`
`FINAL VERDICT: DEFECT-WITH-REPAIR`

*L1, 2026-12-10. Nothing placed; no run on the canonical machine; no placed file modified.*
