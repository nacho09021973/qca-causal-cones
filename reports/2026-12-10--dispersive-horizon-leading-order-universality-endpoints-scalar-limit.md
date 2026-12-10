# Leading-order universality gate — endpoints and scalar limit

Date: 2026-12-10. Gate:
[`DISPERSIVE_HORIZON_LEADING_ORDER_UNIVERSALITY_GATE.md`](../theory/DISPERSIVE_HORIZON_LEADING_ORDER_UNIVERSALITY_GATE.md),
frozen at 8625fbb (obligations 4 and 5). Uses Step 0 (5a5f0e7),
[U-A](2026-12-09--dispersive-horizon-leading-order-universality-lemma-UA.md)
(915c17e),
[U-B](2026-12-09--dispersive-horizon-leading-order-universality-lemma-UB.md)
(2a2f847) and
[U-C](2026-12-09--dispersive-horizon-leading-order-universality-lemma-UC.md)
(00d4d68). Authorization: «Si» (2026-12-10), in answer to «¿Sigo con los
extremos y el límite escalar?».

**Author verdict: obligations 4 (endpoints) and 5 (scalar limit) PASS
(candidate proofs), unreviewed.** Written by a Claude model. No
computation; no new script. Every gate verdict below is an **author
candidate**. None is assigned or promoted before obligation 6, review by
another family.

**Correction after the Astra re-review**
(reports/reviews/2026-12-10-leading-order-universality-repairs-astra/informe_astra.md,
d199407). The constants sentence of the Statement said C depends "only on
the class bounds". After U-B R-B1 (8c639c6) the errors consumed in E2 and
E3 carry constants that also depend on the local norms Λ_k of the coin
profiles on [−3, 3], so that sentence is corrected below. Nothing else in
this report is changed here.

## Notation

Fourier convention: f̂(p) = ∫e^{ipz}f(z)dz, with inverse
g(z) = (2π)⁻¹∫e^{−ipz}ĝ(p)dp, so ‖g‖₂² = (2π)⁻¹‖ĝ‖₂². Under this
convention ∂_z ↔ −ip and k = i∂ ↔ p. G_s = 𝓕⁻¹[e^{isp^n}f̂_*] satisfies
∂_sG = i^{n+1}∂_z^nG, the sign Step 0 fixed.

Put w_t = ℓe^{κt/L} and s_t = c_nℓ^{−n}(L/(nκ))(1 − e^{−nκt/L}). Then
F_t = w_t^{−1/2}G_{s_t}(x/w_t) solves the scalar equation of U-B,
∂_tF = −a∂F − (a′/2)F + i^{n+1}c_n∂ⁿF with a = κx/L. Proof: ẇ = (κ/L)w
gives −(κ/2L)F − (κx/L)∂F from the dilation. The dispersive term needs
ṡ = c_nw_t^{−n}, which holds. ‖F_t‖₂ = ‖f_*‖₂ = 1 for every t.

At ℓ = λL^{1/n}, ℓ^{−n}L = λ^{−n}, so s_t = τ_*(1 − (ℓ/w_t)ⁿ) with
τ_* = c_nλ^{−n}/(nκ). The sign of s_t is that of c_n, and |s_t| ≤ |τ_*|.
(U-A writes 0 ≤ s_j ≤ τ_*, which is the case c_n > 0. The bounds of U-A
and U-B use only |s| ≤ |τ_*|.)

From m = ⌊(L/κ)log(√L/ℓ)⌋: w_m ∈ [√L e^{−κ/L}, √L]. So W = w_m = √L(1 + O(L⁻¹)).

## Statement

For every rule in C with horizon order n and every fixed λ > 0,

  |p_ex − p_n(τ_*)| ≤ C (L^{−1/4} + L^{−1/n})   for L ≥ L₀,

with C and L₀ depending on the class bounds, on the local norms Λ_k of
the coin profiles on [−3, 3] (U-B R-B1), on f_* and on λ. C is finite for
every rule in C but is not controlled by the class bounds alone: the
D_L family with coin R(Ay²) keeps every class bound fixed while the
first-order source grows with A. The estimate is a limit for each rule,
not uniform over C; gate obligations 2 and 3 ask for that uniformity,
which this proof does not give. In addition, for
every odd n ≥ 3 and every real τ ≠ 0, p_n(τ) = ∫₁²|g_τ|² is finite and
strictly positive. Since c_n ≠ 0 in C, τ_* ≠ 0.

## Proof — endpoints (obligation 4)

**E1. Initial state.** The protocol prepares the normalized lattice
sample of f_*(x/ℓ)u₊(x). I read u₊(x) as u₊(x/L), the frame at the site.
The other reading, u₊(0), differs by ‖u₊(x/L) − u₊(0)‖ ≤ C|x|/L on the
support |x| ≤ 2ℓ. That costs O(ℓ/L) in norm and changes nothing below.

So ψ_L = N_L⁻¹(u₊F_0)|_ℤ, with F_0 = ℓ^{−1/2}f_*(x/ℓ) and
N_L = ‖F_0|_ℤ‖ (u₊ is a real unit vector).
- **Normalization.** For h = |F_0|², |Σ_{x∈ℤ}h(x) − ∫h| ≤ ∫|h′|
  ≤ 2‖F_0‖‖F_0′‖ = O(ℓ⁻¹). So |N_L² − 1| = O(ℓ⁻¹) and, for large L,
  ‖ψ_L − (u₊F_0)|_ℤ‖ = |1 − N_L| ≤ |1 − N_L²| = O(ℓ⁻¹).
- **Lift.** QF_0 − u₊F_0 = Σ_{a=1}^{n−1}P_a(x/L)(i∂)^aF_0. By the cell
  inequality, each term is O(ℓ^{−a}) in lattice norm.
- **Corrector.** ‖u₋H_0‖_lat = O(L^{−1/2}ℓ^{1/2}) (U-C).

Hence ‖ψ_L − Φ_0‖_lat = O(ℓ⁻¹ + L^{−1/2}ℓ^{1/2} + ℓ/L).

**E2. Telescoping by unitarity.** W_L is unitary on ℓ²(ℤ) ⊗ ℂ². Every Φ_j
is in ℓ² by the cell inequality. Then

  W_L^mψ_L − Φ_m = W_L^m(ψ_L − Φ_0) + Σ_{j<m}W_L^{m−1−j}(W_LΦ_j − Φ_{j+1}),

so ‖W_L^mψ_L − Φ_m‖ ≤ ‖ψ_L − Φ_0‖ + Σ_{j<m}‖Φ_{j+1} − W_LΦ_j‖. By E1 and
U-C, this is O(L^{−1/4} + L^{−1/n}).

**E3. Final state.** Φ_m − (u₊F_m)|_ℤ = Σ_{a≥1}P_a(i∂)^aF_m + u₋H_m.
The first part is O(W⁻¹) = O(L^{−1/2}) in lattice norm. The second is
O(L^{−1/4}) (U-C). So ‖W_L^mψ_L − (u₊F_m)|_ℤ‖ = O(L^{−1/4} + L^{−1/n}).

**E4. From norm to probability.** For any vectors φ, χ and any
orthogonal projector P,
|‖Pφ‖² − ‖Pχ‖²| ≤ (‖φ‖ + ‖χ‖)‖φ − χ‖. Take φ = W_L^mψ_L (norm 1),
χ = (u₊F_m)|_ℤ (norm 1 + o(1) by E3), and P = P_{I_L}, which counts both
spin components. Since u₊ is a unit vector,

  |p_ex − Σ_{x∈ℤ∩I_L}|F_m(x)|²| ≤ 3‖φ − χ‖   for large L.

**E5. Riemann sum on the window.** Let h = |F_m|² on [√L, 2√L].
- **Sum to integral.** |Σ_{x∈ℤ∩[A,B]}h(x) − ∫_A^Bh| ≤ ∫|h′| + 2 sup|h|.
  Here sup|h| ≤ w_m⁻¹ sup|G_{s_m}|² ≤ w_m⁻¹((2π)⁻¹‖f̂_*‖₁)², and
  ∫|h′| ≤ 2‖F_m‖‖F_m′‖ = 2w_m⁻¹‖G_{s_m}′‖₂ ≲ w_m⁻¹, uniformly in s.
  Error O(W⁻¹).
- **Rescaling.** ∫_{√L}^{2√L}|F_m|²dx = ∫_{√L/w_m}^{2√L/w_m}|G_{s_m}|²dz.
  The endpoints differ from 1 and 2 by O(L⁻¹), so replacing them costs
  sup|G|²·O(L⁻¹).
- **Time.** ‖G_{s_m} − G_{τ_*}‖₂ ≤ (2π)^{−1/2}|s_m − τ_*|‖p^nf̂_*‖₂, and
  |s_m − τ_*| = |τ_*|(ℓ/w_m)ⁿ = O(λⁿL^{1−n/2}). By the same inequality as
  E4 with P = 1_{[1,2]}, the change in ∫₁²|G|² is at most twice this.

So |Σ_{x∈ℤ∩I_L}|F_m(x)|² − p_n(τ_*)| = O(L^{−1/2} + L^{1−n/2}).

**E6. Total.** Collect E1–E5. ℓ⁻¹ = O(L^{−1/n}); L^{−1/2}ℓ^{1/2} =
O(L^{−1/2+1/(2n)}); ℓ/L, W⁻¹ and L^{1−n/2} are O(L^{−1/2}) for n ≥ 3. All
are bounded by L^{−1/4} + L^{−1/n}. ∎ (endpoints)

## Proof — scalar limit (obligation 5)

**S1. Existence.** g_τ ∈ L²(ℝ) with ‖g_τ‖₂ = ‖f_*‖₂ = 1, so
p_n(τ) = ∫₁²|g_τ|² ∈ [0, 1] exists for every real τ.

**S2. Paley–Wiener bound.** supp f_* ⊂ [−A, A] with A = 7/4, and
f_* ∈ C_c^∞. So f̂_* extends to an entire function, and integrating by
parts N times gives |f̂_*(ζ)| ≤ C_N(1 + |ζ|)^{−N}e^{A|Im ζ|} for all ζ ∈ ℂ.

**S3. Contour shift.** Fix τ ≠ 0 and choose σ ≠ 0 with the sign of τ, so
τσ > 0. The sign of τ_* is the sign of c_n. For p real,

  Re[iτ(p + iσ)ⁿ] = −τ Im(p + iσ)ⁿ = −τσ(n p^{n−1} + Σ_{odd k≥3}(…)p^{n−k}σ^{k−1}).

n is odd, so n − 1 is even and np^{n−1} ≥ 0 for both signs of p. Hence
Re[iτ(p + iσ)ⁿ] ≤ −½|τσ|n p^{n−1} + C_σ. For n even this would fail: the
leading term would change sign with p.

Define, for z ∈ ℂ,

  g̃_τ(z) = (2π)⁻¹∫_ℝ e^{−i(p+iσ)z}e^{iτ(p+iσ)ⁿ}f̂_*(p + iσ)dp.

|e^{−i(p+iσ)z}| = e^{p Im z + σ Re z}. Since n − 1 ≥ 2, the factor
exp(−½|τσ|n p^{n−1}) beats e^{p|Im z|} for every z. The integral therefore
converges absolutely and locally uniformly on ℂ, and g̃_τ is entire.

**S4. Equality on ℝ.** For real z, integrate the analytic integrand over
the rectangle with corners ±P and ±P + iσ. On the vertical sides
ζ = ±P + iu, with u between 0 and σ:
- Re[iτζⁿ] = −τu(nP^{n−1} + O(P^{n−3})) ≤ C for large P, since τu ≥ 0;
- |e^{−iζz}| = e^{uz} is bounded;
- |f̂_*(ζ)| ≤ C_N P^{−N}e^{A|σ|} → 0.

So the vertical sides vanish as P → ∞, and g̃_τ = g_τ on ℝ.

**S5. Positivity.** g_τ is the restriction to ℝ of a nonzero entire
function (nonzero since ‖g_τ‖₂ = 1). Its real zeros are isolated, so it
vanishes at only finitely many points of [1, 2]. Hence
p_n(τ) = ∫₁²|g_τ|² > 0. ∎ (scalar limit)

At τ = 0, g_0 = f_* is supported in (−7/4, −5/4) and p_n(0) = 0. The
proof needs τ ≠ 0, which in C is c_n ≠ 0. S1–S5 give no numerical value
of p_n(τ_*) and no bound on it from below.

## Consequences (author candidates, not assigned)

These follow if U-A, U-B, U-C and this report all survive review.

- **U1 → candidate PROVED_UNDER_FROZEN_CONTRACT.** For every rule in C
  and fixed λ > 0, p_ex → p_n(τ_*), at rate O(L^{−1/4} + L^{−1/n}).
- **POSITIVE_SCALAR_LIMIT → candidate.** For every odd n ≥ 3, every
  c_n ≠ 0 and every λ > 0.
- **Anchors.** Class membership comes from Step 0, plus one deduction.
  Step 0 certified conditions 1–4 at the levels it states. 0.1 covers
  conditions 1–3 for both profiles, inherited exactly by V₀^{(q)} and W
  because the added factors have no k¹ term. 0.2 and 0.3 cover
  condition 4 for n = 5 and n = 7.

  Condition 5 is not a Step 0 item. It follows because the coin entries
  √t and √(1 − t) are smooth functions of tanh y or y/√(1+y²) with
  t ∈ (5/16, 7/16), away from 0 and 1, so all their y-derivatives are
  bounded. Given that:
  - **U2:** both rules → p₅(τ_*) with the same τ_*, so the limits are
    equal;
  - **U3:** both rules have τ_* = (2/5)c₅, so the limits are equal;
  - **U4:** p_ex → p₇(2c₇/7).

  The abandonment criterion (a proved difference for U2 or U3) is not
  met.
- NOVELTY = OPEN. The scaling with the dispersive order is prior art
  (Coutant–Parentani–Finazzi 2012). The candidate content is a rigorous
  discrete class statement.

## Where the chain is thinnest (for the reviewer)

The author's own reading, not a review:
1. **U-B, step 2(i).** The truncated symbol [M_yP]_{≤n} is used on the
   whole line through Taylor remainders at bounded shifts, with no
   spectral localization of F_j. Check that no remainder hides a factor
   that does not decay with w_j.
2. **U-C, step 3.** The walk acts on a corrector of width M = L, expanded
   to first order only. Check that the O(sup‖H″‖) remainder and the new
   u₊ source are as small as claimed.
3. **U-B, step 3.** The identity B + Bᵀ = −∂_yA₀ is derived from an
   O(L⁻¹) expansion of W_L*W_L. Check the route bookkeeping of
   (W_L*ψ)(x) = Σ_dK_d(x−d)†ψ(x−d).
4. **Weighted bounds for c_n < 0.** U-A states 0 ≤ s ≤ τ_*. The bounds use
   only |s| ≤ |τ_*|, as noted above.

## Scope

- With this report, obligations 0–5 of the gate have author candidates.
  Obligation 6 (cross-family review, with the user's permission and
  choice of reviewer) is open. Nothing is promoted.
- The rate holds at fixed λ. No statement for λ → 0 or λ → ∞ with L
  (excluded by the gate).
- Dependence: Step 0, U-A, U-B, U-C. No use of the unreviewed quintic
  transfer or the A/B proof.
