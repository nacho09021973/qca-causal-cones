<!-- Procedencia (escrita por ~/herramientas/revision/revision_ciega.sh @ 4a4fccaecc259da07956a30c50ea620f7e21ebd9; lo que sigue a la cabecera es la respuesta sin editar)
script sha256 0bd5b169c5a1662e022af9b3d1a8d816f1dae50a2c2b6a347aa3b19c89bb14e0; biblioteca sha256 af8f09a6b0e93f91a9b34ccbeba6ef48360e8cd5c6971616365fbd9c0528d51c
estado: COMPLETED; salida: 0; motivo de fin: cli_exit_0 (estado operativo, no validación del contenido)
modelo: grok-4.7, esfuerzo: por defecto del CLI, vía: grok CLI sellado como CIRO de Sanedrín (grok 1.0.34 (3736acbc8658) [stable])
grok.json sha256 aa567494bcf3172d580e1ba8aa25568eecdbfdd83fe43763d6e5bde836809344
llamadas a herramienta intentadas (denegadas): 0
inicio: 2026-12-03T09:29:00Z  fin: 2026-12-03T09:40:11Z
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/theory/DISPERSIVE_HORIZON_CUBIC_READOUT_GATE.md ; último commit observado: 9d08b76 ; sha256 de la copia enviada 1d50d9750a393ff3aa3b12cd8afd36815a4d6b3d3884e4fe37a0d20b929e4a43
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/reports/2026-12-03--dispersive-horizon-cubic-readout-transfer.md ; último commit observado: 579c4e6 ; sha256 de la copia enviada 8ac2a034a6d561daa07ef29fb5408180ca4bf9d10848e3bd08b976e4fa6559cc
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/reports/2026-12-03--dispersive-horizon-cubic-readout-codex-review.md ; último commit observado: 4477987 ; sha256 de la copia enviada 1fac51122185be2faee368554dee3e7da9fbabc4d34c3bf09c99485ba5259693
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/reports/2026-12-03--dispersive-horizon-cubic-readout-step0.md ; último commit observado: 579c4e6 ; sha256 de la copia enviada 38acba8cae58e38767a66e5c4244a528cb02715d42b3144bd5d1b760fcafe00c
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/scripts/verify_dispersive_horizon_cubic_readout_step0.py ; último commit observado: 54e0127 ; sha256 de la copia enviada 732ce885f81015ef748f71f6bc9c73d6eac25886c9b558cd83fe057c8b902048
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/reports/2026-12-03--dispersive-horizon-cubic-readout-step0.txt ; último commit observado: 54e0127 ; sha256 de la copia enviada 10b802fafa883c54e300bf4df5fb68459a74f5323b0de314de0607035daf21ab
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/scripts/verify_dispersive_horizon_cubic_readout_step2.py ; último commit observado: bd9d64f ; sha256 de la copia enviada 598d3f0cfd7d0e7753a5e071ef004dca98705969027eb360e88aee70221a6568
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/reports/2026-12-03--dispersive-horizon-cubic-readout-step2.txt ; último commit observado: bd9d64f ; sha256 de la copia enviada 1575c9702609dcebab265beb8d17da79ce1cc6987c61d29459a709ec83970a29
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/reports/2026-12-01--localized-emission-intermediate-readout.md ; último commit observado: 6da6f0a ; sha256 de la copia enviada 62886553770f06f19847c0cbb0aac4325fbd7a8db11d4dfd754e61cee1de1618
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/reports/2026-12-01--localized-emission-dynamic-defect.md ; último commit observado: e3e1c3f ; sha256 de la copia enviada 95bc973a874cfe394864ce31ed67ce79ca8fd2bce2e63424b3000b4e76010745
entrada_grok.txt sha256 9d3603fbe2373689df345c44e2eeaef1ee27028d5506321c0e2aa519e4304594
respuesta sha256 90ed8276a6a5825266d2447b2946c4b8fbb3daefdb523036094b1a0f4631232f
-->

The repaired signs and the off-horizon coefficient are right, and both readout claims follow from them. **R1 PASS. R2 PASS. P0 supported. P2 supported.**

## Verdicts

**R1 — PASS.** With \(z^d\leftrightarrow g(x-d)\) and \(M_3=-s_\rho\gamma_h\hat Z\), one has \((\hat G_\rho-I)g=-s_\rho\gamma_h\hat Z\,g'''+R_4\). The defect \(r=\Phi_{j+1}-V_\rho\Phi_j\) therefore puts \(+s_\rho\gamma_h\) on \(-U_L(\hat G_\rho-I)(u_+F)\). The inherited bracket puts \(-s_\rho\gamma_h\) on \(u_+F'''\). At \(\delta=0\) those two cancel. All three displays now printed in §2 match this.

**R2 — PASS.** On the local \(+\) sheet,
\[
\gamma_{\rho,+}(x)=\gamma_{\mathrm{orig}}(x)-s_\rho\gamma_h\cos\bigl(2(\theta_L(x)-\theta_h)\bigr).
\]
Repair 2 states that. The §2–§3 residual is the difference of this diagonal from the constant horizon value, plus the off-diagonal, not \(\gamma_{\mathrm{orig}}-s_\rho\gamma_h\).

**P0 — supported.** Decisive step: after that cancellation the summed lattice defect is \(o(1)\), the dilated mass of \(u_+F\) and \(u_-\alpha F'\) stays on the negative half-line, and the only piece on \(I_L=[\sqrt L,2\sqrt L]\) is \(H_m\), of size \(O(L^{-1/3})\).

**P2 — supported.** Decisive step: the same defect bound for \(\rho=2\), plus \(\tau_m\to 35/48\) and scaled window endpoints \(\to 1,2\) in both arms, so both exact readouts converge to the inherited strictly positive window mass of \(f_*\).

Strict positivity is inherited from the A/B result, not recomputed. Scope is the frozen pair of rules and the fixed witness only.

---

## 1. Signs

**Moments.** K1 defines \((\hat G g)(x)=\sum_d K_d g(x-d)\) and
\[
M_n=\sum_d K_d\frac{(-d)^n}{n!},
\]
with \(M_0=I\), \(M_1=M_2=0\), \(M_3=-s_\rho\gamma_h\hat Z\), \(s_0=+1\), \(s_2=-1\), \(\gamma_h=35/32\). Taylor expansion in the shift therefore gives
\[
(\hat G_\rho-I)g=-s_\rho\gamma_h\hat Z\,g'''+R_4.
\]

**Second bracket.** \(V_\rho=U_L\hat G_\rho\) with \(\hat G\) first, and \(r=\Phi_{j+1}-V_\rho\Phi_j\), so
\[
r=\bigl[\Phi_{j+1}-U_L\Phi_j\bigr]-U_L(\hat G_\rho-I)\Phi_j.
\]
On \(u_+F\),
\[
-U_L(\hat G_\rho-I)(u_+F)=+s_\rho\gamma_h\,U_L\hat Z(u_+F)'''+R.
\]
Since \(U(0)=I\) and \(\hat Z u_+=\cos 2\delta\,u_+-\sin 2\delta\,u_-\) (K2, rederived below),
\[
-U_L(\hat G_\rho-I)(u_+F)=+s_\rho\gamma_h\bigl(\cos 2\delta\,u_+-\sin 2\delta\,u_-\bigr)F'''+R'.
\]

**First bracket, from the defect convention in Document 10.** The frozen symbol contributes third-derivative coefficient \(\gamma(t)-v^3/6\) to the update. The scalar step with dispersion \(\gamma_h\) contributes \(\gamma_h\). In the convention “target minus update”, the positive defect therefore contains
\[
\bigl(\gamma_h-\gamma(t)+v^3/6\bigr)F'''.
\]
Replacing the scalar coefficient \(\gamma_h\) by \(\gamma_\rho\) adds exactly \((\gamma_\rho-\gamma_h)F'''\). The old piece stays in the summable A/B remainder: \(|\gamma(t)-\gamma_h|\le C|x|/L\). And
\[
\gamma_0-\gamma_h=-\gamma_h=-s_0\gamma_h,\qquad\gamma_2-\gamma_h=+\gamma_h=-s_2\gamma_h,
\]
because \(\gamma_2=35/16=2\gamma_h\). So the first bracket’s leading term is \(-s_\rho\gamma_h\,u_+F'''\).

**Cancellation.** The sum of the two leading terms is
\[
+s_\rho\gamma_h\bigl[(\cos 2\delta-1)u_+-\sin 2\delta\,u_-\bigr]F'''.
\]
At \(\delta=0\) this is zero.

**Cross-check against the symbol.** \(k=i\partial_x\) gives \(\partial_x^3\leftrightarrow i k^3\), so \(-s_\rho\gamma_h\hat Z\partial_x^3\) has symbol \(-i s_\rho\gamma_h\hat Z\,k^3\). For \(\rho=0\), \(\sin\phi=35/128\) and \(G_\phi=I-4i\sin\phi\,Zk^3\) give \(G_3=-i\gamma_h Z\), hence \(\hat G-I=-i\gamma_h\hat Z\,k^3\). For \(\rho=2\), \(\sin\phi=-35/128\) flips the sign. Both match \(M_3\). At the horizon the product of \(e^{i\gamma_h k^3}\) with this factor kills the cubic, in agreement with Step 0 (\(\gamma=(0,35/32,35/16)\)).

The three printed displays — the \(U_L\hat Z\) line, the \((\cos 2\delta\,u_+-\sin 2\delta\,u_-)\) line, and the cancellation line — agree with this. As printed before the repair they would have added, and \(\sum_j\|F_j'''\|\asymp L\ell^{-3}\asymp 1\) at \(\ell=L^{1/3}\).

K2, recomputed: \(\hat Z=C(\theta_h)ZC(\theta_h)^\top\) and \(u_\pm=C(\theta)e_\pm\) give
\[
u_+^\top\hat Z u_+=\cos 2\delta,\qquad u_-^\top\hat Z u_+=-\sin 2\delta.
\]

## 2. Off-horizon cubic coefficient

Freeze \(t\) at a site \(x\). Then \(U(0)=I\) for every \(\theta\), and
\[
V(k)=U(k)+G_3k^3+O(k^4),\qquad G_3=-is_\rho\gamma_h\hat Z,
\]
because \(U(k)G_3k^3=G_3k^3+O(k^4)\). The velocity eigenvalues \(8t-3\) and \(-(8t-1)\) stay simple on \(t\in[5/16,7/16]\) (splitting \(4(4t-1)\neq 0\)). A symbol perturbation of size \(O(k^3)\) shifts a simple eigenvalue by its diagonal matrix element. The other sheet is \(O(k)\) away, so the second-order correction is \(O(k^6)/O(k)=O(k^5)\), past the cubic.

The \(k\to 0\) eigenvector of the \(+\) sheet is the local \(u_+(x)\), up to \(O(k)\). Hence
\[
\delta\lambda=u_+^\top G_3 u_+\,k^3+O(k^4)=-is_\rho\gamma_h\cos 2\delta\,k^3+O(k^4).
\]
If \(\Omega_V=\Omega_U+\delta\Omega\) with \(\delta\Omega=O(k^3)\), then \(\delta\lambda=i\,\delta\Omega+O(k^4)\), so
\[
\delta\Omega=-s_\rho\gamma_h\cos 2\delta\,k^3+O(k^4).
\]
That is Repair 2. At \(\delta=0\) it reproduces \(\Delta\gamma=-\gamma_h\) (\(\rho=0\)) and \(+\gamma_h\) (\(\rho=2\)), i.e. the Step 0 values \((0,35/32,35/16)\). The frozen numbers \(435/256\) and \(-175/256\) are \(\gamma_{\mathrm{orig}}-\gamma_h\) at \(t=5/16\) and \(t=7/16\) (\(715/256-280/256\) and \(105/256-280/256\)). They omit \(\cos 2\delta\neq 1\) in the far field. Leaving the frozen paragraph unedited, and not inventing the corrected far-field rationals, is the right handling. The transfer never uses them.

The residual that is actually summed is
\[
s_\rho\gamma_h(\cos 2\delta-1)\,u_+F'''-s_\rho\gamma_h\sin 2\delta\,u_-F'''.
\]
Since \(|\tanh u|\le|u|\) and \(\theta(t)\) is smooth on \([5/16,7/16]\), \(|\delta|\le C|x|/L\) globally, so the coefficients are \(O(\delta^2)\) and \(O(|\delta|)\). With \(\|x^p\partial^q F\|_2\le C w^{p-q}\),
\[
\|{\rm residual}\|\le C\bigl(L^{-2}w^{-1}+L^{-1}w^{-2}\bigr).
\]
Section 3 sums that, not an \(O(1)\) multiple of \(\|F'''\|\). That is the correct quantity: the scalar target carries the constant \(\gamma_\rho=\gamma_h-s_\rho\gamma_h\), and
\[
\gamma_\rho-\gamma_{\rho,+}(x)=(\gamma_h-\gamma_{\mathrm{orig}}(x))+s_\rho\gamma_h(\cos 2\delta-1),
\]
where the first summand is already inside the inherited remainder.

## 3. The rest of the repaired argument

No further sign or factor error showed up. The §3 sums, at \(\ell\asymp L^{1/3}\), \(m\le CL\log L\), \(\ell\le w\le\sqrt L\), and \(\sum_j w_j^{-q}=O(L\ell^{-q})\) for \(q>0\), are:

| term | sum |
| --- | --- |
| \(w^{-4}\) | \(O(L\ell^{-4})=O(L^{-1/3})\) |
| \(L^{-1}w^{-2}\) | \(O(\ell^{-2})=O(L^{-2/3})\) |
| \(L^{-2}w^{-1}\) | \(O(L^{-1}\ell^{-1})=O(L^{-4/3})\) |
| \(L^{-1}\sqrt w\,M^{-5/2}\) | \(O(L^{-11/6}\log L)\) |
| \(L^{-2}\sqrt w\,M^{-3/2}\) | \(O(L^{-2}\log L)\) |
| \(L^{-3}\) and \(L^{-13/4}\) | \(O(L^{-2}\log L)\) or smaller |

Here \(M=L^{5/6}\). The \(H'''\) bump exponent is \(-1+\tfrac14-\tfrac{25}{12}=-\tfrac{17}{6}\) per step at \(w=\sqrt L\), times \(m\asymp L\log L\), which is \(L^{-11/6}\log L\). Every row is \(o(1)\). Two entries are loose but valid: \(L^{-1}w^{-2}\) in the first row majorizes an \(L^{-1}w^{-3}\) frame term, and \(\|H\|_{\rm lat}\le CL^{-1/4}\) is the inherited bound for width \(L^{2/3}\). In this protocol \(w\le\sqrt L\), so \(\|H\|_2\le CL^{-1}\sqrt{Mw}=O(L^{-1/3})\), which is stronger. P0 uses the stronger bound.

**P0 endpoint.** For \(\kappa=\tfrac12\) and \(m\le(L/3)\log L\), one has \(w_m\le\sqrt L\). Pure dilation (\(\tau=0\), K3–K4) preserves support to the left of \(0\). Document 2’s interval \((-2w_m,-w_m)\) is disjoint from \(I_L\). Then \(u_+F_m\) and \(u_-\alpha F'_m\) contribute nothing there, and
\[
\|H_m\|_{\rm lat}\le CL^{-1}\sqrt{M w_m}=O(L^{-1/3}).
\]
Unitarity gives \(\|V_0^m\psi-\Phi_m\|=o(1)\), so \(p_{\rm ex}\le\bigl(O(L^{-1/3})+o(1)\bigr)^2\to 0\).

**P2 endpoint.** \(\ell_\rho^3=\rho L\) and \(\gamma_\rho=\rho\gamma_h\), so \(\gamma_\rho/\ell_\rho^3=\gamma_h/L\). K4’s formula collapses to
\[
\tau=\frac{35}{48}\Bigl(1-\Bigl(\frac{\ell}{w}\Bigr)^3\Bigr),
\]
because \((35/32)/(3/2)=35/48\). The floor produces \(w_m=\sqrt L\,e^{-\kappa\varepsilon/L}\) with \(\varepsilon\in[0,1)\), so \(\sqrt L/w_m\to 1\), \(2\sqrt L/w_m\to 2\), and \((\ell/w_m)^3\to 0\). Thus \(\tau_m\to 35/48\) for both arms, not only at the exact width \(\sqrt L\) checked by the verifier. The generator \(\partial_y^3\) is skew-adjoint, so \(g_\tau=g_{yyy}\) is unitary on \(L^2\) and strongly continuous in \(\tau\). The moving endpoints change the window mass by \(o(1)\). For \(\rho=1\), \(m_1=\lfloor(L/3)\log L\rfloor\) is the cancellation time in the frozen contract, and the common limit is the inherited positive limit.

Initial lifting is \(O(\ell^{-1}+L^{-1}\sqrt{M\ell})=O(L^{-1/3}+L^{-5/12})\). Step 1 is the full-lattice Duhamel bound the contract explicitly allows; no spectral classification is required for that route.

## 4. Further check: the \(q=4\) bound on \(H\)

Reconstructed from \(H'=h-a\rho_M\), \(h=bF\), \(b=\theta_L'/v_-\), \(\|b^{(p)}\|_\infty\le CL^{-1-p}\), and \(|a|\le CL^{-1}\sqrt w\).

\[
H''''=h'''-a\rho_M'''.
\]
The product rule and \(\|F^{(q)}\|_2\le Cw^{-q}\) give \(\|h'''\|_2\le CL^{-1}w^{-3}\). The lower terms \(L^{-1-j}w^{-(3-j)}\) are smaller by \(O(w/L)\le O(L^{-1/2})\). Scaling \(\rho_M=M^{-1}\rho(x/M)\) gives \(\|\rho_M'''\|_2=M^{-7/2}\|\rho'''\|_2\), so
\[
\|H^{(4)}\|_2\le CL^{-1}\bigl(w^{-3}+\sqrt w\,M^{-7/2}\bigr).
\]
The inherited \(q=3\) bound is \(\|H'''\|_2\le CL^{-1}(w^{-2}+\sqrt w\,M^{-5/2})\). Sampling through \(H''''\) does not worsen it: the fourth derivative is smaller by \(1/w\) on the envelope piece and by \(1/M\) on the bump. So
\[
\|H'''\|_{\rm lat}\le CL^{-1}\bigl(w^{-2}+\sqrt w\,M^{-5/2}\bigr),
\]
which is the bound the table uses. This checks the extension. It does not rederive the \(q\le 3\) Minkowski bounds.

## 5. Accepted without a full reconstruction

- Route coefficients \(T_{\pm,pq}\) and the six-stage word in Document 10. Only the defect sign, the placement of \((\gamma_h-\gamma(t)+v^3/6)F'''\), and the \(G^2\) scaling \(L^{-2}\), \(L^{-1}w^{-3}\), \(\gamma^2 w^{-6}\) were redone.
- Summability inside the A/B corrections \(\alpha F'\) and \(H\) for \(q\le 3\) (Document 9 §§2–3), including the mean-subtracted primitive and the bump source \(O(L^{-1/12})\) in the original scale.
- The telescoping proof of \(\|(U_L-I)g\|_{\rm lat}\le C\sup_{|d|\le 7}\|g'(\cdot+d)\|+CL^{-1}\|g\|\). Used as stated; \(U(0)=I\) for every \(\theta\) was checked from \(W(0)=C(\theta)^2C(-2\theta)=I\).
- Exact rational value of the commutator’s \(k^3\) coefficient beyond the hand identity \(4\cdot(35/128)=35/32\). Absence of \(k\) and \(k^2\), Laurent degree 8, and the K1 moment matrices were read off the verifier text and its output, not re-expanded.
- The explicit profile of \(f_*\). Support to the left of \(0\), and the interval \((-2w_m,-w_m)\), are taken from the contract’s zero-arm sentence and from §4 of Document 2.
- Strict positivity of \(\int_1^2|g(35/48,y)|^2\,dy\). Taken from the inherited A result.
- The sampling inequality on translated lattices.
