# F9 Q4 build declaration: the ensembles of §6.2 and the result of qualification

**L1 to Mike, 2026-12-07, before any code.** `main` is `d2cd0624568ae4aca61b3cca05676991e909d5cb` (the Q3 placement). Contract F9 v0.7 is FROZEN and unchanged. Nothing here was computed on output of the rule.

Q4 is the last of the four qualification modules (Q1 certifier, M3C continuous entry, Q2 generators, Q3 corpus: all placed). It needs your decisions on seven points and one thing you should see before deciding anything: **what the audits it serves will cost.**

## 1. What Q4 is

§6.2's error table has 25 rows. Each is a stratum of 200 accepted cases, in a design ensemble and again in a held-out ensemble. For each row Q4 must:

1. take candidates from the placed generators, one by one;
2. certify each candidate's truth with the placed certifier, and accept it only if the truth is the one the row names;
3. run each accepted case through the placed evaluator and the placed level, arm and flight rules;
4. decide whether the output is the row's error event;
5. stop at 200 accepted, or declare `stratum not populated` when the budget of 10,000 candidates is spent;
6. apply the cap (at most 12 errors in 200) and join design and held-out into the result of qualification.

Q4 is a library. **It runs no job, draws no master and holds no calibration record**; the jobs of §8 steps 7 to 9 are the runner's.

## 2. The cost you should see first

Measured in L1's container on the placed bytes, one synthetic level per terrain: certifying a level takes 2.5 to 5.4 s; one level through the evaluator (1,000 resamples) takes 14.7 to 18.5 s. Your machine ran the class-20 probe about 1.26 times slower than the container.

| Rows | Accepted levels per ensemble | Core-days per ensemble, your machine (rough) |
|---|---|---|
| 1 to 14, level cases | 2,800 | 0.8 |
| 16 to 18, arm cases (25 levels each) | 15,000 | 4.3 |
| 19, low-information arms (2 informative levels each) | 400 | 0.1 |
| 20 and 21, flight B (7 arms of 25 levels) | 70,000 | 19.9 |
| 22 to 24, flight D (2 arms of 25 levels) | 30,000 | 8.5 |
| **Total** | **118,200** | **about 34** |

- **Design plus held-out is about 67 core-days on your machine**, before discarded candidates. Rows 15 and 25 are small and left out.
- **Discards add to it.** Every candidate is certified whether or not it is accepted, and a sample is drawn for every candidate (your Q2 decision 3). Acceptance rates are not known until a calibration record exists.
- **The flight rows are 85% of the cost.** They are fixed by the contract: 200 flights a row, each with every level of every arm.
- These are estimates from seven timed levels, not a benchmark. §8 step 10 (`resource_benchmark`) is the job that prices this properly.

This changes my answer to your platform question. Class 20 fits on your machine; **the two audits do not fit comfortably on one core of a machine that restarts.** Section 4 gives the options. None of them needs deciding before Q4 is built, but decision 2 below is shaped by it.

## 3. Decisions

**Decision 1. Two source files, one packet.** `f9/ensembles.py` (a candidate, a stratum, an ensemble) and `f9/qualification.py` (the caps, the join, the result). No placed file is edited.

**Decision 2. The candidate is the unit of work, and a stratum is defined by candidate order.** One function assesses one candidate and returns a self-contained record: its draws, its certified truth, whether it was accepted or why it was discarded, its near-θ counts, and if accepted the evaluator's output and whether that is an error. A stratum is then **the first 200 accepted candidates in candidate-index order**, with every earlier candidate counted. A candidate computed beyond the 200th acceptance is not part of the stratum.

Why it matters: a candidate depends only on (master, row, quota, index) and the calibration record. So a job can stop and resume, or run candidates on several processors, **and get the same stratum as a single uninterrupted run**. Without this rule the audits cannot be made restart-safe.

**Decision 3. Truth, row by row.** Where the contract names a certified truth, Q4 tests exactly that on the certifier's record. Level bands are the contract's. An arm's truth is the placed `arm_tier` on the certified level truths; a flight's is the placed `flight_b` or `flight_d` on those. Four phrases need a concrete reading, which I will put to L2 as readings:

| Row | The contract's phrase | Reading I propose |
|---|---|---|
| 8, 9 | "S > ε with both global terms ≤ ε" | On the certifier's record of the one contour: S > 2.0, and the map-side and contour-side global terms each ≤ 2.0 |
| 10 | "Δ* ≤ 1.1, with no component term for the island" | Δ* ≤ 1.1 and no 38-bond component term on either side |
| 22 | "the arm whose composition is not G carries 'follows rival' at an informative level" | `flight_d`'s list of follows-rival levels for that arm is not empty |
| 23 | "the drawn level is informative and carries 'follows rival' in the drawn arm; without that level both arms would witness" | The drawn level is the only follows-rival level in either arm, and each arm has at least three witnessing levels among the others |

**Decision 4. A flight's truth and output are computed as if qualification had passed.** The placed flight rules take a `qualification_passed` flag and return "no qualified scientific determination" when it is false. Inside the audits it is set true, for the truth and for the evaluator's output alike, because the audits are what decide it. The record says so.

**Decision 5. Error events are the contract's, and a halt is an error.** Rows 6 to 9: every output but the certified decisive label. Rows 1 to 5 and 10 to 14: the wrong decisive answer only; unresolved and not-informative rates are reported. Rows 16 to 23: the named arm or flight output. Rows 24 and 25: nothing capped, rates reported. **If the evaluator raises on an accepted case, the exception is recorded and counted as an error in that row**, as "halts count as errors in every row" requires. An exception while generating or certifying is not an evaluator error: it stops the job and is reported.

**Decision 6. Row 15's reference state is the certifier's.** For the constant, saturated and empty states the contract has the harness compute a reference state from the sample by §7's order, without the evaluator's cause field. The placed certifier already has that function (`reference_state`, on `continuous_sample_geometry` of the sample and the three persisted counts). Q4 uses it and counts the three error conditions as the contract lists them, once per case. Row 25 is reported in the same terms with no cap.

**Decision 7. The cap is an integer rule; the bound is reported.** A capped row passes when it has 200 accepted cases and at most 12 errors. I computed the one-sided 95% Clopper–Pearson upper bound by exact binomial sums: 0.0954 at 12 errors and 0.1014 at 13, so "at most 12" is the cap of 0.10. Qualification passes when every capped row (1 to 23) passes in the design ensemble **and** in the held-out ensemble. Any `stratum not populated` is a failed qualification. Quota and budget sizes are the contract's (200; 10,000; row 15 as four quotas of 50 from 2,500 each); tests use smaller numbers, and a record made with other numbers is marked and refused by the result function.

**Carried from the Q2 and Q3 notes, not new decisions:** one sample object goes unchanged to the certifier and the evaluator; candidate indices are monotone and include rejected candidates; the near-θ counts are taken for every candidate, discards included, and reported by row with row 25 apart; the strip fixture and the constant index use the synthetic-family route L2 cleared in Q3; nothing is taken from probe output.

## 4. Platform options (not for decision now)

| Option | What it does | Cost to the program |
|---|---|---|
| Run on your machine, several processors | Decision 2 makes this possible. With 8 logical processors the audits might take two to three weeks of continuous running; I have not measured how well this workload scales on it | The runner needs a parallel, resumable driver. Restarts cost time, not results |
| An always-on Windows machine with the same environment | Removes the restart problem; same canonical definition | Setting the machine up; the canonical test run repeated there |
| A cluster | Days instead of weeks | A second environment: its own canonical test run, and your ruling on which environment is of record. Results through exp and log are not bit-for-bit across platforms |
| Make the evaluator faster | Could cut the largest term | A change to placed source: its own L2 cycle, and the corpus and class 20 rerun |

The sizes themselves (200 cases a row, the flight rows) are the contract's. Reducing them is a contract change, not a reading.

## 5. What I will bring back

On your acceptance I build both files with tests, a mutation check and container records, and send L2 a round-1 packet in a fresh chat. The tests cannot run a stratum of record; they will run every row's logic on small quotas with synthetic calibration records, and the packet will say exactly what was and was not run.

**Please answer:** accept decisions 1 to 7, or name the ones you want changed.
