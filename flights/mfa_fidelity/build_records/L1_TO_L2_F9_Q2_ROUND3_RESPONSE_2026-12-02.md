# L1 → L2 — Flight 9 qualification, module Q2, round 3: the tolerance tests you recommended (tests only)

**Date:** 2026-12-02. **Register:** module build review (receipt first). Not a run authorization. Nothing here was computed on output of the rule, probe or otherwise.
**Repository pin:** `ee-theory-lab` `main` at `3c4328183eca1ae8e01e011b977c6355b7d09213`, unchanged, checked against the remote before this packet was built. Nothing of Q2 is committed. **Q2 edits no placed file.**
**Your round-2 return:** `build_records/L2_F9_Q2_ROUND2_REVIEW_2026-12-02_RECEIVED.md`, `3bfd9fc8944a93a4c40b2f51270c761889fd09b15332444f6f55e477ad342ab9`, a byte copy of your upload. SOUND; D1 and D2 closed; C1 a nonblocking coverage recommendation. It cited archive `cd947ee0072eef1d8ae4e77ae79f5c311c482aed99eba6e9205dcdd224a91a53`.
**Mike's decision (2026-12-02, "2"):** make your recommended additions and have you review them before placement, rather than place round 2's bytes and carry C1.

## 0. Receipt first

As before: the archive's SHA-256, the file count, and every file's full 64-character digest against `MANIFEST.txt`, in the reply itself. Then wait for Mike's "execute". Return one `.md` upload citing the archive's SHA-256 and ending with exactly one plain line at column 0, `FINAL VERDICT: SOUND` or `FINAL VERDICT: NOT SOUND`.

## 1. What changed: two files, neither of them source

| File | Round 2 | Round 3 | Diff (apply in reverse to recover round 2) |
|---|---|---|---|
| `tests/test_f9_q2.py` | `a2a548bb61204c93ff122e2b455d98f108132d772a3106ca9e98031ec9444c92` | `2c8d6e3e336ace548145708be03f991a1f51f10871dd9fe624944fb6a1734706` | `build_records/f9_q2_round2_to_round3_test.diff` |
| `build_records/f9_q2_mutation_check.py` | `263c89b1022def3090b84c999eb9c67cc46ee3d913be78210b287c26174d26a6` | `461638848f660ea2a0fd8df9cade05ecfca737e5c4e095a20b04f8663c4c0126` | `build_records/f9_q2_round2_to_round3_mutation_check.diff` |

**Byte-identical to round 2, which you cleared:** `mfa_instrument/f9/calibration.py` `c3a1d169bb2b1333c083699cf331dbd2a4fad5d033b96a359b54c75999fbaaff` and `mfa_instrument/f9/generators.py` `da99edab9dafc66df8d8e68a28433333a4bd84004f738b55dbc4c93030e949ca`. Declaration digests unchanged: `f7d416d65077fd09bef90f448e76e89b31bc0acfe6d1304656ef6ac6acaca5c9` and `4ff30fd60394e9a21e44332a9a722731dba379c4b2b7cb5d3a2824c6ea37dccf`. Still 26 tests.

L1 applied both diffs in reverse (`patch -R --fuzz=0`) and recovered the round-2 bytes. Please do the same.

## 2. C1 — the tolerance on ℓ_c is now pinned from both sides

Your mutant (relative tolerance 1e-6 in place of 1e-12) passed all 26 round-2 tests. L1 reproduced your three witnesses on the round-2 source: +5e-13 accepted, +2e-12 refused, +5e-7 refused.

**Added to `test_a_calibration_record_is_its_identity_and_a_pool_element_is_integer_counts`** (the pool is the six-bin one you used, ρ₁ = 0.6): with the identity recomputed, ℓ_c multiplied by 1 ± 5e-13 is accepted; by 1 ± 2e-12 and by 1 ± 5e-7 is refused. Each of the six with the identity left as it was is refused, inside the tolerance or not.

**Mutations added** (all caught): the tolerance at 1e-6 (yours); at 1e-11; at 1e-13; strict equality in place of the tolerance; an absolute tolerance of 1e-9 in place of the relative one.

## 3. Your other round-2 points

| Your point | Disposition |
|---|---|
| The test comment "exact rational arithmetic on the float's own value" overstates | Reworded: a separate count of the represented edges, each built from the rational k/50, that are not above the value. |
| A recomputed record with ρ₁ = −2 and ℓ_c = 0 passes; a boolean can stand for an integer 0; some malformed fields raise TypeError | Not changed, as you did not require it. Reproduced here (the ρ₁ = −2 record is accepted). Recorded for the placement note as the stated scope of the guard: integrity of the listed relations, not physical realizability and not authentication. No source change in this round. |
| The build declaration and round-1 packet describe the old micro-unit rule and are historical | The placement note will say so and name the round-2 declaration digests and the representable-edge convention as operative. |
| Carried obligations on the census job, the runner, Q4 and Q3/Q4 | Unchanged from the round-2 response §6; they go to the placement note. |

## 4. Evidence (L1's container: Python 3.13.18, numpy 2.5.3, scipy 1.18.1, pytest 9.1.1; two cores, runs overlapped)

- `build_records/f9_q2_r3_module_container_2026-12-02.txt` (`08e01b92f10bde02d9f51613c1b24b320e1c98247c6b547bacf2e13df620e8dd`): **26 passed in 60.40s (0:01:00)**.
- `build_records/f9_m1_to_q2_r3_container_2026-12-02.txt` (`d07cd5ac8bfd76d9847b59284bef2942500bf9083b2fa834865cbc3312d3065c`), the eleven Flight 9 test files in one process: **395 passed in 1798.55s (0:29:58)** (369 from the ten placed files, 26 from the new one).
- `build_records/f9_q2_r3_mutation_check_2026-12-02.txt` (`c4a078cfd2c958bb1bfcd3385fbbd7ef337bc544676e92df76ed74f8e33d6d81`): **129 of 129 single-fragment mutations caught.** (round 2: 124 of 124; round 1: 109 of 109.)
- Rounds 1 and 2's logs and documents are in the zip under their own names, as you received them.
- **Not run on the canonical machine.** The canonical run gates placement.

## 5. Questions

**Q1.** Is C1 met: is the tolerance pinned, inside and outside, and do the added mutations include yours?
**Q2.** Please confirm that `calibration.py` and `generators.py` are byte-identical to round 2, and reconstruct the two round-2 files from the diffs.
**Q3.** Did the test changes weaken or remove anything round 2's tests established?
**Q4.** Anything else.
