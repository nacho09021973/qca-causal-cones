# Cubic readout gate, Steps 1–2: channels and transfer for V₀ and V₂

Preregistration: 9d08b76 (theory/DISPERSIVE_HORIZON_CUBIC_READOUT_GATE.md).
Step 0: reports/2026-12-03--dispersive-horizon-cubic-readout-step0.md (54e0127).
User authorization: «adelante con los pasos 1 y 2» (2026-12-03).
Author verdicts: **P0 PASS**, **P2 PASS**, both PRELIMINARY, unreviewed.
Written with Claude (Opus 5.5). NOVELTY = OPEN.

**Repairs after the Codex review** (reports/2026-12-03--dispersive-horizon-cubic-readout-codex-review.md,
REPAIR_REQUIRED on bd9d64f; applied by the author, not re-reviewed):

- **Repair 1 (R1, sign).** The defect is r = Φ_{j+1} − V_ρΦ_j and K1 gives
  (Ĝ_ρ−I)g ≈ −s_ργ_hẐg‴, so −U_L(Ĝ_ρ−I)(u₊F) carries +s_ργ_h. The two
  displays under "Second bracket on the main envelope" and the residual
  under "Cancellation" (§2) printed −s_ργ_h; they now read +s_ργ_h. As
  printed before, the constant terms would have added, not cancelled. With
  the corrected signs the constant cancels and §3 bounds the residual.
  The verifier was correct; the error was in the report's displays.
- **Repair 2 (R2, cubic coefficient away from the horizon).** On the local
  + sheet the cubic coefficient of V_ρ is
  γ_orig(x) − s_ργ_h cos(2(θ_L(x) − θ_h)), the diagonal expectation of the
  added k³ term (K2), not γ_orig(x) − s_ργ_h. The off-horizon values
  435/256 and −175/256 in the frozen contract's "Horizon-only
  cancellation" paragraph are therefore wrong; the frozen text is left
  unchanged and corrected here. Correct values at t = 5/16, 7/16 are not
  computed. The horizon value (0, 35/32, 35/16) and the transfer argument,
  which already uses the local projection cos 2δ, are unaffected.

Exact support: `scripts/verify_dispersive_horizon_cubic_readout_step2.py`
(15 checks after the 39 of Step 0; output in
`reports/2026-12-03--dispersive-horizon-cubic-readout-step2.txt`).
Labels K1–K4 below refer to it.

## 0. Inherited inputs and what is new

Inherited, used as stated:

- [I1] the reviewed local defect of the exact walk U_L on u₊F, with the
  scalar target entering only through the generator
  G_γ = −a∂ₓ − a′/2 + γ∂ₓ³, a = κx/L, in the terms
  (γ − γ(t) + v³/6)F‴ and E_j
  ([dynamic-defect report](2026-12-01--localized-emission-dynamic-defect.md),
  section "Remainder in lattice norm and comparison with the scalar step");
- [I2] the two corrections αF′ and H_j of the
  [A/B proof](2026-12-01--localized-emission-intermediate-readout.md)
  (6da6f0a), §§2–4, with their estimates, the sampling inequality
  ‖g‖²_lat ≤ ‖g‖₂² + 2‖g‖₂‖g′‖₂ on translated lattices, and the endpoint
  argument;
- [I3] A: for f_*, |p_ex(U_L) − p_sc| = o(1) at ℓ = L^{1/3} and
  liminf p_ex > 0 (branch-local PASS, Gemini only; see CURRENT_STATE).

The A/B proof uses the scalar solution F only through: (a) uniform
weighted Schwartz bounds ‖x^p∂^qF_s‖₂ ≤ C w_s^{p−q} and their L¹ analogues;
(b) the time-step bounds ‖F_{j+1}−F_j‖, ‖∂_sF‖₂ ≤ C(L⁻¹ + |γ|w⁻³),
‖F′_{j+1}−F′_j‖_lat ≤ C(L⁻¹w⁻¹ + |γ|w⁻⁴); (c) the time-one identity
F_{j+1} = F + G_γF + E_j with ‖E_j‖ ≤ C(L⁻² + L⁻¹w⁻³ + γ²w⁻⁶). I checked
§§2–4 of the A/B proof and the comparison section of [I1] for any other use
and found none. With γ replaced by γ_ρ ∈ {0, 2γ_h} and ℓ by ℓ_ρ, (a)–(c)
hold with the same form: for γ = 0, F is the explicit dilation
w_s^{−1/2}f(x/w_s)/‖f‖₂ (K3 with γ = 0, K4); for γ = 2γ_h, F is the
rescaled cubic multiplier at effective time τ in a compact interval (K3).

New: the added factor Ĝ_ρ = Q_hG_{φ_ρ}Q_hᵀ, with V_ρ = U_LĜ_ρ, Ĝ acting
first.

## 1. The added factor in real space

Write (Ĝ_ρg)(x) = Σ_{|d|≤8} K_d g(x−d) (z^d ↔ g(x−d), from
S|x,↑⟩ = |x+1,↑⟩ with symbol e^{ik}). K1 certifies the moments
Σ K_d(−d)ⁿ/n! = I, 0, 0, −s_ργ_hẐ for n = 0, 1, 2, 3, with s₀ = +1,
s₂ = −1, Ẑ = Q_hZQ_hᵀ, γ_h = 35/32. Taylor's formula with integral
remainder and the translated sampling inequality give, for smooth g,
\[
 \|(\hat G_\rho-I)g+s_\rho\gamma_h\hat Z g'''\|_{\rm lat}
   \le C\sup_{|e|\le 8}\|g''''(\cdot+e)\|_{\rm lat},
 \qquad
 \|(\hat G_\rho-I)g\|_{\rm lat}\le C\sup_{|e|\le 8}\|g'''(\cdot+e)\|_{\rm lat}.
 \tag{1.1}
\]
Ĝ_ρ is translation invariant, so there are no "changed shift sites"
beyond the range 8 in (1.1). In the local frame, K2 gives
u₊ᵀẐu₊ = cos 2δ and u₋ᵀẐu₊ = −sin 2δ, δ = θ_L(x) − θ_h, |δ| ≤ C|x|/L.

## 2. Defect decomposition

Let F = F^{(ρ)} be the scalar solution with γ_ρ and the inherited data
F₀ = ℓ_ρ^{−1/2}f_*(x/ℓ_ρ)/‖f_*‖₂, and let
Φ_j = u₊F_j + u₋(αF′_j + H_j) be built from it exactly as in [I2]
(H_j from h_s = θ′_LF_s/v₋, M = L^{5/6}). The defect is
\[
 r^{(\rho)}_j=\Phi_{j+1}-V_\rho\Phi_j
   =\big[\Phi_{j+1}-U_L\Phi_j\big]-U_L(\hat G_\rho-I)\Phi_j .
 \tag{2.1}
\]
(Defect convention of [I1]: target minus update.)

**First bracket.** By [I1]–[I2] with (a)–(c), the first bracket equals
its A/B value with γ_h replaced by γ_ρ in the generator, up to summable
terms. The only change is the term (γ_ρ − γ_h)F‴_j u₊ from
(γ − γ(t) + v³/6)F‴; E_j and the time-step remainders keep their
summable bounds. So the first bracket is
\[
 (\gamma_\rho-\gamma_h)\,u_+F_j''' + \rho_j^{\rm AB},\qquad
 \sum_{j<m}\|\rho_j^{\rm AB}\|_{\rm lat}=o(1),
\]
with γ_ρ − γ_h = −γ_h (ρ = 0) and +γ_h (ρ = 2), i.e. −s_ργ_h.

**Second bracket on the main envelope.** By (1.1) with g = u₊F_j,
\[
 -U_L(\hat G_\rho-I)(u_+F_j)= +s_\rho\gamma_h\,U_L\hat Z(u_+F_j)''' + R_j ,
 \qquad \|R_j\|_{\rm lat}\le C\sup_e\|(u_+F_j)''''(\cdot+e)\|_{\rm lat},
\]
using ‖U_L‖ = 1. Expanding the product, (u₊F)⁗ = u₊F⁗ + O(L⁻¹)·(lower
derivatives), so ‖R_j‖ ≤ C(w_j⁻⁴ + L⁻¹w_j⁻³). Likewise
(u₊F)‴ = u₊F‴ + O(L⁻¹w⁻²). For the leading term, U_L − I on a smooth
slowly varying input g satisfies
‖(U_L−I)g‖_lat ≤ C sup_{|d|≤7}‖g′(·+d)‖_lat + CL⁻¹‖g‖_lat (frozen symbol
U(0) = I, Step 0 S2; coin and spinor products telescoped against frozen
ones with factor differences O(L⁻¹), as in A/B §3). Hence
\[
 -U_L(\hat G_\rho-I)(u_+F_j)= +s_\rho\gamma_h\big(\cos 2\delta\,u_+
   -\sin 2\delta\,u_-\big)F_j''' + R'_j ,
 \quad \|R'_j\|_{\rm lat}\le C(w_j^{-4}+L^{-1}w_j^{-2}).
\]

**Cancellation.** Adding the two leading terms, −s_ργ_h u₊F‴ from the first bracket and
+s_ργ_hẐu₊F‴ from the second,
\[
 +s_\rho\gamma_h\big[(\cos 2\delta-1)\,u_+-\sin 2\delta\,u_-\big]F_j''' .
\]
The constant parts cancel exactly; this is the real-space form of Step 0
(S4, S6) and of K1. What remains has coefficients O(δ²) and O(|δ|), so,
by the weighted bounds (a) and sampling, its lattice norm is at most
C(L⁻²‖x²F‴‖ + L⁻¹‖xF‴‖) ≤ C(L⁻²w_j⁻¹ + L⁻¹w_j⁻²). This term is the
interband coupling away from the horizon named in obligation 2.

**Second bracket on the corrections.** By (1.1), second form, and
unitarity of U_L:

- on u₋αF′_j: ‖(u₋αF′)‴‖_lat ≤ C(w_j⁻⁴ + L⁻¹w_j⁻³);
- on u₋H_j: ‖(u₋H)‴‖_lat ≤ C(‖H‴‖ + L⁻¹‖H″‖ + L⁻²‖H′‖ + L⁻³‖H‖)_lat.
  The A/B bounds ‖H^{(q)}‖₂ ≤ CL⁻¹(w^{1−q} + √w M^{1/2−q}) extend to
  q = 4 by the same derivation (H⁗ = h‴ − aρ_M‴, ‖h‴‖₂ ≤ CL⁻¹w⁻³ since
  θ′_L/v₋ has p-th derivative O(L^{−1−p}), and |a|‖ρ_M‴‖₂ ≤
  CL⁻¹√w M^{−7/2}). With the sampling inequality,
  ‖H‴‖_lat ≤ CL⁻¹(w⁻² + √w M^{−5/2}), ‖H″‖_lat ≤ CL⁻¹(w⁻¹ + √w M^{−3/2}),
  ‖H′‖_lat ≤ CL⁻¹, ‖H‖_lat ≤ CL^{−1/4}.

## 3. Sums

Through the readout, m ≤ CL log L, ℓ_ρ ≤ w_j ≤ √L, and Σ_j w_j^{−q} =
O(Lℓ^{−q}) for q > 0. With ℓ ≍ L^{1/3}:

| term | per step | sum over j < m |
| --- | --- | --- |
| R′_j, (u₋αF′)‴ | w⁻⁴ + L⁻¹w⁻² | O(L^{−1/3}) |
| interband, O(δ), O(δ²) | L⁻¹w⁻² + L⁻²w⁻¹ | O(L^{−2/3}) |
| H‴ | L⁻¹(w⁻² + √w M^{−5/2}) | O(L^{−2/3} + L^{−11/6} log L) |
| L⁻¹H″ | L⁻²(w⁻¹ + √w M^{−3/2}) | O(L^{−4/3} + L^{−2} log L) |
| L⁻²H′, L⁻³H | L⁻³, L^{−13/4} | O(L^{−2} log L) |
| ρ^{AB} | inherited | o(1) |

So Σ_{j<m}‖r_j^{(ρ)}‖_lat = o(1) for ρ = 0 and ρ = 2.

## 4. Endpoints, Step 1, and verdicts

Initial lifting: the A/B estimate applies unchanged (raw versus
normalized sample O(ℓ⁻¹); corrections O(w₀⁻¹ + L⁻¹√(Mℓ))). V_ρ is
unitary, so the discrete Duhamel identity gives
‖V_ρ^{m}ψ − Φ_m‖_lat = o(1) in the full two-component lattice norm.

**Step 1 (channels).** The gate allows a full-lattice approximation by a
trajectory with controlled tails to discharge Step 1. The bound above is
in the full ℓ²(ℤ)⊗ℂ² norm of the exact walk. So it controls the
complementary polarization, interband conversion, any further
propagating channel of V_ρ, and dynamically generated momentum tails up
to m. No separate cutoff argument is used.

**P0 (ρ = 0, ℓ = L^{1/3}, m_L).** F^{(0)}_m is supported in
(−2w_m, −w_m) with w_m ≤ √L, so u₊F_m and u₋αF′_m vanish on
I_L = [√L, 2√L]. Only u₋H_m remains, with ‖H_m‖_lat ≤
CL⁻¹√(Mw_m) = O(L^{−1/3}). Hence p_ex(V₀) ≤ (O(L^{−1/3}) + o(1))² → 0.
**P0 PASS** (author). Together with [I3], two finite-range rules with
the same horizon velocity profile and polarization through first order
(Step 0 S5: V₀ − U = O(k³)) give different limiting readouts under one
protocol.

**P2 (ρ = 1, 2, ℓ_ρ = ρ^{1/3}L^{1/3}, m_ρ).** The endpoint argument of
[I2] gives |p_ex(V₂) − p_sc^{(2)}| = o(1). By K3, p_sc^{(ρ)} =
∫_{√L/w_m}^{2√L/w_m}|g(τ_m, y)|²dy with g the cubic evolution of
f_*/‖f_*‖₂. With the floor in m_ρ, w_m = √L e^{−κε/L}, ε ∈ [0, 1), so
the endpoints tend to 1 and 2. By K4, τ_m → 35/48 in both arms. L²
continuity of the cubic multiplier in τ then gives
p_sc^{(ρ)} → ∫₁²|g(35/48, y)|²dy for ρ = 1, 2. For ρ = 1 this is the
limit of p_ex(U_L) by [I3], and it is strictly positive by [I3]. So both
exact probabilities converge to the same strictly positive limit.
**P2 PASS** (author).

## 5. Limits and points for review

- **Scope of P2.** By construction the cubic scalar equation predicts
  the same limit in both arms (gate text). P2 PASS shows that this
  reduction transfers to a second rule; it is not a universality test.
- **P0 scope.** Only the declared width L^{1/3}, time m_L and witness.
  The ρ = 0 walk has nonzero cubic coefficient away from the horizon
  (gate text, corrected in Repair 2 below) and an unknown leading
  higher-order dispersion at the
  horizon; neither was computed.
- **Dependence on [I3].** Both verdicts rest on the A/B proof, reviewed
  only by Gemini, with the limits recorded in CURRENT_STATE. An error
  there propagates here.
- **The reuse claim in §0** (F enters the A/B proof only through
  (a)–(c)) is a reading of the A/B text by the author. A reviewer should
  check it first.
- **The U_L − I estimate** on slowly varying input is stated in A/B §3
  for first-order retention on u₋H. Here it is used at zeroth order on
  Ẑu₊F‴. A reviewer should check the telescoping constant.
- **The H bound at q = 4** is an extension, not inherited.
- A sign error in the author's hand value of u₋ᵀẐu₊ (+ instead of −)
  was caught by K2 before this report. Only |u₋ᵀẐu₊| ≤ 2|δ| is used.
- Review (Step 3) must come from a family other than Google, with
  the user's permission.
