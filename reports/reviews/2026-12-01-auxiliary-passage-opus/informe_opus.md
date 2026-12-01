<!-- Procedencia (escrita por ~/herramientas/revision/revision_ciega.sh @ 4a4fccaecc259da07956a30c50ea620f7e21ebd9; lo que sigue a la cabecera es la respuesta sin editar)
script sha256 0bd5b169c5a1662e022af9b3d1a8d816f1dae50a2c2b6a347aa3b19c89bb14e0; biblioteca sha256 af8f09a6b0e93f91a9b34ccbeba6ef48360e8cd5c6971616365fbd9c0528d51c
estado: COMPLETED; salida: 0; motivo de fin: cli_exit_0 (estado operativo, no validación del contenido)
modelo: claude-opus-5-5, esfuerzo: high, vía: claude -p sellado (2.1.333 (Claude Code))
opus.json sha256 5c5e6fe1ae41e6aae617297ff798b151ae7d8fa3c2e4af6127e490b1de23a33a
inicio: 2026-12-01T08:12:22Z  fin: 2026-12-01T08:18:49Z
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/reports/2026-12-01--dispersive-horizon-auxiliary-passage.md ; último commit observado: sin versionar ; sha256 de la copia enviada fbc9bec1bf35914885bc44500e055a03c3d4e20dc253ae75fdbc07a3e99093b6
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/theory/DISPERSIVE_HORIZON_AUXILIARY_PASSAGE_GATE.md ; último commit observado: 8ef1b2c ; sha256 de la copia enviada 8ac326e9a0216cc3245ce7fc3a89a8352fc2fa3c61f8329f556238a456e190cb
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/reports/2026-11-26--dispersive-horizon-three-step-transfer.md ; último commit observado: 8e5b540 ; sha256 de la copia enviada 7e372669d0155b26c26b50e464c33a4c7d6612dcf2d5e791b01d57cda90d63b6
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/reports/2026-11-26--dispersive-horizon-channels.md ; último commit observado: 9765804 ; sha256 de la copia enviada 4fdc1476568f36e7be08c9897a4b880affd8894f06acca212daa505155c9bedd
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/reports/2026-11-26--dispersive-horizon-transfer-matrix-audit.md ; último commit observado: f9dce97 ; sha256 de la copia enviada dc35f5e00d3356325aa0447b70df53effe81cef37ca6037263cd4fc2daaa6e90
entrada_opus.txt sha256 01b24f99f4fc1dc984e4a8591cd791c18ec1d22a209ad30f47ac049260380bf0
respuesta sha256 fa8308b0ca252c82bd8b6f607bd12b05be868e054b016138c53cbf382dbb6a31
-->

# Review: auxiliary return-layer passage (`2026-12-01--dispersive-horizon-auxiliary-passage.md`)

**Verdict: PASS.** The partial result as stated is correct:

- the moving-lead classification;
- unit-flux normalization;
- solvability modulo D_l ∩ D_r;
- unitarity of the 5×5 S_aux;
- the exact residual with vanishing join terms;
- the polarized-flux inequality √ε_L ≤ min(1, C·B_L·X_L/L);
- the row bound.

The author verdict **OPEN_AFTER_AUXILIARY_SCATTERING_ANALYSIS** follows from the gate's closure rules, and (C3) correctly stays OPEN. PASS does not mean that passage is proved. I found no mandatory repairs. The editorial corrections below should be applied before promotion.

**Provenance and limits.**
- I reviewed the text supplied in this message. I could not check the bytes of the gate at `8ef1b2c3…` or the candidate's hash.
- The gate's header says "Base: dc9ef32…" while the candidate cites `8ef1b2c…`. This is consistent with the gate having been frozen on top of `dc9ef32`, but I have not confirmed it.
- The reviewer is Claude Opus 5.5 (`claude-opus-5-5`), and the candidate's author family is not recorded. If the candidate was written with Claude, this is not a cross-family review.
- Every derivation below was redone by hand. No code was run.

---

## 1. Moving-lead roots and directions: correct

**Scales.** At the clamped endpoints, t(±X_L) = 3/8 ± tanh(X_L/L)/16, so v₊ = 8t − 3 = ±tanh(X_L/L)/2. This gives:
- η is the same on both sides, with η ~ X_L/(2L) → 0 because X_L ≪ L.
- ω/η^{3/2} ~ 2^{3/2} μ L^{1/2}/X_L^{3/2} → 0 exactly when X_L ≫ L^{1/3}.

**Local branch.**
- Since f is even with 1 − f = c²k²/2 + O(k⁴) and c = 4t − 1 > 0, sin(E/2) = k·√((1−f)/(2k²)) is analytic and odd. So E is analytic and odd, and Ω₊ = −k + 2E = v₊k + β(t)k³ + O(k⁵).
- β(3/8) = 35/32 matches audit G3 (Ω₊ = (35/32)k³ at the horizon). It is used within its documented scope, and continuity in t covers the neighbourhood.

**Completeness near λ = 1.** Near λ = 1 the dispersion factor is (z − λe^{2iE})(z − λe^{−2iE}). So every root near λ = 1 solves e^{iΩ±(k)} = z.

**Rescaled Ω₊ roots.**
- Setting k = √η·p and dividing by η^{3/2} gives (v₊/η)p + βp³ + O(ηp⁵) − ω/η^{3/2}. Here v₊/η = −1 on the left and +1 on the right.
- The limiting polynomials ��p³ ∓ p have simple roots, so the real ones stay real (Ω₊ is real-analytic) and the nonreal pair stays nonreal.
- Roots with √η ≪ |k| ≪ 1 are excluded because there |Ω₊| ≳ |k|³ ≫ ω.
- So there are exactly three Ω₊ roots and one Ω₋ root near λ = 1. This agrees with the algebraic multiplicity 4 at (1, 1) (audit R2), which the candidate should cite as a cross-check.

**Velocities.**
- Central root: k_c ≈ ω/v₊ and Ω₊′ = v₊ + 3βk_c² = v₊(1 + O(ω²/η³)). This is asymptotic to v₊: leftward on the left, rightward on the right.
- Side roots on the left: k ≈ ±√(η/β) and Ω₊′ ≈ −η + 3η = 2η. Both move right, so r is the negative-k one, as the gate defines it.
- Ω₋ root: Ω₋′(0) = −1 − 2c = −(2 + v₊), so k = −ω/(2+v₊) + O(ω³), with velocity near −2.
- The Ω₋ root is separated from k_c because |k_c| ≥ ω/η ≫ ω/2.

## 2. Global carriers at (t_h, ω = 0): correct

**Monotonicity.**
- At t = 3/8, A = −3/32, so g(C) = C(11 − 3C²)/8.
- g′ = (11 − 9C²)/8 ≥ 1/4 and |f| < 1 on (0, π). Hence E′ = g′·sin k / sin E > 0.
- So Ω₋ = −k − 2E decreases strictly from 0 to −3π, with Ω₋′ < −1. It hits −2π exactly once, and that crossing is a simple zero of h, hence a simple root of P.

**Identity.** I expanded it in full:
- (C−1)²(9C⁴ + 18C³ − 39C² − 96C − 32) = 9C⁶ − 66C⁴ + 121C² − 32C − 32 = 64f² − 32(1+C). ✓
- On [0, 1] the quartic is at most 9 + 18 − 32 < 0.
- With f ≥ 0 this gives f < cos(k/2), so 2E > k on (0, π/2).
- On [π/2, π], E ≥ π/2 and E(π) = π.
- Also 2E − k ≤ 2π − k < 2π.

So Ω₊ ≢ 0 (mod 2π) on (0, π]. At k = π both bands equal π (mod 2π).

**Odd continuation.** On (−π, 0) the bands are κ ± 2E(κ) with κ = −k. Odd continuation is the correct description: Ω₋′ is even, so velocity stays negative, and the root sits at κ = k₁.

**Root census at the limit.** λ = 1 (×4), the two simple carriers ±k₁, and six roots off the circle. By continuity the simple carriers persist with v < 0 and the six stay off the circle.

## 3. Counts, decay dimensions, channels: correct

| Lead | Propagating | Right | Left | Decaying | Winding check |
|---|---|---|---|---|---|
| left | 6 | 2 (the two side Ω₊ roots, one of them r) | 4 (central Ω₊, Ω₋ = d_out, ±k₁ carriers) | 3 | 2 − 4 = −2 ✓ |
| right | 4 | 1 (central Ω₊) | 3 (Ω₋ = d_in, ±k₁ carriers) | 4 (includes the slow pair λ = e^{∓√(η/β)}) | 1 − 3 = −2 ✓ |

- **Winding.** The −2 matches channels C2.
- **Decay dimensions.** These follow from the 1/λ̄ pairing and P(0) ≠ 0. On the left there are 3 decaying and 3 growing; on the right, 4 and 4.
- **Channels.** There are 5 incoming and 5 outgoing. The structure agrees with the C2 interior arc 0 < d_π(ω) < δ and the exterior row.

## 4. Unit-flux normalization: correct

- F = (∂ₖΩ)‖q₁‖² comes from the C5 written argument, which applies Hellmann–Feynman at a simple eigenvalue of U(k). The eigenvalues are simple at every root used here, since 4E ≢ 0 at k ≠ 0 small.
- The η^{−1/2} order for the Ω₊ modes and the bounded normalization for v₋ (|v| ≈ 2) follow.
- The candidate should state that it reuses C5 as a written argument. The certified ingredient −iU^H∂ₖU = Σ R_j^H σ_z R_j − I must hold for general θ, not only at the C5 media; the candidate should confirm this or cite its scope.

## 5. Solvability modulo a localized state: correct, if terse

**Ingredients, all valid.**
- G is preserved by M_x for independent angles (C1), including M_x across the joins.
- G is nondegenerate (det G_x = −cot²β₆(x), proved in channels C1 [A1]).
- D_j is isotropic and G-orthogonal to the propagating modes, by constancy and decay.
- Eigenvectors with distinct unimodular multipliers are G-orthogonal.

**Complements.** A_j^⊥ = D_j + I_j follows from inclusion plus dimensions: 12 − 7 = 5 on the left and 12 − 5 = 7 on the right.

**The "Hence" step.** It is correct but compressed. Let V_l = D_l + I_l, on which q ≥ 0.
- If Y ∈ V_l has q(Y) = 0, Cauchy–Schwarz for a semidefinite form puts Y in the radical V_l ∩ V_l^⊥.
- That radical is V_l ∩ A_l = (D_l + I_l) ∩ (D_l + O_l) = D_l, because the eigenspace decomposition is direct.
- The same holds on the right. So (A_l + A_r)^⊥ = V_l ∩ V_r = D_l ∩ D_r.

**Existence.** i_r − i_l ⊥ D_l ∩ D_r, because i_j ⊥ D_j. Hence i_r − i_l ∈ (D_l ∩ D_r)^⊥ = A_l + A_r.

**Uniqueness.** On A_l, q ≤ 0, and the radical is A_l ∩ A_l^⊥ = D_l. Likewise on A_r. So A_l ∩ A_r = D_l ∩ D_r, which carries no outgoing amplitude.

The dimension check is consistent: dim(A_l ∩ A_r) = 12 − dim(A_l + A_r) = dim(D_l ∩ D_r).

## 6. Unitarity: correct

- In unit-flux bases, the flux in each lead is a sum of per-mode fluxes: propagating cross terms vanish and evanescent terms vanish.
- Conservation gives Σ|in|² = Σ|out|². So S_aux is an isometry of ℂ⁵, hence unitary.
- S_aux is well defined modulo D_l ∩ D_r.

## 7. Approximate solution, residual and joins: correct

**Smoothness of u_x.**
- (W(k) − I)/k at k = 0 has eigenvalues ±ic with c ≈ 1/2, which are separated. So the spinor is analytic in (k, t).
- k₋(t, ω) is analytic because ∂ₖΩ₋ ≈ −2.
- The embedding Y = (a_j, b_j/λ) and the factor 1/√|v| are analytic.
- This does not need spectral separation in M_hom, which is important because |λ₋ − λ_c| = O(ω).

**Residual.**
- F_x = p_x[λ_x(u_{x+1} − u_x) + (M_hom(t_x) − M_x)u_x] = O(|t_{x+1} − t_x|).
- In fact Σ_layer |Δt| = tanh(X_L/L)/8 exactly, because t is monotone.

**Joins.**
- At x = −X_L−1 and x = X_L both coin arguments clamp to the same value, so F = 0 there.
- The adjacent inner steps are each O(1/L).

**Leads.** Ỹ is exactly d_in on the right and exactly d_out on the left. So E_approx = 0 and the incidence error is 0.

## 8. Polarized-flux identity: correct

**Telescoping.** J_{x+1} − J_x = −Z_b(x+1)^H G_{x+1} F_x. This uses Z_b(x+1) = M_x Z_b(x) and M_x^H G_{x+1} M_x = G_x.

**Boundary terms.**
- (Y − Ỹ) has only outgoing and decaying components in each lead.
- Z_b has outgoing component e_b, incoming component S*e_b and decaying parts.
- The surviving pairings are +S[o_r, d_in]δ_{b,o_r} on the right and −S[b, d_in] for b on the left with flux −1. In both cases the difference equals S[b, d_in].
- The d_out mismatch of Ỹ (unknown phase and modulus) drops out because b ≠ d_out.
- Evanescent×evanescent terms are constant in each lead and tend to 0, so they vanish.

**Representatives.**
- The signed sum is invariant under Y → Y + κ.
- It is also invariant under Z_b → Z_b + κ, because Σ κ^H G F = J^κ(+∞) − J^κ(−∞) = 0.
- So the absolute-value bound holds for every representative of Z_b, and B_L may be taken as the infimum over representatives.

## 9. Estimate and dependence on B_L: correct

- √ε_L ≤ 2 max_b |S[b, d_in]| ≤ 2‖G‖·B_L·Σ‖F_x‖ ≤ C·B_L·X_L/L, capped at 1 by unitarity.
- With X_L = ⌊√L⌋, the bound closes if and only if B_L = o(√L), as stated.
- The candidate correctly says that unit lead flux does not control the layer amplitudes. So nothing here certifies either decay or leakage. This complies with the gate's rule that a nondecaying upper bound does not certify leakage.

## 10. Row and column relations: correct

- With S_aux unitary, 1 − |S[d_out, d_in]|² = ε_L.
- From the d_out row, |S[d_out, r]| ≤ √ε_L.
- δ_col = δ_row = 0.

## 11. The OPEN verdict follows

- Solvability, uniqueness and unitarity are delivered.
- The amplification of the residual through the outgoing problem (gate Task 2) is not controlled.
- The strongest inequality and the obstructing factor B_L are reported.
- This is exactly the gate's OPEN clause. Neither PASS nor COUNTEREXAMPLE_VERIFIED is supported.

## 12. Scope with respect to (C3) follows

The candidate confines the result to the auxiliary walk and leaves (C3) OPEN. This matches the gate. One omission: of the three separate obligations the gate lists, the candidate omits the third (see E8).

---

## Mandatory repairs

None.

## Editorial corrections (non-blocking; apply before promotion)

- **E1 (§Moving leads ¶1).** Replace "(1 − cos E)/k²" with "(1 − f)/k²" and fix the branch by E′(0) = 4t − 1 > 0.
- **E2 (§Moving leads ¶3–4; Task 1).**
  - Explicitly identify d_in and d_out as the Ω₋ root k = −ω/(2 + v₊(±X_L)) + O(ω³) in the right and left lead.
  - List all five incoming channels: r, the positive-k side root, d_in, and the two right ±k₁ carriers.
  - List all five outgoing channels: d_out, the left central Ω₊ root, the two left ±k₁ carriers, and the right central Ω₊ root.
  - Cite R2 (multiplicity 4) as a cross-check on the local count.
- **E3 (§Solvability).**
  - Write the radical step from §5 of this review explicitly.
  - Replace "distinct unit-circle multipliers are mutually orthogonal" with "eigenvectors with distinct unimodular multipliers are G-orthogonal".
- **E4 (§Forced estimate; Task 2 declarations).**
  - State E_approx = 0, incidence error 0, R_left = R_right = 0 and K_layer = 2‖G‖·B_L.
  - State Σ|Δt| = tanh(X_L/L)/8.
  - State that C is independent of μ and L for L ≥ L₀(μ), so μ enters only through B_L and L₀.
- **E5.** Say that the inequality holds for every representative of Z_b, and define B_L as the infimum over representatives.
- **E6 (Task 3).** State 1 − |S[d_out, d_in]|² = ε_L and δ_col = δ_row = 0.
- **E7.** Define "overlap conditions" or delete the phrase.
- **E8 (§Scope).** Add the gate's third separate obligation: composing the two outer transports in compatible flux bases.
- **E9 (frequency scope).** Say that every proved statement holds for each fixed μ > 0 and L ≥ L₀(μ), with no μ* needed for the partial results.
- **E10.** Note that C5's F = v‖q₁‖² is reused as a written argument, and state the θ-scope of its certified ingredient.

## Observations on B_L (non-binding orientation, not claims)

**Lead norms alone.** If B_L were set only by the lead norms (~η^{−1/2}), the bound would give O((X_L/L)^{1/2}) = o(1) for any admissible X_L. So the obstruction lies inside the layer.

**Frozen-mode heuristic.** A frozen-mode estimate peaks near the turning region |x| ~ μ^{2/3}L^{1/3}, where the unit-flux Ω₊ norm is ~(μ/L)^{−1/3}. This would suggest B_L = O(L^{1/3}), which is o(√L). It is a heuristic only.

**What a rigorous bound must handle.**
- On the exterior half of the layer, the near-horizon Ω₊ pair is evanescent with rate ~√(v₊/β). Across that half, components on it change by factors exp(±c·X_L^{3/2}L^{−1/2}), and this exponent diverges when X_L ≫ L^{1/3}.
- The six O(1)-rate evanescent modes vary like e^{±cX_L}.

So a bound on B_L likely needs two ingredients:
- an exponential dichotomy for the hyperbolic block;
- a connection estimate at the k³ turning point for the four-dimensional block near λ = 1, showing that Z_b's component on the mode growing toward the horizon is correspondingly small at the right join.

Unit flux does not provide either.
