<!-- Procedencia (escrita por ~/herramientas/revision/revision_ciega.sh @ 4a4fccaecc259da07956a30c50ea620f7e21ebd9; lo que sigue a la cabecera es la respuesta sin editar)
script sha256 0bd5b169c5a1662e022af9b3d1a8d816f1dae50a2c2b6a347aa3b19c89bb14e0; biblioteca sha256 af8f09a6b0e93f91a9b34ccbeba6ef48360e8cd5c6971616365fbd9c0528d51c
estado: COMPLETED; salida: 0; motivo de fin: STOP (estado operativo, no validación del contenido)
modelo: gemini-4-argon, esfuerzo: maxOutputTokens=32768, thinkingLevel=medium, vía: API generativelanguage.googleapis.com generateContent, sin herramientas
modelo devuelto por API: gemini-4-argon
gemini.json sha256 a3948f345339cce87e00a22ad659d920ed508253abec95bd1dc12833b03713aa
inicio: 2026-12-02T07:44:44Z  fin: 2026-12-02T07:46:54Z
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/reports/reviews/2026-12-02-intermediate-readout-deepseek/documentos/DISPERSIVE_HORIZON_INTERMEDIATE_READOUT_GATE.md ; último commit observado: 0f5b5df ; sha256 de la copia enviada bba52a91528a1785ad49f92d2dcb0d35cc81749883e77a9f13e05c1a80cf9ea3
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/reports/reviews/2026-12-02-intermediate-readout-deepseek/documentos/2026-12-01--localized-emission-intermediate-readout.md ; último commit observado: 0f5b5df ; sha256 de la copia enviada a47ea78cfb5b43771ca3b9a485018e588fd1528af8722f907cf712b1a2a00625
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/theory/DISPERSIVE_HORIZON_LOCALIZED_EMISSION_GATE.md ; último commit observado: 26d0445 ; sha256 de la copia enviada 87eee3439ec43203debfcf67e893a541832dce727d442e69e83eb7823bfc0204
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/reports/reviews/2026-12-02-intermediate-readout-deepseek/documentos/2026-12-01--dispersive-horizon-localized-emission-scalar-amendment1.md ; último commit observado: 0f5b5df ; sha256 de la copia enviada d8fe865603fe4a54ca07a17337e034dc2ad4169a118f1da1533440b88b05ef87
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/reports/reviews/2026-12-02-intermediate-readout-deepseek/documentos/2026-12-01--localized-emission-dynamic-defect.md ; último commit observado: 0f5b5df ; sha256 de la copia enviada 490bce21cfa0b11333a3cee3e709f8ea0a83eede44f78353c49a4c2fa092ad3f
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/theory/DISPERSIVE_HORIZON_DYNAMIC_DEFECT_GATE.md ; último commit observado: aba4388 ; sha256 de la copia enviada ca164f4dc0171a80ba3208f93e11e66691b641c98d1cfe3b07ebb9970a7e3650
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/reports/2026-12-01--localized-emission-sampling-and-detector-defect.md ; último commit observado: e3e1c3f ; sha256 de la copia enviada e41a4c017b5119ffcb06bd688ceb0b7aa6ee7472c3b0d06973ef6fe6f8e21920
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/reports/reviews/2026-12-02-intermediate-readout-deepseek/documentos/2026-11-26--dispersive-horizon-three-step-transfer.md ; último commit observado: 0f5b5df ; sha256 de la copia enviada 88d2eb1e0d5fd8c6492aa309d57738dc008f7baa4d9ac5df3fe38184ae778cf0
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/theory/DISPERSIVE_HORIZON_FINITE_READOUT_GATE.md ; último commit observado: d8e2659 ; sha256 de la copia enviada 7bd425e0c1db3004e1242e0a82543f0378efe20bccb12a01f4c0de77a7a2bde3
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/reports/2026-12-01--dispersive-horizon-finite-readout.md ; último commit observado: 6da6f0a ; sha256 de la copia enviada 04cf19f04cfc6c1ffb2a0b6e7b2ce66ed4c40a6ff337bf0913c84ee126a04985
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/reports/2026-12-01--dispersive-horizon-finite-readout.csv ; último commit observado: 6da6f0a ; sha256 de la copia enviada b502f3640c733abc5d44a27d4f6c85a0fdb884ac4401965a66a706065a14773f
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/scripts/compute_dispersive_horizon_finite_readout.py ; último commit observado: 72cf61a ; sha256 de la copia enviada a908cf8ab0f6a52b181e13ac522ca8e333b8695834c79e588b7cdf905a835e5d
entrada_gemini.txt sha256 d2388ef255323984c20a3f0fbcef3f4bd365c08e3cdae148a2b0cd4e6d7d0b65
respuesta sha256 d4796a01fdeff0f88436f01e7d6ab5b21c4f060beb5bf366e6a2431634940286
-->

# 1. Reconstruction of the Microscopic Update and Derivation of $v(t)$, $\kappa$, $\gamma_h$

### Microscopic Update and Coin Evaluation Sites (Obligation 1)
From Document 8 (§§2, 4, 6), the Hilbert space is $\mathcal{H} = \ell^2(\mathbb{Z}) \otimes \mathbb{C}^2$ with basis $|x,\uparrow\rangle, |x,\downarrow\rangle$. The local coin rotation, conditional shift $S$, and global left shift $L_-$ are:
$$C(\beta) = e^{-i\beta\sigma_y} = \begin{pmatrix} \cos\beta & -\sin\beta \\ \sin\beta & \cos\beta \end{pmatrix}, \quad S|x,\uparrow\rangle = |x+1,\uparrow\rangle, \quad S|x,\downarrow\rangle = |x-1,\downarrow\rangle, \quad L_-|x,s\rangle = |x-1,s\rangle.$$
In wave-function (coordinate) representation $\psi(x) = (\psi_\uparrow(x), \psi_\downarrow(x))^T$, these act as:
$$(S\psi)(x) = P_{+1}\psi(x-1) + P_{-1}\psi(x+1) = \sum_{\sigma\in\{\pm 1\}} P_\sigma \psi(x-\sigma), \qquad (L_-\psi)(x) = \psi(x+1),$$
where $P_{+1} = \operatorname{diag}(1,0)$ and $P_{-1} = \operatorname{diag}(0,1)$.
The spatial profile is $t_L(x) = \frac{3}{8} + \frac{1}{16}\tanh(x/L)$ with coin angle $\theta_L(x) = \arccos\sqrt{t_L(x)}$.
The walk operator is $U_L = L_- W^2$, where $W = S C(\theta) S C(\theta) S C(-2\theta)$. Let $b = (b_1,\dots,b_6) = (-2, 1, 1, -2, 1, 1)$. Setting $q_1 = \psi$ and $q_{a+1} = S C(b_a \theta) q_a$ for $a=1,\dots,6$, each coin $C(b_a\theta(y))$ acts at the site $y$ occupied by the excitation *prior* to the shift $S$ of stage $a$:
$$q_{a+1}(y) = \sum_{\sigma_a \in \{\pm 1\}} P_{\sigma_a} C(b_a \theta_L(y-\sigma_a)) q_a(y-\sigma_a), \qquad (U_L\psi)(x) = q_7(x+1).$$
Expanding over all $2^6 = 64$ routes $\sigma = (\sigma_1,\dots,\sigma_6) \in \{-1,1\}^6$, let $d_6 = 1$ and $d_{a-1} = d_a - \sigma_a = 1 - \sum_{r=a}^6 \sigma_r$ for $a=6,\dots,1$. Then the exact update at site $x$ is:
$$(U_L\psi)(x) = \sum_{\sigma \in \{-1,1\}^6} P_{\sigma_6} C(b_6 \theta_L(x+d_5)) P_{\sigma_5} C(b_5 \theta_L(x+d_4)) \cdots P_{\sigma_1} C(b_1 \theta_L(x+d_0)) \psi(x+d_0).$$
* **Consistency across documents:** Document 5 (§1) defines $d_6 = 1$, $d_{a-1} = d_a - \sigma_a$, source site $x+d_0$, and the exact ordered product $\prod_{a=6,\dots,1} P_{\sigma_a} C(b_a \theta(x+d_{a-1}))$ acting on the initial spinor at $x+d_0$. Document 2 relies directly on Document 5 and uses the same 6-step route expansion (with $|d_a| \le 7$, since $d_0 \in [-5,7]$). Thus Documents 2, 5, and 8 use the exact same microscopic update.

---

### Independent Derivation of $v(t)$, $\gamma(t)$, $\kappa$, and $\gamma_h$ (Obligation 2)
On a homogeneous lattice ($\theta_L(x) \equiv \theta$, $t = \cos^2\theta$), plane waves $\psi(x) = e^{-ikx}u$ satisfy $S(k) = \operatorname{diag}(e^{ik}, e^{-ik}) = e^{ikZ}$ (where $Z = \sigma_z$) and $L_-(k) = e^{-ik}I$. The Bloch operator for one block is $W(k) = e^{ikZ} C(\theta) e^{ikZ} C(\theta) e^{ikZ} C(-2\theta) \in SU(2)$.
Using $C(\beta) = \cos\beta\,I - i\sin\beta\,\sigma_y$ and $\sigma_y Z = -Z \sigma_y$, we compute the half-trace $f_t(k) = \frac{1}{2}\operatorname{tr} W(k)$:
$$\begin{aligned}
W(k) &= e^{ikZ}(\cos\theta\,I - i\sin\theta\,\sigma_y) e^{ikZ}(\cos\theta\,I - i\sin\theta\,\sigma_y) e^{ikZ}(\cos 2\theta\,I + i\sin 2\theta\,\sigma_y) \\
&= \left[\cos^2\theta\,e^{2ikZ} - \sin^2\theta\,I - i\sin\theta\cos\theta(e^{2ikZ}+I)\sigma_y\right] e^{ikZ}(\cos 2\theta\,I + i\sin 2\theta\,\sigma_y).
\end{aligned}$$
Taking $\frac{1}{2}\operatorname{tr}(\cdot)$ and noting $\operatorname{tr}(e^{mikZ}\sigma_y) = 0$ and $\frac{1}{2}\operatorname{tr}(e^{mikZ}) = \cos(mk)$:
$$f_t(k) = \cos 2\theta\left(\cos^2\theta\cos 3k - \sin^2\theta\cos k\right) + \sin 2\theta\sin\theta\cos\theta(\cos k + \cos k).$$
Since $t = \cos^2\theta$, $\sin^2\theta = 1-t$, $\cos 2\theta = 2t-1$, and $\sin 2\theta\sin\theta\cos\theta = 2t(1-t)$, we have:
$$f_t(k) = t(2t-1)\cos 3k + \left[2t(1-t) - (1-t)(2t-1)\right]\cos k = A\cos 3k + (1-A)\cos k, \qquad A = t(2t-1).$$
Since $W(k) \in SU(2)$, its eigenvalues are $e^{\pm i E(k;t)}$ with $\cos E(k;t) = f_t(k)$. The eigenvalues of $U(k) = e^{-ik}W(k)^2$ are $e^{i\Omega_\pm(k;t)}$ with $\Omega_\pm(k;t) = -k \pm 2E(k;t)$.

Expanding $f_t(k)$ around $k=0$:
$$f_t(k) = 1 - \frac{9A + 1 - A}{2}k^2 + \frac{81A + 1 - A}{24}k^4 + O(k^6) = 1 - \frac{1+8A}{2}k^2 + \frac{1+80A}{24}k^4 + O(k^6).$$
Note that $1+8A = 1 + 8t(2t-1) = 16t^2 - 8t + 1 = (4t-1)^2$. Since $t_L(x) \in (5/16, 7/16)$, $4t-1 > 1/4 > 0$, so $c(t) := \sqrt{1+8A} = 4t-1$.
Comparing with $\cos E = 1 - \frac{1}{2}E^2 + \frac{1}{24}E^4 + O(E^6)$ for the positive branch $E(k;t) = c k + \beta k^3 + O(k^5)$:
$$\frac{1}{2}E^2 - \frac{1}{24}E^4 = \frac{c^2}{2}k^2 + \left(c\beta - \frac{c^4}{24}\right)k^4 + O(k^6) = \frac{c^2}{2}k^2 - \frac{1+80A}{24}k^4 + O(k^6).$$
Therefore,
$$c\beta = \frac{c^4 - (1+80A)}{24}.$$
Since $8A = c^2-1$, we have $1+80A = 1 + 10(c^2-1) = 10c^2 - 9$, so:
$$c\beta = \frac{c^4 - 10c^2 + 9}{24} = \frac{(c^2-1)(c^2-9)}{24} \implies \beta(t) = \frac{(c^2-1)(c^2-9)}{24c}.$$
For the outgoing branch $\Omega_+(k;t) = -k + 2E(k;t) = v(t)k - \gamma(t)k^3 + O(k^5)$ (matching the sign convention $e^{i\Omega_+(k)} = \exp(i(vk - \gamma k^3 + \dots))$ of Document 3 §3 and Document 5 §1):
1. **Infrared velocity:**
   $$v(t) = -1 + 2c(t) = -1 + 2(4t-1) = 8t - 3.$$
2. **Horizon gradient $\kappa$:**
   With $t_L(x) = \frac{3}{8} + \frac{1}{16}\tanh(x/L)$, we have $v(t_L(x)) = \frac{1}{2}\tanh(x/L) = \frac{\kappa x}{L} + O((x/L)^3)$, so:
   $$\kappa = \frac{1}{2}.$$
3. **Cubic coefficient $\gamma(t)$ and horizon value $\gamma_h$:**
   $$\gamma(t) = -2\beta(t) = \frac{(c^2-1)(9-c^2)}{12c} = \frac{8t(2t-1)(9-(4t-1)^2)}{12(4t-1)}.$$
   At the horizon $x=0$, $t_h = 3/8$, so $c = 4(3/8)-1 = 1/2$, $c^2 = 1/4$, and:
   $$\gamma_h = \gamma(3/8) = \frac{(1/4 - 1)(9 - 1/4)}{12(1/2)} = \frac{(-3/4)(35/4)}{6} = -\frac{35}{32}.$$

**Confirmation / Refutation:** The claims $v(t) = 8t - 3$ and $\kappa = 1/2$ are **confirmed**. The claim $\gamma_h = +35/32$ is **refuted in sign**: the true cubic dispersion coefficient of the walk at $t=3/8$ is $\gamma_h = -35/32$ (since $\beta(3/8) = +35/64 > 0$, meaning $\Omega_+(k; 3/8) = +\frac{35}{32}k^3 + O(k^5)$).

---

# 2. Review of Obligations 3–8

## Obligation 3: First Polarization Correction $u_- \alpha F'_j$ (Document 2 §2 & Document 5)

In the local frame $u_\pm(x) = C(\theta_L(x))e_\pm$, the partial coin products $R_a = C(s_a\theta)$ have $s_a = \sum_{i\le a} b_i = (-2,-1,0,-2,-1,0)$, so $R_a u_\pm = C((s_a+1)\theta)e_\pm$ with angles $\phi_a = (s_a+1)\theta \in \{-\theta, 0, \theta\}$. Let $Z_a = C(-\phi_a)ZC(\phi_a) = \cos(2\phi_a)Z + \sin(2\phi_a)X$. The frozen Bloch operator in the $u_\pm$ frame is:
$$U_{\text{frozen}}(k) = e^{-ik} \tilde{W}(k)^2, \qquad \tilde{W}(k) = e^{ikZ_3} e^{ikZ_2} e^{ikZ_1}.$$
Let us check the expansion of $U_{\text{frozen}}(k)$ in powers of $k$:
* **Order $k^1$:** $\sum_{a=1}^6 Z_a = 2(\cos(-2\theta) + 1 + \cos(2\theta))Z = 2(1+2(2t-1))Z = (8t-2)Z = DZ$. Thus $U_{\text{frozen}}(k) = I + i(DZ-I)k + O(k^2)$, giving velocity matrix $V = \operatorname{diag}(v, v_-)$ with $v = D-1 = 8t-3$ and $v_- = -1-D = -8t+1$.
* **Order $k^2$:** In $\tilde{W}(k)$, $\sum_{3 \ge a > b \ge 1} Z_a Z_b = C(2\theta) + C(4\theta) + C(2\theta) = (2\cos 2\theta + \cos 4\theta)I - (2\sin 2\theta + \sin 4\theta)J$. Since $\operatorname{tr}\tilde{W}(k) = 2f_t(k) = 2 - c^2 k^2 + O(k^4)$ and $\det\tilde{W}(k) = 1$, Cayley–Hamilton gives $\tilde{W}(k)^2 = 2f_t(k)\tilde{W}(k) - I$. For the off-diagonal component, $\tilde{W}_{-+}(k)$ has no $k^1$ term (as $\sum_{a=1}^3 \sin(2\phi_a) = 0$), and at order $k^2$ only the two-axis products $\frac{(ik)^2}{2}\sum_{a>b}(Z_a Z_b)_{-+}$ contribute, while at order $k^3$ the three-axis product $Z_3 Z_2 Z_1 = Z$ is diagonal! Hence:
  $$\tilde{W}_{-+}(k) = \frac{B_c}{2} k^2 + O(k^4), \qquad B_c = 2(2\sin 2\theta + \sin 4\theta) = 8t\sin 2\theta.$$
  Then $(\tilde{W}^2)_{-+}(k) = 2f_t(k)\tilde{W}_{-+}(k) = B_c k^2 + O(k^4)$, and multiplying by $L_-(k) = e^{-ik} = 1 - ik - k^2/2 + \dots$ yields:
  $$U_{-+}(k) = B_c k^2 - i B_c k^3 + O(k^4).$$
* **Cancellation of $F''$ and $F'''$:** With $k = i\partial_x$ ($k^2 = -\partial_x^2$, $k^3 = -i\partial_x^3$), the frozen action of $U_L$ on $u_+ F_j$ in the $u_-$ component is $T_{-,02}F_j'' + T_{-,03}F_j''' = -B_c F_j'' - B_c F_j'''$, so the uncorrected defect $r_j^{(0)} = \Phi_{j+1}^{(0)} - U_L\Phi_j^{(0)}$ has $r_{-,j}^{(0)} = B_c F_j'' + B_c F_j''' - \theta_L' F_j$ and $r_{+,j}^{(0)} = \frac{B_c^2}{2D}F_j'''$ (assuming the scalar generator matches $\gamma(t)$, which fails—see below).
  Adding the first correction $\Delta\Phi_j^{(1)} = u_- \alpha F_j'$ with $\alpha = \frac{B_c}{2D}$ changes the defect by $\Delta r_j = \Delta\Phi_{j+1}^{(1)} - U_L\Delta\Phi_j^{(1)}$.
  In the $u_+$ component, $U_{+-}(k) = -U_{-+}(-k) = -B_c k^2 - i B_c k^3 + O(k^4) = B_c \partial_x^2 - B_c \partial_x^3 + \dots$, so:
  $$\Delta r_{+,j} = -U_{+-}(\alpha F_j') = -B_c \alpha F_j''' + O(w_j^{-4} + L^{-1}w_j^{-1}) = -\frac{B_c^2}{2D}F_j''' + o_{\text{sum}}(1),$$
  which cancels $r_{+,j}^{(0)}$.
  In the $u_-$ component, $U_{--}(k) = 1 + i v_- k - \frac{v_-^2}{2}k^2 + O(k^3) = 1 - v_-\partial_x + \frac{v_-^2}{2}\partial_x^2 + \dots$, and replacing $F_{j+1}' - F_j'$ by $-v F_j'' + \frac{v^2}{2}F_j'''$ (up to errors of order $O_f(L^{-1}w_j^{-1} + w_j^{-4})$) gives:
  $$\Delta r_{-,j} = \alpha(F_{j+1}' - F_j') - \alpha\left(-v_- F_j'' + \frac{v_-^2}{2}F_j'''\right) = (v_- - v)\alpha F_j'' + \frac{v^2 - v_-^2}{2}\alpha F_j''' + o_{\text{sum}}(1).$$
  Since $v_- - v = (-1-D)-(D-1) = -2D$ and $v^2 - v_-^2 = (v-v_-)(v+v_-) = (2D)(-2) = -4D$, we have $(v_- - v)\alpha = -B_c$ and $\frac{v^2-v_-^2}{2}\alpha = -B_c$. This exactly cancels $B_c F_j'' + B_c F_j'''$ in $r_{-,j}^{(0)}$.

**Verdict on Obligation 3:** The algebraic structure of the first polarization correction $u_-\alpha F_j'$ and the cancellation of the $B_c F_j''$, $B_c F_j'''$, and $(B_c^2/2D)F_j'''$ terms are **correct**.

---

## Obligation 4: Second Correction $u_- H_j$ (Document 2 §3)

To cancel the remaining undifferentiated gradient $-\theta_L' F_j u_-$ in $r_{-,j}$, Document 2 §3 defines $M = L^{5/6}$, a smooth compactly supported bump $\rho$ with $\int \rho = 1$, $\rho_M(x) = M^{-1}\rho(x/M)$, and:
$$h_s(x) = \frac{\theta_L'(x)}{v_-(x)}F(s,x), \qquad a_s = \int_{\mathbb{R}} h_s(x)\,dx, \qquad H_s(x) = \int_{-\infty}^x \left(h_s(y) - a_s\rho_M(y)\right)dy.$$
Let us verify every estimate in Document 2 §3 on $0 \le s \le m_L + 1$ (where $\ell \le w_s \le W = C L^{2/3} \ll M = L^{5/6}$):
1. **Bound on $a_s$:** Since $|\theta_L'(x)| \le C L^{-1}$ and $|v_-(x)| = 8t_L(x)-1 \in [3/2, 5/2]$, $\|h_s\|_1 \le C L^{-1}\|F(s)\|_1 \le C_f L^{-1} w_s^{1/2}$. Thus $|a_s| \le C_f L^{-1}\sqrt{w_s}$.
2. **Bound on $\|H_s\|_2$:** Writing $S_M(x) = \int_{-\infty}^x \rho_M(y)\,dy$, since $\int h_s = a_s$ we have $H_s(x) = \int_{\mathbb{R}} h_s(y)(\mathbf{1}_{x \ge y} - S_M(x))\,dy$. For fixed $y$, $\mathbf{1}_{x \ge y} - S_M(x)$ is bounded by $1$ and supported on $|x| \le \max(|y|, CM)$, so $\|\mathbf{1}_{\cdot \ge y} - S_M\|_2 \le C\sqrt{M + |y|}$. By Minkowski's integral inequality and the weighted $L^1$ bound $\|(1+|y|/w_s)^{1/2} F(s,y)\|_1 \le C_f w_s^{1/2}$:
   $$\|H_s\|_2 \le \int_{\mathbb{R}} |h_s(y)|\cdot C(\sqrt{M} + \sqrt{|y|})\,dy \le C_f L^{-1}\sqrt{w_s}(\sqrt{M} + \sqrt{w_s}) \le C_f L^{-1}\sqrt{M w_s}.$$
3. **Derivatives of $H_s$:** Since $H_s' = h_s - a_s\rho_M$, for $q \ge 1$, $H_s^{(q)} = h_s^{(q-1)} - a_s \rho_M^{(q-1)}$. Using $\|\partial_x^r h_s\|_2 \le C_f L^{-1} w_s^{-r}$ and $\|\rho_M^{(q-1)}\|_2 = C M^{1/2-q}$, we get:
   $$\|H_s^{(q)}\|_2 \le C_f L^{-1}\left(w_s^{1-q} + \sqrt{w_s} M^{1/2-q}\right) \qquad (1 \le q \le 3).$$
   By the sampling inequality $\|g\|_{\text{lat}}^2 \le \|g\|_2^2 + 2\|g\|_2\|g'\|_2$, the same bounds hold in lattice norm $\|\cdot\|_{\text{lat}}$ for $0 \le q \le 2$. In particular, $\|H_s\|_{\text{lat}} \le C_f L^{-1}\sqrt{MW} = O_f(L^{-1/4})$.
4. **Time increment $\sum_{j<m_L} \|H_{j+1}-H_j\|_{\text{lat}}$:** The scalar evolution satisfies $\partial_s F = -(\kappa x/L)\partial_x F - \frac{\kappa}{2L}F + \gamma_{\text{sc}}\partial_x^3 F$. In rescaled coordinates $z = x/w_s$, this yields $\|(1+|x|/w_s)^p \partial_s F(s)\|_1 \le C_{p,f}\sqrt{w_s}(L^{-1} + w_s^{-3})$. Applying the primitive bound to $\partial_s H_s$ gives $\|\partial_s H_s\|_{\text{lat}} \le C_f L^{-1}\sqrt{M w_s}(L^{-1} + w_s^{-3})$. Integrating over $s \in [j, j+1]$ and summing over $j < m_L$:
   $$\sum_{j<m_L} \|H_{j+1} - H_j\|_{\text{lat}} \le C_f L^{-1}\sqrt{M}\left(L^{-1}\sum_{j<m_L} w_j^{1/2} + \sum_{j<m_L} w_j^{-5/2}\right) \le C_f\left(\frac{\sqrt{MW}}{L} + \sqrt{M}\ell^{-5/2}\right).$$
   With $M = L^{5/6}$ and $W \le C L^{2/3}$, $\frac{\sqrt{MW}}{L} = O(L^{-1/4})$ and $\sqrt{M}\ell^{-5/2} = O(L^{5/12}\ell^{-5/2})$, which is $O(L^{-5/12})$ at $\ell = L^{1/3}$ and $O(L^{-5/6})$ at $\ell = L^{1/2}$.
5. **Spatial update and leftover source:** Applying $U_L$ to $u_- H_j$, the frozen expansion to first order is $u_-(H_j - v_- H_j')$. The Taylor remainder from second derivatives is bounded by $C\sup_{|d|\le 7}\|H_j''(\cdot+d)\|_{\text{lat}} \le C_f L^{-1}(w_j^{-1} + \sqrt{w_j} M^{-3/2})$, which sums to $O_f(\ell^{-1} + L\cdot L^{-1}\sqrt{W}M^{-3/2}) = O_f(L^{-1/3} + L^{-11/12}) = o(1)$. The spatial variation of the coins across $|d|\le 7$ contributes $C L^{-1}\sup_{|d|\le 7}\|H_j(\cdot+d)\|_{\text{lat}} \le C_f L^{-2}\sqrt{M w_j}$, summing to $O_f(L^{-1}\sqrt{MW}) = O_f(L^{-1/4}) = o(1)$.
   Thus the contribution of $u_- H_j$ to the defect $r_j = \Phi_{j+1} - U_L\Phi_j$ is:
   $$u_-(H_{j+1} - H_j + v_- H_j') + o_{\text{sum}}(1) = u_- v_-(h_j - a_j\rho_M) + o_{\text{sum}}(1) = \theta_L' F_j u_- - u_- v_- a_j \rho_M + o_{\text{sum}}(1).$$
   The first term cancels $-\theta_L' F_j u_-$, leaving the source $-u_- v_- a_j \rho_M$. Since $\|\rho_M\|_{\text{lat}} \le C M^{-1/2}$ and $|a_j| \le C_f L^{-1}\sqrt{w_j}$, its one-step norm is $O_f(L^{-1}\sqrt{w_j/M})$, and its sum over $j < m_L$ is:
   $$\sum_{j<m_L} \|u_- v_- a_j \rho_M\|_{\text{lat}} \le C_f L^{-1} M^{-1/2} \sum_{j<m_L} w_j^{1/2} = O_f\left(\sqrt{W/M}\right) = O_f(L^{-1/12}) = o(1).$$

**Verdict on Obligation 4:** Every step and bound in the construction of the second correction $u_- H_j$ in Document 2 §3 is **correct**.

---

## Obligation 5: Initial Mismatch Control (Document 2 §4 & Document 7)

At $j=0$, Alice's physical state is $\psi_{L,\ell,f}(x) = N_{L,f}^{-1} f(x/\ell) u_+(t_L(x)) = N_{L,f}^{-1} \ell^{1/2}\|f\|_2 (F_0 u_+)(x)$, where $F_0(x) = \ell^{-1/2} f(x/\ell)/\|f\|_2$ has $\|F_0\|_2 = 1$.
By Document 7 (§1), the raw sampled state $(F_0 u_+)|_{\mathbb{Z}}$ has squared lattice norm:
$$\|F_0 u_+\|_{\text{lat}}^2 = \frac{N_{L,f}^2}{\ell\|f\|_2^2} = 1 + O_f(\ell^{-1}).$$
Therefore, $\|(F_0 u_+)|_{\mathbb{Z}} - \psi_{L,\ell,f}\|_{\text{lat}} = |\|F_0 u_+\|_{\text{lat}} - 1| = O_f(\ell^{-1})$.
The corrected trajectory at $j=0$ is $\Phi_0 = u_+ F_0 + u_-(\alpha F_0' + H_0)$ sampled on $\mathbb{Z}$. The norms of the corrections at $j=0$ ($w_0 = \ell$) are:
$$\|u_- \alpha F_0'\|_{\text{lat}} = O_f(\ell^{-1}), \qquad \|u_- H_0\|_{\text{lat}} = O_f(L^{-1}\sqrt{M\ell}) = O_f(L^{-7/12}\ell^{1/2}).$$
Thus the total initial mismatch is:
$$\|\Phi_0 - \psi_{L,\ell,f}\|_{\text{lat}} = O_f\left(\ell^{-1} + L^{-7/12}\ell^{1/2}\right) = \begin{cases} O_f(L^{-1/3}) & \text{at } \ell = L^{1/3}, \\ O_f(L^{-1/3}) & \text{at } \ell = L^{1/2}, \end{cases}$$
which is $o(1)$ at both scales. **Obligation 5 is verified.**

---

## Obligation 6: Accumulated Defect $\sum_{j<m_L} \|r_j\|_{\text{lat}}$ at $\ell = L^{1/3}$ and $\ell = L^{1/2}$

Here we find a **fatal error in Document 5** ("Remainder in lattice norm and comparison with the scalar step", third paragraph, displayed formula for the scalar comparison difference) which invalidates the cancellation of the $F_j'''$ defect term at $\ell = L^{1/3}$.

### Location and Nature of the Error in Document 5
In Document 5 (§1), the frozen Bloch multiplier of the walk is expanded as:
$$e^{i\Omega_+(k;x)} = 1 + ivk - \frac{v^2}{2}k^2 + i\left(\gamma_{\text{walk}}(t) - \frac{v^3}{6}\right)k^3 + O(k^4),$$
where $\Omega_+(k;t) = vk - \gamma_{\text{walk}}(t)k^3 + O(k^5)$. With $k = i\partial_x$, we have $ik = -\partial_x$, $k^2 = -\partial_x^2$, and $ik^3 = +\partial_x^3$, so the differential expansion of the frozen multiplier is:
$$e^{i\Omega_+(i\partial_x;x)} = 1 - v\partial_x + \frac{v^2}{2}\partial_x^2 + \left(\gamma_{\text{walk}}(t) - \frac{v^3}{6}\right)\partial_x^3 + \dots$$
In §2 of Document 5, the exact coefficient $T_{+,03}$ of $F_j'''$ in $u_+^* U_L(F_j u_+)$ is computed from $\lambda_+(k) = e^{i\Omega_+(k)}$ via $U_{++}(k) = \lambda_+(k) - i\frac{B_c^2}{2D}k^3 + O(k^4)$:
$$T_{+,03} = \gamma_{\text{walk}}(t) - \frac{v^3}{6} - \frac{B_c^2}{2D}.$$
On the other hand, the scalar model of Documents 3 and 4 uses the Hamiltonian $H_{\text{loc}} = \frac{\kappa}{2L}\{x,k\} + \gamma_{\text{sc}} k^3$ with evolution $e^{+in H_{\text{loc}}}$ and parameter $\gamma_{\text{sc}} = +35/32$. Since $ik^3 = +\partial_x^3$, the real-space scalar generator is:
$$G = i H_{\text{loc}} = -a(x)\partial_x - \frac{a'(x)}{2} + \gamma_{\text{sc}}\partial_x^3, \qquad a(x) = \frac{\kappa x}{L},$$
so the scalar step is $F_{j+1} = F_j + G F_j + E_j = F_j - a F_j' - \frac{a'}{2}F_j + \gamma_{\text{sc}} F_j''' + E_j$.
Therefore, in the uncorrected defect $r_{+,j}^{(0)} = F_{j+1} - u_+^* U_L(F_j u_+)$, the coefficient of $F_j'''$ is:
$$\left(\gamma_{\text{sc}} - T_{+,03}\right) F_j''' = \left(\gamma_{\text{sc}} - \gamma_{\text{walk}}(t_L(x)) + \frac{v^3}{6} + \frac{B_c^2}{2D}\right) F_j'''.$$
After applying the first correction $u_-\alpha F_j'$, which adds $\Delta r_{+,j} = -\frac{B_c^2}{2D} F_j'''$, the remaining cubic term in $r_{+,j}$ is:
$$r_{+,j}^{\text{cubic}} = \left(\gamma_{\text{sc}} - \gamma_{\text{walk}}(t_L(x)) + \frac{v^3}{6}\right) F_j'''.$$
In Document 5 (§3, third paragraph), the author assumes $\gamma_{\text{walk}}(3/8) = \gamma_{\text{sc}} = 35/32$ and writes $|\gamma(t) - \gamma_h| \le C|x|/L$. **However, as proved in Obligation 2, $\gamma_{\text{walk}}(3/8) = -35/32$, whereas the scalar model in Documents 3–4 fixed $\gamma_{\text{sc}} = +35/32$!**
Consequently, at the horizon $x=0$, $\gamma_{\text{sc}} - \gamma_{\text{walk}}(t_L(x))$ does **not** vanish; instead:
$$\gamma_{\text{sc}} - \gamma_{\text{walk}}(t_L(x)) = \frac{35}{32} - \left(-\frac{35}{32}\right) + O\left(\frac{|x|}{L}\right) = \frac{35}{16} + O\left(\frac{|x|}{L}\right).$$
Therefore, the corrected defect $r_{+,j}$ contains the uncancelled dispersive mismatch term:
$$r_{+,j}^{\text{disp}} = \left(\gamma_{\text{sc}} - \gamma_{\text{walk}}(3/8)\right) F_j''' = \frac{35}{16} F_j'''.$$

### Complete Table of Defect Terms and Their Bounds
Below is every term in the corrected defect $r_j = \Phi_{j+1} - U_L\Phi_j$ for $\Phi_j = u_+ F_j + u_-(\alpha F_j' + H_j)$, with its one-step lattice norm bound, its summed bound over $0 \le j < m_L$ (using $\sum_{j<m_L} w_j^{-q} = O(L\ell^{-q})$ and $\sum_{j<m_L} w_j^q = O(L W^q)$ with $W = C L^{2/3}$, $M = L^{5/6}$), and its asymptotic behavior at $\ell_1 = L^{1/3}$ and $\ell_2 = L^{1/2}$:

| Defect Term in $r_j$ | One-step bound $\| \cdot \|_{\text{lat}}$ | Summed bound $\sum_{j<m_L} \| \cdot \|_{\text{lat}}$ | Scale $\ell_1 = L^{1/3}$ | Scale $\ell_2 = L^{1/2}$ |
| :--- | :--- | :--- | :--- | :--- |
| **1. Uncancelled dispersive mismatch** $(\gamma_{\text{sc}} - \gamma_{\text{walk}}(3/8)) F_j''' u_+$ | $O_f(w_j^{-3})$ | $O_f(L \ell^{-3})$ | **$\Theta_f(1)$ (FAILS to vanish!)** | $O_f(L^{-1/2}) = o(1)$ |
| **2. Spatial variation of $\gamma_{\text{walk}}$:** $(\gamma_{\text{walk}}(3/8) - \gamma_{\text{walk}}(t_L(x))) F_j''' u_+$ | $O_f(L^{-1} w_j^{-2})$ | $O_f(\ell^{-2})$ | $O_f(L^{-2/3}) = o(1)$ | $O_f(L^{-1}) = o(1)$ |
| **3. Frozen velocity comparison:** $((v-a)F_j' + \frac{v'-a'}{2}F_j)u_+$ | $O_f(L^{-3} w_j^2)$ | $O_f(L^{-2} W^2)$ | $O_f(L^{-2/3}) = o(1)$ | $O_f(L^{-2/3}) = o(1)$ |
| **4. Frozen higher-drift terms:** $(-v^2 F_j''/2 + v^3 F_j'''/6) u_+$ | $O_f(L^{-2} + L^{-3})$ | $O_f(L^{-1}\log L)$ | $O_f(L^{-1}\log L) = o(1)$ | $O_f(L^{-1}\log L) = o(1)$ |
| **5. Scalar time-step remainder:** $E_j u_+$ (from $\int_0^1 (1-\xi)G^2 F_{j+\xi} d\xi$) | $O_f(L^{-2} + L^{-1}w_j^{-3} + w_j^{-6})$ | $O_f(L^{-1}\log L + \ell^{-3} + L\ell^{-6})$ | $O_f(L^{-1}\log L) = o(1)$ | $O_f(L^{-1}\log L) = o(1)$ |
| **6. Route Taylor remainder ($p+q=4$):** $p=0, q=4$ ($F_j^{(4)}$) | $O_f(w_j^{-4})$ | $O_f(L \ell^{-4})$ | $O_f(L^{-1/3}) = o(1)$ | $O_f(L^{-1}) = o(1)$ |
| **7. Route Taylor & mixed terms:** $1 \le p \le 3, 1 \le q \le 3$ ($p+q \le 4$) | $O_f(L^{-1}w_j^{-1} + L^{-2}w_j^{-1} + L^{-3}w_j^{-1})$ | $O_f(\ell^{-1})$ | $O_f(L^{-1/3}) = o(1)$ | $O_f(L^{-1/2}) = o(1)$ |
| **8. Route Taylor pure profile terms:** $(p,q) \in \{(2,0),(3,0),(4,0)\}$ | $O_f(L^{-2})$ | $O_f(L^{-1}\log L)$ | $O_f(L^{-1}\log L) = o(1)$ | $O_f(L^{-1}\log L) = o(1)$ |
| **9. First correction time/space residual:** $\alpha(F_{j+1}' - F_j' + v F_j'' - \frac{v^2}{2}F_j''')u_-$ and $(U_L - U_{\text{frozen}})(u_-\alpha F_j')$ | $O_f(L^{-1}w_j^{-1} + w_j^{-4})$ | $O_f(\ell^{-1} + L\ell^{-4})$ | $O_f(L^{-1/3}) = o(1)$ | $O_f(L^{-1/2}) = o(1)$ |
| **10. Second correction time increment:** $(H_{j+1}-H_j)u_-$ | $O_f(L^{-1}\sqrt{M w_j}(L^{-1}+w_j^{-3}))$ | $O_f(\frac{\sqrt{MW}}{L} + \sqrt{M}\ell^{-5/2})$ | $O_f(L^{-1/4}) = o(1)$ | $O_f(L^{-1/4}) = o(1)$ |
| **11. Second correction spatial Taylor remainder:** $\sup_{|d|\le 7}\|H_j''(\cdot+d)\|_{\text{lat}}$ | $O_f(L^{-1}(w_j^{-1} + \sqrt{w_j}M^{-3/2}))$ | $O_f(\ell^{-1} + \sqrt{W}M^{-3/2})$ | $O_f(L^{-1/3}) = o(1)$ | $O_f(L^{-1/2}) = o(1)$ |
| **12. Second correction coin variation:** $L^{-1}\sup_{|d|\le 7}\|H_j(\cdot+d)\|_{\text{lat}}$ | $O_f(L^{-2}\sqrt{M w_j})$ | $O_f(L^{-1}\sqrt{MW})$ | $O_f(L^{-1/4}) = o(1)$ | $O_f(L^{-1/4}) = o(1)$ |
| **13. Second correction leftover bump source:** $-u_- v_- a_j \rho_M$ | $O_f(L^{-1}\sqrt{w_j/M})$ | $O_f(\sqrt{W/M})$ | $O_f(L^{-1/12}) = o(1)$ | $O_f(L^{-1/12}) = o(1)$ |

* **Conclusion for $\ell_1 = L^{1/3}$ (Target A):** Because $\gamma_{\text{sc}} - \gamma_{\text{walk}}(3/8) = \frac{35}{16} \ne 0$, Term 1 is $\frac{35}{16} F_j''' u_+$, whose summed norm is $\Theta_f(L\ell_1^{-3}) = \Theta_f(1)$ and does **not** vanish. (Indeed, the exact walk converges at $\ell_1 = L^{1/3}$ to the scalar evolution with $\gamma = -35/32$, i.e., $s_* = -35/48$, whereas Documents 3–4 prove scalar comparison for $s_* = +35/48$).
* **Conclusion for $\ell_2 = L^{1/2}$ (Target B):** At $\ell_2 = L^{1/2}$, even the uncancelled dispersive term $\frac{35}{16} F_j''' u_+$ has summed norm $O_f(L \ell_2^{-3}) = O_f(L^{-1/2}) = o(1)$ for every fixed admissible $f$! Every single term in the table sums to $o(1)$ at $\ell_2 = L^{1/2}$.

---

## Obligation 7: Passage from Norm Estimate to Detector Probability at $m_L$ (Document 2 §4 & Document 7)

By the discrete Duhamel formula (Document 7 §2):
$$U_L^{m_L}\psi_{L,\ell,f} - \Phi_{m_L} = U_L^{m_L}(\psi_{L,\ell,f} - \Phi_0) - \sum_{j=0}^{m_L-1} U_L^{m_L-1-j} r_j.$$
Since $P_L$ is an orthogonal projection ($\|P_L\| \le 1$) and $U_L$ is unitary ($\|U_L\| = 1$), the triangle inequality gives:
$$\left\| P_L U_L^{m_L}\psi_{L,\ell,f} - P_L \Phi_{m_L} \right\|_{\text{lat}} \le \|\psi_{L,\ell,f} - \Phi_0\|_{\text{lat}} + \sum_{j=0}^{m_L-1} \|r_j\|_{\text{lat}}.$$
Whenever $\sum_{j<m_L} \|r_j\|_{\text{lat}} = o(1)$ and $\|\psi_{L,\ell,f} - \Phi_0\|_{\text{lat}} = o(1)$, we have $\|P_L U_L^{m_L}\psi_{L,\ell,f} - P_L \Phi_{m_L}\|_{\text{lat}} = o(1)$.
At site $x \in I_L \cap \mathbb{Z}$, $u_+(t_L(x))$ and $u_-(t_L(x))$ are orthonormal in $\mathbb{C}^2$, and $P_L$ retains both spin components, so:
$$\|P_L \Phi_{m_L}\|_{\text{lat}}^2 = \|P_L(u_+ F_{m_L})\|_{\text{lat}}^2 + \|P_L(u_-(\alpha F_{m_L}' + H_{m_L}))\|_{\text{lat}}^2.$$
The second term is bounded by $\|\alpha F_{m_L}' + H_{m_L}\|_{\text{lat}}^2 = O_f((w_{m_L}^{-1} + L^{-1}\sqrt{M w_{m_L}})^2) = O_f(L^{-1/2}) = o(1)$.
By the sampling theorem of Document 7 (§1), the first term satisfies:
$$\|P_L(u_+ F_{m_L})\|_{\text{lat}}^2 = \sum_{x \in I_L \cap \mathbb{Z}} |F_{m_L}(x)|^2 = \int_{I_L} |F_{m_L}(x)|^2\,dx + O_f(w_{m_L}^{-1}) = p_{\text{sc}}(L,\ell,f) + o(1).$$
Since $\|P_L U_L^{m_L}\psi_{L,\ell,f}\|_{\text{lat}} \le 1$ and $\|P_L \Phi_{m_L}\|_{\text{lat}} \le 1 + o(1)$, the inequality $|a^2 - b^2| \le (a+b)|a-b|$ gives $|p_{\text{ex}}(L,\ell,f) - p_{\text{sc}}(L,\ell,f)| = o(1)$. **Obligation 7 is verified.**

---

## Obligation 8: Consistency with the Scalar Quantities of Documents 3–4

Let us check that the scalar quantities and properties used in Document 2 match Documents 3–4:
1. **Window, time, and normalization:** Document 1 and Document 2 use $I_L = [R_L, 2R_L]$ with $R_L = L^{1/2}$, $\kappa = 1/2$, and $m_L = \lfloor (L/\kappa)\log(R_L/\ell_1)\rfloor = \lfloor (L/3)\log L\rfloor$. The scalar initial state $F_0(x) = \ell^{-1/2}f(x/\ell)/\|f\|_2$ has unit $L^2(\mathbb{R})$ norm, and $p_{\text{sc}}(L,\ell,f) = \int_{I_L} |F(x,m_L)|^2\,dx = M_{L,j}$ is the exact window mass defined and analyzed in Documents 3 and 4.
2. **Additional scalar property used in Document 2 §1:** Document 2 uses the uniform Schwartz envelope bounds $\|\partial_x^q F(s)\|_2 \le C_{q,f} w_s^{-q}$ and $\|(1+|x|/w_s)^p \partial_x^q F(s)\|_1 \le C_{p,q,f} w_s^{1/2-q}$. In Document 4 (§1), it is proved that $F(s,x) = w_s^{-1/2} (e^{i s_j(\tau) q^3} \tilde{f})(x/w_s)$ where $\tilde{f} = f/\|f\|_2 \in C_c^\infty((-2,-1)) \subset \mathcal{S}(\mathbb{R})$, $0 \le s_j(\tau) \le \frac{\gamma\lambda_j}{3\kappa}$ lies in a fixed compact interval $[0, 35/48]$, and "Dilation and the cubic Fourier multiplier preserve Schwartz space." Because $s \mapsto e^{is q^3}\tilde{f}$ is continuous from the compact interval $[0, 35/48]$ into the Fréchet space $\mathcal{S}(\mathbb{R})$, all Schwartz seminorms of $g_s = e^{is_j(s/L)q^3}\tilde{f}$ are uniformly bounded, from which the rescaled $L^2$ and weighted $L^1$ bounds in Document 2 §1 follow immediately by change of variables $x = w_s z$.
3. **Effect of the sign error $\gamma_h = -35/32$ on the scalar results:**
   Because the exact walk has $\gamma_h = -35/32$, its true scalar limit at scale $\ell_1 = L^{1/3}$ is governed by the generator with $\gamma = -35/32$, so $s_1(\tau_L) \to -s_* = -35/48$, and the convolution kernel is:
   $$K_{-s_*}(d) = \frac{1}{2\pi}\int_{\mathbb{R}} e^{i(-s_* p^3 - dp)}\,dp = (3s_*)^{-1/3} \operatorname{Ai}\!\left(+\frac{d}{(3s_*)^{1/3}}\right).$$
   Notice the critical physical difference: for $y \in (-2,-1)$ and $z \in (1,2)$, the propagation distance is $d = z - y \in (2,4) > 0$. With the erroneous sign $\gamma = +35/32$ of Document 4, the Airy argument was $-d/(3s_*)^{1/3} < 0$ (the oscillatory head of the Airy wave packet, moving to the right). With the true walk sign $\gamma_h = -35/32$, the Airy argument on $d \in (2,4)$ is $+d/(3s_*)^{1/3} > 0$, which is the **exponentially decaying tail** of the Airy function (since the cubic dispersion $-35/32 k^3$ has negative group velocity $\partial_k(-\frac{35}{32}k^3) = -\frac{105}{32}k^2 \le 0$, bending the wave packet to the left, whereas only the Airy tail penetrates to the right!).
   Nevertheless, $\operatorname{Ai}(+d/(3s_*)^{1/3}) > 0$ is strictly positive on all of $(0,\infty)$ (and entire), so the analyticity / identity-theorem proof in Document 4 ("Stronger conclusion for each fixed profile") **still holds verbatim** when $s_*$ is replaced by $-s_*$!

---

# 3. Finite-Size Assessment

We evaluate options (a), (b), and (c) for the numerical results of Documents 9–12:
* **(c) Does the implementation mismatch the frozen protocol?** **No.** Checking Document 12 (`compute_dispersive_horizon_finite_readout.py`):
  - The coin angles are $\theta(x) = \arccos\sqrt{3/8 + \tanh(x/L)/16}$ (`angles`), applied in the sequence $(-2\theta, \theta, \theta, -2\theta, \theta, \theta)$ at the exact departure site of each stage before shifting (`make_coins`, `step`, and verified against `reference_step`), followed by the global left shift $L_-$ (`result[:, :-1] = state[:, 1:]`).
  - The preparation uses the exact witness bump $f_*(z) \propto \exp(-1/(1-16(z+3/2)^2))$ (`envelope`), normalized in $\ell^2(\mathbb{Z})$ at $t=0$, with the exact outgoing polarization $u_+(x) = (\cos\theta(x), \sin\theta(x))^T$ (`polarization == "outgoing"`).
  - The readout time is $m_L = \lfloor (L/3)\log L \rfloor$ and the detector window is the closed integer interval $[ \lceil \sqrt{L} \rceil, \lfloor 2\sqrt{L} \rfloor ] = I_L \cap \mathbb{Z}$ (`(math.isqrt(length - 1) + 1, math.isqrt(4 * length))`).
  Thus there is **no mismatch** between the implementation (for `outgoing`) and the frozen protocol.
* **(a) Do the data contradict any explicit inequality of the proof at those sizes?** **No.** The proof in Document 2 only derives asymptotic $O_f(\cdot)$ bounds containing unspecified constants $C_f$ (and slow decay rates such as $O_f(L^{-1/12})$ and $O_f(L^{-1/3})$); it states no explicit numerical inequality at $L \le 128$.
* **(b) Are the data compatible with an asymptotic convergence not yet visible?** **Yes.** Moreover, our finding in Obligation 2 explains why the limiting value at $\ell_1 = L^{1/3}$ is so small! Because $\gamma_h = -35/32 < 0$, the packet at $\ell_1 = L^{1/3}$ reaches the window $z \in [1,2]$ via the *evanescent Airy tail* $(3s_*)^{-1/3}\operatorname{Ai}(+(z-y)/(3s_*)^{1/3})$ rather than the oscillatory peak. For $y \approx -1.5$ and $z \in [1,2]$, $d = z-y \in [2.5, 3.5]$, $(3s_*)^{1/3} = (35/16)^{1/3} \approx 1.298$, so $d/(3s_*)^{1/3} \in [1.92, 2.70]$, where $\operatorname{Ai}(1.92) \approx 0.037$ and $\operatorname{Ai}(2.70) \approx 0.006$. Thus the true asymptotic limit $\lim_{L\to\infty} p_{\text{ex}}(L, L^{1/3}, f_*)$ is strictly positive (since $f_* \ge 0$ and $\operatorname{Ai} > 0$ on $\mathbb{R}_+$) but numerically very small ($\sim 10^{-4}$), while at $L \le 128$ the finite-lattice sampling/gradient transients ($O(L^{-1/3})$ to $O(L^{-1})$) at $\ell_2 = L^{1/2}$ ($\approx 0.022$ at $L=128$, decaying as $L$ grows) still exceed this small positive limit.

---

# 4. Final Verdicts for A and B

### Verdict for B: **PASS**
At scale $\ell_2 = L^{1/2}$, for **each fixed admissible profile $f$**, the proof in Document 2 is valid as written:
1. The scalar window probability satisfies $p_{\text{sc}}(L, L^{1/2}, f) = O_f(L^{-1}) \to 0$ (Document 4).
2. In the dynamical transfer (Document 2), even though the cubic coefficient $\gamma_h = -35/32$ has the opposite sign from $\gamma_{\text{sc}} = +35/32$, at scale $\ell_2 = L^{1/2}$ the entire cubic dispersive term in both the scalar generator and the walk expansion is negligible: $\|F_j'''\|_{\text{lat}} = O_f(w_j^{-3})$ sums over $j < m_L$ to $O_f(L \ell_2^{-3}) = O_f(L^{-1/2}) = o(1)$.
3. All other defect terms (including the first correction $u_-\alpha F_j'$ cancelling $B_c F_j''$, and the second correction $u_- H_j$ cancelling $-\theta_L' F_j u_-$) are proved to sum to $o(1)$ in $\ell^2$ norm, and the initial and readout mismatches are $o(1)$. Hence $|p_{\text{ex}}(L, L^{1/2}, f) - p_{\text{sc}}(L, L^{1/2}, f)| = o(1)$, proving $p_{\text{ex}}(L, L^{1/2}, f) \to 0$.

### Verdict for A: **REPAIR** (or **FAIL** of the proof as presented, with an immediate local repair)
* **Why the proof fails as presented:** Document 3 (§3), Document 4, and Document 5 (§3) use $\gamma_h = +35/32$ instead of the true value $\gamma_h = \gamma_{\text{walk}}(3/8) = -35/32$ for the walk $U_L = L_- W^2$. Because of this sign error, the scalar trajectory $F_j$ used in Document 2 evolves with generator $\gamma_{\text{sc}} = +35/32$, leaving an uncancelled defect term $(\gamma_{\text{sc}} - \gamma_{\text{walk}}(3/8)) F_j''' u_+ = \frac{35}{16} F_j''' u_+$ in $r_{+,j}$ whose accumulated norm at $\ell_1 = L^{1/3}$ is $\Theta_f(L\ell_1^{-3}) = \Theta_f(1) \ne o(1)$. Thus $p_{\text{ex}}(L, L^{1/3}, f_*)$ does **not** converge to the scalar mass $p_{\text{sc}}^{(\gamma = +35/32)}(L, L^{1/3}, f_*)$ defined in Document 1 and Document 3.
* **Concrete local repair:** Replace $\gamma = +35/32$ by the true cubic coefficient $\gamma_h = -35/32$ (and thus $s_* = +35/48$ by $s_* = -35/48$) in the scalar reference solution $F_j$ of Documents 2, 4, and 5:
  1. With $\gamma_{\text{sc}} = \gamma_h = -35/32$, the difference $\gamma_{\text{sc}} - \gamma_{\text{walk}}(t_L(x))$ is genuinely $O(|x|/L)$, so its one-step contribution to $r_{+,j}$ is $O_f(L^{-1}w_j^{-2})$ and its sum over $j < m_L$ is $O_f(\ell_1^{-2}) = O_f(L^{-2/3}) = o(1)$. All other bounds in Documents 2, 5, and 7 depend only on $|\gamma_h|$ and remain unchanged, yielding $|p_{\text{ex}}(L, L^{1/3}, f) - p_{\text{sc}}^{(\gamma = -35/32)}(L, L^{1/3}, f)| = o(1)$.
  2. In Document 4 (§A), replacing $s_* = 35/48$ by $-s_* = -35/48$ replaces the convolution kernel $K_{s_*}(d) = (3s_*)^{-1/3}\operatorname{Ai}(-d/(3s_*)^{1/3})$ by $K_{-s_*}(d) = (3s_*)^{-1/3}\operatorname{Ai}(+d/(3s_*)^{1/3})$. Because $\operatorname{Ai}(+d/(3s_*)^{1/3})$ is strictly positive for all $d > 0$ (and entire in $d \in \mathbb{C}$), and $f_* \ge 0$ is nontrivial on $(-2,-1)$, the limiting scalar mass is directly strictly positive:
     $$\lim_{L\to\infty} p_{\text{ex}}(L, L^{1/3}, f_*) = \int_1^2 \left( \int_{-2}^{-1} (3s_*)^{-1/3} \operatorname{Ai}\!\left(\frac{z-y}{(3s_*)^{1/3}}\right) f_*(y)\,dy \right)^2 dz > 0$$
     (and likewise $>0$ for every fixed nonzero admissible $f$ by the identity-theorem argument of Document 4).

### Single Most Important Open/Flawed Obligation
**Obligation 2 / Obligation 6 (Sign of the cubic dispersion coefficient $\gamma_h$ at $\ell_1 = L^{1/3}$):** Fixing the sign error $\gamma_h = -35/32$ (instead of $+35/32$) in the scalar reference generator $G = -a\partial_x - a'/2 + \gamma_h \partial_x^3$ so that the $O(w_j^{-3})$ cubic dispersion term in the one-step defect $r_{+,j}$ cancels at scale $\ell_1 = L^{1/3}$.
