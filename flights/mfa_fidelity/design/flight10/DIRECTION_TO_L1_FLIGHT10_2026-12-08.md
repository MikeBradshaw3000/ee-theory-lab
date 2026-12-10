# Direction to L1: Flight 10, the indicator test, and a paper design for Q

*From Mike, for a fresh L1 chat. 8 December 2026. Drafted by Claude in the discussion chat and revised against L2's return of the same date, which is attached: `L2_F10_QUICK_TEST_CONSULTATION_RETURN_2026-12-08.md` (SHA-256 8b8a8f6786071f49a9e948d8ae144b42c9c9819fe9992e9bad5313538045d52e, 39,021 bytes). L2's verdicts on all four questions: ACCEPTABLE WITH CHANGES. This direction asks for two short documents for my ruling. It authorizes no build, contract or run.*

**Start from** main at `d8b6f4cc1b02a48cf6cfbdcfedce79bf8e904945`, the Flight 9 close. Clone fresh and confirm HEAD. Read L2's return in full before drafting. Flight 9 is closed: do not reopen it, complete its qualification apparatus, or inherit a qualification result that never existed.

## Part A. Flight 10: a small test of dependence measurements

**The question.** Do a few declared measurements of dependence among cells behave as their definitions say on constructed records, and how do they behave under the placed activation rule at approximately matched activity? It is a test of measurements under ordinary activity coupling. It claims nothing about coherence, Ψ, a collective mode or a second transition.

**Return a short measurement declaration and design note for my ruling, before any code.** It follows L2's return, Q1, Q2 and Q4(A).

1. **Each measurement stated exactly:** formula, normalization, which pairs of cells, lags or windows and the window operation, observation segment, reference, estimator, uncertainty, and the branch where it is undefined. Keep signed estimates; do not clip at zero.
2. **The zero is independence between whole cell histories.** Each cell keeps its own activity level and its own persistence. Shuffling single ticks is not the reference.
3. **Measurements 1 and 2 are related by an exact identity** (L2's Q2.1). Keep both only as neighbour pairs against all pairs, and say what their contrast measures. Name the second for what it is: excess variance of the total count.
4. **The third measurement needs a concrete temporal definition** and its own planted cases. Sameness of a cell with itself over time, and recurrence of whole maps, both fail L2's counterexamples. L2's candidate is lagged covariance between neighbouring cells at a few positive lags. If no sound definition fits the small scope, bring that back to me. Do not fill the slot with a duplicate.
5. **Qualification against planted truth:** L2's panel in Q2.4, fixed before any scored run. Independent records, including independent persistent cells; a shared-mixture family with analytic answers; shared records with no memory against a planted persistent joint process; one local-against-distant construction; degenerate cases; a short history scored directly and through the recorder.
6. **The lattice step is a prediction, not planted truth.** Uniform conditions. A few interior target activities, each checked as attainable (L2's Q1.2 gives the ceiling). A finite set of floor and gain settings. A separate bounded calibration on its own streams to match expected activity, then evaluation on unused streams. Report every arm's achieved activity; a failed match stays visible. No online adjustment and no discarding of runs. The g = 0 world, started from its stationary distribution, is the lattice's independent reference.
7. **Label worlds by their actual floor and gain.** A hazard share may be reported as a diagnostic. The rule does not label events by cause.
8. **New execution only as needed.** Import the placed `step` unchanged. Declare and validate a successor run specification and record. Check the recorder against direct computation and show it leaves the trajectory unchanged. Do not label these outputs as Flight 9 run records.
9. **Fixed budget and three terminal outcomes.** Settings, seeds, duration and calibration attempts are fixed in advance. The lattice result is ordered, not ordered, or cannot tell. An unresolved result closes the test; it does not extend it. Report qualification against planted truth and the lattice ordering as two separate rows.

## Part B. A paper design for Q, in parallel

**The question.** What does activity-directed allocation do to a specified measure of unevenness of conditions, relative to equal allocation of the same declared write budget? No measure of coherence is needed and nothing is claimed about P4.

**Return a concise prospectus for my ruling.** It will go to L2 before any contract. It follows L2's return, Q3 and Q4(B).

1. **The object and the contrast.** One primary quantity: a base across cells, imbalance among the bases within a cell, or the composed field. State absolute or relative. Distinguish the directed world against its own start from the directed world against the evenly written one.
2. **Heterogeneous starting conditions,** since unevenness that starts at zero cannot be reduced.
3. **The declarations:** the action event; per-base write equations in the coordinates (v, u, r) with u = 1 − c and the signs consistent; update order; how floor-supported activity is treated; decay and clipping; fixed controls.
4. **The budget, exactly.** By base and by time, and whether equality is of proposed or retained writes. Say which design it is: a prescribed common budget, or the directed arm's realized budget redistributed evenly.
5. **The arithmetic audit of L2's Q3.2,** and what remains to be found once the arithmetic is taken out.
6. **Which kind of Q it is:** a reduced common-increment candidate with limited claims, or differentiated channels, and how it relates to the placed form.
7. **What each possible result would mean,** including no difference at the declared resolution, and unresolved.

**My standing direction on the bases:** v, c and r are the paper's proposal. A flight with Q on declares its set of bases and how activity writes to each. A rival set may run as its own arm and is not required.

## Not to be carried in

- "Good conditions mean writes add least." Under the product the opposite can hold. It is withdrawn as a premise.
- Any requirement that all three measurements rise, or that agreement between the first two counts as independent support.
- The fading-trace experiment and its stronger controls. It remains a later candidate.
- Coherence, additional modes, transitions, P4, Annex material, manuscript content and field material.

The indicator test coming first is my choice of order. It is not a logical prerequisite for the Q question, and no result of it authorizes Q.
