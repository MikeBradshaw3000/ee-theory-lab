# Ruling note to L1 — Flight 10 Part A and Part B, draft 2

**9 December 2026 · From Mike, Theory Architect · To the Flight 10 L1 chat**

Give receipt first: SHA-256 and byte size of this note, before acting on it.

## Documents ruled on

| Document | SHA-256 | Bytes |
|---|---|---:|
| F10_MEASUREMENT_DECLARATION_AND_DESIGN_DRAFT2_2026-12-08.md (Part A) | dabd38ea389d809edd5848967ccc2cd3e2d7851ce8a67e76a7e06084de4f03e6 | 22,971 |
| Q_ALLOCATION_PROSPECTUS_DRAFT2_2026-12-08.md (Part B) | d67dace7dd93d6777a4c03d2bfa55436c2e24f6e8170b89709535e6d9b5f14da | 19,686 |
| L2_Q_ALLOCATION_PROSPECTUS_DRAFT2_SHORT_ROUND_2026-12-09.md (L2 return on Part B) | 40e605aedddfcf8d051747b408d112236ec198b9b07bd4102dd1d19f4534f5fc | 14,192 |

Source pin for both: ee-theory-lab at d8b6f4cc1b02a48cf6cfbdcfedce79bf8e904945.

## Part B — accepted and held

1. I accept Part B draft 2 as the Q prospectus of record. L2 returned SOUND on all five questions with no required changes.
2. It is held. It authorizes no contract, no implementation and no run. Nothing is to be built for it.
3. The indicator test comes first. Neither its completion nor any result from it authorizes Q. Q moves only on a separate ruling from me.
4. Its standing is as it states: a common-increment first step on two declared maps. It does not test separate writes to viability, cost and reinforcement, and the two maps do not isolate alignment.

## Part A — accepted; draft the contract

1. I accept Part A draft 2 as the measurement declaration and design for the Flight 10 indicator test.
2. One correction to my earlier ruling note. It described these arms as "mostly floor-driven." That description is withdrawn. Your qualification in section 1 stands: the floor's share of the mean hazard is about .22 in the low-target, high-gain arm, and the primitive does not label event causes. No setting changes.
3. Draft the contract for the indicator test from Part A draft 2. The contract fixes what draft 2 declares and adds only what a contract needs.

### What the contract must hold fixed

- The three measurements, the reference of independence between whole cell histories, and the two-replica estimator, exactly as declared.
- D1 as the single primary endpoint for the lattice question; D2, D2a, the lag components and D3 reported, not gated.
- The thirteen planted cases, their tolerances, the deterministic fixtures and the recorder on/off checks.
- The lattice settings, the nine-candidate floor calibration, the match requirement, the budgets and the stream declaration.
- The three terminal outcomes and their rules. No extension, added gain, lag selection or rerun after any outcome.
- The scope: weak coupling at g = .1 and .2, conditions fixed and uniform, Q off. The test supports no claim about coherence, a collective mode or a transition.

### What the contract adds

- Where the successor code and records live in the repository, and the names of its specification and record types. Propose this; I will rule on it.
- The order of execution: deterministic checks, qualification against planted truth, calibration, evaluation. State what stops the sequence.
- The modules to be written, each to be reviewed by L2 before placement.
- The execution record and the final report's contents, leading with qualification and then the lattice ordering.
- A statement that the placed F9 step is imported unchanged, and that no Flight 9 qualification or result is inherited.

### Discipline

- Source before pen: fresh clone, confirm HEAD at the pin above, record the tree.
- If drafting the contract shows that any declared item must change, stop and bring the change to me with the reason. Do not make it in the contract.
- Outcomes are reported as produced or not produced at the declared resolution.
- The contract draft goes to L2 before I ratify it. Nothing is built or run until I ratify and freeze it.

## Filing

Prepare the list of files to be placed in the repository for this stage, with hashes and sizes: both draft 2 documents, both of my ruling notes, the direction, and L2's returns. I make the commits.

## Next

Return the contract draft, draft 1, with its SHA-256 and byte size. I will route it to a fresh L2 chat.
