# DRAFT — Finite-L decomposition of the localized-emission contrast

**Status: DRAFT, not frozen, not authorized.** Written 2026-12-02 by Claude Code
(Claude Opus 5.5) at the user's request. It becomes a contract only if the user
approves it and it is committed as `theory/DISPERSIVE_HORIZON_FINITE_DECOMPOSITION_GATE.md`.
All numerical choices below (k_c rule, thresholds, tolerances) are proposals for the
user to fix before freezing. Branch `research/dispersive-horizon-channels`, base 587ad51.
NOVELTY = OPEN.

## Known (with sources)

- The intermediate readout transfer is promoted in its contractual scope
  (`state/CURRENT_STATE.md`, entry of 2026-12-02; proof
  `reports/2026-12-01--localized-emission-intermediate-readout.md`; blind Gemini review,
  0e1a5f1 and b8b913b): |p_ex − p_sc| = o(1) at ℓ₁ = L^{1/3} and ℓ₂ = L^{1/2}.
  The rates have unknown constants; the dominant term is O_f(L^{−1/12}).
- The finite-L readout (`reports/2026-12-01--dispersive-horizon-finite-readout.md` and
  CSV, SHA-256 b502f364…) gives ΔP_ex < 0 at L ∈ {16,24,32,40,48,64,80,96,128} for
  the outgoing polarization. The largest norm drift is 3.1·10⁻¹⁵, so rounding is
  excluded as an explanation of differences of order 10⁻².
- Inspection on 2026-12-02 (manual count, not a retained result; to be reproduced
  by the script below): the sampled f_* has 1–3 nonzero sites at ℓ₁ and 1–5 at ℓ₂
  over the nine L. Both preparations are lattice-scale.
- The scalar B′ bound (35/48)²‖q³F‖²/L exceeds 1 for every L ≤ 3·10⁴, since
  ‖q³F‖² = 4⁶‖G'''‖² ≥ 4⁶(π²/4)³ for the unit-norm rescaled bump G on [−1,1]
  (Jensen on |Ĝ|² and the first Dirichlet eigenvalue). It is a lower bound on the
  bound, not on p_sc(L, ℓ₂).
- No computation of p_sc at finite L exists in the repository.
- The kernel K_s(d) = (3s)^{−1/3} Ai(−d/(3s)^{1/3}) changes sign inside the A geometry
  (first Airy zero −2.33811 lies in the argument range [−2.889, −1.733] at s = s_*).
  Whether this makes the limiting A mass small is not established.

## Question

For f_*, the outgoing polarization and the nine L of the finite readout, how does
ΔP_ex = ΔP_sc + ε_A − ε_B split, where p_sc(L, ℓ_j) is the scalar window mass at the
frozen finite-L parameters and ε_j = p_ex(L, ℓ_j) − p_sc(L, ℓ_j)?

## Fixed definitions

- F = f_*/‖f_*‖ in z = x/ℓ_j; τ_L = m_L/L, m_L = ⌊(L/3) log L⌋, κ = 1/2, γ = 35/32.
- s_j(τ) = γλ_j(1 − e^{−3κτ})/(3κ), λ₁ = 1, λ₂ = L^{−1/2};
  a_{L,j} = √L/(ℓ_j e^{κτ_L}).
- p_sc(L, ℓ_j) = ‖1_{[a_{L,j}, 2a_{L,j}]} e^{i s_j(τ_L) q³} F‖² (scalar report, §§ exact
  evolution and A).
- p_ex: the existing CSV values (outgoing rows), not recomputed.

## Computation (single permanent script)

`scripts/compute_dispersive_horizon_scalar_readout.py`, importing `envelope`,
`DEFAULT_LENGTHS` and the m_L and window rules read-only from
`scripts/compute_dispersive_horizon_finite_readout.py` (its bytes unchanged). numpy and
mpmath only. Output: a CSV and a report `reports/YYYY-MM-DD--dispersive-horizon-finite-decomposition.md`.

1. **Scalar contrast, two independent routes.** (a) FFT of F, multiplier e^{isp³},
   window mass; refine grid spacing and domain until the change is below the
   tolerance. (b) Direct quadrature of ∫K_s(z−y)F(y)dy with `mpmath.airyai` on the
   window. Proposed tolerance: |route a − route b| ≤ 10⁻⁶ absolute per probability.
   Also report the limits s_*, a = 1 (A) and the value at L of p_sc(L, ℓ₂).
2. **Detector sampling.** Σ_{x ∈ I_L ∩ ℤ} |F(x, m_L)|² (continuum F evaluated at integer
   sites in physical units) against the integral of item 1.
3. **Preparation outside the scalar regime.** Spectral weight W_> of the normalized
   sampled preparation (both spinor components, DFT over sites) at |k| > k_c.
   Proposed k_c rule: the largest k such that the cubic approximation v k + γ k³
   differs from the exact outgoing band of 2f(k)² − 1 = cos(ω + k),
   f = A cos 3k + (1 − A) cos k, A = t(2t − 1), by at most 10% of |Ω₊|, at t = 3/8 and at
   t_L of the preparation centre (take the smaller k_c).
4. **Decomposition.** ΔP_sc, ε_A, ε_B from items 1 and the CSV; record items 2–3 beside them.

## Verdicts (proposed)

- `SCALAR_CONTRAST_NEGATIVE_AT_FINITE_L` if ΔP_sc < 0 at the sampled L: the negative
  sign is already present in the scalar normal form at those s_j, a_{L,j}.
- `TRANSFER_ERROR_DOMINATES` if ΔP_sc > 0 and ε_B − ε_A > ΔP_sc at the sampled L;
  item 3 states whether W_> is of order one.
- `OPEN_AFTER_FINITE_DECOMPOSITION` otherwise (mixed signs across L, or |ΔP_sc|
  below the route tolerance).
- No verdict extrapolates beyond L = 128 or predicts a transition size.

## Stop and abandonment

Stop without interpretation if the two routes of item 1 disagree beyond tolerance
after refinement. Abandon this decomposition (not the promoted theorem) if p_sc
cannot be computed to the stated tolerance with the declared routes. A finite-L
result changes neither the asymptotic statement nor its review. No new walk runs,
no new profiles, no Lean, no change to frozen contracts.
