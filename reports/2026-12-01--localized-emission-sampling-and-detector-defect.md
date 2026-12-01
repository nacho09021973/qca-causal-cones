# Sampling the scalar readout and projecting the discrete defect

Analytic companion to [the corrected scalar execution](2026-12-01--dispersive-horizon-localized-emission-scalar-amendment1.md).
The sampling estimate below is a separate author result. It uses the scalar
propagator of the frozen contract \(\mathtt{26d0445}\).

## Uniform sampling estimate

Let \(f\) be a fixed normalized profile and write the scalar state
\(F_n(x)=w_n^{-1/2}g_n(x/w_n)\), where
\(w_n=\ell e^{\kappa n/L}\) and \(g_n=e^{s_n\partial_z^3}f\).
The unit-modulus cubic multiplier commutes with the spatial derivative.
Plancherel gives \(\|g_n\|_2=1\) and \(\|g'_n\|_2=\|f'\|_2\).
Consequently \(\rho_n=|F_n|^2\) obeys
\[
 \|\rho_n'\|_1\le 2\|f'\|_2/w_n,\qquad
 \|\rho_n\|_\infty\le 2\|f'\|_2/w_n .
\]
For the second inequality, integrate the density derivative from
\(-\infty\), where the Schwartz density tends to zero.

For every integer \(j\), the fundamental theorem of calculus gives
\[
 \left|\rho_n(j)-\int_j^{j+1}\rho_n(x)\,dx\right|
 \le\int_j^{j+1}|\rho_n'(x)|\,dx .
\]
For an interval \(I\), the union of the cells \([j,j+1)\) with
\(j\in I\cap\mathbb Z\) differs from \(I\) by a set of length at most two,
including when \(I\) contains no integer. Hence the error in the mass
is bounded by \(\|\rho_n'\|_1+2\|\rho_n\|_\infty\), uniformly in \(I\) and
\(n\ge0\). On the whole line the endpoint term is zero. Sitewise
multiplication by the unit spinor \(u_+(t_L(j))\) preserves the sampled
density exactly.

At the common readout \(m_L\), the floor changes \(w_{m_L}\) by a relative
factor \(1+O(L^{-1})\). The widths are \(L^{1/2}(1+O(L^{-1}))\) and
\(L^{2/3}(1+O(L^{-1}))\), respectively. Thus the raw sampled readout errors
are \(O_f(L^{-1/2})\) and \(O_f(L^{-2/3})\). The total sampled norm squared
is \(1+O_f(w_n^{-1})\). In particular the norm at \(n=0\) is
\(1+O_f(\ell^{-1})\); dividing by that norm gives precisely the
normalized initial state in the frozen contract.

If using the [Lean detector estimate](../formal/QcaFormal/LocalizedEmission.lean)
with approximate states of norm at most one, divide the raw trajectory
by a single factor \(1+C_f/\ell\) large enough for every \(n\), since
\(w_n\ge\ell\). Its initial mismatch with the normalized preparation is
\(O_f(\ell^{-1})\) and the raw one-step defects are simply scaled by that
same constant inverse. The measured mass after this rescaling has an
additional \(O_f(\ell^{-1})\) error relative to the scalar mass. The
faster rates above are for the raw samples. Both choices give an
\(o(1)\) readout error.

## The remaining dynamical quantity

Let \(\Phi_j\) be the chosen sampled approximate trajectory, let \(\psi_0\)
be the normalized lattice preparation and write
\(r_j=\Phi_{j+1}-U_L\Phi_j\). Iterating the difference equation gives exactly
\[
 P_{I_L}(U_L^{m_L}\psi_0-\Phi_{m_L})
 =P_{I_L}U_L^{m_L}(\psi_0-\Phi_0)
  -P_{I_L}\sum_{j=0}^{m_L-1}U_L^{m_L-1-j}r_j .
\]
The initial term is \(o(1)\) by contractivity and the initial normalization
estimate. If \(\|\Phi_{m_L}\|\le1\), the difference of the two measured masses
is at most twice the norm of the displayed projected difference by the
reverse triangle inequality; the same argument gives a factor \(2+o(1)\)
for raw samples. Together with the sampling bound, it suffices to show
\[
 \left\|P_{I_L}\sum_{j=0}^{m_L-1}U_L^{m_L-1-j}r_j\right\|=o(1)
\]
for each fixed profile and each of the two emitter scales. A global bound
on the sum of defect norms is sufficient. Failure of that bound to decay
leaves the projected estimate open. In particular any error in the other
branch must be estimated after propagation to the detector before
attributing it to the measured contrast.

This closes the scalar sampling obligation, including at the common
logarithmic readout time. The projected dynamical estimate for the exact
walk remains open, as do the exact-walk half-line control and arrival at
the macroscopic detector.
