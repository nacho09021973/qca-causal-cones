# Independent review of the first surviving horizon term of V₀

Local OpenAI Codex review (author family Claude). Candidate:
05c5c32be2ac6610722f018f2fa85a4dddd6ab59. Contract b3202f5.
Reviewed report SHA256:
a5d8b4bf19e4efec6f4c2858d4089712eee45c16ff991d044e35c61a44ea2b3e.

**PASS — LEADING_TERM_K5**, frozen horizon symbol only. The review
uses the submitted verifier and an independent projection calculation
of the leading coefficient. There is no detector verdict.

## Analytic branch and parity

Every conditional shift in this word has real Laurent coefficients in
the horizon frame: its axis is real symmetric and so are its spectral
projectors. The same holds for the rotations, outer translation and
inverses in the frozen symbols. Thus \(V_0(-k)=\overline{V_0(k)}\).
The slopes 0 and −2 separate the analytic branches of \((V_0-I)/k\).
Conjugating and reversing \(k\) preserves the slope of each phase
branch, so \(\Omega_+(-k)=-\Omega_+(k)\) with the local phase through
zero. This also establishes the even-order zeros independently of the
series solver.

## Direct projection at fifth order

In the horizon frame let \(p=\cos\phi_0>0\), \(q=\sin\phi_0\),
\(s=\sin k\), \(c=\cos k\). Write \(C_*=[S_X,S_B]\) and its
Pauli coordinates as \(C_*=aI+i\,b\cdot\sigma\). The vector of
\(S_X(pX+qZ)S_X^{-1}\) is \(m'=(p,q\sin 2k,q\cos 2k)\).
With \(m=(p,0,q)\), multiplication gives
\(b=cs(m'-m)+s^2(m'\times m)\). In particular
\[
 b_y=2qk^2-(8q/3+2pq)k^4+O(k^6),\qquad
 b_z=-2q(1+p)k^3+O(k^5),\qquad b_x=O(k^3).
\]
For \(C_* X C_*^{-1}=n\cdot\sigma\), conjugation gives
\(n=e_x-2a\,b\times e_x+2b\times(b\times e_x)\).
The vector of the outer commutator
\(G=C_*S_X^{-1}C_*^{-1}S_X\) is
\(g=cs(e_x-n)+s^2(n\times e_x)\). Thus
\[
 g_z=-4qk^3+4qk^5+O(k^7),\quad
 g_y=-4pqk^4+O(k^6),\quad g_x=O(k^5).
\]
Its scalar part is \(1+O(k^6)\).

Use the eigenbasis of the unmodified \(U\) to project the added
factor. In the fixed horizon basis the plus eigenvector has
lower entry \(-i\alpha k+O(k^2)\) relative to upper entry one:
the off-diagonal entry starts at \(Bk^2\) and its eigenvalue
denominator at \(2iDk\), with \(D=1\),
\(B=8t\sin(2\theta_h)=3\sqrt{15}/4\), \(\alpha=B/(2D)\).
After normalization, the \(Z\) and \(Y\) expectations are
\(1-2\alpha^2 k^2+O(k^3)\) and \(-2\alpha k+O(k^2)\).
The \(X\) expectation is \(O(k)\). In this eigenbasis the
off-diagonal correction from \(G-I\) starts at order four:
its order-three matrix is diagonal in the horizon basis and
the basis rotates by \(O(k)\). The product of these off-diagonal
entries divided by the simple \(O(k)\) gap is \(O(k^7)\).
It therefore cannot alter the fifth-order phase shift computed
from the diagonal expectation.

The projected phase shift is
\(-4q k^3+(4q+8q\alpha^2+8pq\alpha)k^5+O(k^6)\).
The \(4q\) term is the direct fifth-order diagonal contribution;
the two other terms come from the polarization of the unmodified
band applied to the cubic and quartic operator terms. With
\(q=35/128\), \(p=\sqrt{15159}/128\), and the control coefficient
\(-1897/2048\), this gives
\[
 c_5=-1897/2048+4q+8q\alpha^2+8pq\alpha
    =9793/2048+315\sqrt{25265}/16384>0.
\]
Together with parity, the slope, and the cubic cancellation, this
establishes the leading order without reliance on the two recurrences
in the submitted verifier.

## Verifier and scope
Local run of the committed verifier exited zero after 39 inherited
checks and 14 new checks.

The characteristic recurrence fixes the slope before solving higher
coefficients. The simple linear splitting determines the phase
coefficient of degree \(n\) from the characteristic residual at
degree \(n+1\). The second recurrence instead projects the
eigenvector equation for \((V-I)/k\), fixing the upper component
of the eigenvector and inverting only on the complementary
eigenspace. The two routes share their Laurent input. The direct
calculation above supplies a further check of the leading term
and makes the projection contributions explicit. The seventh-order
coefficient is checked by the submitted routes.

The scale \(L^{1/5}\) follows as a candidate from the balance
\(L\ell^{-5}=O(1)\). A transfer theorem at this new scale would
also have to control the variable-profile terms and the corrections
to the polarized lift. The frozen-symbol calculation settles
neither obligation.
