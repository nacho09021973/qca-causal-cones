# Localized emission: cubic expansion of the one-step defect

Preregistration: aba4388c5cf3dfb905f94ef98d720aba379246f8.
Author verdict: **PASS for the local expansion**, PRELIMINARY.
The exact-walk detector estimate remains OPEN.

## Route coefficients and all terms of degree at most three

Use the [exact six-stage word](2026-11-26--dispersive-horizon-three-step-transfer.md)
and write \(J=C'(0)\), \(Z=\operatorname{diag}(1,-1)\),
\(b=(-2,1,1,-2,1,1)\), and \(s_a=\sum_{i\le a} b_i\).
The positive and complementary spinors can be taken as
\(u_\pm(x)=C(\theta(x))e_\pm\). Indeed, with \(R_a=C(s_a\theta)\),
the frozen velocity matrix is \(\sum_a R_a^{-1}ZR_a-I\), which in this
rotated basis is \(DZ-I\), \(D=2(1+2\cos 2\theta)=8t-2>0\).
The positive spinor satisfies the parallel-transport gauge. A constant
phase common to the spinors does not change any coefficient below.

For a route \(\sigma\in\{-1,1\}^6\), set \(d_6=1\) and
\(d_{a-1}=d_a-\sigma_a\). The source is \(x+d_0\).
Define the following finite, explicit coefficients at each \(x\):
\[
 B_{\pm,\sigma,p}=[z^p]\,
 u_\pm(x)^*
 \prod_{a=6,\ldots,1}
 \left(P_{\sigma_a} C\left(b_a
 \sum_{h=0}^3 \frac{(z d_{a-1})^h}{h!}\theta^{(h)}(x)\right)\right)
 C\left(\sum_{h=0}^3\frac{(z d_0)^h}{h!}\theta^{(h)}(x)\right)e_+ ,
 \quad
 T_{\pm,pq}=\sum_\sigma B_{\pm,\sigma,p}\frac{d_0^q}{q!}.
\]
The product is ordered as displayed and coefficient extraction is
ordinary Taylor coefficient extraction at zero. In particular a coin
with angle increment \(z a_1+z^2 a_2+z^3 a_3\) contributes coefficients
\(I,a_1J,a_2J+a_1^2 J^2/2,a_3J+a_1a_2J^2+a_1^3J^3/6\) after its
undisplaced rotation. This makes the formula explicit in the six coins
and includes the spinor as the last rotation.

In \(u_\pm\) coordinates the exact update is the following polynomial
plus a remainder:
\[
\begin{array}{c|l}
\text{degree}&u_\pm^*U_L(Fu_+)\\ \hline
0&T_{\pm,00}F\\
1&T_{\pm,01}F'+T_{\pm,10}F\\
2&T_{\pm,02}F''+T_{\pm,11}F'+T_{\pm,20}F\\
3&T_{\pm,03}F'''+T_{\pm,12}F''+T_{\pm,21}F'+T_{\pm,30}F .
\end{array}
\]
Here \(T_{+,00}=1\), \(T_{-,00}=0\), \(T_{+,01}=-v\),
\(T_{-,01}=0\), where \(v=D-1\).
The scalar *frozen* multiplier to subtract is
\[
 e^{i\Omega_+(k;x)}
 =1+ivk-v^2k^2/2+i(\gamma(t)-v^3/6)k^3+O(k^4).
\]
Since \(k=i\partial_x\), its second and third derivative coefficients
are \(v^2/2\) and \(\gamma(t)-v^3/6\). Thus the pure frozen residuals
for **update minus comparison** are
\[
 (T_{+,02}-v^2/2)F''+(T_{+,03}-\gamma(t)+v^3/6)F''',
 \qquad T_{-,02}F''+T_{-,03}F''' .
\]
The variable-coefficient terms are exactly the six entries with \(p>0\)
in the table, in each component. To express the defect \(r_j\), reverse
the update-minus-comparison sign and add scalar-step minus comparison
in the positive component as described below.

## First gradient and leading frozen mixing

For the first gradient it suffices to replace each conditional shift
by \(1-Z\partial_x\) at first order. Applying the product rule before
freezing, the resulting first-order update is
\[
 F u_+ + (I-\sum_a R_a^{-1}ZR_a)(Fu_+)'
       -\theta'\sum_a s_a R_a^{-1}ZR_a J\,Fu_+ .
\]
The final global shift contributes the \(+I\) in the derivative
coefficient. To see the product rule directly, insert the derivative at
stage \(a\): the partial coin word to its right is \(R_a\), so the
term is \(-R_a^{-1}Z\,\partial_x(R_a F u_+)\).
Each of the prefix weights \(-2,-1,0\) occurs twice. In the spinor frame,
\(R_a^{-1}ZR_a\) is \(C(-(s_a+1)\theta)ZC((s_a+1)\theta)\).
Its product with \(Je_+\) has coordinates
\((-\sin(2(s_a+1)\theta),-\cos(2(s_a+1)\theta))\).
Summing these entries gives
\[
 T_{+,10}=-v'/2,\qquad \boxed{T_{-,10}=\theta'} .
\]
In particular the complementary defect contains \(-\theta' F\), of
order \(L^{-1}\) and without an envelope derivative. It is nonzero
for the tanh profile. A direct sum of norms only bounds it by
\(O_f(\log L)\).

For a second check on the frozen coefficients, the frozen word in
momentum is \(e^{-ik}\prod_{a=6,\ldots,1}\exp(ik R_a^{-1}ZR_a)\).
Each conjugated \(Z\) squares to \(I\), and the ordered product
of two axes at angles \(\alpha,\beta\) is \(C(2(\alpha-\beta))\).
In the coefficient of \(k^2\), the symmetric part of the ordered
products is fixed by the square of the first-order velocity matrix.
The antisymmetric part is \(B J\), where
\(B=2(2\sin 2\theta+\sin 4\theta)=8t\sin 2\theta\).
Indeed the within-triplet angle differences are \(-\theta,-2\theta,
-\theta\), each triplet occurs twice, and the cross-triplet
commutator sum vanishes. Hence
\[
 T_{+,02}=v^2/2,\qquad T_{-,02}=-B .
\]
For the positive cubic coefficient, the diagonal gap starts at
\(2iD k\) and the product of off-diagonal entries starts at
\(-B^2 k^4\). The two-by-two characteristic equation gives
\(\lambda_+=U_{++}+i B^2 k^3/(2D)+O(k^4)\). Converting to derivatives
yields
\[
 T_{+,03}=\gamma(t)-v^3/6-B^2/(2D).
\]
The complementary cubic coefficient can also be evaluated without
enumerating routes. In the spinor frame the three frozen axes of \(W\),
in left-to-right order, have angles \(-\theta,0,\theta\).
Their sum is diagonal and their product is \(Z\), since a triple
product of axes at angles \(\alpha,\beta,\eta\) is the axis at
\(\alpha-\beta+\eta\). Expanding each exponential as
\(\cos k\,I+i\sin k\,Z_a\), only the two-axis terms contribute to
the lower off-diagonal entry. Thus
\[
 W_{-+}=(2\sin 2\theta+\sin 4\theta)\cos k\,\sin^2 k.
\]
The trace of \(W\) is even and is \(2\) at zero. Since \(\det W=1\),
Cayley–Hamilton gives \((W^2)_{-+}=(\operatorname{tr}W)W_{-+}\).
Therefore \(U_{-+}=B k^2-iB k^3+O(k^4)\), confirming the sign of
\(T_{-,02}\) and giving \(T_{-,03}=-B\) in the derivative expansion.
These coefficients describe the fixed zero-momentum polarization.

## Remainder in lattice norm and comparison with the scalar step

All derivatives \(\theta^{(p)}\) through \(p=4\) are bounded by
\(C_p L^{-p}\) on the full profile. Taylor expand the exact route with
all spatial offsets multiplied by one parameter, then set it to one.
The product rule and integral remainder bound the lattice error by
\[
 C_f\sum_{p+q=4} L^{-p}w_j^{-q}.
\]
For the envelope factors this uses the uniformly translated sampling
estimate
\(\|h(\cdot+a)|_{\mathbb Z}\|_{\ell^2}^2\le
\|h\|_2^2+2\|h\|_2\|h'\|_2\), obtained by integrating the derivative
of \(|h|^2\) on the translated unit cells. Apply it to
\(h=F_j^{(q)}\), whose continuum derivative norms are
\(w_j^{-q}\|f^{(q)}\|_2\) for normalized \(f\).
Coefficient bounds are uniform at all shifted evaluation points.
This covers the whole profile and the Fourier tails.
For \(q>0\), summing \(w_j^{-q}\) gives \(O(L\ell^{-q})\); the
pure fourth-order sum at the smaller scale is \(O_f(L^{-1/3})\).
The \(p=4,q=0\) term sums to \(O_f(L^{-3}\log L)\).
Every retained mixed term \(p>0\) other than \((p,q)=(1,0)\)
also has a vanishing summed norm.

For comparison with the **actual** scalar time-one step, put
\(a(x)=\kappa x/L\) and \(\gamma_h=35/32\).
The real-space scalar generator is
\(G=-a\partial_x-a'/2+\gamma_h\partial_x^3\).
For \(F=F_j\), the time-one identity is
\(F_{j+1}=F+GF+E_j\), with sampled norm
\[
 \|E_j\|_{\ell^2}\le C_f(L^{-2}+L^{-1}w_j^{-3}+w_j^{-6}).
\]
Indeed the time Taylor remainder integrates
\(G^2F_{j+\xi}\), \(0\le\xi\le1\). Weighted derivative norms satisfy
\(\|x^p\partial_x^q F_{j+\xi}\|_2\le C_{p,q,f}w_{j+\xi}^{p-q}\),
since the cubic times stay in a compact interval and its multiplier
preserves the Schwartz space with bounded seminorms on that interval.
Product differentiation of \(G^2\) gives the displayed rates; a
further spatial derivative used for sampling gives an extra
\(w_{j+\xi}^{-1}\). The bound is summable.

Subtracting the actual scalar step adds the following differences to
the positive **defect**, on top of the negatives of the frozen
residuals and of the variable terms in the table:
\[
 (v-a)F'-a'F/2-v^2F''/2+
 (\gamma_h-\gamma(t)+v^3/6)F'''+E_j .
\]
Pair \(-a'F/2\) with \(-T_{+,10}F\), obtaining \((v'-a')F/2\).
The two profile differences are bounded by
\(C(|x|/L)^3\) for \(v-a\) and \(C x^2/L^3\) for \(v'-a'\), globally.
They contribute \(O_f(w_j^2/L^3)\) per step by weighted sampling.
Also \(|v|\le C|x|/L\) and
\(|\gamma(t)-\gamma_h|\le C|x|/L\) by smoothness of the signed
frozen phase near zero on the compact profile range.
Thus the remaining scalar comparison contributions are bounded by
\(C_f(L^{-2}+L^{-1}w_j^{-2}+L^{-3})\) per step, in addition to
\(E_j\). With \(w_j\le C L^{2/3}\) through the common readout, all
these sums vanish.

## Terms requiring another estimate

The terms not controlled to zero by the direct sum bound are, in the
defect convention of the contract,
\[
 r_{+,j}:\quad (B^2/(2D)) F_j''',
 \qquad
 r_{-,j}:\quad B F_j''-\theta' F_j+B F_j''' .
\]
The cubic terms are directly summable for \(\ell=L^{1/2}\) and bounded
at order one by this estimate for \(\ell=L^{1/3}\). The quadratic
complementary term gives a bound \(O_f(L\ell^{-2})\), and the first-gradient
complementary term gives \(O_f(\log L)\) at both scales.
These are upper bounds, so they do not establish nonzero detector
error. Controlling the listed terms requires a corrected lift or a
propagation estimate into \(I_L\); no detector comparison or (C3)
verdict follows from the one-step calculation.
