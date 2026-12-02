# IR-corona — hard-cutoff linear interference: candidate refinement

Date: 2026-12-02. Author: ChatGPT (GPT-6.2), analytical discussion with the user.
Base: 0bc7b599c2c2a61d86f75ea9d155ea026834d41d on research/schur-stability-audit.
**Evidence: PRELIMINARY / author derivation; independent review pending. NOVELTY = OPEN.**
This is a post-discovery note, not a preregistered gate, independent review, promotion, or change of the canonical state. User authorized commit and push. No new numerical experiments, scripts, or model changes.

## 1. Prior results, overlap and question

Sources within this repository:
- [Authoritative flat manuscript](../papers/ir-corona/ir-corona.tex).
- [Canonical state, section 10.1](../state/CURRENT_STATE.md).
- [C1 leakage](2026-09-22--ir-projection-leakage-and-conditioning.md) and [C1 review](2026-09-22--c1-leakage-independent-review.md).
- [C2a oscillatory transfer](2026-09-22--c2a-oscillatory-transfer.md) and [C2a review](2026-09-22--c2a-independent-review.md).
- [C2b block decomposition](2026-09-22--c2b-block-decomposition-candidate.md), [C2b review](2026-09-22--c2b-independent-review.md).

The final repository check before committing found that C1 already gives, for all four original encoders,
\[
\|(I-P)a_N\|^2=D N^{-5/2}(1+O(N^{-1/2})),\qquad
D=\frac{1024\pi^2}{5}\Phi_0(1/4)^2>0,
\]
where \(a_N=(U_M-I)\phi_N\), \(P=1_{|p|\le N^{-1/2}}\).
The December rederivation of this formula is therefore **not new**. C2a and C2b already establish the algebraic block cancellation and the positive order-\(N^{-3}\) quadratic leader for sigma2/I. C2a also proves the bound \(O(N^{-7/2})\) for the linear interference. The earlier conversational description of leakage and cancellation as new was too broad.

**Only candidate refinement here:** obtain the explicit oscillatory boundary coefficient at order \(N^{-7/2}\) in the *linear* interference, show it is not identically zero, and improve the remainder to \(O(N^{-4})\). This is not a new order-\(N^{-3}\) block result. If the refinement is already in existing work or fails independent checking, do not claim a new result; retain C1/C2 unchanged.

## 2. Scope and definitions

Keep the original flat CJWW (5.15) protocol, \(M=\sigma_2\), \(M_B=I\), and integer \(N\to\infty\). Put \(b=1/4\), \(u=(1,1,1)\), \(\ell=|u|=\sqrt3\), \(d=u/\ell\), \(K=\sqrt N\), \(B=\Phi_0(b)>0\), \(\chi=e_\downarrow\). Use the manuscript's Fourier sign \(+ip\cdot x\) for the transform and the inverse with negative sign. Define
\[
a_N(x)=N^{-3/2}A(x/N),\qquad
A(Y)=(e^{i\pi f(Y)\sigma_2/2}-I)\Phi_0(Y)\chi,
\quad f(Y)=(1-16|Y|^2)_+^2 .
\]
The perturbation is local; \(i\sigma_2\chi=e_\uparrow\). Let \(r_N=S^N\phi_N\) denote the unrestricted free resource and \(r_N(y)=N^{-3/2}R_N(y/N)\). Set \(h(Y)=f(Y-u)\), \(w_N=hR_N\). The free resource stays in its original spectral band.

Define linear (signed, real) quantities
\[
J_>=2\Re\langle r_N,E S^N(I-P)a_N\rangle,\qquad
J_<=2\Re\langle r_N,E S^NP a_N\rangle .
\]
These are not the density-matrix PP and QQ blocks of C2b. In particular the full projected observable has a quadratic contribution of order \(N^{-3}\) which dominates the linear term.

**Candidate statement.**
\[
J_>=N^{-7/2}\mathcal F(\sqrt N)+O(N^{-4}),\quad
J_<=-N^{-7/2}\mathcal F(\sqrt N)+O(N^{-4}),
\quad \mathcal F\not\equiv0.
\]
There is no claim of a uniform positive lower bound on \(|\mathcal F(\sqrt N)|\).

## 3. Source, detector, and Poisson estimates

Use the continuous Fourier normalization \(\widehat A(q)=\int e^{iq\cdot Y}A(Y)dY\) and inverse measure \((2\pi)^{-3}d^3q\). In the radial variable \(r=|q|\), \(n=q/r\), the C1/C2a expansions give
\[
\widehat A(rn)=32\pi^2B\,r^{-4}\sum_{a=\pm1}e^{iabr}e_\uparrow+O(r^{-5}),
\]
\[
\widehat w_N(rn)=64\pi r^{-4}e^{irn\cdot u}
\sum_{b'=\pm1}e^{ib'br}R_N(u+b'bn)+O(r^{-5}).
\]
Here \(b'\) is a sign, distinct from the fixed radius \(b\). Both transforms are bounded by \(C(1+r)^{-4}\) globally. After extracting the displayed phases, the expansions may be continued through powers \(r^{-5},r^{-6}\) with remainder \(O(r^{-7})\), also in any fixed number of angular derivatives. For the source this follows by repeated integration by parts in its radial sine transform: it is smooth up to the sphere from within and vanishes quadratically there. The endpoint at zero gives no algebraic terms because the radial profile is smooth and even at zero. For the detector, use the exact finite sine/cosine expansion of \(\widehat f\), convoluted with the uniformly \(L^1\)-bounded transform of \(R_N\) supported in \(|q|\le1\); expand \(|rn-q|\) in \(1/r\) uniformly on that compact set. C2a also gives \(R_N-R_0=O(N^{-2})\) in each fixed \(C^m\) norm on the detector.

In the rescaled Brillouin cube \(\mathcal Q_N=[-\pi N,\pi N]^3\), define \(\mathscr A_N(q)=\sum_{m\in\mathbb Z^3}\widehat A(q+2\pi Nm)\) and similarly \(\mathscr W_N\). The exact exterior functional is
\[
J_>=2\Re\int_{\mathcal Q_N\cap\{|q|>K\}}
\mathscr W_N(q)^\dagger S(q/N)^N\mathscr A_N(q)\frac{d^3q}{(2\pi)^3}.
\]
The noncentral image sums are uniformly \(O(N^{-4})\) since \(\sum_{m\ne0}|m|^{-4}<\infty\) in dimension three. The two central-image errors integrate to \(O(N^{-4}K^{-1})=O(N^{-9/2})\); the image-image error is \(O(N^{-8}N^3)=O(N^{-5})\). Unitarity suffices for these estimates.

For provenance, the C1 leakage constant follows from the same source expansion with \(iM\chi\) in place of \(e_\uparrow\), the radial Parseval factor, and
\[
\int_K^\infty r^{-6}\cos^2(br)\,dr=\tfrac1{10}K^{-5}+O(K^{-6}).
\]
This only reproduces C1.

## 4. Angular and radial expansion

Insert a smooth radial cutoff \(\zeta(r/N)\) equal to one for sufficiently small \(r/N\), supported in a fixed small neighborhood of zero. It is a proof device, not a change to the contractual hard cutoff. The portion removed from the integral is \(O(N^{-5})\), by the two \(r^{-4}\) bounds and unitarity.

Write
\[
S(p)^N=\sum_{s=\pm1}e^{isN\omega(p)}P_s^{\rm phase}(p),
\quad
P_s^{\rm phase}(rn/N)\longrightarrow P_s^0(n)=\tfrac12(I-sH_W(n)).
\]
Here \(\omega(rn/N)=r/N+O((r/N)^3)\) and the projectors, as functions of \(r/N,n\), are smooth up to \(r/N=0\) on the sphere. The phases after multiplication of source and conjugated detector are
\[
r[-n\cdot u+(a-b')b+s\,\omega(tn)/t],\qquad t=r/N.
\]
At \(t=0\) their angular stationary points are \(n=-hd\) for \(h=\pm1\), nondegenerate. For small fixed \(t\), the implicit function theorem and compactness give exactly two smooth, nondegenerate stationary points, with displacement \(O(t^2)\); the remainder of the sphere is uniformly nonstationary. The stationary phase expansion on \(S^2\) is uniform for this compact parameter range and for the bounded smooth amplitudes above. At \(t=0\) the leading angular factor is \(2\pi h/(ir\ell)\). Retain the first two angular orders \(r^{-1},r^{-2}\) and bound the remainder by \(O(r^{-3})\). The leading radial phases \(\psi(r)=r\,\varphi(t)\) obey
\[
\varphi(0)=\beta_{hab's}=h\ell+(a-b')b+s,\quad
|\beta|\ge\ell-3/2>0,\quad
\varphi(t)=\beta+O(t^2).
\]
By reducing the fixed cutoff if necessary, \(|\psi'(r)|=|\varphi(t)+t\varphi'(t)|\) is bounded away from zero throughout its support; \(\psi''=O(N^{-1})\), and the derivatives of the smooth radial coefficients gain powers of \(N^{-1}\). At the lower endpoint \(K\), \(\psi(K)=\beta K+O(K^{-1})\).

The product of two leading profile terms and radial measure is \(r^{-6}\); angular stationary phase gives \(r^{-7}\). Integration by parts twice gives, for the leading smooth coefficient \(c(t)\) including the cutoff,
\[
\int_K^\infty r^{-7}c(r/N)e^{i\psi(r)}\,dr
=-\frac{K^{-7}c(K/N)e^{i\psi(K)}}{i\psi'(K)}+O(K^{-8}).
\]
Indeed the differentiated amplitude is bounded by \(C(r^{-8}+N^{-1}r^{-7})\), and a second differentiation and integration bounds the remaining integral and endpoint by \(O(K^{-8})\). The \(r^{-8}\) subleading radial terms gain one integration by parts, hence are \(O(K^{-8})\); \(r^{-9}\) and smaller radial terms are absolutely integrable with \(O(K^{-8})\). The product terms containing a profile remainder \(O(r^{-7})\) are already \(O(r^{-9})\) after radial measure, without any angular gain. These estimates explain why merely using the one-term angular formula with an absolute \(O(r^{-2})\) remainder would not isolate the coefficient.

Replacing the smooth coefficients at \(t=1/K\) by their limiting values costs \(O(K^{-8})\); the \(R_N\) replacement and image errors are also smaller. Combining the Fourier constants, angular and radial endpoint factors gives the following explicit candidate:
\[
\mathcal F(z)=\frac{1024\pi B}{\ell}
\Re\sum_{h,a,b',s=\pm1}
\frac{h}{\beta_{hab's}}\,
R_0(u+b'b(-hd))^\dagger P_s^0(-hd)e_\uparrow\,
e^{i\beta_{hab's}z}.
\]
The factor of two for the real interference and the \((2\pi)^{-3}\) measure are included. In particular \(J_>=K^{-7}\mathcal F(K)+O(K^{-8})\). The uniform stationary phase remainder and exact signs/constants in this formula are the main items for independent adversarial review.

## 5. Nonzero coefficient: both extreme signs must be included

The maximum frequency \(\beta_{\max}=\ell+3/2\) occurs only for \(h=a=s=+1,b'=-1\); the opposite frequency is uniquely the all-sign reversal. Because the expression takes a real part, both must be included when checking non-cancellation. In both terms \(h/\beta=1/\beta_{\max}\), the detector point is \(w_f=u+bd\), and the projector is \(P_+=(I+H_W(d))/2\). Their combined real contribution is proportional to
\[
2\Re[R_0(w_f)^\dagger P_+e_\uparrow]\cos(\beta_{\max}z).
\]
Using the free-tail formula of the manuscript and \(\rho_f=\ell+b<2\),
\[
\Re[R_0(w_f)^\dagger P_+e_\uparrow]
=\frac{c_r}{2\sqrt3}\,[\mathcal I_0(\rho_f)-\mathcal I_1(\rho_f)].
\]
For \(0\le k\le1\), \(j_0(\rho k)\ge1-(\rho k)^2/6\), \(0\le j_1(\rho k)\le\rho k/3\) for this range, and the elementary sine/cosine bounds yield
\[
\cos k\,j_0(\rho_f k)-\sin k\,j_1(\rho_f k)
\ge 1-\tfrac{11}{6}k^2.
\]
Consequently
\[
\mathcal I_0(\rho_f)-\mathcal I_1(\rho_f)
\ge4\pi\int_0^1k^2(1-k^2)^2(1-11k^2/6)dk
=\frac{16\pi}{135}>0.
\]
Thus the extreme cosine coefficient is nonzero if the above expansion is correct. A nonzero finite trigonometric polynomial has positive long-interval mean square (after grouping coincident frequencies). The mesh \(\sqrt{N+1}-\sqrt N\to0\) and bounded derivative then give \(\limsup_N|\mathcal F(\sqrt N)|>0\). No uniform lower bound follows.

## 6. Consequence and limits

The total linear term satisfies \(J_<+J_>=O(N^{-13/2}e^{-K_*N})\) by the manuscript's interference estimates (the quadratic *full local* term is \(O(N^8e^{-2K_*N})\)). Therefore the opposite linear leading term follows for \(J_<\). This refines, but does not replace, the previously reviewed C2a/C2b cancellation of larger quadratic block contributions of order \(N^{-3}\).

The source's exact spatial locality is lost by either sharp spectral projection separately; the projected components are not autonomous local transmission experiments. The result does not attribute the full exponential signal exclusively to either sector, does not demonstrate a violation of relativistic causality in nature, and does not change the flat IR-corona theorem. No new claim of originality for C1 or C2 is made.

**Status:** LINEAR_INTERFERENCE_REFINEMENT_CANDIDATE / INDEPENDENT_REVIEW_PENDING. The author discussion called it closed analytically, but it is recorded conservatively as preliminary, with an explicit coefficient and proof obligations for review. No promotion or canonical-state change. No external submission authorized by the commit request.
