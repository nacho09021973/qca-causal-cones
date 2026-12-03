# Exact intermediate readout for localized horizon emission

Preregistration: e2d903b87b24d68e8e9ed742b30fc2fad9626682.
Author verdict: **PASS for A and B**, preliminary pending independent
review. NOVELTY = OPEN.

We use the full tanh walk, the physical preparation, and the common
\((I_L,m_L)\) of the [frozen contract](../theory/DISPERSIVE_HORIZON_INTERMEDIATE_READOUT_GATE.md).
We prove a global summable defect for a corrected approximate trajectory.
The corrections are proof devices; Alice starts in the frozen state.

## 1. Data and norm conventions

Write \(F_j=F(j,\cdot)\) for the normalized scalar solution and
\(w_j=\ell e^{\kappa j/L}\).
Let \(u_\pm(x)=C(\theta_L(x))e_\pm\), \(D=8t_L-2\),
\(v=D-1\), \(v_-=-1-D\), \(B_c=8t_L\sin(2\theta_L)\), and
\(\alpha=B_c/(2D)\). A constant phase of the frame can be chosen to
match Alice's preparation. All these coefficients and the inverse of
\(v_-\) are uniformly bounded. Each spatial derivative of order \(p\)
of a profile coefficient is \(O(L^{-p})\).

Below \(\|\cdot\|_{\rm lat}\) means
the norm of sampled values, and \(\|\cdot\|_p\) denotes a continuum
norm. We use the [sampling note](2026-12-01--localized-emission-sampling-and-detector-defect.md)
also on translated lattices:
\[
 \|g\|_{\rm lat}^2\le\|g\|_2^2+2\|g\|_2\|g'\|_2 .
\]
This handles integral Taylor remainders with bounded shifts. From the
scalar factorization, the rescaled envelopes form a bounded family
in Schwartz space, uniformly in nonnegative scalar time at both
scales. Thus the usual weighted derivative estimates hold, with
weights measured in units of \(w_s=\ell e^{\kappa s/L}\) also at
continuous time \(s\). In particular
\[
 \|\partial_x^q F(s)\|_2\le C_{q,f}w_s^{-q},\qquad
 \|(1+|x|/w_s)^p\partial_x^q F(s)\|_1
 \le C_{p,q,f} w_s^{1/2-q}.
\]
The bounds follow by changing coordinates and differentiating the
cubic Fourier multiplier, whose effective time lies in a fixed
compact interval. On \(0\le s\le m_L+1\),
\(\ell\le w_s\le W\) with \(W=C L^{2/3}\).
For \(q>0\), \(\sum_{j<m_L}w_j^{-q}=O(L\ell^{-q})\); for \(q>0\)
also \(\sum_{j<m_L}w_j^{q}=O(L W^q)\).

## 2. First correction, from the frozen symbol

The [reviewed local defect](2026-12-01--localized-emission-dynamic-defect.md)
of \(u_+F_j\) has, up to \(o(1)\) in summed lattice norm, components
\[
 r_{+,j}^{(0)}=(B_c^2/2D) F_j''',\qquad
 r_{-,j}^{(0)}=B_c F_j''+B_c F_j'''-\theta_L' F_j .
\]
In the local frame \(U_{-+}(k)=B_c k^2-iB_c k^3+O(k^4)\) and
\(\lambda_+(k)-U_{--}(k)=2iDk+2Dk^2+O(k^3)\).
Hence the lower component of the eigenvector with upper component
one is \(-i\alpha k+O(k^3)\); the quadratic term vanishes.
With \(k=i\partial_x\) this gives the first correction \(u_-\alpha F_j'\).

To check its effect directly, use the frozen coefficients on the
corrected input and then restore the spatial variation. The leading
variation errors on this input are bounded by \(C_fL^{-1}w_j^{-1}\):
every shifted change in the smooth frame or coefficients is \(O(L^{-1})\),
and the correction already has one envelope derivative. At frozen
coefficients the minus-to-plus coefficient in front of \(\partial_x^2\)
is \(B_c\). This follows from the real antisymmetric \(k^2\) entry of
the frozen symbol in the reviewed expansion. The minus-to-minus
coefficients through quadratic order are \(1,-v_-,v_-^2/2\);
the diagonal quadratic coefficient follows from the square of the
first-order velocity matrix. Higher terms here have at least four
envelope derivatives. Consequently the change in the defect from this
correction is
\[
 \Delta r_{+,j}=-B_c\alpha F_j''',\qquad
 \Delta r_{-,j}=\alpha(F_{j+1}'-F_j')+
          v_-\alpha F_j''-(v_-^2/2)\alpha F_j'''
\]
up to a summed \(o(1)\). Substituting
\(F_{j+1}'-F_j'=-v F_j''+(v^2/2)F_j'''+\text{summable remainder}\)
is legitimate in the summed norm. Indeed the scalar generator
\(-(\kappa x/L)\partial_x-\kappa/(2L)+\gamma_h\partial_x^3\)
and a time integral give
\(\|F_{j+1}'-F_j'\|_{\rm lat}\le C_f(L^{-1}w_j^{-1}+w_j^{-4})\).
The two inserted terms are individually summable since
\(|v(x)|\le C |x|/L\), yielding bounds \(C_f L^{-1}w_j^{-1}\)
and \(C_f L^{-2}w_j^{-1}\). The statement also follows from
the frozen comparison with the eigenvector ratio above.

The two derivative coefficients in the minus correction are now
\((v_--v)\alpha=-B_c\) and
\((v^2-v_-^2)\alpha/2=-B_c\), and \(B_c\alpha=B_c^2/(2D)\).
Thus the only remaining term with a potentially nonvanishing direct
sum is \(-u_-\theta_L' F_j\). Orders discarded here sum to \(o(1)\):
in particular \(w_j^{-4}\) sums to \(O_f(L\ell^{-4})\), and
\(L^{-1}w_j^{-1}\) to \(O_f(\ell^{-1})\).

## 3. Second correction, for the undifferentiated gradient

Set \(M=L^{5/6}\). Fix a real smooth compactly supported bump \(\rho\)
with integral one, \(\rho_M(x)=M^{-1}\rho(x/M)\), and define
\[
 h_s(x)=\frac{\theta_L'(x)}{v_-(x)}F(s,x),\qquad
 a_s=\int h_s(x)\,dx,\qquad
 H_s(x)=\int_{-\infty}^x(h_s(y)-a_s\rho_M(y))\,dy .
\]
The sign is fixed by the exact linear term \(-v_-\partial_x\) in
the minus update: the correction \(u_- H_j\) contributes \(+v_- H_j'\)
to its defect. Subtraction of the mean gives an \(L^2\) primitive,
and the missed source is a broad, small-norm bump.

Here are bounds for this construction, uniform through the readout.
Let \(S_M(x)=\int_{-\infty}^x\rho_M\). The representation
\(H_s(x)=\int h_s(y)(\mathbf1_{x\ge y}-S_M(x))\,dy\) and
\(\|\mathbf1_{x\ge y}-S_M(x)\|_2\le C\sqrt{M+|y|}\)
give, by Minkowski and the weighted envelope bound,
\[
 |a_s|\le C_f L^{-1}\sqrt{w_s},\qquad
 \|H_s\|_2\le C_f L^{-1}\sqrt{M w_s}.
\]
We used \(W\le M\) for large \(L\). From \(H_s'=h_s-a_s\rho_M\),
for \(1\le q\le3\),
\[
 \|H_s^{(q)}\|_2\le C_f L^{-1}
       (w_s^{1-q}+\sqrt{w_s}\,M^{1/2-q}).
\]
The same bounds with adjusted constants hold on the lattice for
\(q\le2\) by the sampling inequality. In particular
\(\|H_s\|_{\rm lat}=O_f(L^{-1}\sqrt{MW})=O_f(L^{-1/4})\).

The scalar equation gives
\[
 \|(1+|x|/w_s)^p\partial_s F(s)\|_1
 \le C_{p,f}\sqrt{w_s}(L^{-1}+w_s^{-3}),\qquad
 \|\partial_s F(s)\|_2\le C_f(L^{-1}+w_s^{-3}).
\]
Applying the primitive argument and the one-derivative sampling
estimate to \(\partial_s H_s\) proves
\(\|\partial_s H_s\|_{\rm lat}\le
 C_f L^{-1}\sqrt{Mw_s}(L^{-1}+w_s^{-3})\).
Integration over unit intervals and the geometric sums then give
\[
 \sum_{j<m_L}\|H_{j+1}-H_j\|_{\rm lat}
 \le C_f\left(\frac{\sqrt{MW}}{L}+\sqrt M\,\ell^{-5/2}\right)=o(1).
\]

To check the spatial update, apply the exact finite route sum to
\(u_-H_j\), retaining frozen terms through first order.
The frozen zeroth-order operator is the identity and the first-order
velocity is diagonal in this frame, so the retained update is
\(u_-(H_j-v_-H'_j)\).
The error in the full two-component lattice norm is at most
\[
 C\sup_{|d|\le7}\|H_j''(\cdot+d)\|_{\rm lat}
 + C L^{-1}\sup_{|d|\le7}\|H_j(\cdot+d)\|_{\rm lat}.
\]
The first term is the integral Taylor remainder of the sampled
envelope. The second follows by telescoping the exact coin and spinor
products against the frozen products, with each factor difference
\(O(L^{-1})\). Thus this estimate includes the mixing generated by
the correction, in either component. The bounds above also hold
uniformly on shifted lattices. The sum of the first term is
\(O_f(\ell^{-1}+\sqrt W M^{-3/2})\); the second sums to
\(O_f(L^{-1}\sqrt{MW})\). Both vanish.

Combining time and space, the new defect is \(u_- v_-H'_j\) up to
summable errors. Its first part is \(\theta_L' F_j u_-\), cancelling
the undifferentiated gradient; its remainder is
\(-u_-v_-a_j\rho_M\). This final source has lattice norm
\(O_f(L^{-1}\sqrt{w_j/M})\), with sum \(O_f(\sqrt{W/M})=O_f(L^{-1/12})\).
This is control in the whole state norm and includes whatever later
reconversion or passage to \(I_L\) occurs under the exact walk.

## 4. Endpoints and the verdict

Take the approximate state
\[
 \Phi_j=u_+F_j+u_-(\alpha F_j'+H_j)
\]
sampled on the lattice. The added norm is
\(O_f(w_j^{-1}+L^{-1}\sqrt{M w_j})=o(1)\) uniformly up to the readout.
Initially the raw sample of \(u_+F_0\) differs from its normalized
physical version by \(O_f(\ell^{-1})\).
Thus the initial mismatch after both corrections is \(o(1)\).
At \(m_L\), both spin components are measured and the two local
polarizations are orthogonal. The correction changes the window
mass by at most
\(O_f((w_{m_L}^{-1}+L^{-1}\sqrt{M w_{m_L}})^2)=o(1)\).
The raw sample reproduces the scalar mass by the existing sampling
bound. No time-dependent rescaling is used.

Sections 2–3 give \(\sum_{j<m_L}\|r_j\|_{\rm lat}=o(1)\) at both scales.
Unitarity and the discrete Duhamel identity then give
\(\|U_L^{m_L}\psi_{L,\ell,f}-\Phi_{m_L}\|_{\rm lat}=o(1)\).
The corrected trajectory norms are bounded, so the corresponding
difference of window probabilities is \(o(1)\).
This argument uses the norm inequality behind the Lean bridge;
the trajectory-specific estimates and the endpoint comparison are
analytic, rather than a Lean instantiation of that theorem.

- **A — PASS.** At \(\ell_1\) the exact probability for the frozen
  witness \(f_*\) converges to the strictly positive scalar limit.
  The same proof gives convergence to the scalar limit for each
  fixed admissible profile.
- **B — PASS.** At \(\ell_2\) the exact probability in the same
  \(I_L\) at the same \(m_L\) tends to zero for each fixed admissible
  profile, in particular \(f_*\).

This report decides the frozen intermediate readout at author level.
The macroscopic detector, a superpolynomial rate for the exact walk,
and (C3) are outside this result.
