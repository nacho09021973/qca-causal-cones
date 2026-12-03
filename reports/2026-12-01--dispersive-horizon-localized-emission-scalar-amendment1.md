# Localized horizon emission — scalar execution

Preregistration: 26d04458bec25f8cdc50f58446e83938612f9798.
Execution authorized by «AUTORIZO ejecucion».
Author verdict: **PASS (A and B); B′ proved**. Evidence: independently
reviewed, one round. NOVELTY = OPEN.

Amendment 1 applies the editorial repairs in the
[sealed Opus review](reviews/2026-12-01-localized-emission-scalar-opus/informe_opus.md).
The [reviewed candidate](2026-12-01--dispersive-horizon-localized-emission-scalar.md)
is preserved. The audit treats κ and γ as frozen parameters.

The calculation uses the scalar stage of the
[frozen contract](../theory/DISPERSIVE_HORIZON_LOCALIZED_EMISSION_GATE.md).
In its §3 the two instances of “au” preceded by a tab denote the already
defined time \(\tau=n/L\). Operator order is specified by the identity
below.

## Exact evolution and common readout

In \(z=x/\ell_j\), write \(F=f/\|f\|_2\), \(q=i\partial_z\),
\(A=\kappa\{z,q\}/2\) and \(h_j=A+\gamma\lambda_jq^3\).
With the reconstruction phase \(e^{-ipz}\), \(q\) has Fourier symbol \(p\),
and \(iA=-\kappa(z\partial_z+1/2)\). Thus
\[
(D_\tau F)(z)=e^{-\kappa\tau/2}F(e^{-\kappa\tau}z),
\qquad D_\tau^{-1}qD_\tau=e^{-\kappa\tau}q.
\]
Writing the evolved state as \(D_\tau V(\tau)F\), differentiation gives
\(V'=i\gamma\lambda_j e^{-3\kappa\tau}q^3 V\), \(V(0)=1\). Hence
\[
 e^{i\tau h_j}=D_\tau e^{is_j(\tau)q^3},
 \qquad s_j(\tau)=\frac{\gamma\lambda_j}{3\kappa}
                         (1-e^{-3\kappa\tau}).
\]
The product obeys the group law since
\(s_j(\tau+\sigma)=s_j(\sigma)+e^{-3\kappa\sigma}s_j(\tau)\).
It defines a strongly continuous unitary group on \(L^2\) and its
derivative on Schwartz data equals \(ih_j\). Dilation and the cubic Fourier multiplier preserve Schwartz space.
By Nelson's invariant-core theorem, this dense invariant space is a
core for the generator, so the self-adjoint operator defining the group
is the closure of the displayed differential operator on Schwartz space.
As a sign check, direct
Fourier transformation gives
\(\partial_\tau\widehat u=\kappa(p\partial_p+1/2)\widehat u
+i\gamma\lambda_j p^3\widehat u\).
Its characteristic solution has incoming momentum \(e^{\kappa\tau}p\)
and phase \(+\gamma\lambda_j(e^{3\kappa\tau}-1)p^3/(3\kappa)\),
which agrees with the product. For all \(\tau\ge0\),
\(0\le s_j(\tau)\le\gamma\lambda_j/(3\kappa)\).

At \(\tau_L=m_L/L\), put \(a_{L,j}=R_L/(\ell_j e^{\kappa\tau_L})\).
The window mass is
\[
 M_{L,j}=\|\mathbf1_{[a_{L,j},2a_{L,j}]}
 e^{is_j(\tau_L)q^3}F\|_2^2.
\]
The unitary dilations include both Jacobian factors, from \(x\) to \(z\)
and from \(z\) to the moving coordinate. The floor in \(m_L\) contributes
\(O(L^{-1})\) to \(\tau_L\). Thus \(\tau_L\to\infty\),
\(a_{L,1}\to1\), and \(a_{L,2}=L^{-1/6}e^{O(L^{-1})}\).

## A — positive detection mass at the first scale

Here \(s_1(\tau_L)\to s_*=\gamma/(3\kappa)=35/48\).
Dominated convergence of the Fourier multipliers gives strong convergence
on \(L^2\). The interval projections also converge strongly by dominated
convergence in position. Therefore
\[
 M_{L,1}\longrightarrow
 \|\mathbf1_{[1,2]} e^{is_*q^3}F\|_2^2 .
\]
For \(s>0\) the cubic multiplier has convolution kernel
\[
 K_s(d)=\frac1{2\pi}\int_{\mathbb R}e^{i(sp^3-dp)}\,dp
 = (3s)^{-1/3}\operatorname{Ai}\!\left(-d/(3s)^{1/3}\right)
\]
in the oscillatory sense, by [DLMF 9.5.1](https://dlmf.nist.gov/9.5.E1).
It is real analytic and not identically zero, the latter also following
from its Fourier multiplier of unit modulus. Thus there is \(d_*\in(2,4)\)
with \(K_{s_*}(d_*)\ne0\). Choose \(z_*\in(1,2)\) and \(y_*\in(-2,-1)\)
with \(z_*-y_*=d_*\). There are open intervals \(J\ni z_*\) and \(Y\ni y_*\)
inside those windows on whose product \(K_{s_*}(z-y)\) has fixed sign and
modulus at least \(c>0\). Choose any fixed nonnegative nonzero smooth bump
supported in \(Y\). The limit is bounded below by
\(|J|c^2(\int_Y F(y)\,dy)^2>0\). This supplies a witness class.

### Stronger conclusion for each fixed profile

For every admissible nonzero \(f\), the function
\[
 G(w)=\int_{-2}^{-1} K_{s_*}(w-y)F(y)\,dy,\qquad w\in\mathbb C,
\]
is entire. For \(w\) in a compact set, the arguments \(w-y\) stay in a
compact set as \(y\) ranges over the support of \(F\). The entire Airy
kernel and its derivatives are bounded there, so differentiation under the
integral is justified by \(|F|\in L^1\). On the real line this is the
continuous representative of \(e^{is_*q^3}F=e^{s_*\partial_z^3}F\), since
\((i\partial_z)^3=-i\partial_z^3\).

If the limiting window mass were zero, \(G\) would vanish almost
everywhere on \([1,2]\), hence everywhere on that interval by continuity.
The identity theorem would give \(G=0\) on the real line, contradicting
\(\|e^{is_*q^3}F\|_2=1\). Thus the limit is strictly positive for every
fixed nonzero profile in the frozen class. This strengthens the author
result for A, whose frozen criterion was existence.

The positive limit does not give a common lower bound across profiles.
The kernel restricted to \([1,2]\times[-2,-1]\) is square integrable, so
the restricted evolution is compact. A sequence of unit bumps with
a fixed smooth envelope and modulation frequencies tending to infinity
is weakly null in \(L^2([-2,-1])\) by the Riemann–Lebesgue lemma.
Each modulation is fixed in \(L\) for the corresponding profile. The
limiting window masses for that sequence therefore tend to zero.
Thus \(\inf_f\lim_{L\to\infty}M_{L,1}(f)=0\), over the admissible
normalized profiles. Pointwise positivity rules out attainment of the
infimum and a positive lower bound uniform in \(f\).


## B and B′ — suppression at the second scale

The positive half-line is invariant under the change to the moving
coordinate, and \(F\) vanishes there. For \(\lambda_2=L^{-1/2}\), Plancherel
and \(|e^{is p^3}-1|\le |s||p|^3\) give
\[
 0\le M_{L,2}\le\|\mathbf1_{(0,\infty)}
     e^{is_2(\tau_L)q^3}F\|_2^2
 \le \frac{(35/48)^2}{L}\,\|q^3F\|_2^2.
\]
The bound integrates over all momenta, including the tails. In fact for
each integer \(N\ge1\) every term of the degree-\((N-1)\) Taylor polynomial
in \(isq^3\) is a derivative supported inside the initial interval.
The integral Taylor remainder for the real Fourier phase gives the
stronger half-line bound
\((35/48)^{2N}L^{-N}\|q^{3N}F\|_2^2/(N!)^2\).
Both bounds hold uniformly in nonnegative scalar time. B′ gives B
at the common readout.

## Sampled preparation and scope

For the lattice preparation of the charter, the two eigenvalues
of \(V(t)\) are separated on the compact profile range, so the chosen
sitewise polarization is smooth with bounded derivatives there.
The interpolated product \(f(x/\ell_j)u_+(t_L(x))\) has derivatives of
order \(M\) bounded by \(C_{M,f}\ell_j^{-M}\) because \(\ell_j\le L\).
Iterating the fundamental theorem of calculus writes each \(M\)-th
lattice difference as the integral of that derivative over a unit
\(M\)-cube. Its support has \(O(\ell_j+M)\) sites. The normalization
\(N_{L,f}\sim\ell_j^{1/2}\|f\|_2\) follows from the Riemann sum. Thus the
normalized difference has \(\ell^2\) norm \(O_{M,f}(\ell_j^{-M})\).
Plancherel and \(|e^{-ik}-1|\ge2|k|/\pi\) give the frozen
\(C_{M,f}(1+K)^{-2M}\) bound for \(K\ge1\), including sampling and the
allowed fixed modulation. The scalar tail bound follows directly
from the same Fourier moment argument for \(F\). This verifies admission
of the initial preparation. The propagation of its momentum tails
under \(U_L\) still requires a dynamical bound.

This proves the contrast for normalizable scalar wave packets with the
frozen readout and establishes the additional exterior-mass control.
The result justifies proposing the separate discrete phase. The discrete phase still requires matching the preparation to the scalar
linear-velocity and cubic model through \(m_L\), controlling the other
channels and the momentum tails under \(U_L\), and transporting the
emergent packet to \([L,2L]\). The channel control includes the incoming
infrared branch and the \(k=\pi/2\) Floquet degeneracy with possible
species doubling flagged in §5 of the three-step transfer report.
The common instant \(n_L\) must be declared after estimating arrival
time and its spread and before evaluating \(p_L(f)\).
Stationary transmission \(\mathcal T_L\) remains OPEN and is unused
in this calculation. Both \(p_L(f)\) and (C3) remain open.
