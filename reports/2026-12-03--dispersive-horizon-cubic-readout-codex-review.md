# Independent review of the cubic readout transfer

Reviewer: OpenAI Codex, independent of the Claude author of the
candidate. Local review with access to the candidate and its stated
weak points. Candidate base: `bd9d64f9e481ad675abe8605fe3e2ef9d3d38e2c`.
Contract: `9d08b76`. Reviewed transfer report SHA256:
`e9d057ad181e1ad6c1e34a3fd7c9b93b2da7e5f1cce1e18f7ade9d860f160970`.

**Review verdict: REPAIR_REQUIRED.** The corrected transfer argument
supports P0 and P2 under the frozen protocol. Three displayed signs in
the transfer argument and the description of the frozen cubic
coefficient away from the horizon require correction. The review
does not promote either result.

Verification run at the candidate base: the Step 2 verifier exited
zero, with 39 Step 0 checks followed by 15 Step 2 checks. This covers
the exact algebra and scalar rescaling identities, with the
transfer estimates reviewed analytically below.

## R1. Sign through the defect decomposition

With the symbol convention \(z\leftrightarrow g(x-1)\), the cubic
symbol \(-i s_\rho\gamma_h Z k^3\) corresponds to
\(-s_\rho\gamma_h \hat Z\partial_x^3\). This follows either from the
Taylor moment in K1 or directly from \(k=i\partial_x\). The definition
of \(r=\Phi_{j+1}-V_\rho\Phi_j\) therefore gives
\[
 -U_L(\hat G_\rho-I)(u_+F)
 = +s_\rho\gamma_h U_L\hat Z(u_+F)''' + R .
\]
Both displays under “Second bracket on the main envelope” in §2
need a plus sign. The residual under “Cancellation” in the same
section also has prefactor \(+s_\rho\gamma_h\), since the inherited
bracket has coefficient \(-s_\rho\gamma_h\). The printed negative
signs in the two second-bracket displays would double the constant
term, with an order-one accumulated bound at \(\ell=L^{1/3}\).
With the corrected signs the constant cancels and the bound in
§3 applies to the residual. The verifier's K1 moment is correct.

## R2. Cubic phase of the frozen symbol away from the horizon

The contract's “Horizon-only cancellation” paragraph and the Step 0
report's “Limits” give \(\gamma_{\rm orig}(x)-\gamma_h\) for the
\(\rho=0\) walk. With the local first-order eigenvector \(u_+(x)\),
the actual frozen phase shift is
\[
 \gamma_{\rho,+}(x)
 = \gamma_{\rm orig}(x)-s_\rho\gamma_h\cos(2(\theta_L(x)-\theta_h)).
\]
To see this, divide the perturbation of the symbol by \(ik\) and
regard the resulting \(O(k^2)\) change as a perturbation of the
simple first-order velocity eigenvalue. Its coefficient is the
diagonal expectation of \(-s_\rho\gamma_h\hat Z\), as also given
by K2. The off-diagonal part can only affect the phase at higher orders.
Diagonality at the horizon simplifies the expectation but is not
required for the first-order eigenvalue perturbation formula.
The horizon value is unchanged. The two stated asymptotic
coefficients away from the horizon must be corrected accordingly.
As the premise appears in a frozen contract, record the correction
explicitly without silently editing the frozen text. The transfer
report already uses the local projection and bounds its difference
from the constant horizon value.

## Reuse of A/B and the two added analytic bounds

I traced the reuse through the local-defect comparison and §§2–4
of the inherited report. The route expansion is independent of
the scalar target. In the comparison with the scalar one-step
solution, the new degree-three term is
\((\gamma_\rho-\gamma_h)u_+F'''\). The time remainder follows by
applying the generator twice: two dilation terms give \(L^{-2}\),
the mixed terms \(L^{-1}w^{-3}\), and two dispersion terms
\(w^{-6}\), up to constants for the fixed arms. The fourth and
higher spatial derivatives of the profile-weighted envelope remain
controlled by compact cubic time and Schwartz seminorms. In A/B §2
the time difference on \(\alpha F'\) sums to
\(O(\ell^{-1}+L\ell^{-4})\). The spatial cancellations in that
section use \(D,B_c,v,v_-\) only. In A/B §3 the needed weighted
\(L^1\) bound on \(\partial_s F\) follows directly from the
same generator and weighted Schwartz estimates. In particular
the time difference of the mean-subtracted primitive sums to
\(O(L^{-1}\sqrt{MW}+\sqrt M\,\ell^{-5/2})\) and its broad bump
residual to \(O(\sqrt{W/M})\), where \(W=O(\sqrt L)\). All vanish.
The sampling and endpoint arguments are unchanged as estimates.
This tests the reuse, without treating the candidate's assertion
as evidence.

For the zeroth-order bound write the finite route update as
\(\sum_d A_d(x)g(x-d)\). Freezing the coins at arrival coordinate
\(x\) gives coefficients \(A_d^{\rm fr}(x)\) with
\(\sum_d A_d^{\rm fr}(x)=I\). Each route differs from its frozen
product by \(O(L^{-1})\) uniformly because its coin sites are a
bounded displacement from \(x\) and the factors have bounded
norms. Thus \(\sum_d(A_d-A_d^{\rm fr})g(x-d)\) is bounded by
\(C L^{-1}\|g\|_{\rm lat}\) using invariance under integer shifts.
The remaining differences \(g(x-d)-g(x)\) are bounded by integrating
\(g'\) over a bounded shift. This proves the claimed estimate for
arbitrary smooth spinor input, including \(g=\hat Zu_+F'''\).
Sampling the product gives the requisite \(O(w^{-4}+L^{-1}w^{-3})\)
bound for \(g'\).

For the fourth derivative put \(b=\theta_L'/v_-\).
The product rule in \(h'''=(b F)'''\), with
\(\|b^{(p)}\|_\infty\le C L^{-1-p}\), gives
\(\|h'''\|_2\le C L^{-1}w^{-3}\) since \(w=O(\sqrt L)\).
The scaled bump satisfies \(\|\rho_M'''\|_2=M^{-7/2}\|\rho'''\|_2\).
Consequently \(\|H^{(4)}\|_2\le C L^{-1}(w^{-3}+\sqrt w M^{-7/2})\).
The \(q=4\) bound is dominated by the \(q=3\) bound for \(w,M\ge1\),
so the translated sampling estimate yields the claimed lattice bound
for \(H'''\). This also verifies that all four derivatives in
the Taylor remainder on the main envelope and all translated
third derivatives on the corrections are admissible.

## Channels and readout

For Step 1, the global defect bound holds uniformly at every
intermediate integer time by the partial Duhamel sums. To make
the tail assertion explicit, sample \(u_+F\) and take one lattice
difference. Its norm is \(O(w^{-1}+L^{-1})\) by the translated
sampling bound on \((u_+F)'\). Discrete Plancherel bounds the
mass in amplitude norm at \(|k|>K/\ell\) by \(C/K\), uniformly
in time, because the difference multiplier is \(e^{ik}-1\),
\(w\ge\ell\), and \(|e^{ik}-1|\ge 2|k|/\pi\) on the Brillouin
zone. Both lift corrections are uniformly \(o(1)\) in norm.
Thus the exact state has the same ordered tail bound
\(C/K+o(1)\). The full-norm estimate controls the effect on the
chosen detector of any omitted modes without a classification of
the modified spectrum.

For P0, the pure-dilation support and its derivatives remain on
the negative half-line. The final primitive has norm \(O(L^{-1/3})\),
and the transfer error is \(o(1)\). For P2, at the floored time
\(w_m/\sqrt L=1+O(L^{-1})\). The effective time is
\(\gamma_\rho L(1-(\ell_\rho/w_m)^3)/(3\kappa\ell_\rho^3)\),
which tends to \(35/48\) for both arms. Strong \(L^2\) continuity
of the cubic multiplier and absolute continuity of the integral
over the moving endpoints give convergence to the common window
mass. Its strict positivity is the inherited scalar positivity
for the fixed witness. These conclusions concern only the frozen
intermediate readout. The inherited A/B promotion retains its
recorded review limitations.
