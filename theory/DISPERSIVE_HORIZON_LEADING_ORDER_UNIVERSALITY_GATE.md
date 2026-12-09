# Leading-order universality of the horizon readout

**Frozen contract.** Status OPEN. NOVELTY = OPEN.
Branch research/dispersive-horizon-channels. Base 8d715c7 (draft 3877bb9).
The user asked for the draft on 2026-12-09 («Contrato de universalidad:
vamos con todo») and authorized freezing with execution on 2026-12-09
(«Ejecuta el contrato»). The text below is the draft unchanged. Nothing
below is a result.

## Known

- [Cubic readout gate](DISPERSIVE_HORIZON_CUBIC_READOUT_GATE.md) (9d08b76):
  P0 and P2 ESTABLISHED in its protocol at ℓ = L^{1/3}. Its own scope
  note says a P2 PASS "does not test a universal law against
  higher-order changes. That test needs rules the cubic theory does not
  decide in advance … and a new charter." This draft is that charter.
- [V₀ surviving-term gate](DISPERSIVE_HORIZON_V0_SURVIVING_TERM_GATE.md):
  LEADING_TERM_K5 ESTABLISHED, c₅ = 9793/2048 + 315√25265/16384.
- [Quintic detector gate](DISPERSIVE_HORIZON_V0_QUINTIC_DETECTOR_GATE.md)
  (frozen, OPEN). Step 0 has an author PASS, unreviewed. The candidate
  transfers (6fda510; 8bb247b with internal audit 4941e65) are
  unreviewed. Its scope excludes "whether c₅ alone determines the
  readout across rules".
- Septic symbol: review check
  `scripts/check_dispersive_horizon_septic_symbol.py` (cb4e5a7). c₃ = c₅ = 0
  and 234.79415955 < c₇ < 234.79415957 for W = V_L Q_h T4 Q_hᵀ. Claude
  only, not independently reviewed. Transfer verdict INCONCLUSIVE.
- Prior art ([phase 0 novelty check](../reports/2026-12-09--dispersive-horizon-phase0-novelty-check.md),
  8bde7ae): Coutant, Parentani and Finazzi, PRD 85, 024021 (2012),
  Eq. (94)–(98), give the dependence of the near-horizon dispersive scale
  on the order 2n+1 of the leading term, for every n, in a continuum
  model (WKB and saddle point, not a theorem). The physical scaling is
  not new. The open content is a rigorous discrete statement.
- Observation, not a result: every transfer argument in the repository
  uses the rule only through a short list of properties. These are
  finite range; real coins (odd phase); the slope κ of v at the horizon;
  a separated opposite branch; the vanishing at the horizon of the
  lower odd coefficients, with O(|x|/L) growth off it; and smooth
  dependence on x/L. This is why a class statement is plausible.

## Question

For every rule in the declared class C, with the fixed witness, window
and dilation-fixed time below, does the exact probability p_ex converge
to the scalar mass p_n(τ_*) fixed by the horizon data (n, c_n, κ) alone?
In particular, do two rules in C with equal effective time τ_* have
equal limits, however they differ away from the horizon or at higher
orders?

**Result that forces abandoning the line.** Two rules in C with equal
(n, τ_*), for which a difference of limiting readouts is proved. Then
the leading horizon coefficient does not determine the readout in C,
and the universality claim is abandoned for C.

## Declared class C (quantifiers)

- **Lattice and internal space.** ℤ, internal dimension 2.
  Representation: the standard one on ℓ²(ℤ) ⊗ ℂ². No symmetry group
  beyond complex conjugation.
- **Rules.** One step W_L is a finite product, in a fixed order, of
  conditional shifts S_A (A a real symmetric involution, S_A = exp(ikA))
  and real orthogonal coins. Each coin is either constant or depends on
  the site through a fixed smooth function of x/L. The range R is fixed
  per rule. Real coins imply W(−k) = conj W(k) for the frozen symbol.
- **Frozen symbol.** M_y(k), y = x/L, is the symbol with all coins frozen
  at y. The class requires:
  1. M_y(0) = I for every y.
  2. (M_y(k) − I)/(ik) at k = 0 has two simple real eigenvalues v(y),
     v₋(y), with v(y) − v₋(y) ≥ g > 0 and |v₋(y)| ≥ g for all y. This is
     the irreducibility condition: no degeneracy at k = 0.
  3. Single horizon: v(0) = 0, v′(0) = κ > 0, v(y) ≠ 0 for y ≠ 0, v
     bounded.
  4. **Horizon node and sector.** On the + sheet at y = 0,
     Ω₊(k) = c_n kⁿ + O(k^{n+2}), with n odd, n ≥ 3, c_n ≠ 0. Oddness of
     Ω₊ follows from point 1 and real coins.
  5. Uniform analyticity of M_y(k) near k = 0, with y-derivatives of
     every order bounded uniformly.
- **Excluded.** Internal dimension > 2, complex coins, several horizons,
  κ = 0, interactions, random or time-dependent rules.

## Protocol

- Witness f_*: as in the quintic gate (support z ∈ (−7/4, −5/4), unit
  norm). Preparation: the normalized lattice sample of f_*(x/ℓ)u₊(x).
- Width and time: ℓ = λL^{1/n}, λ > 0 fixed, and
  m_L = ⌊(L/κ) log(√L/ℓ)⌋.
- Observable: p_ex = ‖P_{I_L} W_L^{m_L} ψ_L‖², with I_L = [√L, 2√L] and
  both spin components counted.
- Scalar comparison: g_τ = 𝓕⁻¹[e^{iτpⁿ} f̂_*] with the inverse kernel
  e^{−ipz}, τ_* = c_n λ⁻ⁿ/(nκ), and p_n(τ_*) = ∫₁² |g_{τ_*}(z)|² dz. Step 0
  confirms the sign convention.

## Predictions

- **U1 (class theorem).** For every rule in C and every fixed λ > 0,
  p_ex → p_n(τ_*).
- **U2 (same horizon, different rule).** Two rules: V₀ as frozen in the
  cubic gate, with profile t^{(a)}(y) = 3/8 + tanh(y)/16, and the same
  factors with t^{(b)}(y) = 3/8 + y/(16√(1+y²)). The coins at y = 0 are
  identical, so the horizon symbol, c₅ and κ = 1/2 are identical. The
  off-horizon coefficients differ from third order in y (tanh y and
  y/√(1+y²) differ at y³), and so do the frames, the cubic profile γ(y)
  and the opposite branch. Prediction: equal limits at ℓ = L^{1/5}. U1
  implies U2. U2 is listed so that a concrete pair can be checked or
  refuted independently of the class proof.
- **U3 (different c₅, rescaled).** V₀ and V₀^{(q)} = V₀ Q_h T4(B_q) Q_hᵀ,
  with T0 = S_{B_q}, T_{j+1} = [S_X, T_j], B_q = (4/5)X + (3/5)Z
  (q = 3/5, exact rationals). Expected horizon data, to be certified by
  Step 0: c₃ = 0 and c₅^{(q)} = c₅ + 16q. The width is
  λ_q = (c₅^{(q)}/c₅)^{1/5}, so both have τ_* = (2/5)c₅. Prediction:
  equal limits. U3 tests the transfer across a structurally different
  factor (larger Laurent degree, different c₇ and frame).
- **U4 (order seven).** W = V_L Q_h T4 Q_hᵀ with q = −c₅/16 (the septic
  construction) at ℓ = L^{1/7}: p_ex → p₇(c₇/(7κ)). This is an instance of
  U1 with n = 7.

## Ordered obligations

**Summability criterion.** Over j < m_L, a per-step term of size w_j^{−p}
sums to O(Lℓ^{−p}) = O(λ^{−p}L^{1−p/n}), which tends to zero iff p > n. A
term of size L⁻¹w_j^{−p}, p > 0, sums to O(ℓ^{−p}). A term L⁻¹ with no
decay sums to O(log L) and must be corrected (H_j-type primitive).

0. **Step 0, exact (after authorization).** A permanent fail-closed
   verifier under `scripts/`, with scope in `scripts/README.md` and exact
   allowlist entries. It may import reviewed verifiers read-only.
   1. For t^{(a)} and t^{(b)}: class conditions 1–3 with an exact gap
      bound, and v′(0) = κ = 1/2 for both.
   2. For V₀^{(q)}: c₁ = 0 slope, c₃ = 0, exact c₅^{(q)}, and the sign of
      the scalar generator.
   3. For W: the septic check promoted to a verifier (fresh file, not
      the review check's bytes), with c₃ = c₅ = 0 and the c₇ enclosure.
   4. τ_* for each instance from the dilation integral.
   Stop the affected anchor if an item fails.
1. **Lemma U-A, lower odd orders.** For 3 ≤ d < n odd, c_d(y) = O(|y|).
   Weighted bound ‖x∂ₓ^d F_j‖ ≲ w_j^{1−d}, and a sum of O(ℓ^{1−d}).
2. **Lemma U-B, corrected trajectory for general n.**
   - Band lift of degree n − 1 with residual O(k^{n+1}), summing to
     O(λ^{−n−1}L^{−1/n}).
   - Route expansion at the exit site, keeping the two first-order
     gradients (−v′/2 and the opposite-polarization source).
   - Linearization |v(y) − κy| ≤ C y², no oddness of the profile
     assumed, summing to O(W/L).
   - Time-Taylor remainder.
   All constants depend on the rule only through the class bounds.
3. **Lemma U-C, opposite branch.** Mean-subtracted primitive with
   auxiliary width M = L, using |v₋| ≥ g. Sum O(√(W/M)) = O(L^{−1/4}),
   plus its temporal variation and freezing remainders, all o(1)
   uniformly in C.
4. **Endpoints.** Initial and final lift errors o(1); normalization;
   probability from norm; Riemann sum on I_L with error O(W⁻¹).
5. **Scalar limit.** Existence of p_n(τ_*). Separately, strict
   positivity for every odd n ≥ 3 and every c_n ≠ 0: contour shift with
   η of the sign of c_n, entire extension, and the identity principle.
6. **Review.** Before any promotion, review by a family other than the
   author's (Claude), with the user's permission, given the verifier,
   the class proof and its dependence on the inherited A/B proof and the
   unreviewed quintic transfer. Record hashes and actual scope.

Order: Step 0, then U-A, U-B, U-C, endpoints, scalar limit. The stop rule
applies lemma by lemma.

## Verdicts

- **PROVED_UNDER_FROZEN_CONTRACT** for U1 if p_ex → p_n(τ_*) is proved
  for every rule in C. This implies PASS for U2, U3 and U4.
- **PASS** per anchor (U2, U3, U4) if that statement is proved directly.
- **COUNTEREXAMPLE_VERIFIED** if, for a rule in C or an anchor pair, an
  order-one discrepancy with p_n(τ_*) is proved, or for U2 and U3 a
  difference of limits.
- **OPEN_AFTER_UNIVERSALITY_ANALYSIS** if a term remains whose sum does
  not tend to zero and cannot be bounded on the detector. Record the
  term, its scale, the class hypothesis it touches and the missing
  inequality.
- Separately, **POSITIVE_SCALAR_LIMIT** if p_n(τ_*) > 0 is proved for the
  stated n and c_n.

## Abandoning the line

Separately from the verdicts:
- COUNTEREXAMPLE_VERIFIED on U2 or U3 abandons "the leading horizon
  coefficient determines the readout" in C (see Question).
- If U1 fails only through one class hypothesis, record it. Do not
  widen or narrow the class by numerics; a different class needs a new
  charter.
- If Step 0 fails, stop the affected anchor with no verdict.
- No size sweep decides any of these limits. At L = 10⁶, L^{1/5} ≈ 16 and
  L^{1/7} ≈ 7 sites.

## What this draft does not cover

- Internal dimension > 2, interacting rules, several horizons, other
  witnesses or detectors.
- λ → 0 or λ → ∞ with L, and crossovers between orders (e.g. U at
  ℓ = L^{1/5}, the candidate cell of 8bb247b).
- Any physical realization. Whether an analogue system realizes a
  class-C readout is a separate question for a separate charter, after
  this one closes.
