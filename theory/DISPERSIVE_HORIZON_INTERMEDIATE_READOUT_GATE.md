# Transfer of localized emission to the exact intermediate readout

**Frozen contract.** Status OPEN. NOVELTY = OPEN.
Branch research/dispersive-horizon-channels.
Base e3e1c3f496e2fedf3bc6b5378935e330323c35f5.
The user authorized freezing and the first analytic attempt.

## Known and question

The [scalar contract](DISPERSIVE_HORIZON_LOCALIZED_EMISSION_GATE.md) at
26d0445, its [corrected report](../reports/2026-12-01--dispersive-horizon-localized-emission-scalar-amendment1.md)
and [sealed Opus review](../reports/reviews/2026-12-01-localized-emission-scalar-opus/informe_opus.md)
establish the scalar contrast, including positivity for each fixed nonzero
profile and the separate B′ half-line bound. The [local-defect contract](DISPERSIVE_HORIZON_DYNAMIC_DEFECT_GATE.md)
at aba4388 supplies a [one-step expansion](../reports/2026-12-01--localized-emission-dynamic-defect.md)
with an [independent PASS](../reports/reviews/2026-12-01-dynamic-defect-opus/informe_opus.md).
The question is whether the same intermediate reading distinguishes
the two preparation scales in the exact walk.

## Fixed protocol and verdict targets

Use the full tanh profile \(t_L(x)=3/8+\tanh(x/L)/16\) and exact
\(U_L=L_-W^2\) of the scalar contract. Alice chooses between vacuum and
the normalized lattice sample \(\psi_{L,\ell,f}\) of
\(f(x/\ell)u_+(t_L(x))\) with the same sitewise parallel-transport
polarization. Keep \(f\in C_c^\infty((-2,-1))\) fixed, nonzero and
independent of \(L\). A fixed modulation \(e^{-iq_0 x/\ell}\) may be
absorbed in \(f\). The frozen Fourier-tail condition in \(\ell|k|\)
and strict interior support apply to the preparation. The initial
admission bound does not give a propagation bound on momentum tails.

The two scales are \(\ell_1=L^{1/3}\) and \(\ell_2=L^{1/2}\).
Use \(I_L=[R_L,2R_L]\), \(R_L=L^{1/2}\), and
\[
 m_L=\left\lfloor (L/\kappa)\log(R_L/\ell_1)\right\rfloor,
 \qquad \kappa=1/2.
\]
\(P_L\) preserves both spin components at the integer sites in the
closed interval. It acts once, at \(m_L\), for both preparations.
Vacuum has zero click probability. The resulting contrast is
\(p_{\rm ex}(L,\ell,f)=\|P_L U_L^{m_L}\psi_{L,\ell,f}\|^2\).
Use \(p_{\rm sc}(L,\ell,f)=\int_{I_L}|F_{\ell,f}(x,m_L)|^2\,dx\)
with the normalized scalar solution of the frozen contract.

Fix \(f_*(z)\) proportional to \(\exp[-1/(1-16(z+3/2)^2)]\) on
\(|z+3/2|<1/4\) and zero elsewhere, with unit \(L^2\) norm.
The reviewed scalar positivity applies to this witness.
The targets are A, \(\liminf_L p_{\rm ex}(L,\ell_1,f_*)>0\), and
B, \(p_{\rm ex}(L,\ell_2,f)\to0\) for each fixed admissible \(f\),
including the same \(f_*\). A sufficient transfer criterion is
\(|p_{\rm ex}-p_{\rm sc}|=o(1)\) for these cases. Constants and thresholds
may depend on \(f\).

## First analytic attempt after authorization

1. **Construct the trajectory.** Start with sampled \(F_j u_+\).
   Derive any correction from the exact update and estimate its size.
   Require \(o(1)\) mismatch with the physical preparation initially
   and \(o(1)\) difference from the scalar readout at \(m_L\).
   The physical preparation is fixed.
   The [sampling proof](../reports/2026-12-01--localized-emission-sampling-and-detector-defect.md)
   gives squared norm \(1+O_f(w_j^{-1})\) and raw readout errors
   \(O_f(L^{-1/2})\) and \(O_f(L^{-2/3})\). Normalizing the raw initial
   sample gives precisely \(\psi_{L,\ell,f}\). Using that initial
   normalization as a constant factor at every step changes the
   readout by \(O_f(\ell^{-1})\). A single factor ensuring final norm
   at most one also gives initial mismatch and additional reading
   error \(O_f(\ell^{-1})\) for the uncorrected lift. Account separately
   for the effect of any correction.

2. **Estimate the defect.** Use \(r_j=\Phi_{j+1}-U_L\Phi_j\), the exact coin
   evaluation sites, and \(e^{+i\Omega_+}\). The reviewed uncorrected defect is
   \[
     r_{+,j}=\frac{B_c^2}{2D}F_j'''+\mathcal R_{+,j},\qquad
     r_{-,j}=B_cF_j''+B_cF_j'''-\theta_L'F_j+\mathcal R_{-,j},
   \]
   where \(D=8t_L-2\), \(B_c=8t_L\sin(2\theta_L)\) and
   \(\sum_{j<m_L}\|\mathcal R_{\pm,j}\|_{\ell^2}=o(1)\).
   Use \(w_j=\ell e^{\kappa j/L}\). The quadratic and cubic terms
   have one-step bounds \(O_f(w_j^{-2})\) and \(O_f(w_j^{-3})\),
   with accumulated bounds \(O_f(L\ell^{-2})\) and
   \(O_f(L\ell^{-3})\). The undifferentiated gradient has a
   one-step bound \(O_f(L^{-1})\) and direct sum \(O_f(\log L)\).
   Identify the dominant terms after the derived correction, accounting
   for its own one-step defect and spatially shifted coins.

3. **Bound the error at the detector.** It suffices to prove
   \[
     \left\|P_L\sum_{j<m_L} U_L^{m_L-1-j}r_j\right\|=o(1).
   \]
   The projected difference equals the propagated initial mismatch
   minus this sum. A global bound \(\sum_j\|r_j\|=o(1)\) suffices.
   If a global estimate does not decay, bound propagation to \(I_L\)
   at \(m_L\), accounting for reconversion from the complementary
   polarization. The sign of a local group velocity does not control
   reconversion. Bound dynamical momentum tails wherever a channel
   decomposition requires it.

The [Lean module](../formal/QcaFormal/LocalizedEmission.lean) certifies
two relevant inequalities. **exterior_mass_scale_half** assumes a
contractive restriction annihilating the initial state, the a.e. Fourier
multiplier and third-moment identities, \(L>0\), and
\(|s|\le(35/48)/\sqrt L\). The full scalar decay is proved analytically
in the reviewed report. **detector_error_of_defect** assumes a linear
isometry, an exact recursion, a contractive detector and final norms
at most one. It bounds the mass error by twice the initial mismatch
plus twice the sum of defect norms. The \(o(1)\) dynamical estimate
for this walk or its projected defect remains to be proved.

## Closure

- **PASS** if A and B hold under the fixed protocol. A proof of the
  sufficient transfer criterion qualifies. State the proved scope.
- **SCALAR_TRANSFER_REJECTED** if a nonvanishing probability mismatch
  is proved for a required case. Record separately whether the witness
  fails A, whether any other witness remains possible, and whether B
  holds. Failure of an approximate trajectory does not establish a
  mismatch of the exact and scalar probabilities.
- **OPEN_AFTER_INTERMEDIATE_READOUT_ANALYSIS** if the estimates do
  not decide the contrast. Give the strongest bound, the explicit
  surviving term, its accumulated scale and the missing projected
  inequality. A nondecaying upper bound cannot support rejection.

Abandon the proposed scalar transfer if a required probability
comparison fails at order one. Use analytic estimates in the first
attempt. A sweep in \(L\) does not decide the limiting verdict.

The contract ends at \(I_L,m_L\). Half-line transfer and its
superpolynomial rate, arrival at \([L,2L]\) and choosing \(n_L\)
from the arrival-time distribution remain separate questions.
(C3) is not a premise. NOVELTY = OPEN.
