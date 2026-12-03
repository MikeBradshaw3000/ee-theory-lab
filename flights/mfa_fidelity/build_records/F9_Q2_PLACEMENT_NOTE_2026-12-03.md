# F9 Q2 placement note (prepared 2026-12-03)

**What is placed.** Module Q2 of the Flight 9 qualification (Contract F9 v0.7 §6.2): the calibration transformations (`f9/calibration.py`) and the generators (`f9/generators.py`), with their tests. Built at Mike's word ("begin Q2", 2026-12-02), against `main` at `3c4328183eca1ae8e01e011b977c6355b7d09213` (the M3C placement), checked against the remote before the kit was built. **No placed file is edited.** The placement itself is Mike's act.

**Qualification apparatus, never scored.** Q2 makes candidate cases. It certifies nothing, evaluates nothing, accepts nothing and holds no master.

**Placed (instrument), all new:**

| File | SHA-256 | |
|---|---|---|
| `mfa_instrument/f9/calibration.py` | `c3a1d169bb2b1333c083699cf331dbd2a4fad5d033b96a359b54c75999fbaaff` | declaration digest `f7d416d65077fd09bef90f448e76e89b31bc0acfe6d1304656ef6ac6acaca5c9` |
| `mfa_instrument/f9/generators.py` | `da99edab9dafc66df8d8e68a28433333a4bd84004f738b55dbc4c93030e949ca` | declaration digest `4ff30fd60394e9a21e44332a9a722731dba379c4b2b7cb5d3a2824c6ea37dccf` |
| `tests/test_f9_q2.py` | `2c8d6e3e336ace548145708be03f991a1f51f10871dd9fe624944fb6a1734706` | 26 tests |

These are the bytes of L2's round-3 packet (`f9_q2_build_round3_L2.zip`, `f5b5532914680ec86b62deaa39568fef0611de9a55f8c76014effb9a8280d73f`). The two source files are also round 2's bytes; round 3 changed tests only.

**Byte-unchanged, and asserted so by the new test:** the seventeen modules of `mfa_instrument/f9/` at the pin and the root, `e1`, `f8` and `gates` trees.

**Review history (every L2 return a byte copy, `_RECEIVED`):**

| Round | L1 document | L2 return | Verdict |
|---|---|---|---|
| 1 | `L1_TO_L2_F9_Q2_BUILD_PACKET_2026-12-02.md` `20ad796c5784ec0e7331c058bc1c044cf52ba85280257ff2831c6d5873f4e883` (packet `884344f5b21f799d9951d1fc7d9ee91218c65b653e9e07b7812292539a616c00`) | `L2_F9_Q2_ROUND1_REVIEW_2026-12-02_RECEIVED.md` `b30bd201f1580d1e418d387c0063c035b9ade32b0f88dd09c90e7799e3d8645b` | **NOT SOUND.** D1: the bin rule rounded a value to a micro-unit before binning, which moved every edge by half a micro-unit. D2: a calibration record's identity omitted `empty_bins` and `kind`, and its fields were not checked against one another. Both L1's errors. Everything else found defensible, conditional on D1 |
| 2 | `L1_TO_L2_F9_Q2_ROUND2_RESPONSE_2026-12-02.md` `546ef26788f169d63e928fdfd9d2dc5fda27776a658289e7813715293511a438` (packet `cd947ee0072eef1d8ae4e77ae79f5c311c482aed99eba6e9205dcdd224a91a53`) | `L2_F9_Q2_ROUND2_REVIEW_2026-12-02_RECEIVED.md` `3bfd9fc8944a93a4c40b2f51270c761889fd09b15332444f6f55e477ad342ab9` | **SOUND.** D1 and D2 closed. C1, nonblocking: a looser tolerance on ℓ_c (1e-6 for 1e-12) passed all 26 tests |
| 3 | `L1_TO_L2_F9_Q2_ROUND3_RESPONSE_2026-12-02.md` `acbae0d240d89ff2f5dc194c680c7751c8454014ed13740937ea30e06144ced1` (packet `f5b55329…`) | `L2_F9_Q2_ROUND3_REVIEW_2026-12-02_RECEIVED.md` `2a247283bee096224eb73d4e6cffa2b9a066189b8c7ac1892caf5b17e85ebe6b` | **SOUND.** C1 closed; tests only; all 57 runtime source files byte-identical to round 2; no further repair required |

Each round's change is in the `f9_q2_round1_to_round2_*.diff` (four) and `f9_q2_round2_to_round3_*.diff` (two); applied in reverse they recover the earlier bytes. L2 did so in rounds 2 and 3, L1 before sending.

**Mike's decisions, for ratification with the governance record.**
1. 2026-12-02, "accept", to the four decisions of `F9_Q2_BUILD_DECLARATION_2026-12-02.md` (`92c8c8d99c09f72cc7b8fbd98f712ef1b5bc86d417bbb8a8586752b680e02803`): (1) Q2 makes candidates and Q4 judges them; (2) two source files, one packet; (3) a sample is generated for every candidate, accepted or not, so the near-θ report covers discards; (4) a value on a bin edge takes the bin above, bins [0.02k, 0.02(k + 1)), the last closed at 1.
2. 2026-12-02, "Accept", on L2's round-1 NOT SOUND: both repairs as L2 recommended; for D1 the repair, not an identified interpretation.
3. 2026-12-02, "2", on L2's round-2 SOUND: make L2's recommended test additions and have L2 review them before placement, rather than place round 2's bytes and carry C1.

**The build declaration and the round-1 packet are historical on one point.** Both describe the bin as found "in integer micro-units". That rule was L1's, was wrong (D1), and is superseded. **The operative rule is the representable-edge convention of `calibration.py` declaration 1, under the declaration digests above:** edge k is the float64 nearest 0.02k, computed as k / 50; a float p is in bin k when edge k ≤ p < edge k + 1 (`numpy.searchsorted`, side "right"); nothing is rounded; a pool cell's bin is `min(T // 800, 49)` from its integer count total. Mike's decision 4 is unchanged by this: it concerned which bin an edge value takes, and that is as he decided. The strip fixture's two pre-noise values, 0.10 and the float 0.10 + 0.20, take bins 5 and 15.

**Declarations and readings awaiting ratification.** Q2-1 to Q2-18 (round-1 packet §4, with Q2-2 as repaired in round 2 and the record rule of `calibration.py` declaration 8 added). Readings R1 to R12: L2 classed all twelve as build declarations (round 1, Q10), R1 as to edge ownership only. R11 (row 7 takes the drawn translation) and R12 (row 13 draws its scored composition and no terrain; row 14 draws neither) arose in the build and were not in the declaration Mike accepted; they are named here so that he ratifies them knowingly.

**Standing limits.**
- No bit-for-bit claim across machines. A sample passes through numpy's normal draws, a Fourier transform and exp; the population map through erf and exp; ℓ_c through log. A design or held-out record is a record of the canonical environment. The σ_seed table and ρ₁ use integer sums and IEEE basic operations only.
- No canonical σ_seed or ℓ_c exists. Every test uses a synthetic record or a pool constructed in the test file. Nothing in Q2 or its tests is taken from probe output.
- A calibration record's check is of integrity, not authentication and not physical possibility. Whoever can recompute the identity can write a consistent record; L2 showed, and L1 reproduced, that a hand-written record with ρ₁ = −2 and ℓ_c = 0 passes. Nothing `transform` produces can look like that. A boolean can stand for an integer 0, and some malformed fields raise TypeError or ValueError. L2 did not require these closed (round 2, §4).
- The tolerance on ℓ_c in a record (relative 1e-12) is tested at ±5e-13 (accepted) and ±2e-12, ±5e-7 (refused). L2: the examples distinguish the named faults; they do not determine the tolerance from behaviour alone.
- The positivity stop of the noise factorization is not reachable from a calibration (least ring eigenvalue computed over ℓ_c from 0.05 to 99.5: 0.00198); it is tested at ℓ_c = 1e17.
- The write flag on a sample stops an accidental write in place, not a caller that turns it back on.
- The near-θ counts are of cells of a smoothed map (at most 10,000), not of the 400,000 seed values.
- Distinct stream keys are not a proof of independent streams (L2 round 1, Q6). No collision among valid requests was found.
- The statistical tests of the noise are weak evidence by themselves; the operator test carries the claim of exact covariance.
- The mutation campaign shows that 129 listed mutations are caught, each by a failing test. It is not a completeness claim. L2 found a surviving mutant in round 2 that the campaign had not listed; round 3 answers that one.

**Obligations on what follows.**
1. **The census job and the runner:** establish the complete declared pool (read literally, "every realization arm and level of the calibration census" includes T0·P); establish that the admitted calibration record is the census's; refuse a synthetic record and a test master in a job of record; an empty pool is refused by the module, not turned into a stop.
2. **Q4:** generate each sample once and hand the one object, unchanged, to the certifier and the evaluator; allocate candidate indices monotonically, rejected candidates included; use distinct stage masters; generate a sample and take the near-θ counts for **every** candidate, discards included (Mike's decision 3 is carried by functions here, and by a loop only there); establish the canonical comparison bundle's identity; take truth from certification, never from a construction's name.
3. **Q3 and Q4, an integration gate (L2 round 1, Q12):** the strip fixture's and the constant index's families must go through the continuous evaluator as themselves. The placed `evaluator.IndexFamily` requires a declared terrain for its level labels and constructs on the strip index only under a borrowed terrain name; **a borrowed label is not to be used in a job of record.** If it needs a further touch of placed source, that is its own authorized L2 cycle.
4. The M3C placement note's obligations 1 to 4 on Q2 are met as far as a generator can meet them: the source identity of `evaluator.py` and both its declaration digests are in a case's provenance; the sample is a plain float64 array with its write flag off; the near-θ function exists. What remains of them is item 2 above.

**What was run, and by whom.**
- L2, round 1 (Linux, Python 3.13.5, NumPy 2.3.5): the 26 tests, passed; the seventeen placed identities.
- L2, round 2 (Linux, Python 3.12.16, NumPy 2.3.5): the 26 tests, passed; all 49 edges with both neighbouring floats; every pool total 0 to 40,000; four inverse reconstructions; one loosened-tolerance mutant (survived).
- L2, round 3 (the same environment): the 26 tests, passed; the five added mutations, each caught at the new assertion; two inverse reconstructions; all 57 runtime source files against round 2.
- L2 ran neither the eleven-file suite nor the whole mutation campaign in any round, did not fetch the remote, and did not run on Windows.
- L1's container (Python 3.13.18, numpy 2.5.3, scipy 1.18.1, pytest 9.1.1; two cores, runs overlapped), round 3, the placed bytes: the test file, 26 passed in 60.40 s; the eleven Flight 9 test files in one process, 395 passed in 1798.55 s; the mutation check, 129 of 129. Rounds 1 and 2's records are placed beside them (26 and 395 passed each round; 109 of 109; 124 of 124). In round 1 the container restarted twice during the suite; the placed round-1 record is the third run, whole, on the same bytes.
- The canonical machine: the eleven Flight 9 test files in one process on the placed bytes, before anything is staged (`f9_m1_to_q2_canonical_2026-12-03.txt`, written by the placement script; its identity of record is measured from a fresh clone after the push). **This is the first execution of Q2 in the canonical environment.** The record's name carries the date the kit was prepared; if the run happens on another day, the next note records the true date.

**A correction to the M3C placement note.** It says the canonical record's identity "is measured from a fresh clone after the push". Measured on 2026-12-02 at `3c43281`: `f9_m1_to_q1_with_m3c_canonical_2026-12-02.txt`, `2e2dfceb8de1d7a4046db0956fd48a1e740bc6a280b18f27882ddcc698a7b8d2`, 369 passed in 2098.28 s. The placement script's own output for that run was lost with the clipboard; the committed record and the exit-0 gate stand without it.

**Carried, unchanged by this placement.** Q3, Q4; the runner with the authorization kit; the governance record (carrying the ratification of M1-1 to M5-11 of 2026-11-19, M6-1 to M6-10 with eight readings, M6B-1 to M6B-9 with seven readings, M6C-1 to M6C-15 with nine readings, Q1-1 to Q1-13 with seven readings, M3C-1 to M3C-10 with four readings, Q2-1 to Q2-18 with twelve readings, and Mike's decisions, when he ratifies them); the runner obligations of the M6 part 3 note; the narrowing of the two placed one-way tests; M3's two cause strings, deferred by Mike's ruling; L2's three further crossed-state tests for the next touch of `test_f9_m3.py`; L2's two optional parser bounds at the next touch of `dynamics.py`; the two Flight 8 test notes. Held, nothing authorized: Gemini commission v3.1; the third-order lattice-versus-ODE comparison; onset continuity; the PD7-versus-floor correspondence.

**Placement authorizes no run.** No job has been run, no master has been drawn, and nothing here was computed on output of the rule.
