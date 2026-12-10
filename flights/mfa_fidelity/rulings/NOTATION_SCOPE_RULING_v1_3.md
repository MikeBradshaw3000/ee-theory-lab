# Ruling — Notation Scope and the Overview ↔ Contract ↔ Frozen-Specification Translation Table (v1.3)

**Status:** v1 RATIFIED by Mike, 2026-10-15, with §3 ruled as option (a); **v1.1 appends four rows (§2a) for Contract F8** and changes nothing above them — ratified by the F8 freeze commit that placed v1.1; **v1.2 appends five rows (§2b) for Contract F9** and changes nothing above them — ratified by Mike by the commit that placed v1.2 (`b2a5674`), after the F9 freeze (`595ddc8`, 2026-11-15); **v1.3 appends seven rows (§2c) for Contract F10** and changes nothing above them — ratified by Mike by the F10 freeze commit, which places this file. Drafted by L1 under the introduction plan Mike agreed 2026-10-11; v1.1 drafted 2026-10-22 against Contract F8 §9 and conformed to the frozen v0.8.4 on 2026-10-23.
**Purpose:** to fix, once, which symbols belong to which document, so that the same letter meaning different things in the Overview, the E1 contract and amendment, and the frozen specification can never be read across a boundary. The E1-R amendment §9 repaired one such collision (the unlabelled η(t)); this ruling makes the rule general and records the table.

---

## 1. The scope rule

1. **Three notational domains, each sovereign in its own documents.**
   - **O** — the Overview of the Theory (`theory/overview/`, currently v1.8.1): the mean-field statement.
   - **C** — flight contracts, amendments and governance records (`flights/mfa_fidelity/contracts/`, `governance/`): the pre-registered claims and their grammar. Flight 8's contract will carry the amendment §9 names.
   - **S** — the frozen specification and the instrument (`flights/mfa_fidelity/spec/MERGE_SPECIFICATION_v0_4_FROZEN.md`, `instrument/`): the substrate rule as implemented. Frozen; its names cannot change without a new specification version.
2. **A symbol means what its domain's document says, and nothing else.** No document may use a symbol from another domain without naming the domain (e.g. "the Overview's β", "the specification's β").
3. **Correspondence is stated only in this table.** Where an object in one domain corresponds to an object in another, the correspondence is an entry here, with its nature stated (identity, projection, or name-only). A correspondence not in the table does not exist for governance purposes.
4. **Frozen names win in S.** Where S and the amendment disagree (the specification's `η_MFA` for the Landau noise term; the amendment's ξ_ρ(t)), S keeps its name inside S, the amendment's name is used in C and O, and the table records the pair. Nothing in S is renamed.
5. **The table is append-only.** A new flight, specification version or Overview version adds rows; existing rows are never rewritten, only marked superseded with the version that superseded them.

## 2. The translation table

| Object | O — Overview v1.8.1 | C — E1-R amendment §9 / Flight 8 | S — frozen spec v0.4 / instrument | Nature of correspondence |
|---|---|---|---|---|
| Structural bases | v, c, r | v, c, r | v, c, r (`u_base ≡ 1 − c` is the cost-complement base; `u_t` is the exogenous drive — never the same symbol) | identity of meaning; S adds the complement and the drive |
| Control quantity | Λ = F(v, c, r), one function at two resolutions (§7) | Λ (per-cell, locally configured) | Λ via the F dispatch, per cell | identity; O's aggregate Λ is the coarse-graining of S's per-cell Λ (MFP bridge) |
| Activation density | ρ (§10) | ρ | `density/8` (Moore-neighborhood active fraction, local read, D2 ruling); global ρ as committed comparator | projection: O's ρ is the mean-field projection of S's lattice density |
| Coherence | Ψ (§12) | Ψ | Ψ_local (mechanism telemetry); aggregate Ψ a secondary observable (D5 ruling) | projection |
| Self-reinforcement coupling | **g₀** in g₀Λρ(1 − ρ) | **g** in the activation hazard h + g·λ·d (Flight 8) | **β** in drive = αΛ + β·(density/8) − δ·(density/8)² − γ_offset (symmetric chain) | projection; **the same letter β names different objects in O and S — see §3** |
| Lapse / deactivation | **β** (lapse rate, −βρ) | **μ** (deactivation rate; amendment §9: "β is already taken by the density coupling") | none — the frozen symmetric chain is memoryless per cell and has no deactivation term (E1-R amendment §1) | O's β ↔ C's μ: identity of meaning, different letters; absent in S by construction |
| Spontaneous registration | **αΛ(1 − ρ)** — the spontaneous term, part of the mean dynamics; an imperfection parameter | **η_floor** reserved for the deterministic spontaneous-action floor (amendment §9) | **η_floor** = 0.01, A's nucleation floor: p_act = p_base + η_floor(1 − p_base) | projection: O's spontaneous term is the mean-field image of S's floor; O's α is not S's α |
| Λ-coefficient in the drive | (none; absorbed in F and g₀) | — | **α** in drive = αΛ + … | S-only; **not** O's α |
| Fluctuation / noise | **ξ_ρ(t)** (v1.8.1), the residue the mean field does not resolve; never merged with the spontaneous term | **ξ_ρ(t)**, law and covariance stated (amendment §9) | **η_MFA**, "the Landau noise term" (spec §1.4 naming note, frozen) | identity of meaning; name-only difference, frozen in S |
| External deterministic field | — | **h(t)** (amendment §9) | — | C-only |
| Coherence coefficient | **μ(ρ)** (§12), sign change at the second transition | μ(ρ) | (not realized in E1; Ψ_local mechanism only) | identity; **O's μ(ρ) is not C's μ — see §3** |
| Second-transition saturation | γ in −γΨ³ | — | — | O-only; S's `γ_offset` is an unrelated drive offset |
| Activation boundary | Λ* = β/g₀ (minimal form, spontaneous term removed) | Λ* (Flight 8: discrete crossing gλ̄Δt = 1 − e^(−μΔt); zero-floor skeleton exact, positive-floor realization rounded) | no boundary — the symmetric chain has a unique fixed point everywhere (E1-R reference of record: NO-NULL-PHASE) | O's Λ* is the continuous limit of C's crossing; absent in S |
| Window | W (PD5) | W declared per contract | one tick | declaration, per PD5 |
| Feedback operator | Q(ρ, Ψ) → bases | Q | Q base update, clipped, per-base (Γ = 0 in E1) | identity; D2 ruling fixes the read mode |

## 2a. Rows appended for Contract F8 (v1.1, 2026-10-22; append-only — rule 1.5)

Source: Contract F8 §9 (frozen at v0.8.4, `e87277a2d11e948f`; the §9 rows are unchanged from v0.8.2 onward). The C column is the Flight 8 contract. Existing rows above are unchanged; where an F8 row refines a v1 row (the spontaneous-registration row, the window row), the v1 row stands and the F8 row adds the flight-specific correspondence.

| Object | O — Overview v1.8.1 | C — Contract F8 | S — frozen spec v0.4 | Nature of correspondence |
|---|---|---|---|---|
| Control coordinate | Λ/Λ* (implicit) | **m** = gλ̄Δt/(1 − e^(−μΔt)) | (none) | C-only; m = 1 ⇔ Λ = Λ* in the homogeneous mean-field closure; the lattice crossing is a measured quantity, not m = 1 (F8 §1.2′) |
| Spontaneous floor (F8) | spontaneous term | **η_floor**, a per-tick *hazard*; committed value η₀ = −ln(1 − 0.01) | **η_floor** = 0.01, a per-tick *probability* | identity of meaning, name shared, **units differ**: η_floor,C = −ln(1 − η_floor,S) |
| Skeleton / realization (F8's two committed objects) | spontaneous term removed / restored | η_floor = 0 / η_floor = η₀ | — / η_floor = 0.01 | identity of meaning; the skeleton has no S image (the frozen chain always carries the floor) |
| Resolution (F8) | — | **W_res** (declared, F8 §4.5; 3 pass-1 spacings) | — | C-only; a declaration with the status PD5 (as amended 2026-10-22, commit `50c6003`) gives W: existence committed, value declared |

## 2b. Rows appended for Contract F9 (v1.2, 2026-11-16; append-only — rule 1.5)

Source: Contract F9 §10 (frozen at v0.7, `60cf50fc8936abef`, by the freeze commit `595ddc8`; the §10 rows are unchanged from v0.5 onward). The C column is the Flight 9 contract. Existing rows above are unchanged. The first four columns of each row are the contract's, word for word. The contract's table has no S column; the S entries below are L1's, written from the frozen specification and the rows above, and are ratified with this version.

The O column cites Overview v1.8.2, the statement of record since `47272f2` (2026-11-14). The header of §2 and rule 1.1 above name v1.8.1 and are left as written (rule 1.5); v1.8.1 remains the version those rows were written against. L2's round-4 review of Contract F9 (§7.1) found the Overview's §10 byte-identical between the two versions and its uses of β, μ(ρ) and Λ* unchanged.

| Object | O — Overview v1.8.2 | C — Contract F9 | S — frozen spec v0.4 | Nature of correspondence |
|---|---|---|---|---|
| Spectral-relative gain | Λ/Λ* (implicit) | **κ** = g/g_spec,X; equals Flight 8's m on a flat terrain | (none) | C-only |
| Sweeping g against scaling Λ | the spontaneous term scales with Λ | the floor is fixed; g and λ enter only as g·λ_i | (none; the frozen chain has no g) | rule-specific equivalence |
| Observed boundary | activation surface Λ = Λ* (PD7) | operational occupancy boundary: edge of {p̃ ≥ θ} | no boundary (the activation-boundary row of §2) | instrument-level bridge, C-only |
| Permitted discrepancy; component resolution | — | **ε** in cells; **m** in bonds | — | C-only; declared resolutions |
| Compositions | F (open) | **P** = `F_canonical`, **H** = `F_baseline` (rival only) | `F_canonical` = v·u·r and `F_baseline` = (v+u+r)/3, two of the committed F-candidates (spec §2.1) | prescribed inputs; no selection claimed |

**Two letters to read with care (rule 1.2).** Contract F9's **m** is the component resolution in bonds; Contract F8's **m** (§2a) is the control coordinate. Contract F9's own control coordinate is κ, and the two are related only by the first row above. Contract F9's **ε** is the permitted discrepancy in cells; Contract F8's ε is a gap quantile (0.01). Each contract is sovereign over its own symbols, and neither letter may be read across the two without naming the contract.

## 2c. Rows appended for Contract F10 (v1.3, drafted 2026-12-10; append-only — rule 1.5)

Source: Contract F10 §14 (frozen at v0.2, `b544fe8d64aa2cca`, committed at `d9e3f95`; the §14 rows are unchanged from v0.1). The C column is the Flight 10 contract. Existing rows above are unchanged. Each row's Object, O, C and Nature entries are the contract's, word for word. The contract's table has no S column; the S entries below are L1's, written from the frozen specification and the rows above, and are ratified with this version. The O column cites Overview v1.8.2, as §2b does.

| Object | O — Overview v1.8.2 | C — Contract F10 | S — frozen spec v0.4 | Nature of correspondence |
|---|---|---|---|---|
| Mean neighbour covariance | none | D1 | (none) | C-only |
| Excess variance of the total count; all-pairs mean covariance | none | D2; D2a | (none) | C-only |
| Mean lagged neighbour covariance | none | L_ℓ at ℓ = 1, 4, 16; D3 their mean | (none) | C-only. No correspondence to Ψ is stated. |
| Declared resolution | none | δ = .001 covariance units | (none; the specification's δ is another object, see the note below) | C-only |
| Gain | g₀ | literal g in η + g·λ_i·d_i; Flight 9's κ is not used | as the self-reinforcement row of §2 | as Flight 8's row |
| Occupancy | ρ | p the target; achieved occupancy the mean of X over cells and retained ticks | as the activation-density row of §2 | projection |
| Planted persistence | none | r_M (A2 writes r) | (none) | C-only; not the base r |

The measurement names D1, D2 and D3 are unrelated to the rulings named D2 and D5 (`rulings/D2_RULING_RECORD.md`, `rulings/D5_RULING_RECORD.md`). That sentence is the contract's.

**Letters to read with care (rule 1.2).** Contract F10 uses several letters that this table, or the contract itself, also uses with another meaning. Its **δ** is the declared resolution; the specification's δ (§2) is the coefficient of the squared density term in the drive. Its **θ** is the mixture probability of planted cases 5 to 8; Contract F9's θ (§2b) is the occupancy threshold. Its **m** is the mean of the 24 pair scores (§3.4) and, separately, the lattice row (§§4.2, 4.5); neither is Contract F8's control coordinate or Contract F9's component resolution. Its **c** in §4.1 is the planted mixture covariance θ·p(1 − p), not the base c. Its **u** in "v = u = r = 1" (§5.1) is the cost-complement base, the specification's `u_base`, written as Contract F9 writes it; the `u` of §12.1 is the placed step's array of uniform draws. Its **q** is the per-tick deactivation probability 1 − exp(−μΔt) (§5.2), `q_deact` in `f9/config.py`. Its **h** is an interval half-width (§3.4), not the h of the Flight 8 hazard h + g·λ·d (§2) and not the amendment's h(t). Inside the contract, **E** is both the set of neighbour pairs and the expectation, **t** both the tick and the Student critical value, and **s** both a time argument and the sample standard deviation. Each takes its meaning from the section that uses it. Each contract is sovereign over its own symbols, and none of these letters may be read across contracts or domains without naming its source.

## 3. The collision Mike must rule on: β and μ

Assembling the table made one fact explicit that the amendment's §9 repair did not address, because §9 looked only at the contract and the specification:

- In the **Overview**, β is the lapse rate and μ(ρ) is the coherence coefficient.
- In the **frozen specification**, β is the density-coupling coefficient in the drive.
- In the **amendment's Flight 8 names**, μ is the deactivation rate — chosen *because* β was "already taken by the density coupling," i.e. taken in S.

So the Overview's β (lapse) is the amendment's μ (deactivation), and the Overview's μ(ρ) (coherence) is a different object from the amendment's μ. Under rule 1.2 this is legal — each domain is sovereign — and the table records it. But Flight 8's contract will state its rule in C's names and cite the Overview's §10 as the mean-field target, and a reader will meet "β" and "μ" meaning two things on one page.

Options, for Mike:

- **(a) Keep all names; the table governs.** Flight 8's contract carries a one-line reminder at first use ("μ here is the deactivation rate; the Overview's lapse rate β; not the Overview's μ(ρ)"). No document changes. *L1's recommendation:* lowest cost; the Overview was written for its own readers and its β/μ are the natural letters there; the frozen β cannot change; and the amendment's μ is already of record.
- **(b) Rename in the Overview** at the next version (v1.9): lapse rate → μ₀ or δ, coherence coefficient keeps μ(ρ). Requires a §15-sanctioned notation revision and re-registration; touches §10, §12, §14, §18.
- **(c) Rename in Flight 8's contract**: deactivation rate → some letter other than μ (κ, say), freeing μ for coherence across O and C. Contradicts the committed amendment §9 wording ("deactivation rate is written μ"), so it would need a Flight 8 contract clause superseding §9's letter for Flight 8 — permitted, since §9 is E1-R's amendment, but it should be done once, before the contract freezes.

**Ruled by Mike, 2026-10-15: option (a).** All names kept; this table governs; Flight 8's contract carries the one-line reminder at first use of μ. The table above stands as written.

## 4. Consequences

- **Flight 8 drafting:** the contract states its rule in C's names, cites Overview §10 as the mean-field target through this table, and cites PD1–PD7 for participation. It may not cite the Annex (TDA-000 §3).
- **The third-order lattice-versus-ODE comparison** (held per amendment §10) is a comparison across the O–S boundary and may be specified only in terms of table rows marked "projection" or "identity"; a comparison that pairs objects not in the table is not evaluable.
- **Review packets to L2** that quote across domains must name the domain of every symbol.
- **The Overview README** cross-references this ruling.

## 5. Provenance

Amendment §9 (ratified 2026-10-06, commit `cbbc767`): η_floor reserved, ξ_ρ(t) for forcing, h(t) for a field, μ for deactivation, η(t) retired. Spec §1.4 naming note (frozen v0.4): u_base, u_t, η_floor, η_MFA, no symbol reuse. Overview v1.8.1 §10 (2026-10-11): ξ_ρ(t) adopted; the substrate's floor and forcing named as the program names them. D2 and D5 ruling records (2026-08-18) for the read modes. MFP registration v1.1 for the projection relationship.

*End of ruling. v1 ratified 2026-10-15; v1.1 (rows §2a) 2026-10-22; v1.2 (rows §2b) 2026-11-16; v1.3 (rows §2c) with the F10 freeze commit.*
