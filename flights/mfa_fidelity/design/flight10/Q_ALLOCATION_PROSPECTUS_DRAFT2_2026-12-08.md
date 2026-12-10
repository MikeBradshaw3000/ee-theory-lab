# Q — a common-increment first step: two maps and two reads

**Draft 2 · 8 December 2026 · For the short L2 round directed by Mike**

**Standing.** Mike did not accept Part B Draft 1. This revision implements his ruling: add a frozen-read comparison and an aligned starting map, lead with quantitative forecasts, and retain the action unit, numerical controls, unclipped writes and single primary quantity. It is a prospectus, not a contract or authorization. The numerical work below is deterministic calculation of stated approximations; no stochastic or lattice experiment has been run.

## 1. Direct endpoint and forecasts

The primary quantity remains **raw spatial variance of viability**,

\[
V(v)=\frac1N\sum_i(v_i-\bar v)^2.
\]

For each map $m$ and read $R$, the directly observed endpoint is

\[
\Delta_{m,R}=V(v_{m,R}(1000))-V(v_{m,0}).
\]

Both reads accumulate the same kind of activity-directed writes. **Evolving read (E)** lets the written conditions affect later activation. **Frozen read (F)** holds the condition field read by activation at its initial values. The primary feedback comparison, separately on each map, is

\[
F_m=E[\Delta_{m,E}-\Delta_{m,F}].
\]

It estimates the contribution of allowing accumulated condition changes to enter subsequent activation. Ordinary neighbor activity coupling remains present in both reads. The two reads may produce different amounts and locations of writing.

### Four forecasts, fixed before any run

The complementary map is forecast to reduce viability variance under both reads. The aligned map is forecast to increase it under both reads. These are conditional numerical predictions to check, not general directions for Q.

Let $\mu_i=E[W_i]$ denote mean cumulative writing. The following finite-horizon mean-field forecasts distinguish the variance of mean writes, $V(\mu)$, from the extra dispersion of realized writes. Section 6 gives the equations and approximation limits.

| Map/read | Alignment: $2\operatorname{Cov}(v_0,\mu)$ | Variance of mean writes: $V(\mu)$ | Independent-cell dispersion approximation | Approximate $E[\Delta]$ including that dispersion |
|---|---:|---:|---:|---:|
| Complementary / frozen | $-4.51571\times10^{-4}$ | $9.73617\times10^{-6}$ | $1.14007\times10^{-5}$ | **$-4.30434\times10^{-4}$** |
| Complementary / evolving | $-5.23821\times10^{-4}$ | $1.24610\times10^{-5}$ | $1.19753\times10^{-5}$ | **$-4.99384\times10^{-4}$** |
| Aligned / frozen | $+4.18887\times10^{-3}$ | $1.21920\times10^{-4}$ | $1.17442\times10^{-5}$ | **$+4.32253\times10^{-3}$** |
| Aligned / evolving | $+4.64549\times10^{-3}$ | $1.49165\times10^{-4}$ | $1.18478\times10^{-5}$ | **$+4.80651\times10^{-3}$** |

All entries are in squared viability units. The first two columns sum to means-only contrasts of −.000441835, −.000511360, +.004310786 and +.004794659. The last column adds a separate approximation to stochastic dispersion; it is not an actual lattice expectation or an uncertainty bound.

| Map | Means-only feedback contrast | With the dispersion approximation | Interpretation at $\delta=10^{-4}$ |
|---|---:|---:|---|
| Complementary | $-6.95250\times10^{-5}$ | **$-6.89505\times10^{-5}$** | Forecast inside the declared resolution band; a resolved small contribution or an unresolved result is possible. |
| Aligned | $+4.83873\times10^{-4}$ | **$+4.83977\times10^{-4}$** | Forecast positive contribution about 4.84 resolution units above zero. |

The experiment checks these forecasts and the dependencies omitted by their approximations. Neither the predicted signs nor the eventual precision are guaranteed.

## 2. Two starting maps and retained controls

Use a 32×32 periodic Moore lattice, repeating the same 2×2 tile positions: A at even row/even column, B at even/odd, C at odd/even, and D at odd/odd. Each type occupies one quarter of the cells.

The favorable coordinates are $(v,u,r)$ with **$u=1-c$**. In the aligned map the favorable conditions rise together; in the paper's original coordinates, cost $c$ falls as viability and reinforcement improve. [S2]

| Type | Complementary $(v,u,r)$ | Initial product | Aligned $(v,u,r)$ | Initial product |
|---|---|---:|---|---:|
| A | (.20, .70, .70) | .098 | (.20, .20, .30) | .012 |
| B | (.40, .40, .50) | .080 | (.40, .40, .40) | .064 |
| C | (.60, .50, .40) | .120 | (.60, .50, .50) | .150 |
| D | (.70, .20, .30) | .042 | (.70, .70, .70) | .343 |

The aligned map preserves each base's original marginal multiset and the exact viability map. Both therefore start at $V(v_0)=.036875$. Their mean products differ: **.085 versus .14225**. These are two declared cases differing in alignment and the resulting composed field, not an isolation of alignment at matched conduciveness or activity, and not a representative landscape ensemble.

| Retained control | Declaration |
|---|---|
| Activation | Unchanged F9 hazard step with the periodic eight-neighbor fraction. [S1] |
| Floor, gain and deactivation | $\eta=-\log(.99)$, $g=2$, $\mu=.2$, $\Delta t=1$. |
| Initial activity | Independently Bernoulli(.25) across cells; paired across reads as stated in section 5. |
| Write size and horizon | $\varepsilon=10^{-4}$ per active-cell tick per favorable base; 1,000 advances. |
| Other controls | No decay, no clipping, no added forcing/noise channel, no gain normalization, activity matching or adaptive control. |
| Primary quantity and resolution | Raw $V(v)$; $\delta=10^{-4}$ squared viability units. |

This is a finite-horizon question from a stated start. No warm-up or stationarity claim is introduced.

## 3. Two reads, common action and exact budget reference

In either read, an action is **one active-cell tick after the activity update**:

\[
a_{m,R,i}(t)=X_{m,R,i}(t+1),\qquad
W_{m,R,i}(t)=\varepsilon\sum_{s=0}^{t-1}a_{m,R,i}(s).
\]

A cell active for five consecutive ticks supplies five actions. All activity counts, including floor-supported activity. The primitive supplies no causal event labels with which to exclude such actions. [S1]

Both reads accumulate writes to all three favorable coordinates:

\[
b_{m,R,k,i}(t)=b_{m,0,k,i}+W_{m,R,i}(t),
\qquad k\in\{v,u,r\}.
\]

The field supplied to activation differs:

\[
\lambda_{m,E,\mathrm{read},i}(t)
=(v_{m,0,i}+W_{m,E,i})(u_{m,0,i}+W_{m,E,i})(r_{m,0,i}+W_{m,E,i}),
\]

\[
\lambda_{m,F,\mathrm{read},i}(t)=v_{m,0,i}u_{m,0,i}r_{m,0,i}.
\]

**Frozen read freezes only what activation reads.** Its recorded base arrays and cumulative writes continue to change. It is not a no-write arm.

At each tick, select the stated read field; apply the unchanged hazard step with the previous activity state and fixed controls; obtain the new activity state; then write $\varepsilon X_i(t+1)$ to each favorable base. Evolving-read writes first affect the next activity advance. The corresponding original-coordinate update is $\Delta c=-\Delta u$.

### Equal allocation belongs separately to each run

For every map/read realization, let

\[
B_{m,R,k}(t)=\varepsilon\sum_i a_{m,R,i}(t).
\]

That run's analytic uniform-allocation reference receives $B_{m,R,k}(t)/N$ at every cell, for every base and tick. Its base path is exactly

\[
b^U_{m,R,k,i}(t)=b_{m,0,k,i}+\bar W_{m,R}(t).
\]

These references need no activity simulations. They preserve the equal-budget interpretation separately for each run. **The evolving-versus-frozen comparison is not an equal-budget comparison.** Its effect can include both the volume and location of writing.

For example, the deterministic forecasts give total per-base budgets about **17.6646 versus 19.5302** on the complementary map and **24.2331 versus 26.6747** on the aligned map, frozen versus evolving. These differences are part of the feedback forecast; no matching or repair is proposed.

### Retained writes and bounds

Every cell's cumulative write lies in $[0,\varepsilon T]=[0,.1]$. Initial favorable bases lie in $[.2,.7]$, so every written base in both maps, reads and analytic references stays in **$[.2,.8]$**. Proposed and retained writes therefore coincide. No decay, clipping or discarded budget enters the comparison.

Retain the proposed numerical tolerances: $10^{-12}$ for coordinate bounds and variance identities, and $10^{-10}$ for summed budgets. A violation beyond tolerance is a validity failure, not a scientific outcome.

## 4. Arithmetic and the expected-variance distinction

For each run, using spatial covariance and variance with divisor $N$,

\[
\Delta_{m,R}
=2\operatorname{Cov}(v_{m,0},W_{m,R})+V(W_{m,R}).
\]

Its uniform reference has $V(v^U_{m,R}(T))=V(v_{m,0})$. The directly observed change from start is thus exactly its own-budget equal-allocation contrast. Their agreement is an identity, not additional evidence.

For $\mu_{m,R}=E[W_{m,R}]$, the expectation is

\[
E[\Delta_{m,R}]
=2\operatorname{Cov}(v_{m,0},\mu_{m,R})+V(\mu_{m,R})+\mathcal R_{m,R},
\]

\[
\mathcal R_{m,R}
=\frac1N\sum_i\operatorname{Var}(W_{m,R,i})
-\operatorname{Var}(\bar W_{m,R})
=E[V(W_{m,R}-\mu_{m,R})]\ge0.
\]

The variance of mean writes omits $\mathcal R$. The opening forecasts display an approximation to it separately. Neither the additional term nor the correlations affecting it are presumed known for the actual lattice.

Report the two realized decomposition terms for each run and the means/raw variances of the other favorable bases as interpretation data. They do not become additional primary quantities. A viability result alone does not establish a common direction for all conditions.

## 5. Revised size, pairing and outcomes

| Map | Frozen-read trajectories | Evolving-read trajectories | Independent replicate pairs |
|---|---:|---:|---:|
| Complementary | 24 | 24 | 24 |
| Aligned | 24 | 24 | 24 |
| **Total** | **48** | **48** | **48 pairs / 96 trajectories** |

Within a map, each replicate pair uses the **same initial activity state and the same per-tick uniform arrays** across the two reads. Pairs are independent of one another and of the other map's pairs. This couples counterfactual runs for comparison; it does not change either read's marginal law or guarantee a variance reduction.

These pairs serve a different purpose from Part A's independent copies of the same world. The inference unit here is one evolving/frozen pair.

For pair $j$ on map $m$, calculate

\[
f_{m,j}=\Delta_{m,E,j}-\Delta_{m,F,j}.
\]

Use its mean and an approximate simultaneous 95% Student interval across the **two map-specific feedback contrasts**:

\[
I_m=\bar f_m\ \pm\ t_{23,.9875}s_{f,m}/\sqrt{24}.
\]

The Bonferroni adjustment covers those two contrasts. Report each read's mean $\Delta$ with an ordinary pointwise 95% interval as descriptive information, and retain $\delta=10^{-4}$ for interpretation.

| Feedback outcome on a given map | Rule and meaning |
|---|---|
| Positive contribution | $\inf I_m>\delta$: reading accumulated conditions increased the viability-variance change relative to frozen read. |
| Negative contribution | $\sup I_m<-\delta$: reading accumulated conditions decreased that change relative to frozen read. |
| No additional change at the declared resolution | $I_m\subseteq[-\delta,\delta]$. This can coexist with substantial variance change under both reads. |
| Unresolved | All remaining interval positions or insufficient evidence. |

There is **no pooled-map verdict**, no requirement that both contrasts resolve, and no extension to obtain a desired sign. A resolved small effect and an unresolved one remain distinct. The forecasted complementary-map contribution is already within the resolution band; that is not a reason to alter the retained controls.

All runs remain in the account. Invalid records or violated identities are incomplete evidence. An unexpected zero estimated stochastic standard error is flagged; an analytically identified structural zero, such as the floor-only read contrast in section 7, is not an estimation failure.

For future reproducibility, proposed keys are $(11,20261208,2,\mathrm{map\_id},\mathrm{pair\_id})$, with map IDs 0 and 1 and pair IDs 0–23, under PCG64 with SeedSequence. Both reads replay the same key; the read label remains a separate mandatory record field. Each stream supplies one initialization grid and 1,000 advance grids. These are prospective identities; none has been instantiated as a lattice run.

## 6. Forecast equations and product changes

The four-type closure respects the tile's actual neighbor multiplicities. With type order A, B, C, D,

\[
\boldsymbol d(t)=
\begin{pmatrix}
0&1/4&1/4&1/2\\
1/4&0&1/2&1/4\\
1/4&1/2&0&1/4\\
1/2&1/4&1/4&0
\end{pmatrix}\boldsymbol p(t).
\]

From the source hazard, [S1], [S3]

\[
a_k(t)=1-.99e^{-2\lambda_{k,\mathrm{read}}(t)d_k(t)},\qquad q=1-e^{-.2},
\]

\[
p_k(t+1)=(1-q)p_k(t)+(1-p_k(t))a_k(t),
\qquad
w_k(t+1)=w_k(t)+10^{-4}p_k(t+1).
\]

Initialize $p_k(0)=.25,\ w_k(0)=0$ and evaluate 1,000 deterministic advances. The frozen read uses the initial type product throughout; the evolving read uses the product at the type's accumulated mean write. Each type has weight one quarter in the forecasted covariance and variance.

| Map/read | Mean cumulative writes, A–D |
|---|---|
| Complementary / frozen | (.01817196, .01747518, .02100128, .01235389) |
| Complementary / evolving | (.02017944, .01931827, .02327689, .01351539) |
| Aligned / frozen | (.00880790, .01897216, .02825323, .03862739) |
| Aligned / evolving | (.00938274, .02107706, .03139079, .04234743) |

### The separate dispersion approximation

Treat cells as independent time-inhomogeneous binary chains driven by the deterministic rate paths above. This approximation retains temporal persistence but omits spatial dependence and random substrate-state coupling.

For $S_t=\sum_{s=1}^tX_s$, let $C_t=\operatorname{Cov}(S_t,X_t)$, $J_t=\operatorname{Var}(S_t)$, $r_t=1-a_t-q$ and $z_{t+1}=p_{t+1}(1-p_{t+1})$. Starting with $C_0=J_0=0$,

\[
C_{t+1}=r_tC_t+z_{t+1},\qquad
J_{t+1}=J_t+2r_tC_t+z_{t+1}.
\]

Then $\operatorname{Var}(W_k)=\varepsilon^2J_{k,T}$ and

\[
\mathcal R_{\rm ind}=(1-1/N)\frac14\sum_k\operatorname{Var}(W_k).
\]

These are the separate dispersion entries in section 1. Common randomness between the two reads affects uncertainty of their paired difference, not the difference of these marginal expectation forecasts. No paired lattice precision forecast is claimed.

### Conditions are not presumed nearly frozen

For evolving read, the final written product is also the field available to the next activation step. The forecasted relative changes are:

| Map | Type A | Type B | Type C | Type D |
|---|---:|---:|---:|---:|
| Complementary | +16.53% | +14.14% | +15.04% | +13.72% |
| Aligned | +13.03% | +16.66% | +18.86% | +19.27% |

For frozen read, the **read product changes by zero**. Its written-base products still rise: approximately 12.50–14.82% on the complementary map and 12.20–17.48% on the aligned map. Frozen read therefore removes the effect of accumulated changes on activation while retaining their accumulation.

The closure neglects focal-state/neighborhood correlations, dependence among neighbors, variation of writes within each type, and coupling between a cell's random activity history and its written conditions. Product at mean writes is also an approximation to the mean random product. Those omissions are the purpose of checking the forecasts against the declared stochastic process. Two maps do not establish a landscape-general result.

## 7. Floor-only limit

This is an analytical limit, **not an additional simulated arm**. At $g=0$, the activity transition probabilities do not depend on the condition field. [S1] With $q=1-e^{-.2}$,

\[
p_*=\frac{.01}{.01+q}=.0522823201\ldots .
\]

From the declared Bernoulli(.25) start, the 1,000-tick calculations give

\[
E[W_i]=.005311831636,\qquad
E[\Delta]=(1-1/1024)\operatorname{Var}(W_i)
=4.7228489\times10^{-6}.
\]

This small positive variance change comes from unequal realized writing, even though mean writing is equal across cells. It is only .047 of the resolution. Under the shared initialization and uniforms, the two reads then have identical activity and writes, so their paired feedback contrast is **exactly zero**.

Thus a resolved small feedback contribution is a legitimate result and differs from insufficient precision. No assumption that observed events can be labeled as floor-caused is introduced.

## 8. Common-increment limitation and next step

This is a **common-increment first step**. All favorable coordinates receive the same cell-specific $W_i$, so their within-cell differences remain fixed. It does not test separate writes to viability, cost and reinforcement; differentiated channels remain a later design.

The candidate combines the unchanged F9 hazard step with the declared focal active-tick writing rule and the two read choices. It is distinct from the placed root Q, whose driver/timing and activation kernel differ. [S1], [S2], [S3] It does not establish the Overview's stronger differentiated-channel account. [S4]

A future implementation would need only the checks required by this comparison: correct read field and action timing, retained-budget equality to each run's own analytic reference, the unclipped bound, the variance decomposition, and reproducibility of paired inputs. Records must distinguish the evolving written bases from the field actually read by activation.

**Routing under the ruling:** Draft 2 goes to L2 for one short round on the new map and frozen-read comparison, then returns to Mike. The indicator test comes first by Mike's choice of order. Neither its completion nor any result authorizes Q; completing this prospectus authorizes no contract or run.

## Identity and sources

The ruling was read in full from the attached copy matching the supplied identity of **claude/RULING_NOTE_TO_L1_F10_AND_Q_DRAFT1_2026-12-08.md**.

| Governing or reviewed document | SHA-256 | Bytes |
|---|---|---:|
| Mike's ruling | 69cc0c45d17392e4bf68c67bc28e7ce928a714e6f9c337e76dc5984eb841f7a4 | 4,786 |
| Part B Draft 1 | a7062f8bf8b66b22aaa7c2340640618f47a2614c388eedbc289f913b70782bf8 | 13,847 |
| L2 round-2 return | 6571b7702c57ac24935218c7a37331ffd4069cf83902edbc7da1a3e38bf33a0e | 29,293 |

The source checkout was re-established at **d8b6f4cc1b02a48cf6cfbdcfedce79bf8e904945**, tree **533d735a5d1efbab9f074191aa07d9cf90dd9b78**. The complementary forecasts reproduce and extend the round-2 calculation; the aligned-map and its two-read forecasts are new deterministic calculations for this revision.

| Source | SHA-256 | Bytes |
|---|---|---:|
| [S1: F9 dynamics][S1], hazard and step | 34bc6843c9a354746a2cccd4f32c7422456aff9acc17b1cb6df1b48a21d1f82e | 30,952 |
| [S2: Frozen merge specification][S2], coordinate signs and placed Q | 39f66673657b0f429691c908142f889d9ef3d463a8372455cba95db7c486f52a | 20,166 |
| [S3: Root dynamics][S3], Moore offsets and placed Q | 483b8a378ebc6186c49f8627dd5897ef59312ed953b5a33f507cdf5eb12ae7a8 | 15,781 |
| [S4: Overview v1.8.2][S4], §§8–9 | 9c77bcd47385714c2588e5e5ba7fd4da401c36dfd744cc4bff787c78178fd53e | 53,759 |

[S1]: https://github.com/MikeBradshaw3000/ee-theory-lab/blob/d8b6f4cc1b02a48cf6cfbdcfedce79bf8e904945/flights/mfa_fidelity/instrument/mfa_instrument/f9/dynamics.py
[S2]: https://github.com/MikeBradshaw3000/ee-theory-lab/blob/d8b6f4cc1b02a48cf6cfbdcfedce79bf8e904945/flights/mfa_fidelity/spec/MERGE_SPECIFICATION_v0_4_FROZEN.md
[S3]: https://github.com/MikeBradshaw3000/ee-theory-lab/blob/d8b6f4cc1b02a48cf6cfbdcfedce79bf8e904945/flights/mfa_fidelity/instrument/mfa_instrument/dynamics.py
[S4]: https://github.com/MikeBradshaw3000/ee-theory-lab/blob/d8b6f4cc1b02a48cf6cfbdcfedce79bf8e904945/theory/overview/EE_emergence_overview_v1_8_2.md
