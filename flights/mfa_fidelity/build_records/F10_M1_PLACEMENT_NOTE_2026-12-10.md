# F10 M1 placement note (prepared 2026-12-10)

**Module.** Flight 10 instrument module M1, the first of the four of Contract F10 v0.2 §9: the frozen declarations under a declaration digest; the specification `F10DependenceSpec` v1 and its identity; the keys of phases 0 to 4; the three critical values; the floor expressions; the estimators with integer accumulators; the explicit direct-sum scorer; the unavailable and invalid branches; the recorder; fixtures F1 to F6. Built at Mike's word "build m1" (2026-12-10). Placed against `main` at `93764a283a0ee2840a7e77a8215ff5830d9f607c` (the freeze commit), checked against the remote on 2026-12-10 before the kit was built.

**Placed (instrument), all NEW; no placed file is edited:**

| File under `flights/mfa_fidelity/instrument/` | SHA-256 |
|---|---|
| `mfa_instrument/f10/__init__.py` | `7fcf8450a768facc7858ac35b56b9eaaf39753007fd757d4b13c94b770daf927` |
| `mfa_instrument/f10/config.py` | `318717575381cfb7a0a213ab9e9da7d9ab3d19b77224c218f876b992e908b864` |
| `mfa_instrument/f10/streams.py` | `fc43ad6ffc4ee92b6633f974943b4d6a681360c54cee3d700130df0e4f16ba31` |
| `mfa_instrument/f10/measures.py` | `81ee32e2e9e1a9b8ed9875ba383412bffaf6a82ecd12cbd13b7e98541a50a6d7` |
| `mfa_instrument/f10/recorder.py` | `d93838892f701ca44da7f11405b306b4dbf9eca7a9370f309678c3bfae7ccead` |
| `tests/test_f10_m1.py` (57 tests) | `7fa8b96e0b00187e10a89947c5521cfde54df6ce9ac2ab49ba56ad176358ea99` |

These are the bytes of L2's round-2 packet (`F10_M1_L2_PACKET_R2_2026-12-10.zip`, `dd7b736deb8de12e39532fa14e5801286cc0d11e200f83e1d2cc1c9de40264d8`), which L2 cleared. The kit takes them from that zip.

**Identities in the placed source.** Specification `8a7fc634a5ebe2e33af0acf71a78ad43b68c553b01f69f7b930130790db985df` (14,016 bytes of canonical JSON). Declaration digest `e65385e4cd39db7de8827fba0f38cdafb757f93f460a0828777e5bce3870918c`, which binds the version string `f10_dependence_v1`, the frozen contract, its freeze record, the three imported source identities of contract §0 (S2, S3, S5) and the specification. `verify_frozen_identity()` recomputes them.

**Review history (every L2 return a byte copy, `_RECEIVED`):**

| Round | L1 document | L2 return | Verdict |
|---|---|---|---|
| 1 | `F10_M1_L1_TO_L2_BUILD_PACKET_2026-12-10.md` `59dabeef8c8b19c3` (packet `ec0b8ff493277be1`) | `F10_M1_L2_ROUND1_REVIEW_2026-12-10_RECEIVED.md` `723a76c1890c9cb13a78920d307b0426ad352966e2111f0ae49099764d88b8e8` | DEFECT-WITH-REPAIR: D1 a masked array was scored with its missing cells skipped, and recorded with its mask dropped; D2 the F6 harness counted any invalid-input error as F6's prescribed refusal; D3 the specification left out settings of §§5.1, 5.2, 5.3, 5.7 and 6.4; M1-12's wording |
| 2 | `F10_M1_L1_TO_L2_ROUND2_RESPONSE_2026-12-10.md` `71f1191e27a2c0e7` (packet `dd7b736deb8de12e`) | `F10_M1_L2_ROUND2_REVIEW_2026-12-10_RECEIVED.md` `1bb41d493c6526da237df737133cc2edaa14a99e65ffcccb12e7a5b028a72e8e` | **SOUND**: D1, D2 and D3 closed; M1-12 and the new M1-17 acceptable; no further source repair |

All three defects were L1's. L2's round-1 program is placed as extracted (`f10_m1_l2_round1_counterexamples.py`, `3700be7ad7b8bec1`, equal to the hash L2 states) with its output on the round-1 bytes, where it reproduces all three. `F10_M1_R1_to_R2.diff` (`fb95f0cd9b44d1f1`) is the whole difference between the rounds; L2 applied it in both directions and reproduced both sets of bytes.

**Names (contract §8.1).** The contract gives build records names beginning `F10_` or `f10_`. L1 named four documents otherwise in the packets. They are placed under conforming names, bytes unchanged. L2's returns and L1's response cite the packet names.

| Placed as | Name in the packets |
|---|---|
| `F10_M1_L1_TO_L2_BUILD_PACKET_2026-12-10.md` | `L1_TO_L2_F10_M1_BUILD_PACKET_2026-12-10.md` |
| `F10_M1_L1_TO_L2_ROUND2_RESPONSE_2026-12-10.md` | `L1_TO_L2_F10_M1_ROUND2_RESPONSE_2026-12-10.md` |
| `F10_M1_L2_ROUND1_REVIEW_2026-12-10_RECEIVED.md` | `L2_F10_M1_ROUND1_REVIEW_2026-12-10.md` as L2 delivered it; `L2_F10_M1_ROUND1_REVIEW_2026-12-10_RECEIVED.md` in the round-2 packet |
| `F10_M1_L2_ROUND2_REVIEW_2026-12-10_RECEIVED.md` | `L2_F10_M1_ROUND2_REVIEW_2026-12-10.md` as L2 delivered it |

**Correction of L1's count (L2 round 2, Q6).** L1's round-2 response says the difference adds 264 lines and removes 42. It adds **287** and removes 42. L1's count left out the 23 added lines that are blank. The difference itself, its identity and the bytes it produces are as stated. L2's counting program is in its round-2 return; L1 ran it and it gives 287 and 42.

**Declarations awaiting Mike's ratification:** M1-1 to M1-17, as listed in the round-1 packet document, with M1-2, M1-9, M1-12, M1-13 and M1-14 as restated and M1-17 as added in the round-2 response. L2 finds all seventeen acceptable. That is a technical disposition and is not the ratification.

**Carried to later modules (L2 rounds 1 and 2; not obligations of M1).**
- **M2:** the thirteen constructions with their draw orders; the exact analytic answers, by the governing expressions and not the rounded displays; the ordinary interval, the band rules of reading R3 and the inadequacy rule of R5; the qualification result.
- **M3:** the recorder on and off comparison on the placed step (§4.6), which M1's synthetic test does not replace; identical settings and independence of the two replicas of a pair, which equal recorder metadata cannot establish; matching and the D1 contrasts. **The reported contrasts of §5.7** are formed as the D1 contrasts are, by subtraction at the same replication index, with the ordinary critical value and no gate: L2 reads this from §§3.4, 5.5 and 5.7 together and finds no ruling needed; M3's declaration states it for Mike's ratification. The specification's `calibration.terminal` text is read with `flag_rule`: a poor calibration candidate still goes to evaluation, and nothing stops at the descriptive flag.
- **M4:** plain arrays at M1's interfaces when retained evidence is read back; the authorization check, including who may pass `run_of_record=True`; the imported source identities; durable evidence; the four journal points of the freeze record §5.

**Records placed with the module (container, noncanonical):** `f10_m1_module_container_2026-12-10.txt` (53 passed, round 1) and `f10_m1_module_container_r2_2026-12-10.txt` (57 passed, round 2); `f10_m1_r2_l2_scenarios.py` with its output, which runs L2's D1 and D2 inputs on the repaired module. L1's mutation checks (29 single changes in round 1, 38 in round 2, each making a test fail) are reported in the two L1 documents; their script is not placed.

**Canonical module run (gate for the commit).** `python -m pytest tests\test_f10_m1.py -v -s -p no:cacheprovider` from `flights\mfa_fidelity\instrument` in the canonical environment, whole module, one process, on the placed bytes before commit. Its output is `f10_m1_module_canonical.txt`, committed with this placement. The name carries no date; the run's date is the commit's. Nothing is staged unless that run exits 0, and the log's identity of record is measured from a fresh clone after the commit. This is the first run of M1 on Windows and under Python 3.14.

**Not run at this placement:** the whole canonical suite. M1 adds five source files and a test file and edits nothing.

**What placement does NOT do.** No run is authorized and no authorization exists. No key of phases 1 to 4 has been instantiated by anyone: the tests enumerate the 1,058 tuples and assert that each is refused a generator. No lattice has been advanced under this contract. Modules M2, M3 and M4 are not built.

**Inside contract §6.4.** In building and testing M1, L1 drew random numbers from phase 0 streams only, advanced no lattice, and imported nothing of `e1`, `f8` or `f9`. The one smoke test of the estimators on planted data was read for whether it passed and for nothing else.

*L1, 2026-12-10.*
