# Flight 10 — measurement declaration and small test design

**Draft 2 incorporating Mike's ruling · 8 December 2026**

**Purpose.** Qualify three dependence measurements against planted truth, then apply them to a bounded, analytically expected lattice ordering question at approximately matched activity. D1 remains the primary endpoint within that application.

**Standing.** Mike accepted Part A with the changes incorporated here. The measurements, replica estimator, D1 endpoint, grids, settings, budgets and terminal outcomes stand. This revision adds the ruled forecasts and scope statements and replaces the signed temporal fixture. No implementation, contract or experimental run is authorized or performed. Flight 9 remains closed; no Flight 9 qualification or scientific result is inherited. [S1]

## 1. Source and scope

Draft 1's fresh clone, remote-main check and detached checkout identified `d8b6f4cc1b02a48cf6cfbdcfedce79bf8e904945`, tree `533d735a5d1efbab9f074191aa07d9cf90dd9b78`. Draft 1 recorded these founding inputs:

| Supplied document | SHA-256 | Bytes |
|---|---|---:|
| Mike's `DIRECTION_TO_L1_FLIGHT10_2026-12-08.md` | `28c609bf99c086d60203404fbdfc5806562b47b5d04cb4035bcd75e5cf7961a4` | 6,566 |
| `L2_F10_QUICK_TEST_CONSULTATION_RETURN_2026-12-08.md` | `8b8a8f6786071f49a9e948d8ae144b42c9c9819fe9992e9bad5313538045d52e` | 39,021 |

This revision follows the ruling named **claude/RULING_NOTE_TO_L1_F10_AND_Q_DRAFT1_2026-12-08.md**, read through its supplied byte-matching copy: SHA-256 **69cc0c45d17392e4bf68c67bc28e7ce928a714e6f9c337e76dc5984eb841f7a4**, 4,786 bytes. Draft 1's identity is **4fbf6e9a0cf96e3d097f0e4a380b39334d6248eaaddd84071677c03bb07d7a41**, 18,681 bytes; the round-2 L2 return is **6571b7702c57ac24935218c7a37331ffd4069cf83902edbc7da1a3e38bf33a0e**, 29,293 bytes. Both were read in full. Forecasts below come from that return, F10-1 through F10-4; they are calculations, not experimental results.

**Scope.** Mike confines this to the weak-coupling laboratory application at $g=.1,.2$: faint dependence under ordinary activity coupling, fixed uniform conditions and Q off, with no inference about anything nearer the activation boundary. It supports no coherence, collective-mode or transition claim.

**Qualification of the ruling's “mostly floor-driven” description.** That is Mike's scope description, not an established property of every arm. In the existing low-target/high-gain mean-field forecast, $\eta/(\eta+gp)\approx.01558/(.01558+.2\times.27111)\approx.22$. This is a mean-hazard share; the primitive does not label event causes. This factual qualification changes no setting, budget or inference program. Floor dominance across the arms is not established.

## 2. Exact measurements

Let $X_i(t)\in\{0,1\}$. Let $E$ contain each unordered pair of distinct Moore neighbors once, with periodic boundaries; on the proposed grids, $|E|=4N$. There is no self-pair. Write $p_i(t)=\mathbb E[X_i(t)]$, $S(t)=\sum_iX_i(t)$, and

\[
C_{ij}(t,s)=\operatorname{Cov}(X_i(t),X_j(s)).
\]

For $T$ retained instantaneous states, define:

| Measurement | Exact estimand and scale |
|---|---|
| **D1: mean neighbor covariance** | $D_1=(T\lvert E\rvert)^{-1}\sum_t\sum_{\{i,j\}\in E}C_{ij}(t,t)$. Raw occupancy-covariance units. |
| **D2: excess variance of the total count** | $D_2=T^{-1}\sum_t[\operatorname{Var}S(t)-\sum_i p_i(t)(1-p_i(t))]$. Raw count-squared units. Also report $D_{2a}=D_2/[N(N-1)]$, the all-pairs mean covariance, solely as a comparison scale. |
| **D3: mean lagged neighbor covariance** | $L_\ell=[2\lvert E\rvert(T-\ell)]^{-1}\sum_{t=1}^{T-\ell}\sum_{\{i,j\}\in E}[C_{ij}(t,t+\ell)+C_{ji}(t,t+\ell)]$; $D_3=(L_1+L_4+L_{16})/3$. Report the three components as well. |

The temporal operation is arithmetic averaging of instantaneous products. Lags are exactly **1, 4 and 16 ticks**, with equal weight in D3; overlapping time pairs are included, and no pair wraps from the end to the beginning. There are no active-at-any-tick windows. **D3 measures the strength of dependence between neighbors across those three lags. It does not measure how long a pattern lasts** or identify a stable spatial pattern.

The estimands are averages of ensemble covariances at the specified observation times. Under stationarity they reduce to the usual stationary formulas. This finite-horizon definition avoids presuming that a coupled lattice has equilibrated.

### Reference and the identity between D1 and D2

The reference is independence **between whole cell histories**:

\[
P(X_1(0:T),\ldots,X_N(0:T))=\prod_iP_i(X_i(0:T)).
\]

Each marginal retains its own activity level and temporal persistence. All three measurements are then zero at the population level. Individual-tick shuffling is not used. Signed estimates are retained.

Writing $\overline C_{ij}=T^{-1}\sum_t C_{ij}(t,t)$,

\[
D_2=2|E|D_1+2\sum_{\substack{i<j\\\{i,j\}\notin E}}\overline C_{ij}.
\]

D1 against D2a compares average neighbor covariance with average covariance over all pairs. The residual $D_2-2|E|D_1$ is twice the sum over unordered non-neighbor pairs, with signed cancellation possible. These summaries do not determine a correlation length; their agreement is not independent corroboration. Zero pairwise scores also do not establish general joint independence. These limitations follow L2 Q2.1 and Q2.4.

## 3. Estimator, uncertainty and unavailable cases

**Use two independent complete replicas per replication unit.** Replicas $a,b$ have identical settings and independent initialization and dynamics streams. This requirement makes it a **laboratory qualification estimator, not a method for a single observed record**. Splitting one history does not supply the declared independent copies of the same world. Form the signed difference $\Delta_i(t)=X_i^a(t)-X_i^b(t)$. Then

\[
\tfrac12 \mathbb E[\Delta_i(t)\Delta_j(s)]=C_{ij}(t,s).
\]

Thus an unbiased estimate of a time-averaged covariance is

\[
\widehat K_{ij}(\ell)=\frac{1}{2(T-\ell)}
\sum_{t=1}^{T-\ell}\Delta_i(t)\Delta_j(t+\ell).
\]

Use $\widehat D_1=\lvert E\rvert^{-1}\sum_{\{i,j\}\in E}\widehat K_{ij}(0)$ and $\widehat L_\ell=(2\lvert E\rvert)^{-1}\sum_{\{i,j\}\in E}[\widehat K_{ij}(\ell)+\widehat K_{ji}(\ell)]$ in D3. Estimate D2 directly by

\[
\widehat D_2=\frac1{2T}\sum_t
\left[\left(\sum_i\Delta_i(t)\right)^2-\sum_i\Delta_i(t)^2\right].
\]

The D1–D2 identity holds for every finite recorded pair, before averaging over replications. The subtraction estimates each cell's own variance; it does not substitute a global-mean Bernoulli baseline. Replica differences also avoid the short-record centering bias of estimating means from the same history. This is an analytical estimator choice, not a claim from an executed experiment.

Each qualification or evaluation measurement mean uses **24 independent replica pairs**. Cells and ticks are not replicates. Ordinary uncertainty is the mean plus/minus $t_{23,.975}s/\sqrt{24}$, calculated from pair scores. These are approximate 95% Student intervals, not an exact finite-sample or universal error guarantee. Primary ordering uses the stated adjustment in section 6.

No empirical variance appears in a denominator. Consequently known deterministic all-zero or all-one worlds legitimately have zero raw covariance. An empty/invalid edge set, $N<2$, or $T\le16$ makes the affected measurement unavailable; missing samples are not silently omitted. Nonfinite or malformed input is invalid. Unexpected absence of variation across all sampled histories, or zero estimated standard error in a stochastic case, is reported as inadequate evidence rather than a conclusive null. It prevents a stochastic qualification pass or a resolved lattice ordering. Failed cases retain their records.

## 4. Fixed qualification against planted truth

Use an **8×8 periodic grid**, $N=64, |E|=256$, and $T=4096$. Each stochastic case receives 24 independent replica pairs, initialized in its declared stationary law. The following thirteen cases are fixed before any scored execution.

| Construction | Cases | Exact population answers | Covariance tolerance |
|---|---:|---|---:|
| Independent cell Markov histories, $p\in\{.25,.5\}$, $r\in\{0,.8\}$ | 4 | D1, D2 and every positive lag are zero. $r=0$ is iid. | .002 |
| Shared iid mixture, $p\in\{.25,.5\},\ \theta\in\{.5,1\}$ | 4 | With $c=\theta p(1-p)$: D1=$c$, D2=$N(N-1)c$, every positive lag zero. | .005 |
| All cells share one stationary Markov process, $p\in\{.25,.5\},\ r=.8$ | 2 | D1=$p(1-p)$, D2=$N(N-1)p(1-p)$, $L_\ell=p(1-p)r^\ell$. | .010 |
| Independent fair iid signals shared within disjoint local pairs, then within disjoint distant pairs | 2 | Local D1=.03125; distant D1=0; both D2=16; every positive lag zero. | .002 |
| Local pairs carry complementary fair iid bits | 1 | D1=−.03125, D2=−16; every positive lag zero. | .002 |

The Markov generator has $P(0\to1)=p(1-r)$ and $P(1\to0)=(1-p)(1-r)$. For the mixture, at each tick independently draw $B\sim\operatorname{Bernoulli}(\theta)$, $Z\sim\operatorname{Bernoulli}(p)$, and independent $Y_i\sim\operatorname{Bernoulli}(p)$, then set $X_i=BZ+(1-B)Y_i$. The $\theta=0$ cases are already included in the independent panel.

Local pairs join columns $2k,2k+1$ within each row. Distant pairs join row $r$ to row $r+4$, $r=0,\ldots,3$, at the same column. Different pairs have independent signals. Complementary local pairs use $Z,1-Z$.

**Qualification rule.** For every case, the pointwise interval for D1, D2a, each of the three lag components and D3 must lie wholly inside its analytic answer plus/minus the table's tolerance. D2 uses the D2a scale for this check. These are fixed diagnostic accuracy requirements, not fitted tolerances or a familywise error certification. An interval disjoint from its tolerance band is a detected disagreement; other failures to fit inside the tolerance remain unresolved. Both leave qualification incomplete. No cases, tolerances or repetitions are changed after seeing results.

Add deterministic checks on 64-tick, 8×8 histories: both replicas all zero, then both all one; signed arithmetic and the finite-record identity; also test length 16 and mismatched 7×8/8×8 replicas. One retained 64-tick pair has a fully specified fixture: on coordinates $r,c=0,\ldots,7$, $t=0,\ldots,63$, set $X^a_{rc}(t)=1\{(t+3r+5c)\bmod7<3\}$ and $X^b_{rc}(t)=1\{(2t+r+4c)\bmod11<5\}$. Score it by explicit direct sums and the recorder, requiring absolute agreement within $10^{-12}$.

The second 64-tick fixture is now **period three**: $X^a_{rc}(t)=1\{t\bmod3\in\{0,1\}\}$ and $X^b_{rc}(t)=1-X^a_{rc}(t)$ at every cell. The signed difference repeats $(+1,+1,-1)$; all three retained lag-product lengths are multiples of three. Direct arithmetic gives $\widehat L_1=\widehat L_4=\widehat L_{16}=\widehat D_3=-1/6$. This replaces the period-two fixture and checks preservation of a negative aggregate without adding a case.

Finally compare recorder-on against recorder-off for **two fixed short step trajectories**, 8×8 and 64 advances, one at $(\eta,g)=(.02,0)$, one at $(.02,.2)$, with $\lambda=1$, the declared $\mu,\Delta t$, and independent Bernoulli(.25) starts. Reuse each trajectory's seed only for its on/off replay. Require identical states at every tick and identical final generator states. This checks noninterference, not lattice ordering. All deterministic checks and all thirteen stochastic cases must qualify before the ordering result is interpreted.

### Precision forecast and dependent checks

For the shared-Markov cases, L2's finite-record moment calculation gives these anticipated 95% Student half-widths at the retained **24 pairs and ±.010 tolerance**:

| Quantity | At p=.25 | At p=.5 |
|---|---:|---:|
| D1 | .004018 | .003520 |
| L1 | .003783 | .003520 |
| L4 | .003277 | .003521 |
| L16 | .002693 | .003527 |
| D3 | .002632 | .002753 |

The calculation includes overlapping lag products and cross-lag covariance. Actual interval centers and widths remain stochastic; qualification is not guaranteed. The true L16 values, .00527766 and .00703687, are below .010. **Qualification at ±.010 does not establish sensitivity to the lag-16 signal or its positive sign.** D3's strength interpretation remains limited to its declared lags and qualification resolution.

In fully shared records D2a equals D1 exactly. With the same critical value and tolerance, containment of all three lag-component intervals also implies containment of D3's interval. These are dependent checks, not independent corroboration. Their arithmetic checks remain; their statistical repetition adds no independent evidence.

## 5. Bounded lattice comparison

Import the placed `f9.dynamics.step` unchanged. It reads the eight-neighbor fraction, uses one supplied full-grid uniform per tick, and advances synchronously. The successor supplies validated inputs and its own specification and record; the F9 executor and F9 record identity do not describe these settings. [S2], [S3]

| Choice | Accepted declaration |
|---|---|
| Geometry and conditions | 32×32 periodic Moore lattice; $v=u=r=1$, hence $\lambda_i=1$ throughout; Q off. |
| Dynamics | $\mu=.2, \Delta t=1$; literal gains $g=0,.1,.2$. No spectral gain normalization. |
| Target activities | $p=.25,.5$. |
| Initialization | Independent Bernoulli($p$) cells in every trajectory. For $g=0$, the chosen floor makes this exactly stationary. It is only a declared start for coupled arms. |
| Time | 5,120 advances; discard ticks 1–1,024; retain 1,025–5,120 ($T=4096$). One full-grid uniform per advance, including any zero-activity period. |
| Evaluation | 24 independent replica pairs per target/gain arm, on unused streams: 288 trajectories. |

### Floors, feasibility and calibration

With $q=1-e^{-.2}=.181269246922018\ldots$, the independent reference has

\[
\eta_{\rm ind}(p)=-\log\left(1-\frac{qp}{1-p}\right),
\qquad p<\frac1{1+q}=.846547053185086\ldots .
\]

The selected targets lie below this stationary-balance ceiling; their independent floors are approximately .0623255925988961 and .2. The expressions, rather than rounded displays, govern. These are deductions from the placed step, not a certificate of finite-horizon matching. [S2], [S3]

For each of the **four coupled target/gain combinations**, evaluate exactly nine floor candidates

\[
\eta_j=j\eta_{\rm ind}(p)/8,\quad j=0,\ldots,8,
\]

with four independent calibration trajectories each, using the same initialization and time horizon as evaluation. Select the candidate whose mean retained occupancy is closest to the target; break an exact tie by the lowest $j$. This is **144 calibration trajectories**, with no refinement, interpolation or rerun. The $g=0$ floor is analytical and needs no search.

Keep all candidate means and the chosen floor. If none appears to match, identify that as failure to match within this candidate set, not proof that no floor could work. Evaluate the chosen candidate anyway on the fixed unused streams, retaining the failed match if evaluation does not resolve it.

The evaluation match requirement is explicit: intervals must fit within **±.03 of the target** for every arm and **±.03 for the occupancy difference** between each adjacent-gain pair. Use the 24 pair-averaged occupancy scores, and Student intervals with Bonferroni adjustment across these ten quantities (six target deviations and four adjacent differences). A failed or unresolved match makes the primary matched-activity result **cannot tell**; it does not remove trajectories.

Targets refer to expected activity over the fixed observation segment. Report first-half and second-half occupancy as a transient diagnostic; make no coupled-stationarity claim. The comparison follows a path through both floor and gain. Report actual floors, gains, achieved activity and intervals. No event-cause share is inferred; no new hazard-share recording is added.

### Coupled-sensitivity forecast

For the homogeneous stationary mean-density closure, write $h(p)=\eta_{\rm ind}(p)$. Then $\eta_{\rm MF}=h(p)-gp$ and $dp/d\eta=[h'(p)-g]^{-1}$, where $h'(p)=q/[(1-p)(1-(1+q)p)]$. L2's calculation gives:

| Target | Gain | Local occupancy step for nine floors | Best j | Forecast occupancy |
|---:|---:|---:|---:|---:|
| .25 | .1 | .03206 | 5 | .25660610 |
| .25 | .2 | .05449 | 2 | .27110944 |
| .50 | .1 | .03182 | 6 | .50000000 |
| .50 | .2 | .03646 | 4 | .50000000 |

The tightest forecast target-match margin is .00889. A linear-noise approximation gives arm half-widths about .00023–.00057 and a largest adjacent-difference half-width about .00067 under the ten-quantity adjustment. These approximations omit actual spatial correlations and do not establish attainable matching. **Nine points and the fixed budget remain; a failed or unresolved match remains visible and terminal.**

## 6. Ordering, fixed budget and execution record

**D1 carries the primary lattice question:** does its mean increase by more than $\delta=.001$ covariance units at each adjacent gain change, at both targets? This is a bounded application after qualification. A first-order stationary expansion around the independent world predicts increases about .00589 and .00275 per .1 gain increment at the two targets. That explains the expected ordering without proving it for finite gains, imperfect matching or the retained segment. A qualified instrument's unexpected lattice result remains a result about this path.

There are four contrasts. For each, subtract the two arm scores at the same replication index; their streams remain independent. Form the mean and Student interval from the resulting 24 independent differences, using $t_{23,1-.05/(2\cdot4)}$. This gives an approximate simultaneous 95% interval family under the stated Student approximation.

| Terminal lattice outcome | Rule, after qualification and activity matching |
|---|---|
| **Ordered** | All four lower bounds exceed $\delta$. |
| **Not ordered at the declared resolution** | At least one upper bound is below $\delta$. State whether this excludes a meaningful increase through reversal, negligible change or an increase smaller than $\delta$. |
| **Cannot tell** | Neither rule is resolved, or qualification, matching or required evidence is unavailable. |

Report D2/D2a, all lag components, D3 and their fixed adjacent contrasts with ordinary uncertainty. They do not form an all-three gate. No post hoc lag selection, additional gain, boundary search or seed extension follows any outcome.

The maximum budget is **624 synthetic qualification histories, 144 calibration trajectories and 288 lattice evaluation trajectories**, plus the stated deterministic fixtures and four short on/off executions. Incomplete or failed execution closes as incomplete evidence within this attempt; replacing or extending it requires a separately ruled attempt, with the original result retained.

**Stream declaration (unchanged):** Generator(PCG64(SeedSequence(key))), where key is (10,20261208,phase,case_id,target_id,gain_id,floor_id,replication_id,copy_id). Phases 1–4 are qualification, calibration, evaluation and recorder checks. Qualification case IDs 1–13 follow the table; parameter tuples ascend lexicographically, and local precedes distant. Phase 4 uses case IDs 0 and 1 for its two listed trajectories. Other case IDs are zero. Phases 2–3 use target/gain IDs starting at zero in displayed order; calibration floor IDs are $j=0,\ldots,8$. All unused fields, including evaluation floor ID, are zero. Replication IDs start at zero; replica copies are 0 and 1. Calibration uses copy 0 and four replication IDs. Recorder checks use all remaining IDs zero and replay the same key for on/off; the toggle never enters the key. Each lattice stream consumes one initialization uniform grid, then one per advance. These successor keys are outside the F9 system. [S4]

The successor types remain `F10DependenceSpec v1` and `F10DependenceRecord v1`. The specification must validate grid/shape, Boolean states, finite float64 arrays, uniforms in $[0,1)$, the declared condition domain, nonnegative floor/gain, and the fixed time/lag settings. The unchanged primitive does not perform those checks. [S2] Record specification and source hashes, seed keys, environment versions, completion, the selected calibration candidate, per-pair measurement accumulators and occupancy summaries. Retain bit-packed observation histories and counts so direct recomputation is possible. Recording consumes no dynamics randomness and cannot write to live states. No output is called an F9 run record.

The final report leads with **qualification against planted truth** (qualified / disagreement / unresolved), followed by **primary lattice ordering** (ordered / not ordered at the declared resolution / cannot tell). Qualification is restricted to this laboratory panel. An unresolved result closes this test.

## 7. Standing after this revision

Mike's acceptance stands for the declared measurements, estimator, D1 endpoint, settings, budgets and terminal outcomes. This draft incorporates the named changes and explicitly discloses the floor-description qualification in section 1. Per his ruling, no further L2 round is needed for Part A unless a change goes beyond the ruling. **The next step waits for Mike's direction.** The indicator test comes first by his choice of order; neither completion nor any result authorizes Q. This document is not a contract.

## Pinned source register

Paths are relative to `flights/mfa_fidelity/` at the verified commit. Source statements retain the inspected baseline from Draft 1 and the L2 return; numerical settings are the accepted Draft 1 declarations.

| ID | Source and passage | SHA-256 | Bytes |
|---|---|---|---:|
| S1 | [Flight 9 close record][S1], §§2, 10–11 | `a5eee4f8ffb034e18b464be98c998d036736fc252dfde8bfe83a01c0daa11385` | 22,319 |
| S2 | [F9 dynamics][S2], `step`, `stationary_pi1`, `F9RunSpec`, `run` | `34bc6843c9a354746a2cccd4f32c7422456aff9acc17b1cb6df1b48a21d1f82e` | 30,952 |
| S3 | [F9 configuration][S3], lattice constants and `q_deact` | `5295fef5e21e8350a41d5a57d11f8589272714dc75a179a282043f989f6bf6bb` | 11,239 |
| S4 | [F9 streams][S4], `generator_from_key` | `5e6bb8afad20530d06a91f2cf6d0c937ac22aa004b207c0c14ce4f00d0981b06` | 10,856 |

[S1]: https://github.com/MikeBradshaw3000/ee-theory-lab/blob/d8b6f4cc1b02a48cf6cfbdcfedce79bf8e904945/flights/mfa_fidelity/governance/f9_stage1/FLIGHT_9_CLOSE_RECORD_v1_0.md
[S2]: https://github.com/MikeBradshaw3000/ee-theory-lab/blob/d8b6f4cc1b02a48cf6cfbdcfedce79bf8e904945/flights/mfa_fidelity/instrument/mfa_instrument/f9/dynamics.py
[S3]: https://github.com/MikeBradshaw3000/ee-theory-lab/blob/d8b6f4cc1b02a48cf6cfbdcfedce79bf8e904945/flights/mfa_fidelity/instrument/mfa_instrument/f9/config.py
[S4]: https://github.com/MikeBradshaw3000/ee-theory-lab/blob/d8b6f4cc1b02a48cf6cfbdcfedce79bf8e904945/flights/mfa_fidelity/instrument/mfa_instrument/f9/streams.py
