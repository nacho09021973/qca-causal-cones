<!-- Procedencia (escrita por ~/herramientas/revision/revision_ciega.sh @ 4a4fccaecc259da07956a30c50ea620f7e21ebd9; lo que sigue a la cabecera es la respuesta sin editar)
script sha256 0bd5b169c5a1662e022af9b3d1a8d816f1dae50a2c2b6a347aa3b19c89bb14e0; biblioteca sha256 af8f09a6b0e93f91a9b34ccbeba6ef48360e8cd5c6971616365fbd9c0528d51c
estado: COMPLETED; salida: 0; motivo de fin: cli_exit_0 (estado operativo, no validación del contenido)
modelo: gpt-6-astra, esfuerzo: high, vía: codex exec sellado (codex-cli 0.175.0)
inicio: 2026-12-10T10:11:19Z  fin: 2026-12-10T10:13:54Z
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/reports/2026-12-09--dispersive-horizon-leading-order-universality-lemma-UA.md ; último commit observado: a8f9bf9 ; sha256 de la copia enviada b8944b29724f55a9a1f928ef99c2f384eb53e929e6414fa08f361933e29babef
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/reports/2026-12-09--dispersive-horizon-leading-order-universality-lemma-UB.md ; último commit observado: 8c639c6 ; sha256 de la copia enviada 5c5f6c048e5d92d260ba979674055f9d9e940dff168efea81fc675b67ff14ff9
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/reports/2026-12-09--dispersive-horizon-leading-order-universality-lemma-UC.md ; último commit observado: d96cfc5 ; sha256 de la copia enviada 31ad13fd1ecac9df3569dcdd0572927fb07d416a62005e0e6781d5af7b959902
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/reports/reviews/2026-12-10-leading-order-universality-astra/informe_astra.md ; último commit observado: 7379f45 ; sha256 de la copia enviada 44d5a90db7a9251b6a2bb3c6c31ed40b53a5bf85bc14e046238bba810296b1f5
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/theory/DISPERSIVE_HORIZON_LEADING_ORDER_UNIVERSALITY_GATE.md ; último commit observado: 8625fbb ; sha256 de la copia enviada 8b3c1bc2a5405f6265bc429057caf55292f49fda129bce4aad9fa915c68dedc4
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/reports/2026-12-10--dispersive-horizon-leading-order-universality-endpoints-scalar-limit.md ; último commit observado: 72cd3a4 ; sha256 de la copia enviada 3b5768270d66c9c7edc2abf81b0b31f11880acb359d00c4eaf047f2113556c7f
entrada_astra.txt sha256 83f81afcaf0df598e47cbdc5c8bea33c788108b198d93380f87cba72a91ff736
respuesta sha256 a0e6b46935bf6b2cbc84043593006451dea5903dc69672891e0188983d1b133e
-->

| Unidad | Veredicto |
| --- | --- |
| R-A1 | PASS |
| R-A2 | PASS |
| R-A3 | PASS |
| R-B1 | PASS |
| R-B2 | PASS |
| R-C1 | PASS |
| R-C2 | PASS |
| Lema U-A (reparado) | PASS |
| Lema U-B (reparado) | PASS |
| Lema U-C (reparado) | PASS |

Los PASS de U-B y U-C corresponden a sus enunciados reparados: **para cada regla fija, con constantes que pueden depender de las normas locales \(\Lambda_k\)**. No resuelven el cumplimiento de las cláusulas de uniformidad del contrato. Examino esa diferencia por separado al final.

Revisión realizada únicamente sobre los textos adjuntos. No he comprobado hashes ni commits.

**1. Reparaciones locales: R-A1, R-A2, R-B2, R-C1 y R-C2.**

En U-A, punto 5, la suma está correctamente restringida a \(d\ge2\):
\[
L^{-1}\sum_{j<m}w_j^{1-d}
\le
\frac{L^{-1}\ell^{1-d}}{1-e^{-(d-1)\kappa/L}}
=O(\ell^{1-d}).
\]
La comprobación directa del caso excluido da
\[
L^{-1}\sum_{j<m}1
=\frac1\kappa\left[\left(\frac12-\frac1n\right)\log L-\log\lambda\right]
+O(L^{-1}),
\]
como ahora reconoce el documento.

U-B, paso 2(i), utiliza esa suma exclusivamente con \(q\ge2\). En el paso 2(ii) aparece \(L^{-1}w_j^{-a}\), \(a\ge1\), que también tiene decaimiento geométrico. No encuentro una utilización encubierta del caso \(d=1\).

Las cotas reparadas de U-A y U-B usan \(|s|\le|\tau_*|\). En particular, el término de U-A, punto 3, es ahora \(n|s|\), y las derivadas superiores del multiplicador \(e^{isp^n}\) producen polinomios en \(s\) que se acotan mediante potencias de \(|s|\). Ninguna estimación posterior exige \(s\ge0\). Las referencias al intervalo antiguo en el documento 6 son comentarios desactualizados sobre U-A; no aparecen como hipótesis en las pruebas reparadas.

Para R-C1, de \(\rho\ge0\) y \(\int\rho=1\) se obtiene \(0\le R_M\le1\), luego \(|K|\le1\). Además,
\[
\operatorname{supp}K(\cdot,z)
\subseteq[\min(z,-M),\max(z,M)].
\]
La longitud de ese intervalo es \(2M\) si \(|z|\le M\), y \(M+|z|\) si \(|z|>M\). En ambos casos es como máximo \(2M+|z|\). Por tanto,
\[
\|K(\cdot,z)\|_2\le\sqrt{2M+|z|}.
\]
Quedan corregidas tanto la cota puntual como la cota integral.

Para R-C2, escribiendo \(b=g/v_-\), la fórmula de Leibniz es correcta:
\[
\partial^{q-1}h_j
=
L^{-1}\sum_{r=0}^{q-1}
\binom{q-1}{r}L^{-r}b^{(r)}(x/L)
\partial^{q-1-r}F_j.
\]
Cada término tiene norma acotada por
\[
C_qL^{-1-r}w_j^{1-q+r}
=C_qL^{-1}w_j^{1-q}(w_j/L)^r.
\]
Como \(w_j\le W\le L\), la suma finita queda absorbida por \(C_qL^{-1}w_j^{1-q}\). La misma comprobación con una derivada adicional permite el muestreo. En particular, el término \(L^{-2}b'F_j\) de \(H_j''\) ya está contabilizado.

**2. R-A3: derivadas en \(y\) sin cotas de derivadas de monedas.**

El argumento funciona.

Para \(m\ge1\), \(M_y(0)=I\) implica \(\partial_y^mM_y(0)=0\). Así,
\[
\partial_y^mA_y(k)=\frac{\partial_y^mM_y(k)}{ik}
\]
tiene singularidad removible en cero. Aplicando el principio del máximo —a las formas escalares de esta matriz— resulta
\[
\sup_{y,\ |k|\le r_0}\|\partial_y^mA_y(k)\|
\le D_m/r_0.
\]
Para \(m=0\) se utiliza \(M_y-I\); la cota correspondiente ya está disponible en el primer párrafo de U-A.

La formulación de la condición 5 permite la lectura empleada en U-A. Además, **no es necesario introducir como hipótesis adicional cotas complejas de las derivadas** si se interpreta que las cotas se dan inicialmente para \(k\) real cerca de cero. En esta clase,
\[
M_y(k)=\sum_{d=-R}^R B_d(y)e^{-idk}.
\]
Evaluando en \(2R+1\) puntos reales fijos y distintos de ese entorno, una matriz de Vandermonde invertible recupera cada \(\partial_y^mB_d(y)\) a partir de las \(\partial_y^mM_y(k_\nu)\). Sus cotas proporcionan, a su vez, cotas en cualquier disco complejo fijo, mediante \(|e^{-idk}|\le e^{R|\operatorname{Im}k|}\). Esta deducción usa el grado finito y las cotas del símbolo, no las derivadas de sus factores.

Con el radio y \(\delta\) indicados,
\[
\|A_{y'}(k)-A_y(0)\|
\le C_1|k|+\frac{D_1}{r_0}|y'-y|
<g/4.
\]
Sobre \(\Gamma_y\), el resolvente de la matriz normal \(A_y(0)\) está acotado por \(2/g\); la serie de Neumann da \(4/g\) para \(A_{y'}(k)\). En \(k=0\), la perturbación desplaza cada autovalor como máximo \(g/8\): \(v(y')\) queda dentro del círculo y \(v_-(y')\) fuera. Para \(k\) complejo pequeño, la proyección conserva rango uno.

Mantener ese contorno fijo permite diferenciar el resolvente repetidamente. Se obtienen cotas uniformes de las derivadas en \(y\) de \(P\) y \(\mu\). Conservando también la reducción del radio que garantiza \(|k\mu|<1/2\), se obtienen las de \(\Omega_+\); Cauchy proporciona las de \(c_d\).

He comprobado también el paso que U-B necesita para el lift. La proyección real \(P(y,0)\) admite sobre \(\mathbb R\) un vector unitario real suave con derivadas acotadas: su derivada satisface \(u_+'=P' u_+\), y las derivadas superiores se controlan iterando. El autovector normalizado puede construirse como
\[
p(y,k)=
\frac{P(y,k)u_+(y)}
{\langle u_+(y),P(y,k)u_+(y)\rangle}.
\]
El denominador está uniformemente cerca de uno al reducir el radio. Por tanto, los coeficientes del lift y sus derivadas también quedan controlados sin \(\Lambda_k\).

**3. R-B1: localización y aplicación a U-C.**

**Región interior.** Con la cota de desplazamientos de las rutas utilizada en el paso 0,
\[
|x|\le2L,\quad |r|\le R,\quad L\ge R
\quad\Longrightarrow\quad
|(x+r)/L|\le3.
\]
Todos los segmentos empleados en el Taylor de las monedas permanecen asimismo en \([-3,3]\). Las expansiones de rutas tienen allí constantes finitas dependientes de \(\Lambda_k\).

Los restos espaciales de los pasos 1–5 son identidades o estimaciones puntuales, con coeficientes acotados, aplicadas a derivadas de \(F_j\) en desplazamientos acotados. Los restos temporales son integrales de expresiones de esa misma naturaleza. Restringir la norma al interior conserva las cotas. No se diferencia el indicador del interior: el muestreo se aplica a las funciones suaves que dominan cada término. Por ello no aparece un término de frontera.

**Región exterior.** Cada producto de una ruta tiene norma como máximo uno, por ser producto de monedas ortogonales y proyectores. Sumando las rutas,
\[
\|K_d(x)\|\le N_{\mathrm{rutas}}
\]
globalmente, sin derivadas. La constante depende del número de factores y rutas; no de las derivadas de las monedas.

La estimación exterior también incluye la derivada necesaria para muestrear. Para \(h=\theta(x/L)\partial^aF_j\),
\[
\|h\|_2\lesssim L^{-N}w_j^{N-a},\qquad
\|h'\|_2\lesssim
L^{-N}w_j^{N-a}(L^{-1}+w_j^{-1}).
\]
La segunda cota sigue aplicando la misma estimación de colas al término con \(\theta'\) y al término con \(\partial^{a+1}F_j\). Como \(w_j\ge1\) para \(L\) grande, la desigualdad de celda conserva la escala. Los coeficientes \(P_a\) se acotan puntualmente; no es necesario diferenciarlos para este paso.

Esto prueba
\[
\|\mathbf1_{|x|>2L}D_j\|_{\rm lat}
\lesssim (w_j/L)^N,
\]
incluyendo \(F_{j+1}\), pues \(w_{j+1}/w_j=e^{\kappa/L}\). Para \(N>0\),
\[
\sum_{j<m}(w_j/L)^N
\lesssim L^{1-N}W^N
=O(L^{1-N/2}).
\]
Con \(N=4\), el coste es \(O(L^{-1})\).

**Fuente e identidad de unitaridad.** En el anillo \(L<|x|\le2L\), \(g_0\) está acotada por constantes locales. Por tanto,
\[
\|L^{-1}(1-\chi)g_0u_-F_j\|_{\rm lat}
\lesssim L^{-1}(w_j/L)^N.
\]
Su suma es \(O(L^{-N/2})\), en particular \(o(1)\). Fuera del interior no hace falta estimar \(g_0\): allí se acota directamente el defecto exacto.

He vuelto a comprobar los signos del adjunto. Su coeficiente de orden \(L^{-1}\) es
\[
A_0\partial_y+\partial_yA_0+B^\dagger,
\]
mientras que el de \(W_L\) es \(-A_0\partial_y+B\). La unitaridad implica puntualmente
\[
B+B^\dagger=-\partial_yA_0.
\]
Como \(B\) es real y el marco es real y unitario,
\[
\langle u_+,(B-A_0\partial_y)u_+\rangle
=-\tfrac12\partial_yv.
\]
Es una identidad exacta del **coeficiente de primer orden**, válida en todo \(y\); no afirma que la expansión completa carezca de restos. La parte antisimétrica de \(B\) sigue sin estar controlada por esta identidad.

**Prueba con \(D_L\).** Para \(C_A(y)=R(Ay^2)\),
\[
D_L\psi(x)=R(-2Ay/L-A/L^2)\psi(x).
\]
Su símbolo congelado es \(I\), y su coeficiente de primer orden es \(-2AyJ\). En cualquier intervalo fijo \(|y|\le3\), el resto es \(O_A(L^{-2})\), y todas las derivadas de las monedas están acotadas para cada \(A\) fijo. Fuera se utiliza la cota de norma uno del operador multiplicativo.

Así, la reparación cubre \(D_LW_L^{(0)}\) para cada \(A\) fijo. La fuente pasa a
\[
g^{(A)}=\chi(g_0-2Ay)
\]
con la orientación \(u_-=Ju_+\). Sus constantes pueden crecer con \(A\), pero todos los errores sumados siguen tendiendo a cero para ese \(A\) fijo. La construcción ya no refuta la prueba localizada.

**Corrector de U-C.** El soporte de \(h_j\) está contenido en \([-2L,2L]\). El de \(\rho_M\), con \(M=L\), está en \([-L,L]\). Además,
\[
\int(h_j-a_j\rho_M)=0.
\]
Por ello \(H_j\) se anula tanto a la izquierda de \(-2L\) como a la derecha de \(2L\). Es suave; no se introduce un corte discontinuo.

En consecuencia,
\[
\operatorname{supp}W_L(u_-H_j)\subseteq[-2L-R,2L+R].
\]
Las monedas relevantes se evalúan en \(|x'|\le2L+2R\), que implica \(|x'/L|\le3\) si \(L\ge2R\). Esto cubre el paso 3 de U-C con constantes locales. Los restos integrales de Taylor también quedan confinados a esa región ampliada.

Finalmente, la localización no deja un término nuevo \(L^{-1}\) sin decaimiento. No se ha truncado \(QF_j\), por lo que no aparece un conmutador del walk con un corte de ese estado. Las derivadas del corte de la fuente entran en \(b=g/v_-\) y llevan los factores \(L^{-r}\) contabilizados en R-C2. En particular,
\[
\sum_j L^{-1}\|H_j\|_{\rm lat}
\lesssim L^{-1}\sqrt{MW}=O(L^{-1/4}),
\]
y
\[
\sum_j L^{-1}\|H_j'\|_{\rm lat}
=O(L^{-1}\log L).
\]
La fuente principal se cancela exactamente mediante \(v_-H_j'\). No encuentro otro sumando constante de orden \(L^{-1}\).

**4. Dependencia de constantes y texto del contrato.**

La descripción de la familia \(D_L\) es correcta, con la orientación del marco indicada arriba. Al variar \(A\), permanecen fijos el símbolo congelado, sus cotas, los datos espectrales y el número de factores de la familia. Sin embargo,
\[
B^{(A)}=B^{(0)}-2AyJ,\qquad
g_0^{(A)}=g_0^{(0)}-2Ay.
\]
En cualquier intervalo fijo que contenga puntos distintos de cero, estas fuentes no admiten una cota independiente de \(A\). También la fuente truncada \(\chi g_0^{(A)}\) crece con \(A\). Esto demuestra que las cotas del símbolo congelado no determinan ni acotan uniformemente esa fuente. **No demuestra que sea imposible obtener la convergencia mediante otra prueba con estimaciones uniformes.**

Los cuantificadores deben distinguirse:

- **U1** dice «para toda regla en C y todo \(\lambda>0\) fijo». Exige un límite para cada regla; no enuncia convergencia uniforme respecto de la regla.
- **La obligación 2** exige explícitamente que todas las constantes dependan de la regla solo mediante las cotas de clase.
- **La obligación 3** añade expresamente que los restos sean \(o(1)\) «uniformly in C».

La prueba reparada proporciona estimaciones de la forma
\[
C_{\mathcal C,\Lambda,\lambda,f_*}
\bigl(L^{-1/4}+L^{-1/n}\bigr),
\]
con constantes finitas para cada regla fija. No proporciona una constante controlada únicamente por las cotas de clase ni una estimación uniforme sobre familias con esas cotas fijas y \(\Lambda_k\) no acotadas.

Por la misma razón, el documento 6 puede consumir los errores reparados **con dependencia adicional en \(\Lambda_k\)**; su afirmación de dependencia exclusiva en cotas de clase no se obtiene de estos lemas reparados. Esto identifica exactamente qué exige el texto y qué entrega la prueba, sin decidir el cumplimiento de las obligaciones contractuales.