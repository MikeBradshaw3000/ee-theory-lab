# Ruling Record (DRAFT 1) — F9 Interpretation 004: the extent of class 20 on the noisy corpus classes (Contract F9 v0.7 §6.1, row 20)

**Authority, stated exactly.**
- Mike, 2026-12-03, on the Q3 build declaration: "Accept to decisions 1, 2, 3 and 5, and to deferring the extent of class 20 as Decision 4 proposes." Decision 4 deferred the extent to a costed proposal with L2's view, before any corpus job.
- L2's Q3 round-1 review (`L2_F9_Q3_ROUND1_REVIEW_2026-12-03_RECEIVED.md`, `b597881cdea6059a68d2caebd700bbeba72afad415df02e23c0f5147d88a04a2`, Q9): comparing fewer than every valid resample "narrows the literal requirement and therefore needs an identified interpretation accepted by Mike before the corpus job"; benchmark the canonical implementation and quantify exact reuse before proposing omitted comparisons. Its round-2 review (`L2_F9_Q3_ROUND2_REVIEW_2026-12-03_RECEIVED.md`, `21e26343e950daee299d4e2961f9297d8edaa3b942d1cf2b918518716002bd1a`, §5): exact reuse of identical computed regions does not itself narrow the extent.
- The costed proposal, L1 to Mike, 2026-12-07, on a timing probe of the placed bytes at `d2cd0624568ae4aca61b3cca05676991e909d5cb` run by Mike on the canonical machine (figures below).
- **Mike, 2026-12-07: "r = 20"**, choosing the proposal's option (c) with 20 rows.
- **This draft has not been reviewed by L2 and has not been accepted as a record by Mike.**

**Status:** a draft of an identified interpretation of the FROZEN contract (`FLIGHT_9_CONTRACT_v0_7.md`, SHA-256 `60cf50fc8936abef7f92ef20ad3ab7f6d12e6e1dbdbd2d8f963058c09e73d168`). The contract's bytes and identity are unchanged.

**What kind of record this is.** Interpretations 001 to 003 read text that could be read more than one way. This one is different and says so: **the sentence is clear, and this record sets a smaller extent than its words for six sets of cases, by Mike's ruling, because the extent as written is not affordable.** It is prospective: it is fixed before any corpus job exists, on timings of synthetic cases only.

**Scope.** Class 20 of §6.1, for the noisy classes (1, 2, 3, 4, 5 and 8) only. Nothing here touches the evaluator, the comparison class 20 makes, any other class, the flight, θ, ε, the resample count, the 95-of-100 rule, or what any case must return.

## The sentence

§6.1, row 20: "pruned against unpruned search, on every point map and every valid resample of every class | the same decision in each; the same minimizer where Δ ≤ ε".

## Why the words cannot be met as written

Measured on the canonical machine, 2026-12-07, on one synthetic case of each noisy set (a synthetic calibration record and a test master; not a job of record), one map through both searches: about 42, 52 and 40 s on TB's three sets, 23 s on TA, 1.4 s and 0.05 s on TD-4-2's two. Of a case's 1,000 declared resample rows, the number computing distinct regions was 1,000 on every TB and TA set, and 823 and 788 on class 8's two sets. A hundred cases of each set as written: about 1.58 × 10⁷ s, **183 days of one core**. Class 8 alone, as written: about 1.4 days. The figures are means of four maps a set and are rough.

## Point 1 — where the words stand as written

- **Every deterministic class and class 19's levels:** the observed map and every resample row, by comparing one row of every distinct computed region and accounting for every row (`corpus.search_coverage`; Q3-11 as amended). Unchanged.
- **Class 8, both sets, all 100 cases of each:** the same. Every observed map and every row.

## Point 2 — the extent for classes 1 to 5

For every one of the 100 cases of each of the four sets (classes 1 and 2 share one; 3; 4; 5), class 20 compares:

1. the observed map; and
2. **rows 0 to 19 of the case's declared resample stream** (`evaluator.resample_multiplicities` of the case's evaluator key), taken as they come.

A row whose map is not informative has no search to compare; it is one of the twenty all the same, is reported as such, and is not replaced by a later row. Rows of one computed region are compared once.

That is 21 maps a case: 6,300 on TB and 2,100 on TA. Estimated cost with class 8 as written: about 5.2 days of one core on the canonical machine.

## Point 3 — the rule is fixed, and failing it is failing

- The number 20 and the choice of rows were fixed on 2026-12-07, before a calibration record, a master or a corpus case of record existed. **They are not to be changed after any corpus output exists**, in either direction, except by a new ruling made without reference to that output.
- Any difference on any compared map is a failure of class 20, as the contract states it. The 95-of-100 rule does not apply to class 20.
- A case's record names the rows compared, the regions, the rows that were not informative, and every difference.

## Point 4 — what a pass then says, and does not say

A pass says: on the observed map and the first twenty resample rows of every case of classes 1 to 5, on every map of class 8, and on every map of the deterministic classes, the pruned search and the unpruned search gave the same decision, and the same minimizer where Δ ≤ ε.

It does not say "every valid resample of every class", and **the record of qualification is to state the extent in those terms and cite this record.** The 980 rows a case of classes 1 to 5 leaves uncompared are not covered by reuse, by argument, or by the deterministic classes.

**Why Mike judged the smaller extent enough** (his reasons, as L1 put them to him; they are reasons, not a proof):
- The pruned search examines a subset of the contours the unpruned search examines. A pruning fault can therefore turn a compatible map into an adverse one and cannot do the reverse.
- A fault frequent enough to change a level's result under the 950-of-1,000 rule would show on a large share of maps, and 8,400 compared maps would show it. A fault on 1 map in 1,000 would be seen with probability about 0.998 on TB and 0.88 on TA if the compared maps were independent; they are not (a case's rows resample the same 40 seed maps), so those figures are upper estimates.
- The deterministic corpus exercises each pruning mechanism by construction (class 23), and the endpoint conventions are tested by fault injection.

## Point 5 — a fuller comparison later

Comparing more rows later, up to the contract's words, tightens the record and is not barred by this one. It is not required for qualification. If a later, fuller comparison finds a difference, that is a failure of class 20 found late: it comes to Mike, and nothing that rested on the earlier pass is to be treated as unaffected until he has ruled.

## Consequences

- No placed byte changes. `corpus.search_coverage` and `corpus.pruned_against_unpruned` already take the rows they are given; the runner selects rows 0 to 19 for classes 1 to 5 and every row for class 8.
- **Runner obligations added:** implement Points 1 to 3 exactly; refuse any other extent for a job of record; write the extent and this record's identity into the corpus job's record; make the job resumable case by case, since it runs for days on a machine that restarts.
- The timings above are of synthetic cases. Under the real calibration record the cost may differ; a different cost is not a reason to change the extent after output exists (Point 3).
- The probe's output as Mike pasted it is kept as `f9_class20_timing_probe_canonical_2026-12-07_RECEIVED.txt`, with the probe script, for placement with this record.

*Draft 1 by L1, 2026-12-07. Not reviewed by L2. Not accepted by Mike as a record.*
