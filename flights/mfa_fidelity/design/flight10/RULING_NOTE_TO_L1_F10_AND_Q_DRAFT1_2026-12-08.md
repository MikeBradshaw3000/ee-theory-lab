# Ruling note to L1: Flight 10 draft 1 and the Q prospectus draft 1

*From Mike, for L1 in the Flight 10 design chat. 8 December 2026. Drafted by Claude in the discussion chat. It rules on the two drafts and asks for one revision of each. It authorizes no code, contract or run.*

**Documents ruled on, by identity.**

| Document | SHA-256 | Bytes |
|---|---|---:|
| `F10_MEASUREMENT_DECLARATION_AND_DESIGN_DRAFT1_2026-12-08.md` (Part A) | `4fbf6e9a0cf96e3d097f0e4a380b39334d6248eaaddd84071677c03bb07d7a41` | 18,681 |
| `Q_ALLOCATION_PROSPECTUS_DRAFT1_2026-12-08.md` (Part B) | `a7062f8bf8b66b22aaa7c2340640618f47a2614c388eedbc289f913b70782bf8` | 13,847 |
| `L2_F10_Q_ROUND2_RETURN_2026-12-08.md` | `6571b7702c57ac24935218c7a37331ffd4069cf83902edbc7da1a3e38bf33a0e` | 29,293 |

## Part A. Accepted, with these changes

Return a draft 2. The measurements, the replica estimator, D1 as the primary lattice endpoint, the grid, the budgets and the terminal outcomes stand as drafted.

1. **L2's four changes (its F10-1 to F10-4):**
   - add the precision forecast for the shared-Markov cases and state that qualification at ±.010 does not establish sensitivity to the lag-16 signal; keep 24 pairs and the tolerance;
   - add the coupled-sensitivity forecast for the floor grid; keep nine points and failed matching as a visible terminal outcome;
   - present the study as qualification of measurements first, with the lattice ordering as a bounded and analytically expected application;
   - replace the period-two fixture with L2's period-three fixture; state the dependent checks as dependent; keep "not ordered at the declared resolution" throughout.
2. **State two limits of scope.**
   - Gains of 0.1 and 0.2 are weak coupling. The result speaks to faint dependence under mostly floor-driven activity and to nothing nearer the activation boundary.
   - The estimator needs two independent copies of the same world. It qualifies the measurements in the lab. It is not a method for a single record, and the draft should say so.
3. **State what D3 is not.** It measures the strength of dependence between neighbours across the three lags. It does not measure how long a pattern lasts.

No further L2 round is needed for Part A unless a change goes beyond these. After draft 2, the next step waits for my direction.

## Part B. Not accepted as drafted. Revise.

The draft is careful and its limits are honestly stated. Three things lead me to ask for a revision.

- On the one map chosen, the sign of the result follows from the map. L2's forecast shows it.
- The comparison does not identify what feedback contributes, and that is the part not settled beforehand.
- A single map invites a general reading that one map cannot support.

**Return a draft 2 with these changes.**

1. **Add the frozen-read comparison (L2's Q-4).** Activity-directed writes accumulate as before, while the conditions read by activation are held at their starting values. The contrast with the evolving-read process is the estimate of feedback's contribution. Their budgets may differ; say so, and do not call it an equal-budget comparison.
2. **Add a second starting map** in which the three conditions rise and fall together across cells, beside the present complementary map. State the forecast for each before any run. The purpose is that no single result is read as "Q reduces unevenness" or the reverse.
3. **Lead with the forecasts (L2's Q-1).** Give the quantitative forecast for each map and each read, separate the variance of mean writes from the expected variance of realized writes, and describe the experiment as a bounded check of those forecasts and of what they omit.
4. **Lead with the directly observed endpoint (L2's Q-3):** the change in raw viability variance, with equal allocation as its exact budget-reference reading under these declarations.
5. **Remove "nearly frozen" as a premise (L2's Q-1).** State the predicted relative change in the product.
6. **Add the floor-only limiting calculation (L2's Q-2)** and keep a resolved small effect distinct from an unresolved one.
7. **Name it for what it is:** a common-increment first step. It does not test separate writes to v, c and r. That is a later design and is not to be added here.
8. **Keep** the action unit, the retained floor-supported activity, no decay, no clipping, the stated gain, write size and horizon, and the single primary quantity.
9. **State the new size:** two maps by two reads, with the repetition count for each and the total.

Draft 2 of Part B goes to L2 for one short round before it returns to me, since the second map and the frozen-read arm are new.

## Standing

The indicator test comes first by my choice of order. Neither its completion nor any result of it authorizes Q. Nothing here is a contract.
