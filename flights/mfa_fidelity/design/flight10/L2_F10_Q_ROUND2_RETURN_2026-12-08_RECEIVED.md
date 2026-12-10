# L2 return — Flight 10 design and Q prospectus, round 2

**8 December 2026 · Consultation before Mike's ruling**

This return answers F10-1 through F10-4 and Q-1 through Q-5. Mike remains the decision authority. The drafts are considered independently. The return changes neither draft and grants no implementation, contract or execution authority.

**Evidence and method.** I read both drafts and the request in full and checked the pinned hazard source. Numerical work here consists of deterministic probability calculations, stationary closure solutions and finite-horizon mean-field recurrences. No random records, lattice experiments or qualification runs were executed. No code artifact, contract or run plan is supplied. Calculations described as exact concern the specified mathematical model; closure forecasts are not measured lattice outcomes.

## Receipt and source identity

| Received or retained file | SHA-256 | Bytes |
|---|---|---:|
| L2_CONSULTATION_REQUEST_F10_AND_Q_ROUND2_2026-12-08.md | dc80ed55bcd656d477bdeab0d1c2f66109e6ff216b3a4c4a9fda3b5e2d0f2f07 | 5,908 |
| F10_MEASUREMENT_DECLARATION_AND_DESIGN_DRAFT1_2026-12-08.md — **Part A** | 4fbf6e9a0cf96e3d097f0e4a380b39334d6248eaaddd84071677c03bb07d7a41 | 18,681 |
| Q_ALLOCATION_PROSPECTUS_DRAFT1_2026-12-08.md — **Part B** | a7062f8bf8b66b22aaa7c2340640618f47a2614c388eedbc289f913b70782bf8 | 13,847 |
| DIRECTION_TO_L1_FLIGHT10_2026-12-08.md | 28c609bf99c086d60203404fbdfc5806562b47b5d04cb4035bcd75e5cf7961a4 | 6,566 |
| L2_F10_QUICK_TEST_CONSULTATION_RETURN_2026-12-08.md | 8b8a8f6786071f49a9e948d8ae144b42c9c9819fe9992e9bad5313538045d52e | 39,021 |

The retained detached checkout was rechecked at **d8b6f4cc1b02a48cf6cfbdcfedce79bf8e904945**, tree **533d735a5d1efbab9f074191aa07d9cf90dd9b78**. References to Part A and Part B mean the exact bytes above.

| Source | SHA-256 | Bytes |
|---|---|---:|
| [S1: F9 dynamics][S1], local_density, activation_probability, stationary_pi1 and step | 34bc6843c9a354746a2cccd4f32c7422456aff9acc17b1cb6df1b48a21d1f82e | 30,952 |
| [S2: F9 configuration][S2], time/deactivation constants | 5295fef5e21e8350a41d5a57d11f8589272714dc75a179a282043f989f6bf6bb | 11,239 |
| [S3: Root dynamics][S3], Moore offsets and placed Q | 483b8a378ebc6186c49f8627dd5897ef59312ed953b5a33f507cdf5eb12ae7a8 | 15,781 |
| [S4: Frozen merge specification][S4], §§1.4 and 4 | 39f66673657b0f429691c908142f889d9ef3d463a8372455cba95db7c486f52a | 20,166 |
| [S5: Overview v1.8.2][S5], §§8–9 | 9c77bcd47385714c2588e5e5ba7fd4da401c36dfd744cc4bff787c78178fd53e | 53,759 |

## Arithmetic L1 confirmed

**I found no error in the listed confirmed arithmetic.**

For F10, the 32 correlated unordered pairs contribute $32(\pm.25)/256=\pm.03125$ to D1 and $2(32)(\pm.25)=\pm16$ to D2. Row-offset-four pairs on the 8×8 torus are not Moore neighbors. The values of $q$, both independent floors, and $1/(1+q)=.8465470532\ldots$ are correct; the last is a stationary-balance ceiling. The budgets 624 / 144 / 288 and the ten activity-match quantities are correct.

For Q, the four products, initial viability variance .036875, variance identity, illustrative changes −.011875 and +.013125, and coordinate upper bound .8 are correct. The rough precision, grid-sensitivity and “nearly frozen” claims are separate matters addressed below.

## F10-1. Shared-Markov qualification tolerance

**The proposed 24 pairs and ±.010 tolerance have more margin than L1 estimated.** The relevant score is the paired squared difference, not an ordinary variance estimate with the original chain's correlation time.

Let $A_t,B_t$ be independent stationary binary Markov chains with mean $p$, persistence eigenvalue $r=.8$, and $v=p(1-p)$. Set $D_t=A_t-B_t$. In the fully shared spatial cases, the spatial averages collapse to

\[
\widehat D_1=\frac1T\sum_t\frac{D_t^2}{2},
\qquad
\widehat L_\ell=\frac1{T-\ell}\sum_t\frac{D_tD_{t+\ell}}2.
\]

Their means are $v$ and $vr^\ell$. For the actual D1 score $Y_t=D_t^2/2$, direct Markov algebra gives

\[
\gamma_Y(h)=
\frac{v(1-2p)^2}{2}r^{|h|}+v^2r^{2|h|}.
\]

Consequently,

\[
\operatorname{Var}(\widehat D_1)=
\frac{T\gamma_Y(0)+2\sum_{h=1}^{T-1}(T-h)\gamma_Y(h)}{T^2}.
\]

At $p=.5$, the first term vanishes: this score retains $r^2=.64$ persistence, rather than $r=.8$. The equivalent independent-observation counts are approximately **647 for p=.25 and 900 for p=.5**, rather than 455.

### Anticipated interval widths

The table uses the exact finite-record variances of these Markov scores and

\[
H=t_{23,.975}\sqrt{\operatorname{Var}(\text{one pair score})/24},
\qquad t_{23,.975}=2.06865761.
\]

These are planning half-widths for the stated approximate Student intervals. They are not guarantees about realized widths or exact coverage. Under an approximately normal pair-score distribution, using the expected random sample standard deviation would reduce these values by about 1.1%.

| Quantity | Truth at p=.25 | Half-width at p=.25 | Truth at p=.5 | Half-width at p=.5 |
|---|---:|---:|---:|---:|
| D1 | .187500 | **.004018** | .250000 | **.003520** |
| L1 | .150000 | **.003783** | .200000 | **.003520** |
| L4 | .076800 | **.003277** | .102400 | **.003521** |
| L16 | .00527766 | **.002693** | .00703687 | **.003527** |
| D3 | .0773592 | **.002632** | .103146 | **.002753** |

The positive-lag calculations include overlap between lag pairs and covariance between the three lag estimates. In particular, D3's variance is the sum of all nine cross-lag covariances divided by nine; its components are not treated as independent.

For reproducibility, the one-pair variances, ordered as D1, L1, L4, L16, D3, are:

- p=.25: $(9.0522485,\ 8.0253555,\ 6.0209569,\ 4.0686775,\ 3.8847254)\times10^{-5}$.
- p=.5: $(6.9475468,\ 6.9492425,\ 6.9543346,\ 6.9747776,\ 4.2508748)\times10^{-5}$.

They follow from the four-state chain $(A_t,B_t)$ with transition matrix $M=K\otimes K$, where

\[
K=
\begin{pmatrix}
1-p(1-r)&p(1-r)\\
(1-p)(1-r)&1-(1-p)(1-r)
\end{pmatrix}.
\]

Using stationary distribution $((1-p)^2,v,v,p^2)$ and difference values $(0,-1,1,0)$, evaluate each fourth moment at its sorted observation times. For $n_\ell=T-\ell$, the finite covariance is

\[
\frac1{n_\ell n_m}
\sum_{t=0}^{n_\ell-1}\sum_{s=0}^{n_m-1}
\left[
\frac14E(D_tD_{t+\ell}D_sD_{s+m})-v^2r^{\ell+m}
\right].
\]

Repeated times use the corresponding powers of the difference value. This computation also reproduces the separate D1 formula.

### What the margin means

The largest anticipated half-width is about .0040, leaving about .0060 within the ±.010 tolerance. Containment also depends on the estimated center: it requires $|\widehat\mu-\mu|+H\le.010$. A stochastic miss remains possible, and the terminal unresolved branch remains appropriate. There is no quantitative reason here to widen the tolerance or add repetitions simply to avoid that possibility.

L16 is noisier **relative to its small mean**, but not substantially noisier in absolute covariance units. Both L16 truths are smaller than .010. Therefore, qualification at that tolerance does not itself establish sensitivity to the smallest lag signal or preservation of its positive sign. Actual intervals may resolve it; that is a separate result. The larger L1/L4 signals and the iid-versus-persistent controls still discriminate the temporal property.

Recommendation (F10-1): Retain 24 replica pairs and the ±.010 shared-Markov tolerance; add the estimator-specific precision forecast and the limited-resolution statement for lag 16.

## F10-2. Floor-grid granularity against the ±.03 match

**The nine-point grid is defensible, although L1 understated the coupled sensitivity at the low target.** The calculation does not establish that a denser grid is necessary.

For a homogeneous stationary mean-density approximation to the actual discrete-time rule, [S1], [S2]

\[
qp=(1-p)\{1-\exp[-(\eta+gp)]\}.
\]

Thus the closure's target floor and sensitivity are

\[
\eta_{\rm MF}(p,g)=h(p)-gp,\qquad
h(p)=-\log\left(1-\frac{qp}{1-p}\right),
\]

\[
\frac{dp}{d\eta}=\frac1{h'(p)-g},\qquad
h'(p)=\frac{q}{(1-p)[1-(1+q)p]}.
\]

This substitutes mean activity for the fluctuating neighborhood and neglects its correlation with focal-cell inactivity. It supplies a forecast, not verified lattice matching.

| Target | Gain | Sensitivity dp/dη | Local occupancy step for the nine-point grid |
|---:|---:|---:|---:|
| .25 | .1 | 4.11556 | .03206 |
| .25 | .2 | 6.99397 | .05449 |
| .50 | .1 | 1.27289 | .03182 |
| .50 | .2 | 1.45855 | .03646 |

Spacing alone is insufficient: the targets' locations between the actual candidates matter. Solving the closure at the declared floors gives:

| Target | Gain | Best j | Floor | Predicted occupancy | Target error |
|---:|---:|---:|---:|---:|---:|
| .25 | .1 | 5 | .03895350 | .25660610 | +.00660610 |
| .25 | .2 | 2 | .01558140 | .27110944 | +.02110944 |
| .50 | .1 | 6 | .15000000 | .50000000 | 0 |
| .50 | .2 | 4 | .10000000 | .50000000 | 0 |

For the low target, adjacent-arm occupancy differences are approximately .00661 and .01450, both inside ±.03. The smallest target-match margin is **.00889**, at low target/high gain.

An approximate global-density linear-noise calculation also puts the anticipated Bonferroni uncertainty well below that margin. With $a=qp/(1-p)$, use global-mode coefficient

\[
\alpha=1-a-q+g(1-p)(1-a)
\]

and innovation variance per cell

\[
b=pq(1-q)+(1-p)a(1-a).
\]

For 48 independent evaluation trajectories, the large-T occupancy half-width is approximately

\[
t_{23,.9975}\sqrt{\frac{b}{48NT(1-\alpha)^2}},
\qquad t_{23,.9975}=3.103997.
\]

The finite-T version predicts arm half-widths approximately **.00023–.00057**, and a largest adjacent-difference half-width about **.00067**. This is a closure-based precision forecast, not a bound. Actual correlations and departure from the closure remain unknown; they matter more than the Bonferroni multiplier in this estimate.

A fixed seventeen-point grid $jh(p)/16$ would improve the low-target/high-gain closure prediction to .24545293, an error of −.00454707. Its benefit is reduced discretization sensitivity. Using it for all four coupled arms would raise calibration from 144 to 272 trajectories; using it only at the low target would give 208. Neither expansion is compelled by these calculations.

The nine-point design should retain its honest failure branch: it may fail to match within its candidate set. The stationary occupancy ceiling is a feasibility reference, not a certificate of this finite-horizon calibration.

Recommendation (F10-2): Retain the nine-point grid and the ±.03 match requirements; add the coupled-sensitivity forecast and retain failed matching as a terminal visible outcome.

## F10-3. Informativeness of the primary endpoint

**The principal value of Flight 10 is qualification of specified measurements.** D1 can remain primary within the subsequent lattice application, with the overall report framed in that order.

Ordinary coupling already gives an analytical reason to expect neighbor covariance to increase initially. Around the stationary independent law, let $a=qp/(1-p)$ and $R=1-a-q$. A first-order perturbation at matched mean activity gives

\[
D_1(g)=
g\frac{2R(1-a)(1-p)p(1-p)}{8(1-R^2)}
+O(g^2).
\]

The next-tick covariance has the first-order balance

\[
C'=R^2C+\frac{2gR(1-a)(1-p)p(1-p)}8+O(g^2).
\]

It follows from independent next-tick innovations and the direct neighbor term in the hazard. The first-order floor adjustment does not itself create cross-cell covariance. [S1]

The coefficients are approximately .05894 at p=.25 and .02747 at p=.5. A gain increment of .1 therefore has leading-order increases **.00589 and .00275**, respectively, above the declared .001 resolution.

This is not a monotonicity theorem for gains .1 and .2, the particular imperfectly matched floors, or the finite observation segment. A failure of the declared ordering can still teach something about that path, approximation or measurement response. A successful ordering would be a useful controlled application of the instrument, with an expected physical interpretation. It would not establish a new organizational property.

The two report rows remain valuable: qualification establishes performance on the planted families; the lattice row assesses the separate ordering prediction. An unexpected lattice result does not retrospectively make an otherwise qualified estimator defective.

Recommendation (F10-3): Retain D1 as the primary lattice endpoint, while presenting the overall study as measurement qualification followed by a bounded, analytically motivated application.

## F10-4. Other changes before ruling

The replica estimator and its finite-horizon interpretation are sound. Independence between copies, the exact D1–D2 identity, separate calibration/evaluation streams and explicit phase-4 keys are correctly stated. The terminal rule appropriately requires an interval to exclude the specified meaningful increase before declaring it absent.

**Replace one signed temporal fixture.** The current period-two fixture gives

\[
\widehat L_1=-\tfrac12,\qquad
\widehat L_4=\widehat L_{16}=+\tfrac12,\qquad
\widehat D_3=+\tfrac16.
\]

It detects a clipped negative component, but does not directly detect clipping only the aggregate D3. A replacement with the same 64-tick extent is

\[
X_i^a(t)=1\{t\bmod3\in\{0,1\}\},\qquad
X_i^b(t)=1-X_i^a(t)
\]

at every cell. The difference repeats $(+1,+1,-1)$. Since $64-1$, $64-4$ and $64-16$ are multiples of three,

\[
\widehat L_1=\widehat L_4=\widehat L_{16}
=\widehat D_3=-\tfrac16.
\]

This is a deterministic arithmetic fixture, not a sampled qualification world. It adds no case or execution budget.

Two forms of dependent evidence should remain explicit. In fully shared records, D2a equals D1 exactly. Also, containment of all three component-lag intervals within a common tolerance implies containment of D3's interval: its mean error is bounded by the average absolute component error, and its sample standard deviation by the average component standard deviation. Neither repeated check supplies independent corroboration. The aggregate's direct arithmetic check still matters.

Finally, keep **“not ordered at the declared resolution”** throughout the report: the rule permits a positive increment smaller than .001. Preserve pointwise qualification and approximate-interval language. The planted tolerances do not confer a universal .001 measurement-error bound on the lattice comparison.

Recommendation (F10-4): Substitute the period-three negative-D3 fixture and clarify dependent qualification evidence and resolution language; retain the estimator, stream separation and bounded terminal logic.

## Q-1. Is the outcome largely fixed by the map?

**The map supplies a clear negative quantitative forecast.** The opposite-sign admissible allocations in Part B establish algebraic possibility, but are not sufficient grounds for treating the likely sign under the declared dynamics as unknown.

With accumulating Q and no decay, the declared Q-on field is evolving; a stationary four-type activity calculation must first refer to the **frozen initial field**. I make that approximation explicitly, then calculate the finite-horizon evolving-field closure.

### Source-aware four-type stationary approximation

The tile's Moore-neighbor multiplicities are two horizontal, two vertical and four diagonal neighbors. Consequently, [S1], [S3]

\[
\begin{aligned}
d_A&=(p_B+p_C)/4+p_D/2,\\
d_B&=(p_A+p_D)/4+p_C/2,\\
d_C&=(p_A+p_D)/4+p_B/2,\\
d_D&=p_A/2+(p_B+p_C)/4.
\end{aligned}
\]

The actual hazard gives $q=1-e^{-.2}$ and $a_k=1-.99e^{-2\lambda_kd_k}$. The exact frozen-field stationary balance is

\[
q p_k=E[(1-X_i)(1-.99e^{-2\lambda_kd_i})].
\]

The mean-density closure replaces its right side by $(1-p_k)a_k$, giving $p_k=a_k/(a_k+q)$. Solving those four coupled equations yields:

| Type | Initial λ | Mean neighbor activity d | Stationary p | Mean write approximation 0.1p |
|---|---:|---:|---:|---:|
| A | .098 | .157200 | .180916 | .0180916 |
| B | .080 | .180542 | .174014 | .0174014 |
| C | .120 | .162929 | .209240 | .0209240 |
| D | .042 | .186271 | .122773 | .0122773 |

The ranking **C > A > B > D** survives the neighborhood calculation. Ranking the products alone would not have been a sufficient derivation.

Using these mean writes,

\[
2\operatorname{Cov}(v_0,EW)\approx-4.51197\times10^{-4},
\]

\[
V(EW)\approx9.73333\times10^{-6},
\qquad
\Delta_{\rm mean\ writes}\approx-4.41463\times10^{-4}.
\]

That is a predicted decline about **4.4 times** the declared resolution.

### Expected variance needs a stochastic-dispersion term

Variance of mean writes is not expected variance of realized writes. The exact expectation identity is

\[
E[\Delta]
=2\operatorname{Cov}(v_0,EW)+V(EW)+R_W,
\]

\[
R_W=\frac1N\sum_i\operatorname{Var}(W_i)
-\operatorname{Var}(\bar W)
=E[V(W-EW)]\ge0.
\]

The table's plug-in result omits $R_W$. Under the additional approximation of independent cells with frozen activation rates, put $r_k=1-a_k-q$. Then

\[
\operatorname{Var}(W_k)=
\varepsilon^2p_k(1-p_k)
\left[T+2\sum_{h=1}^{T-1}(T-h)r_k^h\right].
\]

This gives $R_W\approx1.13682\times10^{-5}$ and

\[
E[\Delta]\approx-4.30095\times10^{-4},
\]

still about **4.3 resolutions below zero**. This is an independent-cell correction, not the actual coupled lattice's dispersion. Spatial dependence affects both terms in $R_W$.

### The finite start and evolving conditions

Starting the deterministic four-type recurrence at the declared $p_k(0)=.25$, use

\[
p_k(t+1)=(1-q)p_k(t)+(1-p_k(t))a_k(t),
\qquad
w_k(t+1)=w_k(t)+\varepsilon p_k(t+1).
\]

Holding the condition field frozen gives $w(1000)\approx(.0181720,.0174752,.0210013,.0123539)$ and a means-only contrast **−4.41835×10⁻⁴**. For this closure, the finite start hardly changes the stationary forecast.

Allowing the bases read by activation to evolve as $b_k(t)=b_{0,k}+w_k(t)(1,1,1)$ gives:

| Type | Cumulative write at 1000 | Occupancy at 1000 | Final λ | Relative λ increase |
|---|---:|---:|---:|---:|
| A | .0201794 | .224286 | .114198 | 16.53% |
| B | .0193183 | .213833 | .091311 | 14.14% |
| C | .0232769 | .258226 | .138050 | 15.04% |
| D | .0135154 | .148014 | .047763 | 13.72% |

The decomposition is

\[
2\operatorname{Cov}(v_0,w)\approx-5.23821\times10^{-4},
\qquad V(w)\approx1.24610\times10^{-5},
\]

\[
\Delta_{\rm evolving,\ mean\ writes}\approx-5.11360\times10^{-4}.
\]

These remain means-only closure quantities. They do not include the actual stochastic $R_W$, and product-at-mean-writes also approximates a heterogeneous, correlated substrate.

**“Nearly frozen” is too strong without specifying a metric.** The writes are small in absolute coordinate units, but the predicted products rise approximately 14–17%. Small additions to factors as low as .2 need not be small relative product changes.

### What the experiment would still establish

The closure neglects focal-state/neighborhood correlations, correlations among neighbors, within-type variation of cumulative writes, and dependence between current activity and accumulated conditions. An alternative closure that averages the exponential over independent Bernoulli neighbors,

\[
a_k=1-.99\prod_j[1-p_j+p_je^{-2\lambda_k/8}]^{n_{kj}},
\]

gives means-only forecasts approximately **−4.326×10⁻⁴** on the frozen field and **−4.995×10⁻⁴** with evolving bases. This checks sensitivity to one approximation; it does not bound the omitted correlations.

The 24-run experiment can therefore be informative as a **quantitative check of this conditional forecast**: actual magnitude, stochastic dispersion, and departures caused by the local and history-dependent process remain to be measured. An outcome inconsistent with the forecast would be informative. A negative outcome would support this map-specific calculation, not a general principle that Q reduces inequality.

The calculation supplies a stronger rationale than the two extreme allocation examples. Those examples may remain as arithmetic illustrations, but should cease to carry the justification for empirical uncertainty. Nor should 24 runs be described as a guaranteed resolution budget; a lattice uncertainty estimate has not yet been obtained.

Recommendation (Q-1): Add the explicit negative quantitative forecast, distinguish mean-write variance from expected realized variance, and justify the experiment as a bounded test of that forecast and its omitted dependencies.

## Q-2. Floor-dominated case

**The proposed controls are not predominantly floor-driven in the present closure.** The floor's shares of total mean hazard are approximately .246, .258, .204 and .391 for A, B, C and D. These are hazard shares, not cause-labeled shares of activation events. The primitive does not supply such cause labels. [S1]

The floor-only limit is nevertheless useful. At $g=0$,

\[
p_*=\frac{.01}{.01+q}=.0522823201\ldots,
\qquad r_0=1-.01-q.
\]

From the stated initial Bernoulli(.25) law,

\[
p_t=p_*+(.25-p_*)r_0^t,
\]

and the expected cumulative write at 1000 ticks is approximately **.00531183**, identical across types. Expected alignment with initial viability is zero.

Independent histories still produce unequal realized writes. Using $\operatorname{Cov}(X_s,X_t)=p_s(1-p_s)r_0^{t-s}$ for $t\ge s$, the finite-horizon calculation gives

\[
E[\Delta]=(1-1/N)\operatorname{Var}(W_i)
\approx4.72285\times10^{-6}.
\]

This is only **0.047 of the declared resolution**. It is a small positive dispersion effect, not exactly zero.

A sufficiently floor-dominated regime could thus give a resolved “no difference at the declared resolution.” That would describe the chosen intervention. A small effect and insufficient precision remain different outcomes. The current source-aware forecast, however, supplies no reason to change gain, write size or horizon merely to escape an anticipated null.

Recommendation (Q-2): Keep the declared gain, write size and horizon for the allocation question; add the floor-only limiting calculation and preserve the distinction between a resolved small effect and unresolved precision.

## Q-3. Value of the equal-allocation reference

Keep the reference, but lead with the directly observed endpoint:

> Change in raw viability variance under activity-directed writing; under the declared unsaturated, equal-budget reference, this is also exactly the allocation contrast.

Here $v_U(T)=v_0+\bar W(T)$, so $V(v_U(T))=V(v_0)$ for every directed run. This is an exact accounting identity, not a separate dynamic finding. It explains why unequal allocation can be interpreted at the same per-base, per-tick budget and why another activity simulation is unnecessary.

The equivalence depends on these additive, unclipped, no-decay declarations. It should not be carried automatically to a different Q form or unevenness measure.

Recommendation (Q-3): Lead with change in initial raw viability variance, retaining equal allocation as its exactly equivalent budget-reference interpretation.

## Q-4. Feedback

**Feedback is present, but its contribution is not identified by the primary contrast.** Writes alter the bases, altered bases change activation, and altered activity changes later writes. The relative product changes in Q-1 show why that loop cannot simply be dismissed as negligible.

The analytic uniform reference redistributes the directed process's budget. It does not remove substrate readback from that directed process. Consequently, its comparison cannot separate writing generated on the initial condition field from the additional effect of allowing writes to alter subsequent activity.

In the same deterministic four-type calculation,

\[
\Delta_{\rm evolving}\approx-5.11360\times10^{-4},
\qquad
\Delta_{\rm frozen\ read}\approx-4.41835\times10^{-4}.
\]

The difference is **−6.95250×10⁻⁵**, below the current resolution scale $10^{-4}$. Thus most of the negative primary forecast already exists with the initial field held fixed, even though the evolving products change materially.

If Mike wants the effect of feedback itself, the smallest conceptual addition is a **frozen-read counterfactual**: keep activity-directed accumulation of writes, but hold the condition field read by activation at its initial value. Comparing it with the evolving-read process identifies a different question. Their realized budgets may differ; that difference is part of feedback and must not be mislabeled an equal-budget allocation comparison.

Increasing writes alone would not supply that identification. If a larger prospective feedback contrast were subsequently desired, $\varepsilon=2\times10^{-4}$ at the same horizon still proves a coordinate upper bound of .9. The same closure gives an evolving-minus-frozen-read contrast about **−3.07×10⁻⁴** at that setting. This is a sensitivity calculation, not a selected change, a guarantee or a new run plan.

The current allocation question can stand with its limited interpretation. A feedback-specific question would require an explicit revision of the comparison and its intended resolution.

Recommendation (Q-4): Describe the present result as allocation under a process containing feedback; use a separately declared frozen-read contrast if the intended claim concerns feedback's contribution.

## Q-5. Other changes before ruling

The principal revision is to strengthen the quantitative justification. As Part B correctly states, its two examples establish algebraic possibility rather than forecasts; they do not establish that the signs are comparably likely under the chosen map. Add the source-aware forecast and its limitations. Preserve the one-map scope: the deliberately complementary starting profiles are a legitimate conditional case, but they do not represent a population of possible landscapes.

The common-increment limitation is correctly acknowledged. Equal writes keep each cell's pairwise favorable-base differences invariant. A result here cannot establish differentiated generated channels or validate the Overview's stronger account of historical distinctness. [S4], [S5] Mike's direction permits the reduced candidate; this review does not impose differentiated channels or a rival base set.

Keep the source distinction explicit. The proposal imports the F9 hazard step and adds its own post-update focal-cell action rule; it does not invoke the placed root Q unchanged. Keep the action unit as active-cell ticks, retain floor-supported activity, and preserve the exact retained-budget and unclipped-domain reasoning.

The proposed approximate Student interval is acceptable for this single bounded mean contrast, with its stated limitations. It is not evidence that the effect will be resolved. Numerical failure and scientific “no difference” must remain separate.

Recommendation (Q-5): Retain the reduced candidate and single-map scope, while adding the quantitative baseline and limiting conclusions to its accuracy or departure under the declared stochastic process.

## Closing dispositions

**Part A — accept with named changes.**

- Add the shared-Markov precision forecast and lag-16 qualification limit; retain 24 pairs and ±.010.
- Add the coupled grid-sensitivity/matching forecast; retain the nine-point grid and fixed budgets.
- Present measurement qualification as the principal contribution, with D1 primary within the lattice application.
- Replace the period-two signed fixture with the period-three negative-D3 fixture; clarify dependent evidence and “not ordered at the declared resolution.”

**Part B — accept with named changes for the stated allocation question.**

- Add the negative source-aware forecast and the stochastic-dispersion distinction.
- Make the direct viability-variance change the leading endpoint, with its exact equal-allocation interpretation.
- Strengthen the algebraic rationale with the quantitative forecast and its limits; do not adopt L1's near-frozen estimate as an established premise.
- State that the present comparison does not identify feedback's contribution; retain the common-increment and one-map limitations.

No numerical change to the present Q gain, increment, horizon or repetition count is required by this review. A question specifically about feedback's causal contribution would need a revised comparison. These dispositions are advice for Mike's ruling, not authorization of either draft.

[S1]: https://github.com/MikeBradshaw3000/ee-theory-lab/blob/d8b6f4cc1b02a48cf6cfbdcfedce79bf8e904945/flights/mfa_fidelity/instrument/mfa_instrument/f9/dynamics.py
[S2]: https://github.com/MikeBradshaw3000/ee-theory-lab/blob/d8b6f4cc1b02a48cf6cfbdcfedce79bf8e904945/flights/mfa_fidelity/instrument/mfa_instrument/f9/config.py
[S3]: https://github.com/MikeBradshaw3000/ee-theory-lab/blob/d8b6f4cc1b02a48cf6cfbdcfedce79bf8e904945/flights/mfa_fidelity/instrument/mfa_instrument/dynamics.py
[S4]: https://github.com/MikeBradshaw3000/ee-theory-lab/blob/d8b6f4cc1b02a48cf6cfbdcfedce79bf8e904945/flights/mfa_fidelity/spec/MERGE_SPECIFICATION_v0_4_FROZEN.md
[S5]: https://github.com/MikeBradshaw3000/ee-theory-lab/blob/d8b6f4cc1b02a48cf6cfbdcfedce79bf8e904945/theory/overview/EE_emergence_overview_v1_8_2.md
