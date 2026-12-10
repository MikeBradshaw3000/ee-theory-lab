# L2 return — Flight 10 quick indicator test and the proposed question for Q

**Date:** 8 December 2026.  
**Register:** off-protocol consultation, advisory only.  
**For:** Mike, to direct a fresh L1 chat.  
**Repository inspected:** `d8b6f4cc1b02a48cf6cfbdcfedce79bf8e904945`.

This return answers Q1–Q4 of the supplied consultation. It changes no placed source or frozen text and grants no build, contract, or execution authorization.

## Receipt and evidence

| Item | Verified value |
|---|---|
| Received consultation | `L1_TO_L2_F10_QUICK_TEST_CONSULTATION_2026-12-08.md` |
| SHA-256 | `8b0af347bec5920e28b9300a2dce932f81b1f560f09adfccfe4a3613d3004fb4` |
| Size | 6,564 bytes |
| Line endings | LF; no carriage-return bytes |
| Fresh remote `main` | `d8b6f4cc1b02a48cf6cfbdcfedce79bf8e904945` |
| Clean detached checkout inspected | `d8b6f4cc1b02a48cf6cfbdcfedce79bf8e904945` |
| Commit tree | `533d735a5d1efbab9f074191aa07d9cf90dd9b78` |
| Commit time | 8 December 2026, 11:00:17 America/New_York |
| Commit subject | CLOSE Flight 9: discontinued at the Q3 placement, before canonical execution |

I cloned the repository, independently checked remote `main`, and read the cited material at that commit. This was a source and design review. I ran no lattice experiment, scientific job, or test suite. The equations and small numerical examples below are analytical deductions; elementary arithmetic was checked separately. They are not results of Flight 10. Exact identities of the cited repository files appear in the source register.

## Verdicts

| Question | Verdict | Main reason |
|---|---|---|
| **Q1 — Is the quick test well posed and bounded?** | **ACCEPTABLE WITH CHANGES** | The small scope is appropriate. Define independence over cell histories, match expected activity through separate calibration, and treat the lattice ordering as a prediction to test. Give “cannot tell” a terminal place at a fixed budget. |
| **Q2 — Are these sensible, distinct indicators, and what qualification is proportionate?** | **ACCEPTABLE WITH CHANGES** | Local covariance and excess total-count variance are useful but algebraically related. The third indicator needs an exact temporal definition and its own planted answers; synchrony alone does not imply persistence. A small fixed qualification panel is sufficient for the stated claim. |
| **Q3 — Can the Q question fail, and is equal spread the right comparison?** | **ACCEPTABLE WITH CHANGES** | Equal spread is a suitable comparator for allocation at a declared budget. Specify the unevenness measure, initial conditions, per-base budget and timing, and distinguish arithmetic consequences from a finding about feedback. |
| **Q4 — What should a fresh L1 be told?** | **ACCEPTABLE WITH CHANGES** | Prepare the bounded indicator test and the parallel Q paper design with the corrections below. Preserve the chosen small scope and the separation between advice, Mike’s direction, and subsequent authorization. |

**Recommendation:** proceed toward the quick test. Its useful result is a qualified, limited account of what these measurements detect, followed by a test of their behavior under the placed activation rule. Develop the allocation question for Q on paper in parallel. Neither task needs to establish coherence, a collective mode, or a second transition.

## 1. What the pinned source establishes

The consultation’s account of the Flight 9 close is supported. Mike’s decision was made on 7 December and entered through the 8 December commit. The close preserves the frozen contract and placed implementation, records that canonical qualification and scientific execution did not occur, and leaves no qualification result or B/D determination to inherit. It expressly requires new measurements to receive their own appropriate qualification. [R1 §§1–2, 5–6, 10][R1]

Three source details should be carried accurately into the next brief:

| Consultation point | Pinned-source finding and consequence |
|---|---|
| `step` accepts a declared floor and gain | Correct. The primitive accepts `eta_floor`, `g`, `lam`, `mu`, and `dt`; it does not itself validate the proposed scientific parameter domain. A new wrapper must validate its declared inputs. [R2, `activation_probability` and `step`][R2] |
| No runner is placed | Correct for the Flight 9 job runner and authorization kit. There **is** a placed single-run executor, `run(spec, arm)`. Its specification fixes the floor to the realization value or zero and its execution/serialization is bound to F9 declarations. The successor needs its own specification and record, while importing the unchanged step primitive. [R1 §6][R1]; [R2, `F9RunSpec`, `run`, `run_header`][R2] |
| Indicator 2 is available from the record; 1 and 3 need more recording | Correct for indicator 2 as excess variance of the instantaneous total count: use the count series **and** each cell’s `A_W1` over the same observation tail. The saved summaries do not recover general neighbor coincidences or lagged joint histories. Indicators 1 and a substantive intercell version of 3 require new accumulation or recording. [R2, run-record documentation, `_Windows`, `F9RunResult`][R2] |

The existing windows of 1, 10, and 100 use **active at any tick in the window**, not average activity. Reusing those widths does not automatically adopt the right temporal measurement for this study. The window operation and the window width must both be declared. [R4 §2.11][R4]

These corrections do not require editing F9 or completing its abandoned runner. They identify what the small successor must supply.

## Q1. Well-posedness, zeros, activity matching, and bounds

**Verdict: ACCEPTABLE WITH CHANGES.**

### 1.1 The appropriate zero preserves each cell’s own temporal behavior

“Independent timing” should mean independence **between cell histories**, while allowing persistence within a cell. Writing the observed history of cell $i$ as $X_i(0:T)$, the reference is

\[
P\{X_1(0:T),\ldots,X_N(0:T)\}
=\prod_i P_i\{X_i(0:T)\}.
\]

Each marginal history law can retain its activity level, spell structure, and temporal dependence. This makes “beyond each cell’s own persistence” a coherent reference. Independently shuffling individual ticks within each cell preserves its activity count but destroys its persistence, so it is not a sufficient reference for the third indicator.

A zero is an expected or reference value, with finite-record scatter. It is not a demand that every independent realization return exactly zero. Preserve signed estimates and their uncertainty; clipping negative estimates to zero would distort the null.

The observation protocol must address common trends. Independent cells following the same startup or external time trend can look correlated when their records are pooled across time. For this small experiment, fixed controls and a declared approximately stationary observation segment are the straightforward choice. Whole-history surrogate methods, if used, need an explicit stationarity and boundary convention; they are not automatically valid for arbitrary transients.

### 1.2 The native independent reference has an exact discrete-time answer

For the placed synchronous rule with $g=0$, define

\[
a=1-e^{-\eta_{\rm floor}\Delta t},\qquad
q=1-e^{-\mu\Delta t}.
\]

Then an independent cell’s stationary occupancy is

\[
p=\frac{a}{a+q}.
\]

This is implemented in `stationary_pi1`. It is not the continuous-time expression $\eta/(\eta+\mu)$. With the retained $\Delta t=1$, the floor for a target occupancy is

\[
\eta_{\rm floor}(p)
=-\log\!\left(1-\frac{qp}{1-p}\right).
\]

At the placed $\mu=0.2$, $q=0.181269246922018$. Finite nonnegative floors permit $p=0$ and interior targets

\[
0<p<\frac{1}{1+q}=0.846547053185086.
\]

The upper limit arises because deactivation and reactivation cannot occur in the same synchronous tick. A stationary coupled arm obeys the same ceiling: its activation inflow cannot exceed $1-p$, while its deactivation outflow is $qp$. Thus target feasibility must be checked rather than presumed. These formulas are deductions from the placed step and constants. [R2, `stationary_pi1` and `step`][R2]; [R3, constants and `q_deact`][R3]

The $g=0$ world is independent when the initial cell states and subsequent cell innovations are independent, with no shared adaptive control. Use its stationary product initialization or explicitly handle the transient. The placed `stationary_floor` initialization is stationary for the floor-only reference; it is generally only an initial distribution for a coupled arm. [R2, `initial_state` and `run`][R2]

A correct $g=0$ result establishes an implementation and negative-reference check under that observation protocol. It does not establish sensitivity to every dependence pattern, and a positive coupled-world score does not acquire a higher organizational meaning from this comparison.

### 1.3 Match expected activity before evaluation

Comparing different floor/gain settings at approximately the same expected activity is sound for the proposed descriptive comparison. It does not make the dependence of those worlds known in advance.

Use a small, bounded calibration stage:

1. Declare a few interior target occupancies, a finite set of gain settings, and a fixed uniform condition field.
2. Use separate calibration streams to choose a floor for each setting. Record the search budget and an unattainable-target branch.
3. Freeze those parameters, initialization, burn-in, observation period, and an activity-match tolerance.
4. Evaluate on unused streams and report every arm’s realized activity and uncertainty. A failed match remains visible and limits the matched-activity conclusion.

This is a modest calibration/evaluation separation, not the large audit program abandoned with F9. An analytical or closure estimate can initialize calibration; it cannot certify the coupled lattice’s actual stationary occupancy.

Do not adjust floors online to keep the active count fixed, discard evaluation runs whose means differ, or select matched trajectories afterward. Those procedures change the question. Holding the instantaneous total count fixed would itself introduce dependence: the total-count variance would be zero even while individual cells fluctuate.

By contrast, subtracting each observed cell’s marginal activity when computing a covariance is legitimate statistic construction. It is different from selecting worlds on their realized outcomes.

The resulting comparison follows a declared path through **both** floor and gain. Describe it as dependence at approximately matched mean activity, not as the total effect of changing $g$ while every other input stays fixed.

### 1.4 A larger neighbor term does not plant the indicator order

The synthetic records in Step 1 can have an analytically known order. Step 2 has a **mechanistic prediction**: the selected measurements are expected to increase along the declared parameter path. That prediction is not established by calling the worlds ordered.

Increasing gain while reducing the floor changes interacting hazards and temporal behavior. None of the supplied declarations proves that all three measurements, especially a duration measure, must rise monotonically. If a qualified measurement fails to order those lattice worlds, the immediate result concerns the ordering prediction for that measurement and path. It is not automatically a detector defect.

“Neighbor share” also needs a definition. The placed code draws an activation from the combined probability

\[
1-e^{-(\eta_{\rm floor}+g\lambda_i d_i)\Delta t};
\]

it does not label events by cause. A ratio of accumulated neighbor hazard to total hazard, evaluated over eligible inactive cells, can be a declared diagnostic. It is a hazard share, not an observed fraction of events known to have been caused by neighbors. Merely quoting $g$ supplies neither quantity. The simplest primary labels are the actual floor and gain settings, with the intended contribution diagnostic reported separately. [R2, `activation_probability` and `step`][R2]

### 1.5 Keep the bounds and make the stopping condition complete

Three declared measurements, uniform conditions, no boundary search, and no audit ensembles are appropriate bounds. Add fixed limits on settings, seeds, duration, and any calibration attempts. The study closes at that budget with **ordered, not ordered, or cannot tell** as terminal outcomes. An unresolved result must not trigger extensions until the desired ordering appears.

## Q2. The three indicators and proportionate qualification

**Verdict: ACCEPTABLE WITH CHANGES.**

### 2.1 The first two are different spatial summaries of the same covariance structure

Let $p_i=E[X_i(t)]$, let $S(t)=\sum_iX_i(t)$, and let $E$ be the set of unordered neighbor pairs. An unnormalized version of the first measurement is

\[
D_1=\frac{1}{|E|}\sum_{(i,j)\in E}
\left(E[X_iX_j]-p_ip_j\right).
\]

The proposed excess total-count variance is

\[
D_2=\operatorname{Var}(S)-\sum_i p_i(1-p_i)
=2\sum_{i<j}\operatorname{Cov}(X_i,X_j).
\]

Consequently,

\[
D_2=2|E|D_1+
2\sum_{\substack{i<j\\(i,j)\notin E}}
\operatorname{Cov}(X_i,X_j).
\]

These are exact population identities, not empirical findings. With consistently centered sample covariances and the same variance divisor, an analogous identity holds exactly for the finite record.

The measurements are **not redundant** if the first is restricted to neighbors and the second includes all pairs: their contrast can describe the spatial reach of covariance. If the first instead averages all pairs with equivalent weights, the two become rescalings of one another. Their agreement under an exchangeable shared-signal construction is therefore expected by arithmetic, not two independent confirmations.

For a homogeneous population the independent baseline is $Np(1-p)$. For cell-specific marginals it is the sum above; replacing it with a baseline based only on the global mean changes the reference. Declare normalization before comparing activity levels: raw covariance has an activity-dependent scale, and normalized measures become undefined or unstable near zero variance.

Call indicator 2 **excess total-count variance** if that is the actual formula. Coordinated increments would be a different quantity:

\[
\operatorname{Var}(\Delta S)-\sum_i\operatorname{Var}(\Delta X_i)
=2\sum_{i<j}\operatorname{Cov}(\Delta X_i,\Delta X_j).
\]

Either can be studied, but the word “change” must not substitute for deciding which is intended.

### 2.2 A small planted family can give exact answers for the zero-lag measures

For each tick independently, draw a common switch $B_t\sim\mathrm{Bernoulli}(\theta)$, a common state $Z_t\sim\mathrm{Bernoulli}(p)$, and independent states $Y_{it}\sim\mathrm{Bernoulli}(p)$. Set

\[
X_i(t)=B_t Z_t+(1-B_t)Y_{it}.
\]

Every cell retains mean activity $p$. For distinct cells,

\[
\operatorname{Cov}(X_i,X_j)=\theta p(1-p),\qquad
D_2=N(N-1)\theta p(1-p).
\]

Thus $\theta=0$, intermediate values, and $\theta=1$ give genuinely planted independent, mixed, and fully shared answers. A few activity levels suffice to test the declared scaling. The finite-record estimator and its uncertainty still need checking; population identities do not make noisy sample rankings exact.

This family has **no temporal memory at any positive lag**, whatever $\theta$. It demonstrates why the instruction that every indicator should be high on “fully shared” records cannot stand without a temporal qualification.

### 2.3 The third indicator needs a definition that survives two simple counterexamples

**Additive map overlap can be only individual persistence in disguise.** For example,

\[
\frac1N\sum_i E[(X_i(t)-p_i)(X_i(t+\ell)-p_i)]
\]

is entirely a sum of individual autocovariances. A reference preserving each cell’s own temporal behavior preserves this quantity. Its excess over that reference is zero, even when the cells are strongly dependent. An additive same-cell matching score has the same problem.

**Whole-map recurrence can confuse restricted variety with memory.** Take two cells at activity $1/2$, with each tick independently either `00` or `11`. The cells are perfectly synchronous but the maps are independent through time. At every positive lag, the probability of the same map recurring is $1/2$. For two independent fair cells it is $1/4$. The recurrence excess is therefore $1/4$ at every lag despite there being no temporal memory to measure.

These examples rule out two easy interpretations of the current phrase. They do not rule out a useful third measurement.

A compact candidate is a declared summary of **lagged cross-cell covariance**, such as neighbor $\operatorname{Cov}(X_i(t),X_j(t+\ell))$ at a few positive lags. Another is persistence of an explicitly defined joint-pattern variable with an appropriate recurrence baseline. L1 should choose the formula and name what it measures. A lagged cross-cell score detects temporal dependence between cells; it does not, by itself, identify a stable spatial pattern or a collective mode.

Separate amplitude from duration. A stronger shared signal can increase a lagged covariance without lengthening its decay time. Therefore the third measurement needs its own temporal planted cases and expected answers. It should not be required to increase merely because the instantaneous mixture becomes more shared.

The $g=0$ reference at matched activity also need not reproduce the single-cell spell structure of a coupled arm. Where the third measurement claims to remove individual persistence, that removal must follow from its formula or a suitable marginal-history reference, not from activity matching alone.

### 2.4 Qualification can remain small

The minimum useful panel is a fixed set of constructions, each chosen for a specific ambiguity:

| Construction or check | What it establishes |
|---|---|
| Independent records at a few activity levels, including independent persistent cells | Zero behavior and uncertainty without mistaking individual persistence for intercell dependence |
| A declared shared-mixture family with analytic answers | Scale, sign, and ordering for the zero-lag measurements |
| Shared iid records versus a separately planted temporally persistent joint process | Whether the third measurement detects its claimed temporal property |
| One local-versus-distant correlation construction | Whether retaining both indicators 1 and 2 supplies the intended spatial distinction |
| Degenerate activity or insufficient transitions/windows | Correct “undefined” or “cannot tell” behavior rather than artificial zeros or passes |
| A short retained history scored directly and through the proposed recorder | Correct accumulation, with recording leaving the state path and dynamics random stream unchanged |

The construction parameters, expected values or ordering, tolerance, and a finite number of independent repetitions should be fixed before scored evaluation. Repetitions should support the uncertainty actually claimed; this return imposes no arbitrary large seed count or population error cap.

Use independent runs as the primary replication unit. Cells and neighboring ticks are not independent replicates under the alternatives. Predeclare the ordering contrasts and any meaningful resolution; distinguish a resolved reversal from an interval too wide to tell. If several windows are shown descriptively, do not select the most favorable one afterward as the success criterion.

Separate two report rows: **qualification against planted truth** and **the lattice ordering result**. A failed former row and an unexpected latter row have different meanings. The scope is sensitivity to the declared dependence families, not detection of every possible dependence. Pairwise covariances can all vanish in a jointly dependent system—for example, independent fair bits $A,B$ together with $A\mathbin{\mathrm{XOR}}B$.

## Q3. The proposed question for Q

**Verdict: ACCEPTABLE WITH CHANGES.**

The question is suitable for a small paper design. It can have a substantive answer once the declarations leave something to discover. The equal-spread arm is appropriate for:

> What does activity-directed allocation do to a specified measure of unevenness, relative to equal allocation of the same declared write budget?

That comparison is sufficient for this bounded question. It need not become a test of P4 or coherence, and it does not require a rival composition by default.

### 3.1 Identify the object and the contrast

“Unevenness of conditions” can refer to each base **across cells**, imbalance among the three bases **within a cell**, or unevenness of the composed $\lambda$ field. These are different outcomes. Reducing within-cell imbalance can increase between-cell disparity. Uniform additions to each base need not preserve the spatial variance of their nonlinear product.

Choose one primary quantity and report the base-specific information needed to interpret it. Also distinguish

\[
U_A(T)-U_A(0)
\quad\text{from}\quad
U_A(T)-U_U(T),
\]

where $A$ is activity-directed and $U$ is uniform allocation. The first asks whether the directed world became more or less uneven. The second asks what allocation changed relative to the comparator. They can have opposite signs.

Use the favorable substrate coordinates $b=(v,u,r)$, with $u=1-c$. An improving write to cost is $\Delta c<0$, corresponding to $\Delta u>0$. The product and write signs must use this translation consistently. [R5 §§1.4, 2.1, 4.4][R5]

### 3.2 Audit the arithmetic before calling a sign a discovery

For one scalar base $b_i$, define raw spatial variance $V(b)=N^{-1}\sum_i(b_i-\bar b)^2$. With actual additive increments $w_i$ before any separate clipping or loss,

\[
V(b+w)-V(b)=2\operatorname{Cov}(b,w)+V(w).
\]

This exact identity separates alignment of writes with existing conditions from the dispersion of writes themselves.

Equal additive writes leave raw variance unchanged. If the declaration directly makes writes a nondecreasing function of that same base, the covariance is nonnegative and raw variance cannot decline. Such a sign is an implication of the chosen rule. Actual activity-directed writes need not satisfy that simple monotone relationship to every individual base; whether they do is part of the proposed study, not something to assume from high composed conduciveness.

A two-cell calculation shows what a genuinely open allocation question can distinguish. Start at $b=(0.2,0.8)$, with variance $0.09$, and distribute a total write of $0.2$:

| Allocation | Final conditions | Final raw variance |
|---|---|---:|
| Equal | $(0.3,0.9)$ | 0.09 |
| To the initially better cell | $(0.2,1.0)$ | 0.16 |
| To the initially worse cell | $(0.4,0.8)$ | 0.04 |

These are constructed arithmetic examples, not predictions for the lattice. If every cell instead starts identical, raw variance starts at its minimum. Nonuniform writes can create dispersion, but cannot reduce pre-existing dispersion that is zero. The parallel Q study should therefore declare heterogeneous starting conditions if reduction of existing unevenness is part of its question. The uniform-only bound belongs to the quick indicator test; it need not migrate into this different design.

Relative measures can reverse the impression. Equal additions raise the mean while leaving raw variance fixed, so $V(b)/\bar b^2$ falls mechanically. That is a legitimate relative-inequality definition, but its decline is not evidence that absolute differences shrank.

Similarly, if a candidate includes common retention $a$ toward a common baseline $b_0$,

\[
b'_i=a b_i+(1-a)b_0+w_i,
\]

then

\[
V(b')=a^2V(b)+2a\operatorname{Cov}(b,w)+V(w).
\]

Decay can make the directed world’s variance fall even while it remains more unequal than the uniformly written world. Decay is a candidate choice to declare, not a standing requirement to add. Clipping and unequal decay targets introduce further changes that must enter the interpretation.

### 3.3 “Where conditions are good, writes add least” is not established

For the placed product,

\[
\lambda=vur,\qquad \frac{\partial\lambda}{\partial v}=ur.
\]

High complementary conditions can make a viability increment add **more** conduciveness. At $u=r=0.9$, the derivative is $0.81$; at $u=r=0.2$, it is $0.04$. The general claim of low returns at good locations therefore does not follow from the product. It may arise for a particular activity-response endpoint, saturation regime, or clipping rule; that must be stated and tested. [R6, F dispatch][R6]

The “weakest base” arithmetic concerns equal additive improvement to one favorable factor **within the same cell**, holding the others fixed and respecting the bounds. It does not settle where across cells to write, how much an improvement costs, or whether the chosen outcome is $\lambda$, activity, or unevenness. Retain the proposal’s decision to avoid making that within-cell arithmetic the scientific question. Also remove the new between-cell diminishing-returns premise as an established fact.

### 3.4 Equal budgets must mean something operationally exact

For an allocation comparison, specify budgets by **base and time**, not only a final sum across all bases. Matching only the cumulative total permits different timing and decay exposure. Matching only the three-base total permits a different base composition.

Two coherent choices are available:

- **Prescribed common budgets:** both arms receive a declared $B_k(t)$ for each base. One distributes it using activity weights and the other evenly. The zero-activity case needs a rule. This tests allocation of supplied writes; it does not test how much writing unconstrained endogenous activity would produce.
- **A yoked comparator:** the uniform arm receives the directed arm’s realized per-base budget path, redistributed evenly. This tests redistribution of that path. It is an engineered comparison, not two autonomous worlds independently producing their own write budgets.

If each arm instead produces a fixed write per action from its own evolving activity, Q can change the total volume as well as location of writing. That is a legitimate broader feedback comparison, but it is no longer an equal-budget isolation of allocation. Do not force equality afterward by selecting favorable runs.

Declare whether equality concerns proposed or retained writes. Clipping can discard more of the same proposed budget in one arm. A predeclared unsaturated domain, an explicit cap-aware allocation rule, or reporting unequal retention under equal proposed budgets are different defensible choices. Select one before outcomes exist.

Likewise, name the action event, the causal update order, and the treatment of floor-supported activity. The present activation primitive supplies no cause labels from which “floor-generated actions” can simply be removed. Any exclusion needs an explicit attribution convention or a changed registration mechanism. Hold the declared exogenous control settings fixed while bases evolve; adaptive renormalization, if desired, is another intervention to name rather than an invisible implementation convenience. [R2, `step`][R2]; [R8 Q2.9][R8]

### 3.5 Equal spread is sufficient for allocation, with a limited interpretation

Uniform allocation changes both the concentration of writes and their alignment with the existing condition field. A difference from that arm does not alone establish that activity selects unusually effective or ineffective recipients beyond the effect of unequal writing.

A permutation of the write field could isolate alignment while preserving its concentration. That is an **optional additional comparison** if the stronger targeting claim is wanted. It is not necessary for the stated allocation contrast. For raw per-base variance, the decomposition above already reports the concentration and alignment contributions without adding an arm.

A direction-neutral descriptive question can legitimately report increase, decrease, negligible difference at the declared resolution, or unresolved. If L1 advances the stronger prediction that activity-directed Q amplifies inequality, it must identify the opposing or negligible result that would count against that prediction. A declaration that algebraically excludes the contrary result is an accounting exercise, not a test of that directional prediction.

### 3.6 Separate declared channels from three destination arrays

The Overview describes differentiated Q channels; the frozen substrate specification and placed root implementation include a common increment applied to $v,u,r$. The specification defines diagonality as no base value entering another base’s update; common-driver correlations are allowed. These are source facts to acknowledge when proposing the successor. [R7 §§8–9][R7]; [R5 §§4.1–4.4][R5]; [R6, Q computation and base update][R6]

The accepted December 7 advice preserved a choice: a reduced common-increment candidate with limited claims, **or** differentiated channels. Keep that choice. A fixed proportional split of one scalar action total can still give rank-one generated changes even though three arrays are written. State what the proposed equations do rather than claiming that separate storage establishes differentiated histories. This does not impose new mandatory decay, a no-write gate, or a rival arm. [R8 Q2.9][R8]

The current consultation reports Mike’s 29 November hold requiring declaration of the bases and writes, with a rival allowed but not required. I did not locate that dated direction in the pinned repository. I treat it as a direction reported by this consultation, without inventing a pinned ruling identity or rejecting it for that reason. The fresh handoff should carry its source or reproduce Mike’s operative direction accurately.

## Q4. Recommended direction to a fresh L1

**Verdict: ACCEPTABLE WITH CHANGES.**

The following is proposed direction for Mike to issue. The pinned close leaves next-flight work subject to his direction; this advisory return does not issue it. [R1 §11][R1]

### A. Prepare the small indicator test

1. **Start from the close pin and preserve the small question.** Use `d8b6f4cc1b02a48cf6cfbdcfedce79bf8e904945`. Describe F10 as a test of specified dependence measurements under ordinary activation coupling. Inherit the identified source and applicable component evidence, with their limits.

2. **Write a short measurement declaration before implementation fixes the choices.** Give each formula, its units or normalization, spatial pairs, temporal lags/windows, observation segment, reference, estimator, uncertainty, and undefined branch. Retain the third indicator only with a concrete temporal estimand and discriminating planted cases. If that cannot be supplied within the small scope, return that issue to Mike rather than filling the slot with a duplicate score.

3. **Separate planted truth from lattice predictions.** Use the bounded qualification panel of Q2. State which known answers are analytical. For the lattice, choose finite target activities and floor/gain settings, a separate bounded calibration, and unused evaluation streams. Freeze the ordering claim and the activity-match criterion before evaluation.

4. **Supply only the new execution and recording needed.** Import the unchanged F9 `step`; declare and validate the successor specification and output schema. Preserve the chosen synchronous update and random-stream semantics. Check streaming measurements against direct computation on a short history and verify that recording does not alter the trajectory. Record the source identity, settings, seed identities, and environment needed to reproduce the result. Do not label arbitrary-floor outputs as frozen F9 run records.

5. **Close at the declared budget.** Report planted-case qualification separately from ordered/not-ordered/cannot-tell lattice results. Show achieved activity, uncertainty, and failed matches. A negative or unresolved result is a completed outcome of this bounded attempt, not a reason to search until the indicators agree.

### B. Prepare the Q paper design in parallel

Return a concise prospectus that declares the unevenness object and primary contrast; initial base distributions; action event; per-base write equations and coordinate signs; update order; floor treatment; decay and clipping choices; fixed controls; exact equal-budget comparison; and the meaning of each possible result. Include the arithmetic audit in Q3 and identify what remains empirical after it.

State whether the proposal is a reduced common-driver candidate or a differentiated-channel candidate, and how it relates to the placed Q form. Preserve the reported permission for a rival without making one compulsory. Consult on this paper design before a Q contract, as the present note requests.

### C. Keep the inherited limits narrow

Do not reopen F9, complete its abandoned qualification apparatus for this task, or inherit a qualification result that never existed. Do not force all three indicators to rise, count covariance identities as independent discoveries, or identify a shared iid process as temporally persistent. Do not equate allocation at fixed budget with the full endogenous production of writes, or assume that good conditions imply low marginal product returns.

Keep P4, coherence, additional modes, transitions, Annex material, manuscript content, and field material outside these deliverables. The former fading-trace design and its stronger controls remain a later candidate; they are not silently carried into this quick test.

Mike’s chosen sequence—quick test first, Q implementation afterward—can stand as a program choice. Successful ordering of these indicators is **not a logical prerequisite** for the stated activity-only Q allocation question, which has a different endpoint. If Q later uses one of these measurements, its adequacy for that use must be addressed. No result here automatically authorizes Q implementation.

## Presuppositions to test or correct

| Presupposition | Treatment |
|---|---|
| Independent timing means no within-cell persistence | Correct the reference to independence between whole cell histories. |
| The selected activity targets can all be matched | Check feasibility in bounded calibration and retain unmatched outcomes. |
| A floor-only start is stationary for coupled worlds | Treat it as initialization; declare the observation protocol. |
| A larger neighbor coefficient means a known larger event share | Define the contribution diagnostic; the primitive supplies no causal event labels. |
| More neighbor contribution orders all three scores | Test as a lattice prediction, not as the truth used to qualify the measurements. |
| Agreement between indicators 1 and 2 is independent corroboration | Audit their covariance identity and the actual distinction between local and global pairs. |
| Fully shared activity has persistent patterns | Separate instantaneous synchrony, recurrence due to a limited repertoire, and temporal dependence. |
| The third score removes individual persistence | Demonstrate this with its formula and independent-persistent controls. |
| Zero pairwise scores establish general independence | Limit the claim to the declared dependence families. |
| Uniform additions reduce unevenness | Specify absolute versus relative unevenness and the object being measured. |
| Writes in favorable locations add least | Withdraw as a general product premise; test the specified response and saturation mechanism. |
| Equal total writes isolate allocation | Match or disclose per-base timing and retained amounts; distinguish supplied budgets from endogenous volume. |
| Uniform starting conditions permit reduction of existing disparity | Use appropriate heterogeneous starts for that Q question. |
| Three written arrays establish differentiated Q histories | Declare the actual channels and the limited or stronger claim they support. |

## Source register

All repository links below point to the exact inspected commit. Section names and function names identify the passages used. Hashes and byte sizes were measured from the clean checkout; they identify sources, not newly executed experimental evidence.

| ID | Source | SHA-256 | Bytes |
|---|---|---|---:|
| R1 | [Flight 9 close record v1.0][R1] | `a5eee4f8ffb034e18b464be98c998d036736fc252dfde8bfe83a01c0daa11385` | 22,319 |
| R2 | [Flight 9 dynamics and run record][R2] | `34bc6843c9a354746a2cccd4f32c7422456aff9acc17b1cb6df1b48a21d1f82e` | 30,952 |
| R3 | [Flight 9 configuration][R3] | `5295fef5e21e8350a41d5a57d11f8589272714dc75a179a282043f989f6bf6bb` | 11,239 |
| R4 | [Frozen Flight 9 contract v0.7][R4] | `60cf50fc8936abef7f92ef20ad3ab7f6d12e6e1dbdbd2d8f963058c09e73d168` | 114,441 |
| R5 | [Frozen merge specification v0.4][R5] | `39f66673657b0f429691c908142f889d9ef3d463a8372455cba95db7c486f52a` | 20,166 |
| R6 | [Placed root dynamics and Q][R6] | `483b8a378ebc6186c49f8627dd5897ef59312ed953b5a33f507cdf5eb12ae7a8` | 15,781 |
| R7 | [Theory Overview v1.8.2][R7] | `9c77bcd47385714c2588e5e5ba7fd4da401c36dfd744cc4bff787c78178fd53e` | 53,759 |
| R8 | [December 7 advisory return, as received and placed][R8] | `dfa94cc3222bdbeb3dd17df697f70a94d42e94af29fc9fb33e885bb44b848522` | 39,027 |

[R1]: https://github.com/MikeBradshaw3000/ee-theory-lab/blob/d8b6f4cc1b02a48cf6cfbdcfedce79bf8e904945/flights/mfa_fidelity/governance/f9_stage1/FLIGHT_9_CLOSE_RECORD_v1_0.md
[R2]: https://github.com/MikeBradshaw3000/ee-theory-lab/blob/d8b6f4cc1b02a48cf6cfbdcfedce79bf8e904945/flights/mfa_fidelity/instrument/mfa_instrument/f9/dynamics.py
[R3]: https://github.com/MikeBradshaw3000/ee-theory-lab/blob/d8b6f4cc1b02a48cf6cfbdcfedce79bf8e904945/flights/mfa_fidelity/instrument/mfa_instrument/f9/config.py
[R4]: https://github.com/MikeBradshaw3000/ee-theory-lab/blob/d8b6f4cc1b02a48cf6cfbdcfedce79bf8e904945/flights/mfa_fidelity/contracts/flight9/FLIGHT_9_CONTRACT_v0_7.md
[R5]: https://github.com/MikeBradshaw3000/ee-theory-lab/blob/d8b6f4cc1b02a48cf6cfbdcfedce79bf8e904945/flights/mfa_fidelity/spec/MERGE_SPECIFICATION_v0_4_FROZEN.md
[R6]: https://github.com/MikeBradshaw3000/ee-theory-lab/blob/d8b6f4cc1b02a48cf6cfbdcfedce79bf8e904945/flights/mfa_fidelity/instrument/mfa_instrument/dynamics.py
[R7]: https://github.com/MikeBradshaw3000/ee-theory-lab/blob/d8b6f4cc1b02a48cf6cfbdcfedce79bf8e904945/theory/overview/EE_emergence_overview_v1_8_2.md
[R8]: https://github.com/MikeBradshaw3000/ee-theory-lab/blob/d8b6f4cc1b02a48cf6cfbdcfedce79bf8e904945/flights/mfa_fidelity/governance/f9_stage1/L2_F9_Q3_CLOSE_AND_F10_PLAN_RETURN_2026-12-07_RECEIVED.md

**Standing of this return:** advice to Mike on the proposed bounded work. The four dispositions above are consultation verdicts, not a module SOUND verdict or an act of authorization.
