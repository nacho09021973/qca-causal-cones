<!-- Procedencia (escrita por ~/herramientas/revision/revision_ciega.sh @ 4a4fccaecc259da07956a30c50ea620f7e21ebd9; lo que sigue a la cabecera es la respuesta sin editar)
script sha256 0bd5b169c5a1662e022af9b3d1a8d816f1dae50a2c2b6a347aa3b19c89bb14e0; biblioteca sha256 af8f09a6b0e93f91a9b34ccbeba6ef48360e8cd5c6971616365fbd9c0528d51c
estado: COMPLETED; salida: 0; motivo de fin: cli_exit_0 (estado operativo, no validación del contenido)
modelo: gpt-6-astra, esfuerzo: high, vía: codex exec sellado (codex-cli 0.175.0)
inicio: 2026-12-10T12:08:43Z  fin: 2026-12-10T12:13:13Z
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/reports/2026-12-09--dispersive-horizon-cubic-quintic-comparison.md ; último commit observado: 8bb247b ; sha256 de la copia enviada 90fa99f2aad3f5c40b8edabe70d0d316fb7f46bd290e940fc5be66cc5f7297ce
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/reports/2026-12-09--dispersive-horizon-cubic-quintic-transfer-audit.md ; último commit observado: 4941e65 ; sha256 de la copia enviada 3cf47d8ef3782fecaa57e1b21af1bb5ec8a80bd97b60356c19fa5ca1944eb2d6
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/theory/DISPERSIVE_HORIZON_CUBIC_READOUT_GATE.md ; último commit observado: 9d08b76 ; sha256 de la copia enviada 1d50d9750a393ff3aa3b12cd8afd36815a4d6b3d3884e4fe37a0d20b929e4a43
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/theory/DISPERSIVE_HORIZON_V0_QUINTIC_DETECTOR_GATE.md ; último commit observado: 1bbaef4 ; sha256 de la copia enviada e805f65bd8fb44ee2c342d24c0b1c5f971dd4826d1f12c0e7c758c4c30c91101
entrada_astra.txt sha256 d1772060d3f41c1260b72790354862d0e3371f51f1e769cadaebec49ec4d482b
respuesta sha256 3f060a3ae8a0c31488d5ae9e191708ca3e87f48d09c36dc703ade9e4d071eacd
-->

| Prioridad | Veredicto |
|---|---|
| 1. Transferencia desde la regla exacta | **INCONCLUSIVE** |
| 2. Primitiva y sumabilidad | **PASS como estimación del perfil candidato**, bajo las cotas declaradas de los coeficientes lentos |
| 3. Ley límite y ventana | **PASS para el perfil escalar** |
| Casilla de \(U_L\) exacto | **INCONCLUSIVE** |

No encuentro una divergencia en las cotas propuestas. Sí falta una pieza necesaria para transferirlas a \(U_L\): los adjuntos no contienen las matrices que definen \(W\), las rutas originales ni el símbolo congelado completo. La denominación \(U_L=L_-W^2\) remite a material heredado que no está adjunto. Por tanto, no puedo comprobar independientemente sus coeficientes ni su marco de banda. Los valores exactos del símbolo y su identificación con esta regla quedan **[UNVERIFIED]** en esta revisión.

La comprobación central sobre el logaritmo resulta favorable: **en las cuatro estimaciones de la primitiva señaladas por el encargo se puede conservar \(Q_j\)**. Su contribución conjunta admite \(O(L^{-1/20})\), sin el logaritmo de la cota publicada.

**1. Expansión y transferencia: INCONCLUSIVE**

**Coordenada.** Es correcta, para el transporte declarado. Escribamos
\[
a(x)=r'(x)=\cosh(x/L)=\sqrt{1+(r/L)^2},
\qquad F^{x}(x)=a(x)^{1/2}F^{r}(r(x)).
\]
Esta transformación conserva la norma. Si \(\mathcal U F^x=F^r\),
\[
\mathcal U\partial_x\mathcal U^{-1}
=a\partial_r+\frac{r''}{2r'}.
\]
Además,
\[
\mathcal U\left(-v\partial_x-\frac{v'}2\right)\mathcal U^{-1}
=-va\,\partial_r-\frac12\partial_r(va).
\]
Como \(va=r/(2L)\), resulta exactamente
\[
-\frac r{2L}\partial_r-\frac1{4L}.
\]
No hay error de signo ni de semidensidad.

**Momentos.** También son correctos. Primero, la acotación de \(b_t\) no es circular:
\[
\int_0^m w_t^{-5}\,dt=O(L\ell^{-5})=O(1),
\]
\[
\int_0^m \frac{s_t}{Lw_t^2}\,dt
=O(S\ell^{-2})=O(1).
\]
Para \(h,q\) fijos, Plancherel reduce el momento a derivar \(h\) veces
\[
p^q e^{i(s_tp^3+b_tp^5)}\widehat f_*(p).
\]
Cada derivación introduce polinomios en \(p\) con coeficientes \(O(S)\). Puesto que \(\widehat f_*\) es Schwartz,
\[
\|r^h\partial_r^qF_t^r\|_2
\le C_{h,q}(w_tS)^h w_t^{-q}.
\]
El factor quíntico no exige otra escala. Cauchy–Schwarz con un peso integrable de escala \(Q_t=w_tS\) da el factor adicional \(\sqrt{Q_t}\) en \(L^1\), también con pesos de cualquier orden fijo.

**Muestreo.** La desigualdad de celda es válida para \(h\in H^1(\mathbb R)\), uniformemente en el desplazamiento. Debe aplicarse a la función en \(x\), porque las muestras siguen siendo los sitios físicos.

El Jacobiano no es uniformemente próximo a uno en toda la recta, pero esto no invalida el argumento. En la derivada física aparecen
\[
a\partial_r,\qquad \frac{r}{2L^2a}.
\]
Sus factores adicionales se controlan mediante momentos en \(r/L\). Por ejemplo,
\[
\|a\partial_r F_t^r\|_2
\lesssim w_t^{-1}(1+Q_t/L).
\]
Como \(Q_t/L=o(1)\), no se pierde ninguna potencia positiva de \(L\). El argumento correcto usa los momentos globales; no supone que el perfil tenga soporte en \(|r|\lesssim Q_t\).

**Coeficiente cúbico.** Aquí aparece la primera identificación con el símbolo exacto que no puedo verificar con los adjuntos.

Condicionalmente a un coeficiente físico \(\gamma(y)\) suave, el coeficiente principal después de conjugar es
\[
\widetilde\gamma(\eta)
=\gamma(\operatorname{arsinh}\eta)(1+\eta^2)^{3/2},
\qquad \eta=r/L.
\]
Por tanto,
\[
\widetilde\gamma(\eta)=\gamma_0+\gamma_1\eta+O(\eta^2).
\]
La fórmula del informe es correcta si se entiende así; no basta con sustituir \(x\) por \(r\) en \(\gamma\).

El resto cuadrático satisface, por paso,
\[
\|(\widetilde\gamma-\gamma_0-\gamma_1r/L)\partial_r^3F_t^r\|_2
\lesssim L^{-2}Q_t^2w_t^{-3}
=L^{-2}S^2w_t^{-1}.
\]
Su suma es
\[
O(L^{-1}S^2\ell^{-1})=O(L^{-2/5}).
\]

La absorción lineal tiene el signo y el grado correctos:
\[
\widehat{z\partial_z^3G}
=\partial_p(p^3\widehat G),
\]
\[
\partial_p(p^3e^{i(sp^3+bp^5)}\widehat f_*)
=e^{i(sp^3+bp^5)}
\left(3p^2\widehat f_*+p^3\widehat f_*'
+i3sp^5\widehat f_*+i5bp^7\widehat f_*\right).
\]
El término \(i3sp^5\) se incorpora exactamente en \(b'_t\). Los demás cuestan \(O(L^{-1}w_t^{-2})\), con los correspondientes factores \(Q_t^h\) en normas ponderadas. Suman \(O(\ell^{-2})\).

Los términos inferiores producidos por la conjugación también son sumables. Por ejemplo, el coeficiente de \(\partial_r^2\) procedente de \(\partial_x^3\) es proporcional a \(ar/L^2\), que da una suma \(O(S/(L\ell))\).

**Productos de \(\lambda-1\).** La contabilidad funciona si la fase congelada tiene los términos declarados. Conviene escribir la cota completa:
\[
O\!\left(L^{-2}S^2+L^{-1}S w_t^{-3}+w_t^{-6}\right).
\]
Los tres sumandos cubren, respectivamente, \(v^2k^2\), \(v\gamma k^4\) y \(\gamma^2k^6\). El último pertenece al resto de grado seis; no debe desaparecer de la explicación porque no contiene \(v\).

En esta escala puede absorberse numéricamente en el primer sumando, pues
\[
w_t^{-6}\le\ell^{-6}\asymp S^2/L^2.
\]
Conservarlo separado da la suma más informativa:
\[
O(L^{-1}S^2\log L+S\ell^{-3}+L\ell^{-6})=o(1).
\]

**Taylor temporal.** La cota propuesta es consistente y se obtiene del perfil explícito. La dilatación aplicada al perfil cuesta \(O(S/L)\), mientras que
\[
s'_t=O(w_t^{-3}),\qquad
b'_t=O(w_t^{-3}),
\]
usando \(Sw_t/L=o(1)\). Al derivar otra vez, los términos mixtos se absorben mediante \(2ab\le a^2+b^2\); las derivadas de \(s'_t,b'_t\) tienen cotas menores. Así,
\[
\|\partial_t^2F_t\|_2
\lesssim (S/L)^2+w_t^{-6}.
\]
La suma es
\[
O(L^{-1/5}\log L).
\]
Este logaritmo es distinto del de la primitiva: aquí la cota \((S/L)^2\) no conserva una potencia creciente de \(w_t\).

**Rutas, marco y gradientes.** La distancia \(L^{9/10}\) no destruye por sí misma la uniformidad. Si las matrices de ruta son suaves en un entorno fijo de \(y=0\), entonces sus desplazamientos \(y+c/L\) admiten un Taylor uniforme allí. Una separación uniforme de las velocidades del símbolo reducido también daría el marco analítico y
\[
(S-\lambda_+I)P_4=O(k^6).
\]

Pero los adjuntos no permiten comprobar esas hipótesis para las matrices originales. Tampoco permiten reconstruir \(J_d\), el marco \(P_4\), ni la fuente opuesta \(g\). La identidad de unitariedad
\[
B+B^\top=-\partial_y A
\]
sí explica algebraicamente \(-v'/2\), una vez justificada la expansión de rutas y la identificación de \(A\). No sustituye esa justificación.

Además, una prueba únicamente local debe tratar las colas. Los momentos disponibles permiten hacerlo: fuera de un entorno fijo de tamaño \(L\), la norma es \(O((Q_t/L)^N)\). Incluso usando la anchura máxima durante todos los pasos,
\[
O(L\log L\,(Q/L)^N)=o(1)
\]
para \(N>10\). Hay margen suficiente, pero este paso debe figurar en la transferencia.

**Reparación mínima:** adjuntar la definición matricial de \(U_L\) y una expansión verificable que identifique velocidades, coeficientes hasta grado cinco, marco y ambos gradientes, con restos uniformes y sus cotas ponderadas. No hace falta cambiar las escalas propuestas.

**2. Primitiva: PASS bajo las hipótesis de coeficientes declaradas**

Para evitar confundir los dos \(b\), llamo \(\beta(x)=g(x)/v_-(x)\) al coeficiente de la fuente.

Hay una precaución necesaria al obtener la ecuación física: **no** se puede interpretar directamente \(b'_tw_t^5\) como un coeficiente quíntico uniformemente acotado, porque contiene
\[
3\gamma_1s_tw_t^3/L,
\]
que puede crecer. Hay que devolver esa contribución al término cúbico lineal y dejar en \(E_t\) los tres términos residuales calculados arriba. Con esa reconstrucción, la ecuación del documento 2 y sus cotas para \(E_t\) son compatibles con el perfil explícito.

Dada esa ecuación,
\[
h_t=\beta F_t/L,\qquad
J_t=L^{-1}\left(-\beta vF_t+
\beta\sum_{q=1}^5d_q\partial_x^{q-1}F_t\right),
\]
la identidad es exacta si se define
\[
R_t=\frac1L\left[
\left(\beta'v+\frac12\beta v'+\beta d_0\right)F_t
-\sum_{q=1}^5(\beta d_q)'\partial_x^{q-1}F_t
+\beta E_t
\right].
\]
Esto comprueba tanto el signo como los términos de la regla del producto.

El decaimiento del perfil y de sus derivadas implica \(J_t(\pm\infty)=0\), para los coeficientes lentos acotados considerados. Entonces
\[
\int J_t'=0,\qquad T_L(J_t')=J_t
\]
exactamente.

Las cotas resultantes son
\[
\|J_t\|_{\rm lat}
\lesssim L^{-1}(Q_t/L+w_t^{-2}),
\]
\[
\|R_t\|_2\lesssim L^{-2},\qquad
\|R_t\|_{1,\mathrm{pond}}\lesssim L^{-2}\sqrt{Q_t}.
\]
El núcleo de \(T_L\) da
\[
\|T_LR_t\|_2
\lesssim L^{-2}\big(\sqrt{LQ_t}+Q_t\big)
\lesssim L^{-2}\sqrt{LQ_t}.
\]
La identidad
\[
(T_LR_t)'=R_t-\left(\int R_t\right)\rho_L
\]
permite aplicar muestreo sin empeorar esa escala.

Para la comprobación central, como \(S\) es fijo respecto de \(j\),
\[
\sum_{j<m}Q_j^\alpha=O(LQ^\alpha)\quad(\alpha>0),
\qquad
\sum_{j<m}w_j^{-p}=O(L\ell^{-p})\quad(p>0).
\]
De aquí:

| Término | Cota por paso conservando \(Q_j\) | Suma |
|---|---:|---:|
| \(J_j\) | \(Q_j/L^2+L^{-1}w_j^{-2}\) | \(O(Q/L+\ell^{-2})\) |
| \(T_LR_j\) | \(L^{-3/2}\sqrt{Q_j}\) | \(O(\sqrt{Q/L})\) |
| Fuente ancha \(\mu_jv_-\rho_L\) | \(L^{-3/2}\sqrt{Q_j}\) | \(O(\sqrt{Q/L})\) |
| Rutas: \(L^{-1}H_j\) | \(L^{-3/2}\sqrt{Q_j}\) | \(O(\sqrt{Q/L})\) |

En la tercera fila se usa \(|\mu_j|\lesssim L^{-1}\sqrt{Q_j}\). En la cuarta,
\[
\|H_j\|\lesssim L^{-1}\sqrt{LQ_j}.
\]
La anchura auxiliar fija \(L\) no obliga a sustituir \(Q_j\) por \(Q\): el otro factor procede de la fuente en el instante \(j\).

Por tanto, **ninguno de esos cuatro términos necesita el logaritmo**:
\[
O(Q/L+\ell^{-2}+\sqrt{Q/L})
=O(L^{-1/20}).
\]
No encuentro una potencia oculta que cierre el margen. Este PASS verifica el mecanismo de la primitiva; la identificación de \(\beta\) con la fuente del paseo exacto sigue dependiendo de la prioridad 1.

**3. Ley límite: PASS para el perfil escalar**

El signo es positivo. Con la inversa \(e^{-ipz}\), la fase es \(sp^3-pz\); su condición estacionaria es \(z=3sp^2\). La función característica lo confirma sin depender de esa interpretación.

Si \(Z_m\) tiene densidad \(|G_m(z)|^2\), entonces
\[
\mathbb E e^{itZ_m/s_m}
=\int \overline{\widehat G_m(p)}
\,\widehat G_m(p+t/s_m)\,dp.
\]
La diferencia de fases cúbicas converge a \(3tp^2\). La quíntica converge a cero porque \(b_m\) está acotado y \(s_m\to\infty\). La continuidad de traslaciones en \(L^2\), seguida de convergencia dominada contra \(|\widehat f_*|^2\), da
\[
\mathbb E e^{itZ_m/s_m}
\longrightarrow
\int e^{i3tp^2}|\widehat f_*(p)|^2\,dp.
\]
Así,
\[
\frac r{w_ms_m}\Rightarrow3P^2.
\]

Integrando la ecuación declarada para \(s_t\),
\[
s_m=\frac{2\gamma_0L}{3\ell^3}
\left(1-e^{-3m/(2L)}\right)
\sim\frac{35}{48}L^{2/5},
\]
y \(w_ms_m\asymp L^{9/10}\).

Como \(P\) tiene densidad, \(\Pr(P=0)=0\). Por tanto, la ley límite tiene masa uno en \((0,\infty)\) y ningún átomo en cero. Portmanteau da masa positiva total tendente a uno y masa tendente a cero en la ventana contraída.

El paso a \(x\) requiere también tightness, proporcionada por la convergencia en ley. Si \(a_L=w_ms_m=o(L)\),
\[
\frac{x}{a_L}
=\frac L{a_L}\operatorname{arsinh}
\left(\frac{a_L}{L}\frac r{a_L}\right).
\]
Esta transformación converge a la identidad uniformemente sobre compactos. En consecuencia, \(x/a_L\) tiene la misma ley límite. Además, \(x\) y \(r\) tienen exactamente el mismo signo.

**Veredicto global: INCONCLUSIVE para \(U_L\).** La ley escalar y las sumas examinadas son compatibles con la afirmación; no he obtenido un contraejemplo. Falta verificar la expansión del paseo exacto y su identificación con la trayectoria corregida. Sin esa pieza, los adjuntos no establecen las tres conclusiones para \(U_L\), aunque sí establecen el límite del perfil candidato.