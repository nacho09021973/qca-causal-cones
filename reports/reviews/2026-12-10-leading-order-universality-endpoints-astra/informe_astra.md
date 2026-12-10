<!-- Procedencia (escrita por ~/herramientas/revision/revision_ciega.sh @ 4a4fccaecc259da07956a30c50ea620f7e21ebd9; lo que sigue a la cabecera es la respuesta sin editar)
script sha256 0bd5b169c5a1662e022af9b3d1a8d816f1dae50a2c2b6a347aa3b19c89bb14e0; biblioteca sha256 af8f09a6b0e93f91a9b34ccbeba6ef48360e8cd5c6971616365fbd9c0528d51c
estado: COMPLETED; salida: 0; motivo de fin: cli_exit_0 (estado operativo, no validación del contenido)
modelo: gpt-6-astra, esfuerzo: high, vía: codex exec sellado (codex-cli 0.175.0)
inicio: 2026-12-10T11:16:45Z  fin: 2026-12-10T11:18:18Z
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/reports/2026-12-10--dispersive-horizon-leading-order-universality-endpoints-scalar-limit.md ; último commit observado: ea313b7 ; sha256 de la copia enviada 16193628ee24495c6d685ba5f3021d30443497476066b71d677ca8893ab1b1ec
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/reports/2026-12-10--dispersive-horizon-leading-order-universality-UL-coin-identification.md ; último commit observado: 71ced8f ; sha256 de la copia enviada 09f249ac250048311d257b5943d38faffd8e19c58220fbbb535fd3b792dc01aa
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/reports/2026-11-26--dispersive-horizon-three-step-transfer.md ; último commit observado: 8e5b540 ; sha256 de la copia enviada 7e372669d0155b26c26b50e464c33a4c7d6612dcf2d5e791b01d57cda90d63b6
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/scripts/verify_dispersive_horizon_leading_order_universality_step0.py ; último commit observado: 40d2701 ; sha256 de la copia enviada e09e6ffcb40efa98aa45d1e7584babe267dd4a1ee11b3cc01e9b70ef3b88f223
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/reports/2026-12-09--dispersive-horizon-leading-order-universality-step0.md ; último commit observado: 5a5f0e7 ; sha256 de la copia enviada f71998bbd9a9d887d63f20cee037d61c1f8c6da32b470681293b3f5e4a2050f9
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/reports/2026-12-09--dispersive-horizon-leading-order-universality-step0-run-2.txt ; último commit observado: 5a5f0e7 ; sha256 de la copia enviada 35b070fd3c0fb2e877f83f3523f35d29467f058c1a06d2a02675239608875f87
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/theory/DISPERSIVE_HORIZON_CUBIC_READOUT_GATE.md ; último commit observado: 9d08b76 ; sha256 de la copia enviada 1d50d9750a393ff3aa3b12cd8afd36815a4d6b3d3884e4fe37a0d20b929e4a43
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/reports/2026-12-09--dispersive-horizon-leading-order-universality-lemma-UB.md ; último commit observado: 8c639c6 ; sha256 de la copia enviada 5c5f6c048e5d92d260ba979674055f9d9e940dff168efea81fc675b67ff14ff9
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/reports/2026-12-09--dispersive-horizon-leading-order-universality-lemma-UC.md ; último commit observado: d96cfc5 ; sha256 de la copia enviada 31ad13fd1ecac9df3569dcdd0572927fb07d416a62005e0e6781d5af7b959902
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/theory/DISPERSIVE_HORIZON_LEADING_ORDER_UNIVERSALITY_GATE.md ; último commit observado: 8625fbb ; sha256 de la copia enviada 8b3c1bc2a5405f6265bc429057caf55292f49fda129bce4aad9fa915c68dedc4
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/theory/DISPERSIVE_HORIZON_LEADING_ORDER_UNIVERSALITY_GATE_AMENDMENT_1.md ; último commit observado: 5f61b2b ; sha256 de la copia enviada 111137f62d09165ad453171d7eef132c451f36ed1eed1136ed6114cecc1e6070
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/reports/reviews/2026-12-10-leading-order-universality-repairs-astra/informe_astra.md ; último commit observado: d199407 ; sha256 de la copia enviada 9fe87d466c15bc013c8181285055f36274caacbcbbe6e6348e1caa9b7bd4198b
entrada_astra.txt sha256 13a7887a530b154703fefeddec35552d175e5444ff6ddaba2fa6ba978422134a
respuesta sha256 a874dea0b4a7dee589f2cb5475018a8946808aaa59b56e17491f0f2cf95a7cda
-->

| Unidad | Veredicto |
| --- | --- |
| Identificación de las monedas de U_L | **PASS** |
| Step 0 (obligación 0) para las anclas | **PASS** |
| Condición 5 para las anclas (deducción) | **PASS** |
| Extremos (obligación 4), por regla | **PASS** |

Revisión limitada a los textos adjuntos. No he ejecutado el verificador ni comprobado hashes o commits. El PASS de Step 0 corresponde a la identificación pendiente de sus símbolos con las anclas; el de extremos consume los enunciados reparados de U-B y U-C, bajo la Enmienda 1.

**1. Identificación de las monedas.** Las cinco filas del documento 2 coinciden con las definiciones del documento 3, §§2 y 4, y con las construcciones del documento 4:

- Para \(\theta=\arccos\sqrt t\in(0,\pi/2)\), `symC(c,s_)` es exactamente \(C(\theta)\).
- Como \(\cos2\theta=2t-1\) y \(\sin2\theta=2\sqrt{t(1-t)}\), `symC(c2,-s2)` es \(C(-2\theta)\), incluidos los signos de ambas entradas fuera de la diagonal.
- `Sz=diag(z,1/z)`, con \(z=e^{ik}\), representa \(S(k)\).
- `Win` conserva el orden \(SC(\theta)SC(\theta)SC(-2\theta)\), con el factor derecho actuando primero.
- `Usym=Win*Win/z` representa \(L_-W^2\).

He comprobado el signo Fourier directamente desde la acción espacial:
\[
(S\psi)_\uparrow(x)=\psi_\uparrow(x-1),\qquad
(S\psi)_\downarrow(x)=\psi_\downarrow(x+1).
\]
Sobre \(e^{-ikx}\), los multiplicadores son \(e^{ik}\) y \(e^{-ik}\). Asimismo, \((L_-\psi)(x)=\psi(x+1)\) produce \(e^{-ik}\). No hay inversión de signo.

La construcción exacta del horizonte proporciona una segunda comprobación:
\[
\cos\theta_h=\frac{\sqrt6}{4},\quad
\sin\theta_h=\frac{\sqrt{10}}4,\quad
\cos2\theta_h=-\frac14,\quad
-\sin2\theta_h=-\frac{\sqrt{60}}8.
\]
Son precisamente `CT`, `ST` y la primera columna de `Cm2`.

Además,
\[
QH=Cth=
\begin{pmatrix}c&-s\\s&c\end{pmatrix}_{t=3/8}
=(u_+(0),u_-(0)).
\]
Las columnas coinciden con `up`, `um` del cálculo simbólico y con la convención del marco de moneda requerida por el documento 7. El orden de las columnas es el de las pendientes \(0,-2\).

Congelar en \(y=x/L\) significa sustituir **todos** los valores de moneda de las rutas por su valor en ese mismo \(y\). Eso construye el símbolo congelado del operador definido mediante evaluación local por etapa. No afirma igualdad con el operador espacial completo: las diferencias entre sitios \(x+r\) son justamente las tratadas por U-B.

**2. Step 0 para las anclas.** La identificación anterior elimina el dato ausente. He comprobado también que los factores añadidos conservan las definiciones pertinentes:

- En \(V_0\), `B0` tiene \(\sin\phi=35/128\) y \(\cos\phi=\sqrt{15159}/128\), conforme a la rama principal del documento 7. `G` implementa \([[S_X,S_{B0}],S_X^{-1}]\).
- `tower` implementa las cuatro iteraciones \(T_{j+1}=[S_X,T_j]\); `V0q` y `W` añaden el factor en el lado y marco prescritos.
- Esos factores son constantes en \(y\), valen \(I\) en \(k=0\) y carecen de término lineal. Por ello la herencia del primer orden vale para todo \(y\), no solamente en el horizonte.

Así, 0.1 se aplica a ambos perfiles de U2: \(v=8t-3\), \(v_-=-(8t-1)\), separación al menos \(1\), \(|v_-|\ge3/2\), horizonte único y \(\kappa=1/2\). Ambos perfiles tienen las mismas monedas en \(y=0\), por lo que comparten el símbolo de horizonte usado para \(V_0\).

Los símbolos de 0.2 y 0.3 son, respectivamente, los de las modificaciones quintica y séptica declaradas. La identificación tampoco altera 0.4:
\[
\int_0^\infty c_n(\ell e^{\kappa t/L})^{-n}\,dt
=\frac{c_n\lambda^{-n}}{n\kappa}.
\]
Esto da los tiempos efectivos indicados para U2, U3 y U4. No detecto una discrepancia entre los símbolos certificados y las anclas en el alcance solicitado.

**3. Condición 5.** La deducción es correcta, con una precisión que evita depender solamente de la suavidad en un intervalo abierto: las cuatro funciones de \(t\) son suaves en un entorno del **compacto**
\[
[5/16,7/16]\subset(0,1).
\]
Por tanto, todas sus derivadas respecto de \(t\) están acotadas allí.

Las derivadas sucesivas de \(\tanh y\) son polinomios en \(\tanh y\), y están acotadas. Las de \(y/\sqrt{1+y^2}\) son funciones racionales con potencias de \(1+y^2\) en el denominador, sin singularidades reales y acotadas en ambos infinitos. La regla de la cadena, a cualquier orden fijo, proporciona entonces
\[
\sup_{y\in\mathbb R}
\left|\partial_y^m a(t(y))\right|<\infty
\]
para cada entrada de moneda \(a\) enumerada en el documento 2.

Los factores añadidos son constantes en \(y\): \(Q_h\), los generadores de \(G_\phi\) y los de ambas torres \(T4\). Finalmente, el símbolo congelado es una suma finita de términos \(A_d(y)e^{-idk}\). Las cotas anteriores controlan todas sus derivadas en \(y\), uniformemente en cualquier disco complejo fijo de \(k\). Esto establece la condición 5 para las anclas.

**4. Extremos E1–E6.** No encuentro una desigualdad faltante después de incorporar las reparaciones.

- **E1.** La lectura \(u_+(x)=u_+(x/L)\) concuerda con la polarización por sitio del documento 7. La alternativa constante \(u_+(0)\) cuesta \(O(\ell/L)\): en el soporte inicial, \(|x|\le2\ell\), y la derivada del marco está acotada. La variación total de \(|F_0|^2\) da \(|N_L^2-1|=O(\ell^{-1})\). El lift aporta \(O(\ell^{-1})\), mediante los coeficientes acotados y el muestreo de las derivadas de \(F_0\); U-C aporta \(O(L^{-1/2}\ell^{1/2})\).

- **E2.** La identidad telescópica y su desigualdad de norma son correctas. Consumen la suma de defectos de la trayectoria \(\Phi_j\) de U-C, que ya incluye los restos de U-B. Con \(g=\chi g_0\), tanto \(h_j\) como \(H_j\) están soportados en \([-2L,2L]\); para \(H_j\) también se usa la integral nula del integrando. La acción del walk sobre el corrector solo necesita monedas en \([-3,3]\) para \(L\ge2R\). No se vuelve a exigir una cota global de \(g_0\).

- **E3.** En el tiempo final, cada término del lift de orden \(a\ge1\) cuesta \(O(W^{-a})\); su suma es \(O(W^{-1})\). El corrector cuesta \(O(L^{-1/4})\). Ambas cotas corresponden a la trayectoria reparada.

- **E4.** La desigualdad entre probabilidades y norma es válida. El proyector cuenta ambos espines, de modo que
  \(\|u_+(x/L)F_m(x)\|_{\mathbb C^2}^2=|F_m(x)|^2\).
  La norma del estado aproximante es \(1+o(1)\), y el factor \(3\) es válido para \(L\) suficientemente grande.

- **E5.** La variación total y los dos términos de borde acotan el error de Riemann por \(O(W^{-1})\), incluidos extremos no enteros. Del redondeo temporal se obtiene
  \[
  e^{-\kappa/L}\sqrt L\le W\le\sqrt L,
  \]
  por lo que los extremos reescalados cambian \(O(L^{-1})\). La estimación Fourier
  \[
  \|G_{s_m}-G_{\tau_*}\|_2
  \le (2\pi)^{-1/2}|s_m-\tau_*|\,
  \|p^n\widehat f_*\|_2
  \]
  da el coste \(O(L^{1-n/2})\). No requiere \(c_n>0\).

- **E6.** Para \(n\ge3\),
  \[
  L^{-1/2}\ell^{1/2}=O(L^{-1/2+1/(2n)}),\qquad
  \ell/L=O(L^{1/n-1}),
  \]
  y estos términos, \(W^{-1}\), el error temporal y los restos reparados quedan absorbidos por
  \[
  O(L^{-1/4}+L^{-1/n}).
  \]

La dependencia corregida de \(C\) y \(L_0\) en \(\Lambda_k\) es coherente con U-B y U-C. Los pasos adicionales de los extremos utilizan cotas del marco y del lift, normas del testigo y los datos escalares de la regla fija. No encuentro otra exigencia de uniformidad que la prueba reparada no suministre. Este PASS es **por regla**, sin afirmación de uniformidad sobre \(\mathcal C\).