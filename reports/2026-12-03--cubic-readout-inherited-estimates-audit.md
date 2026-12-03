# Reconstruction of estimates inherited by the cubic readout proof

Base 6d4eed0438c85b275774ba7089511a324b159600. Contract 9d08b76.
Scope: the repaired transfer in 579c4e6, including the inherited
A/B estimates identified in the Grok re-review. This is a local
Codex analytic check. The promotion would stop if any required
uncancelled defect failed to be summable and lacked detector control.

## Route expansion and the zeroth-order bound

In the exact six-shift word the coin weights are
\((-2,1,1,-2,1,1)\). The cumulative weights \(s_a\) therefore run
through \((-2,-1,0)\) twice. A route has source \(x+d_0\),
where \(d_6=1\) and \(d_{a-1}=d_a-\sigma_a\) for conditional
shift \(\sigma_a\in\{-1,1\}\). Its matrix is the ordered product
of the six projected rotations with angles
\(b_a\theta_L(x+d_{a-1})\). Freezing at \(x\) changes each factor
by \(O(L^{-1})\), since \(|d_a|\le7\) and
\(\|\theta'_L\|_\infty=O(L^{-1})\). Projectors and rotations
are contractions, so telescoping costs at most six such differences
per route. The sum of the frozen route matrices is \(I\) because
the projectors sum to \(I\) at each stage and the coin weights sum
to zero.

Subtract \(g(x)\) by inserting it in each frozen route. The
coefficient errors cost \(CL^{-1}\|g\|_{\rm lat}\) by integer
shift invariance. The envelope errors cost
\(C\sup_{|d|\le7}\|g'(\cdot+d)\|_{\rm lat}\) by integrating along
the source displacement. This gives the claimed bound for
\(U_L-I\) on a spinor and in particular on \(\hat Z u_+ F'''\).

For the retained gradient term, inserting the first-order shift
\(-Z\partial_x\) at stage \(a\) differentiates
\(C((s_a+1)\theta_L)e_+ F\), including the polarized input.
In the local frame the gradient multiplier contributed by the
six insertions on \(F\) is
\(\theta_L'\sum_a(s_a+1)(\sin(2(s_a+1)\theta_L),
\cos(2(s_a+1)\theta_L))^\top\). The summed entries are
\(4\theta_L'\sin(2\theta_L)\) and zero. The final global translation
adds \(\theta_L'e_-\). Thus the update coefficients are
\(-v'/2\) and \(\theta_L'\), as required.

In the frozen local frame the three axes of \(W\) in product order
have angles \(-\theta,0,\theta\). Their sum and triple product
are diagonal. The lower off-diagonal entry comes from the
two-axis terms and is \((2\sin 2\theta+\sin 4\theta)\cos k\sin^2 k\).
The trace of \(W\) is even and is 2 at zero. Cayley–Hamilton and
the global phase then give \(U_{-+}=B k^2-i B k^3+O(k^4)\),
where \(B=8t\sin(2\theta)\). The frozen off-diagonal product is
\(-B^2 k^4+O(k^5)\) and the eigenvalue gap is \(2iDk+O(k^2)\).
Consequently the positive eigenphase comparison contributes
\(B^2 F'''/(2D)\) to the target-minus-update defect.
The diagonal quadratic terms follow from unitarity and the
real rotation symmetry \(U(-k)=\overline{U(k)}\) with the
frozen product expansion. Mixed Taylor terms other than the
retained gradient have at least \(L^{-2}\) or \(L^{-1}w^{-1}\)
in their lattice norm, hence sum to \(o(1)\). Pure spatial
remainders of order four sum to \(O(L\ell^{-4})\).

## Summability of the corrections

Write \(w=\ell e^{\kappa j/L}\), \(W=\sup_j w_j=O(\sqrt L)\)
for the cubic protocol, \(M=L^{5/6}\), and use
\(\sum_j w_j^{-p}=O(L\ell^{-p})\),
\(\sum_j w_j^p=O(LW^p)\) for \(p>0\). These follow by summing
the geometric progression. Compact rescaled cubic time
bounds every weighted Schwartz seminorm in the units of \(w\).
Translated sampling preserves the corresponding spatial bounds
by using one extra derivative.

For the first correction \(\alpha=B/(2D)\), \(v=D-1\) and
\(v_-=-D-1\). Its upper cubic term is \(-B\alpha F'''\).
Inserting \(-vF''+v^2F'''/2\) in its time difference costs
only a summable error. Both inserted terms are summable using
\(|v|\le C|x|/L\), while the actual time difference on \(F'\)
is \(O(L^{-1}w^{-1}+w^{-4})\) by integrating the scalar
generator. The lower coefficients including the frozen spatial
update are \((v_--v)\alpha=-B\) and
\((v^2-v_-^2)\alpha/2=-B\). These cancel the original lower
quadratic and cubic terms. The shifts of \(\alpha u_-\) contribute
\(O(L^{-1}w^{-1})\), and the spatial truncation \(O(w^{-4})\).
Their sums are \(O(\ell^{-1}+L\ell^{-4})\).

For the primitive, set \(h=bF\), \(b=\theta_L'/v_-\),
\(a=\int h\), and \(H'=h-a\rho_M\), with the primitive based at
\(-\infty\). The \(p\)-th derivative of \(b\) is \(O(L^{-1-p})\)
and \(\|\rho_M^{(p)}\|_2=O(M^{-1/2-p})\). The product rule
and \(\|F\|_1=O(\sqrt w)\) give
\[
 |a|\le CL^{-1}\sqrt w,\qquad
 \|H^{(q)}\|_2\le CL^{-1}(w^{1-q}+\sqrt w\,M^{1/2-q}),
 \quad 1\le q\le 3.
\]
Minkowski applied to the kernel
\(\mathbf1_{x\ge y}-\int_{-\infty}^x\rho_M\), whose norm is
\(O(\sqrt{M+|y|})\), gives \(\|H\|_2=O(L^{-1}\sqrt{Mw})\).
The weighted \(L^1\) norm of \(\partial_s F\) gains a factor
\(L^{-1}+w^{-3}\) by the scalar equation. The same primitive
argument and sampling thus give
\(\|\partial_s H\|_{\rm lat}\le CL^{-1}\sqrt{Mw}(L^{-1}+w^{-3})\).
The spatial Taylor error on \(u_- H\) is bounded by the shifted
sampled second derivative of \(H\), plus \(CL^{-1}\) times its
sampled norm from freezing coins and polarization. The \(q=3\)
bound above supplies the sampling derivative for \(H''\).

The retained lower defect \(v_- H'\) cancels
\(-\theta_L'F\), leaving the broad bump \(-v_-a\rho_M\).
The sums of the time variation, spatial remainder and bump
are respectively bounded by
\[
 C(L^{-1}\sqrt{MW}+\sqrt M\,\ell^{-5/2}),\quad
 C(\ell^{-1}+\sqrt W M^{-3/2}+L^{-1}\sqrt{MW}),\quad
 C\sqrt{W/M}.
\]
All tend to zero. These estimates also vanish with the larger
\(W=O(L^{2/3})\) used in the original A/B proof. The added
convolution estimate on \(H'''\) uses the fourth derivative
checked in both reviews. The global norm bound consequently
covers the exact two-component state and the fixed detector.

## Positivity and disposition

For \(s=35/48>0\), the cubic kernel with phase
\(sp^3-dp\) extends to an entire function of \(d\).
Indeed the Fourier integral for real \(d\) can be shifted
to \(p+i b\) with \(b>0\). On the vertical sides at \(\pm R\)
the cubic exponential gives the factor \(e^{-3sR^2 y}\) for
\(0\le y\le b\), so the side integrals vanish as \(R\to\infty\).
On the shifted line the Gaussian dominates the linear growth for
complex \(d\) in compact sets. Convolution against the compactly
supported witness gives an entire evolved envelope. A zero
window mass would make it identically zero by continuity and the
identity theorem, contradicting preservation of its nonzero
\(L^2\) norm by the unitary Fourier multiplier.

The inherited estimates support the repaired P0 and P2 proof
at the frozen widths, readout times and witness. This check does
not extend the conclusion to other scales or to a universal
cubic reduction.
