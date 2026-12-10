# L2 return — Q prospectus draft 2, short round

**9 December 2026 · Advisory review for Mike**

## Receipt

Computed from the actual file bytes before substantive review. All three identities match the supplied SHA-256 and byte size.

| Reference / file | Computed SHA-256 | Bytes | Result |
|---|---|---:|---|
| D2 — Q_ALLOCATION_PROSPECTUS_DRAFT2_2026-12-08.md | d67dace7dd93d6777a4c03d2bfa55436c2e24f6e8170b89709535e6d9b5f14da | 19,686 | Match |
| R — RULING_NOTE_TO_L1_F10_AND_Q_DRAFT1_2026-12-08.md | 69cc0c45d17392e4bf68c67bc28e7ce928a714e6f9c337e76dc5984eb841f7a4 | 4,786 | Match |
| P — L2_F10_Q_ROUND2_RETURN_2026-12-08.md | 6571b7702c57ac24935218c7a37331ffd4069cf83902edbc7da1a3e38bf33a0e | 29,293 | Match |

P arrived with a “(1)” filename suffix. D2 and R were recovered from saved copies; their measured bytes match the requested identities exactly.

## Dispositions and method

| Question | Disposition |
|---|---|
| Q1. Frozen read and estimand | **SOUND** |
| Q2. Aligned map and side-by-side standing | **SOUND** |
| Q3. Forecast arithmetic and approximation labels | **SOUND** |
| Q4. Pairing, intervals and outcome rules | **SOUND** |
| Q5. Compliance with Mike’s ruling | **SOUND** |

**No required changes within the requested scope.** These dispositions concern the prospectus on paper. They grant no contract, implementation or run authority.

I checked the additions against R, the relevant earlier findings in P, and source bytes at commit **d8b6f4cc1b02a48cf6cfbdcfedce79bf8e904945**, whose verified tree is **533d735a5d1efbab9f074191aa07d9cf90dd9b78**. The calculations below independently evaluate the stated deterministic approximations from their equations and unrounded inputs. No stochastic records, lattice experiments or prospective random streams were generated. Source identities appear at the end.

## Q1. Frozen read — SOUND

The proposed timing agrees with the placed F9 **step**. It computes the eight-neighbor fraction from the previous activity state, activates an inactive cell with probability \(1-\exp[-(\eta+g\lambda_i d_i)\Delta t]\), and retains an active cell when its uniform draw is at least \(q=1-\exp(-\mu\Delta t)\). Draft 2 chooses the read field before this step and writes \(\varepsilon X_i(t+1)\) afterward. Those writes first affect the following advance. Its separate Bernoulli(.25) initialization is an explicit prospectus choice; the imported object is the step, not the entire F9 run protocol. [D2 §§2–3; S1, `local_density`, `activation_probability`, `step`; S2]

Frozen read correctly fixes \(\lambda_{\mathrm{read},i}=v_{0,i}u_{0,i}r_{0,i}\), while recorded bases and writes continue accumulating. Ordinary activity coupling remains in both arms. Thus

\[
F_m=E[\Delta_{m,E}-\Delta_{m,F}]
   =E[V(v_{m,E}(T))-V(v_{m,F}(T))]
\]

is the **total effect, on this endpoint and map, of allowing accumulated condition changes to affect later activation**. It includes subsequent changes in writing volume and location, including effects propagated through neighbor activity. Different totals are consequences of the declared intervention and do not invalidate this estimand. Shared inputs do not alter the difference of marginal expectations. [D2 §§1, 3, 5; R, Part B item 1]

Each arm’s uniform reference separately receives that arm’s own budget. Since adding its spatially uniform increment leaves viability variance unchanged, \(\Delta_{m,R}\) is exactly its own-budget allocation contrast. Subtracting the two arm outcomes does not create an equal-budget comparison between arms. Draft 2 makes that distinction correctly; no matching or normalization is needed. [D2 §§3–4; P, Q-3–Q-4]

## Q2. Aligned map — SOUND

The aligned map preserves the exact viability map and each favorable coordinate’s marginal multiset. Both maps therefore have initial viability variance .036875. Their different joint assignments yield mean products .085 and .14225. The coordinate convention is also correct: alignment in favorable \(u=1-c\) means cost decreases as the other favorable coordinates increase. [D2 §2; S4 §§1.4, 4.4]

**“Two declared cases” is the right standing.** The side-by-side presentation supports conditional results for those two complete maps. It does not identify an isolated effect of alignment at matched composed field or activity, and D2 explicitly excludes that interpretation. The ruling required a second aligned case to prevent a single direction being generalized; it did not require matched mean products. No rescaling, activity matching or replacement map is required. [D2 §§1–2, 5–6; R, Part B item 2]

## Q3. Forecasts — SOUND

**Every forecast value reported in §§1, 3, 6 and 7 reproduces to its displayed rounding.** I recomputed the four-type recurrences at 45-digit arithmetic precision, including the transient from \(p_k(0)=.25\), writes from \(X_1\) through \(X_{1000}\), and the separate dispersion recursion. The two horizontal, two vertical and four diagonal neighbors reproduce the stated type-mixing matrix. [D2 §6; S3, `_MOORE_OFFSETS_A` and `_moore_sum_a`]

### Section 1: decompositions and feedback

Values below retain extra digits to make the independent calculation checkable. Here \(w\) is the closure’s mean-write vector.

| Map/read | \(2\operatorname{Cov}(v_0,w)\) | \(V(w)\) | \(\mathcal R_{\rm ind}\) | Means-only change | Change including dispersion |
|---|---:|---:|---:|---:|---:|
| Complementary / frozen | -4.515708435e-4 | 9.736167998e-6 | 1.140073556e-5 | -4.418346755e-4 | -4.304339400e-4 |
| Complementary / evolving | -5.238206595e-4 | 1.246100229e-5 | 1.197525932e-5 | -5.113596572e-4 | -4.993843979e-4 |
| Aligned / frozen | 4.188865860e-3 | 1.219202781e-4 | 1.174421541e-5 | 4.310786138e-3 | 4.322530353e-3 |
| Aligned / evolving | 4.645494591e-3 | 1.491645437e-4 | 1.184777016e-5 | 4.794659135e-3 | 4.806506905e-3 |

| Map | Means-only E−F | Dispersion difference | E−F including dispersion |
|---|---:|---:|---:|
| Complementary | -6.952498171e-5 | 5.745237693e-7 | **-6.895045794e-5** |
| Aligned | 4.838729967e-4 | 1.035547499e-7 | **4.839765514e-4** |

The latter forecasts are respectively −.6895045794 and +4.839765514 resolution units. These are recomputations of D2’s approximations, not measured lattice expectations.

### Sections 3 and 6: writes, budgets and products

| Map/read | Mean cumulative writes, A–D | Total budget per base |
|---|---|---:|
| Complementary / frozen | (.018171958115, .017475175580, .021001276543, .012353890646) | 17.6645890263 |
| Complementary / evolving | (.020179438178, .019318266848, .023276885777, .013515393206) | 19.5302359065 |
| Aligned / frozen | (.008807898088, .018972155512, .028253226152, .038627387058) | 24.2331307033 |
| Aligned / evolving | (.009382735407, .021077055666, .031390787901, .042347431583) | 26.6746907026 |

Budgets are \(1024\bar w\). The evolving-minus-frozen differences are 1.8656468802 and 2.4415599992 per base.

| Map | Evolving product increases, A–D | Frozen written-product range |
|---|---|---|
| Complementary | (16.528490%, 14.138241%, 15.041856%, 13.721379%) | 12.500293%–14.823225% |
| Aligned | (13.030739%, 16.655376%, 18.859808%, 19.268982%) | 12.202103%–17.484913% |

Frozen **read** products change by zero. The evolving product at \(T=1000\) is available to the next advance, as D2 says; calculating it does not add a 1,001st step. The bound \(0\le W_i\le.1\) also reproduces the coordinate range [.2,.8], including each analytic uniform reference. [D2 §§3, 6]

### Dispersion approximation

For the declared auxiliary chains,

\[
E[X_{t+1}\mid X_t]=a_t+(1-a_t-q)X_t.
\]

Consequently \(\operatorname{Cov}(S_t,X_{t+1})=r_tC_t\), which gives D2’s two recurrences for \(C_{t+1}\) and \(J_{t+1}\). Starting both at zero is correct because \(S_0=0\); initialization itself is not written. Independence across cells then gives

\[
\mathcal R_{\rm ind}
=(1-1/1024)\frac14\sum_k\varepsilon^2J_{k,1000}.
\]

The label is appropriately limited. This calculation is exact for those deterministic-rate auxiliary chains, but is an approximation to the coupled lattice. It retains temporal persistence while omitting spatial dependence and random activity/substrate coupling. Product at mean writes is another approximation. D2 expressly excludes an actual-lattice expectation, an uncertainty bound and a paired precision forecast. In particular, a nonnegative exact dispersion term does not make this numerical approximation a bound on the true term. No stronger claim is made. [D2 §§1, 4, 6]

### Section 7: floor-only limit

The independent finite-start calculation gives

\[
\begin{aligned}
q&=.1812692469220181,\\
p_*&=.05228232013731446,\\
E[W_i]&=.005311831636099057,\\
\operatorname{Var}(W_i)&=4.727465561253\times10^{-6},\\
E[\Delta]&=4.722848895666\times10^{-6}.
\end{aligned}
\]

I also checked the mean by the geometric-sum formula and the count variance by the analytical temporal covariance sum. The expected variance increase is .04722848896 resolution units. At \(g=0\), independent cell histories give this positive dispersion, while replaying identical inputs across reads makes their feedback difference **exactly zero for every pair**. This is an analytical limit, with no added simulated arm. [D2 §7; S1, `step` and `stationary_pi1`]

## Q4. Pairing, intervals and outcome rules — SOUND

The unchanged step takes one full-grid uniform array per advance. Replaying initialization and advance arrays across reads preserves each arm’s marginal law. Across independent replicate pairs, the sampling unit is correctly one \(f_{m,j}\); uncertainty uses the standard deviation of those 24 differences. The draft correctly promises neither pathwise ordering nor variance reduction. [D2 §5; S1, `step`]

The two-comparison adjustment is correct:

\[
I_m=\bar f_m\pm t_{23,.9875}s_{f,m}/\sqrt{24},
\qquad t_{23,.9875}=2.39787506466.
\]

Each two-sided interval has nominal error .025, giving simultaneous coverage at least .95 **if** the individual coverage is valid. Since these Student intervals are approximate, the simultaneous claim also remains approximate. Bonferroni does not require independence between maps. The per-read pointwise intervals are explicitly descriptive and do not enlarge the stated two-contrast family. [D2 §5]

The four outcome rules are disjoint and complete for valid intervals: wholly above \(+\delta\), wholly below \(-\delta\), wholly within the closed band, or otherwise unresolved. An interval excluding zero while contained in the band still indicates a resolved small effect at this resolution. Invalid evidence is not converted into a scientific null, and the analytical floor-only zero is properly distinguished from an unexpectedly zero estimated standard error. [D2 §§5, 7]

The complementary forecast is handled correctly. If an interval were centered on the recomputed forecast, containment would require half-width

\[
h\le10^{-4}-6.895045794\times10^{-5}
=3.104954206\times10^{-5}.
\]

D2 supplies no paired precision forecast and makes no promise that 24 pairs achieve this width. It permits either a resolved small effect or an unresolved result, with no extension to force a sign or resolution. The within-band forecast is therefore not mistaken for an established small effect. [D2 §§1, 5–6]

## Q5. Ruling compliance — SOUND

All nine Part B instructions are carried out:

| Ruling items | Draft 2 implementation |
|---|---|
| 1–2: frozen read and aligned map | §§1–3 define both, disclose unequal budgets and different mean products, and retain case-specific interpretation. |
| 3–6: forecasts, direct endpoint, product changes, floor-only limit | §§1, 4, 6–7 supply the required calculations, distinctions and limits. |
| 7–8: common-increment scope and retained controls | §§2–3 and 8 retain the active-cell tick, floor-supported activity, no decay/clipping, \(g=2\), \(\varepsilon=10^{-4}\), 1,000 advances and raw viability variance. Differentiated channels remain deferred. |
| 9: new size | §5 declares 24 pairs per map: 24 trajectories per map/read, 48 pairs and 96 trajectories overall. |

Making E−F the principal feedback comparison implements the ruling while retaining the single underlying viability-variance quantity. Pairing and the two-contrast adjustment specify that new comparison; they add no arm or adaptive extension. Mike’s instruction to add a second map supersedes P’s earlier recommendation to retain one map. [R, Part B; P, Q-4–Q-5; D2 §§1–5]

The indicator test remains first by Mike’s chosen order. Draft 2 returns through this short review to Mike and claims no contract or run authority. I found no scope expansion or unfulfilled Part B instruction. [R, Standing; D2 §8]

## Pinned source identities

These bytes were independently extracted from the verified commit, rather than treating the source hashes printed in D2 or P as verification.

| Source | SHA-256 | Bytes |
|---|---|---:|
| [S1 — F9 dynamics][S1] | 34bc6843c9a354746a2cccd4f32c7422456aff9acc17b1cb6df1b48a21d1f82e | 30,952 |
| [S2 — F9 configuration][S2] | 5295fef5e21e8350a41d5a57d11f8589272714dc75a179a282043f989f6bf6bb | 11,239 |
| [S3 — Root dynamics][S3] | 483b8a378ebc6186c49f8627dd5897ef59312ed953b5a33f507cdf5eb12ae7a8 | 15,781 |
| [S4 — Frozen merge specification][S4] | 39f66673657b0f429691c908142f889d9ef3d463a8372455cba95db7c486f52a | 20,166 |

[S1]: https://github.com/MikeBradshaw3000/ee-theory-lab/blob/d8b6f4cc1b02a48cf6cfbdcfedce79bf8e904945/flights/mfa_fidelity/instrument/mfa_instrument/f9/dynamics.py
[S2]: https://github.com/MikeBradshaw3000/ee-theory-lab/blob/d8b6f4cc1b02a48cf6cfbdcfedce79bf8e904945/flights/mfa_fidelity/instrument/mfa_instrument/f9/config.py
[S3]: https://github.com/MikeBradshaw3000/ee-theory-lab/blob/d8b6f4cc1b02a48cf6cfbdcfedce79bf8e904945/flights/mfa_fidelity/instrument/mfa_instrument/dynamics.py
[S4]: https://github.com/MikeBradshaw3000/ee-theory-lab/blob/d8b6f4cc1b02a48cf6cfbdcfedce79bf8e904945/flights/mfa_fidelity/spec/MERGE_SPECIFICATION_v0_4_FROZEN.md

**For Mike, outside Q1–Q5:** No additional issue identified in this limited review.

