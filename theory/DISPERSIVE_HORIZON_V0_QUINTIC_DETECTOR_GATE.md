# Quintic readout of the cancelled-cubic walk V₀ at ℓ ≍ L^{1/5}

**Frozen contract.** Status OPEN. NOVELTY = OPEN.
Branch research/dispersive-horizon-channels.
Base e3128ab3b9efaa793d59f507351ece4b95d2a3bb.
The user authorized drafting (2026-12-03, «autorizado») and freezing
with execution («CONGELALO y ejecuta», 2026-12-03).
The structure (three transfer lemmas, analytic stop rule) follows a
proposal pasted by the user from another model; the estimates quoted
from it below were rechecked by the author and are scoping estimates,
not results.

## Known

- [Cubic readout gate](DISPERSIVE_HORIZON_CUBIC_READOUT_GATE.md) (9d08b76):
  P0 and P2 ESTABLISHED within its protocol (0a48ece; merged to `main`
  in PR #33). For V₀ = U_L Q_hG_{φ₀}Q_hᵀ, sin φ₀ = 35/128, at ℓ = L^{1/3}:
  p_ex(V₀) → 0.
- [V₀ surviving-term gate](DISPERSIVE_HORIZON_V0_SURVIVING_TERM_GATE.md)
  (b3202f5), LEADING_TERM_K5 ESTABLISHED (e3128ab; Codex review PASS,
  7615059). At t = 3/8 the + sheet phase of V₀ is
  Ω₊ = c₅k⁵ + O(k⁷), c₅ = 9793/2048 + 315√25265/16384 ≈ 7.84. Horizon
  symbol only.
- [Transfer report](../reports/2026-12-03--dispersive-horizon-cubic-readout-transfer.md)
  (repaired, 579c4e6). Away from the horizon the cubic coefficient of
  the local + sheet of V₀ is γ_orig(x) − γ_h cos 2δ(x),
  δ = θ_L(x) − θ_h (Repair 2). It vanishes at x = 0 and is bounded by
  C|x|/L on the whole line (smooth in x/L, bounded profile).
- In that proof the per-step remainders are O(w⁻⁴) plus terms carrying
  L⁻¹. Over the readout they sum to O(Lℓ⁻⁴), which tends to zero at
  ℓ = L^{1/3} and diverges at ℓ = L^{1/5}. The inherited estimates
  [I1] (local defect of U_L) and [I2] (corrections αF′, H_j) are stated
  only to that order. **The existing proof does not carry over.**
- Scaling, not a result: with w_s = ℓe^{κs/L}, κ = 1/2, and
  τ′ = c₅w⁻⁵, the readout time below gives
  τ_L → τ_* = c₅λ⁻⁵/(5κ) = (2/5)c₅λ⁻⁵ at ℓ = λL^{1/5}. The same formula
  with exponent 3 gives the 35/48 of P2.

## Question

For V₀ as frozen in the cubic readout gate, the fixed witness f_*, the
window I_L = [√L, 2√L], ℓ = L^{1/5} (λ = 1) and the readout time fixed by
the dilation, does the exact probability p_ex(V₀) converge to the mass
p_sc that the quintic scalar equation predicts?

A proof would show that, **in this protocol and for this V₀ only**,
c₇ and the profile variations that the reduction omits do not affect
the limit. Saying the same for other rules needs a declared class of
modifications, or a second rule with the same c₅, and a new charter.

## Rule, preparation, readout

- Rule: V_{0,L} exactly as in the cubic readout gate (ordering
  G_φ = [[S_X,S_B],S_X⁻¹], Q_h = C(θ_h), rightmost factor first,
  profile t_L(x) = 3/8 + tanh(x/L)/16).
- Preparation: the inherited vacuum and normalized lattice sample of
  f_*(x/ℓ)u₊(x), with f_*(z) ∝ exp[−1/(1−16(z+3/2)²)] on |z+3/2| < 1/4
  (support z ∈ (−7/4, −5/4), left of the horizon), unit L² norm.
- ℓ_L = L^{1/5}; m_L = ⌊(L/κ) log(√L/ℓ_L)⌋ = ⌊(3/5) L log L⌋, so the
  final dilated width is √L up to time rounding.
- Observable: p_ex = ‖P_{I_L} V_{0,L}^{m_L} ψ_L‖², both spin components
  at the integer sites of I_L.
- Scalar comparison: in y = x/w the target is ∂_τ g = −∂_y⁵ g with
  g(0) = f_* (sign to be confirmed by Step 0; with eigenvalues e^{+iΩ}
  and k = i∂ₓ, e^{ic₅k⁵} = e^{−c₅∂ₓ⁵}), and
  p_sc = ∫₁² |g(τ_*, y)|² dy, with rounding of m_L and the finite-time
  correction to τ_L accounted for.

## Ordered obligations

**Summability criterion** (applies to every lemma). Over j < m_L, a
per-step defect term of size w_j^{−p} sums to O(Lℓ^{−p}); one of size
L⁻¹w_j^{−p} sums to O(ℓ^{−p}). At ℓ = L^{1/5}:

| per-step term | sum | at ℓ = L^{1/5} |
| --- | --- | --- |
| w⁻⁴ | Lℓ⁻⁴ | L^{1/5}: fails |
| w⁻⁵ | Lℓ⁻⁵ | O(1): fails |
| w⁻⁶ | Lℓ⁻⁶ | L^{−1/5}: passes |
| L⁻¹w^{−p}, p > 0 | ℓ^{−p} | passes |
| L⁻¹ (no decay) | O(log L) | fails unless corrected (H_j-type) |

0. **Step 0, exact (after authorization).** A permanent fail-closed
   verifier under `scripts/`, with its scope in `scripts/README.md` and
   exact allowlist entries; it may import the reviewed verifiers
   read-only and must not change their bytes.
   1. At t = 3/8, an exact unitary frame T(k) = (u₊,u₋) + O(k) that
      block-diagonalizes the symbol of V₀ through k⁶. Require that the
      + diagonal entry reproduces e^{iΩ₊} with Ω₊ = c₅k⁵ + O(k⁷), and
      list, order by order through k⁵, the off-diagonal terms that the
      corrected trajectory must absorb.
   2. The sign of the scalar generator, −c₅∂ₓ⁵, checked against the
      symbol convention.
   3. τ_* = (2/5)c₅ from the dilation integral.
   Stop if any item fails.
1. **Lemma A, cubic residual.** On the corrected trajectory, the
   off-horizon cubic term has coefficient O(|x|/L). Prove the weighted
   bound ‖x∂ₓ³F_j‖ ≤ Cw_j⁻² for the quintic scalar solution, its
   lattice-norm version (translated sampling), and the resulting sum
   Σ_j L⁻¹w_j⁻² = O(ℓ⁻²).
2. **Lemma B, higher-order corrected trajectory.** Build
   Φ_j = T_x(k̂)u₊F_j + (inherited-type corrections), with T_x the local
   frame of item 0.1 at t_L(x), and prove Σ_j ‖Φ_{j+1} − V₀Φ_j‖_lat = o(1)
   under the criterion above. This requires redoing the local defect
   [I1] of the exact walk through order w⁻⁵, with remainders
   O(w⁻⁶) + O(L⁻¹w^{−p}) + summable L⁻¹ terms, and rechecking that
   [I2]'s corrections (αF′, H_j with M = L^{5/6}) keep their bounds at
   ℓ = L^{1/5}. Re-derive the scalar bounds (a)–(c) of the transfer
   report with γw⁻³ replaced by c₅w⁻⁵. That Ω₊ is odd removes k⁴ and k⁶
   only from the scalar phase, not from the off-diagonal or
   x-dependent parts of the operator.
3. **Lemma C, rest of the spectrum and band mixing.** As obligation 1
   of the cubic gate, at ℓ = L^{1/5}: control the detector contribution
   from outside the shrinking momentum region, the complementary
   polarization, interband conversion and any additional propagating
   channel of the modified symbol; or a full-lattice approximation by a
   trajectory with controlled tails.
4. **Endpoints.** o(1) initial lifting error (the frame correction
   T − I is O(ℓ⁻¹) on the data) and o(1) final lifting error on the
   detector.
5. **Scalar limit.** Existence of p_sc and convergence of the finite-L
   scalar readout to it. Strict positivity of p_sc is a separate
   claim; if made, it needs an analytic argument or a rigorous
   enclosure, no floating point.
6. **Review.** Before any promotion, review by a family other than the
   author's (Claude), with the user's permission, given the exact
   verifier, the transfer proof and the dependence on the inherited
   A/B proof. Record hashes and actual scope.

Lemma order: Step 0, then A, B, C, endpoints. The stop rule is applied
lemma by lemma.

## Verdicts

- **PASS** if |p_ex(V₀) − p_sc| → 0 is proved.
- **COUNTEREXAMPLE_VERIFIED** if limsup |p_ex(V₀) − p_sc| > 0 is proved
  (an order-one discrepancy). This refutes the proposed quintic transfer
  for V₀ in this protocol.
- **OPEN_AFTER_QUINTIC_READOUT_ANALYSIS** if, after the corrected
  trajectory is built, a term remains whose sum does not tend to zero and
  whose contribution to the detector cannot be bounded. Record the term,
  its scale and the missing inequality.
- Separately, **POSITIVE_SCALAR_LIMIT** if p_sc > 0 is proved. Only PASS
  together with POSITIVE_SCALAR_LIMIT says that V₀ is not opaque at this
  scale in this protocol.

## Abandoning the line

Separately from the verdicts:
- Stop with no verdict if Step 0 fails (the block-diagonal entry does not
  reproduce c₅, or the sign check fails).
- On COUNTEREXAMPLE_VERIFIED, abandon the quintic scalar reduction as the
  description of V₀'s detector at ℓ ≍ L^{1/5}. This says nothing about
  other rules or other scales.
- On OPEN, close the attempt; do not continue it by numerics.
- Finite sizes do not decide between these outcomes. At L = 10⁵ and 10⁶,
  ℓ = L^{1/5} is 10 and about 16 sites, and L^{1/5} and L^{1/4} differ by
  a factor L^{1/20}, about 2 at L = 10⁶. No size sweep is part of this
  gate; any finite-size computation would be orientation only.

## What this draft does not cover

- Any λ ≠ 1, any other witness, any other rule, including other
  cubic-cancelling factors (which would generally have a different c₅).
- Universality of the quintic law, or whether c₅ alone determines the
  readout across rules.
- The comparison with U at the same ℓ (its cubic effective time is of
  order L^{2/5}, so its scalar limit is a different question).
- Orders above those needed by the summability criterion.
