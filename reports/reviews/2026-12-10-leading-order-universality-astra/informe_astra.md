<!-- Procedencia (escrita por ~/herramientas/revision/revision_ciega.sh @ 4a4fccaecc259da07956a30c50ea620f7e21ebd9; lo que sigue a la cabecera es la respuesta sin editar)
script sha256 0bd5b169c5a1662e022af9b3d1a8d816f1dae50a2c2b6a347aa3b19c89bb14e0; biblioteca sha256 af8f09a6b0e93f91a9b34ccbeba6ef48360e8cd5c6971616365fbd9c0528d51c
estado: COMPLETED; salida: 0; motivo de fin: cli_exit_0 (estado operativo, no validación del contenido)
modelo: gpt-6-astra, esfuerzo: high, vía: codex exec sellado (codex-cli 0.175.0)
inicio: 2026-12-10T09:55:02Z  fin: 2026-12-10T10:01:12Z
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/scripts/verify_dispersive_horizon_leading_order_universality_step0.py ; último commit observado: 40d2701 ; sha256 de la copia enviada e09e6ffcb40efa98aa45d1e7584babe267dd4a1ee11b3cc01e9b70ef3b88f223
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/reports/2026-12-09--dispersive-horizon-leading-order-universality-step0.md ; último commit observado: 5a5f0e7 ; sha256 de la copia enviada f71998bbd9a9d887d63f20cee037d61c1f8c6da32b470681293b3f5e4a2050f9
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/reports/2026-12-09--dispersive-horizon-leading-order-universality-step0-run-2.txt ; último commit observado: 5a5f0e7 ; sha256 de la copia enviada 35b070fd3c0fb2e877f83f3523f35d29467f058c1a06d2a02675239608875f87
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/reports/2026-12-09--dispersive-horizon-leading-order-universality-lemma-UA.md ; último commit observado: 915c17e ; sha256 de la copia enviada 5d236efbac35850dd5a20a5e3669fada36f772732d120e3bf8b9ef77bb1a972c
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/reports/2026-12-09--dispersive-horizon-leading-order-universality-lemma-UB.md ; último commit observado: 2a2f847 ; sha256 de la copia enviada f49c7171d64a13141fec54176f7c3b8f0f21704cdde0cc08f3d554cde069198b
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/reports/2026-12-09--dispersive-horizon-leading-order-universality-lemma-UC.md ; último commit observado: 00d4d68 ; sha256 de la copia enviada 83c1f4ae1f07a374f2a468a77c38144043d049b3ed9f3a4e8144c36dbfc72846
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/reports/2026-12-10--dispersive-horizon-leading-order-universality-endpoints-scalar-limit.md ; último commit observado: 72cd3a4 ; sha256 de la copia enviada 3b5768270d66c9c7edc2abf81b0b31f11880acb359d00c4eaf047f2113556c7f
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/theory/DISPERSIVE_HORIZON_LEADING_ORDER_UNIVERSALITY_GATE.md ; último commit observado: 8625fbb ; sha256 de la copia enviada 8b3c1bc2a5405f6265bc429057caf55292f49fda129bce4aad9fa915c68dedc4
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/theory/DISPERSIVE_HORIZON_CUBIC_READOUT_GATE.md ; último commit observado: 9d08b76 ; sha256 de la copia enviada 1d50d9750a393ff3aa3b12cd8afd36815a4d6b3d3884e4fe37a0d20b929e4a43
entrada_astra.txt sha256 69dba38dbb3a71cb84cdbbab00e2161e91787a903b515bd32210fb42f777bcde
respuesta sha256 9f0054c10bbabfda3ebc0471a6fd85c958f7c8ac888ded8b40a6a8429bee9f4f
-->

| Unidad | Veredicto |
| --- | --- |
| Step 0 (obligación 0) | INCONCLUSIVE |
| Lema U-A (obligación 1) | FAIL |
| Lema U-B (obligación 2) | FAIL |
| Lema U-C (obligación 3) | FAIL |
| Extremos (obligación 4) | INCONCLUSIVE |
| Límite escalar (obligación 5) | PASS |
| Condición 5 para las anclas (deducción) | INCONCLUSIVE |

Los FAIL de U-A y U-C corresponden a cotas concretas falsas tal como están escritas, con correcciones locales identificadas abajo. El problema sustantivo está en U-B: **la clase C controla las derivadas del símbolo congelado, pero no exige cotas globales para las derivadas de cada moneda**. Estas últimas se utilizan en la expansión de rutas y no se deducen de las primeras.

No he encontrado un contraejemplo a la convergencia propuesta. Sí una expansión uniforme falsa para reglas permitidas por C. La revisión es documental: no he ejecutado el verificador ni comprobado los hashes.

**Prioridad 1.1 — U-B, paso 2(i): truncamiento sin localización espectral.**

Este paso se sostiene **si los coeficientes del lift tienen las cotas indicadas**. Para cada \(0\le a\le n-1\), desarrollar \(\partial^aF(x+d)\) hasta orden \(n-a\) deja únicamente derivadas \(\partial^{n+1}F\) en desplazamientos acotados. La desigualdad de muestreo da, uniformemente en esos desplazamientos,
\[
\|(\partial^{n+1}F_j)(\cdot+\delta)\|_{\rm lat}
 \le Cw_j^{-n-1}(1+w_j^{-1})^{1/2}.
\]
Para \(L\) suficientemente grande, \(w_j\ge1\). Por tanto, el resto es \(O(w_j^{-n-1})\), y su suma es \(O(L\ell^{-n-1})\). No aparece un factor sin decaimiento.

También es correcta la identidad
\[
(M_y-\lambda_+I)(P-p)=O(k^{n+1}).
\]
Los términos restantes contienen coeficientes que se anulan en \(y=0\) y derivadas de orden \(q\ge2\). Aquí solo se necesita la suma geométrica válida de U-A para \(q>1\).

El primer problema de hipótesis aparece **antes**, en U-B, paso 0:
\[
K_d(x)=K_d^{\rm fr}(y)+L^{-1}J_d(y)+O(L^{-2}),
\qquad J_d\ \text{acotado},
\]
uniformemente en toda la recta. Esto no es consecuencia de C.

Una construcción explícita lo muestra. Sea
\[
R(\theta)=e^{\theta J},\qquad
J=\begin{pmatrix}0&-1\\1&0\end{pmatrix},
\quad C(y)=R(y^2),
\]
y sea \(T\psi(x)=\psi(x+1)\), permitido como desplazamiento asociado a la involución \(-I\). Introduzcamos
\[
D_L=C(x/L)\,T\,C(x/L)^T\,T^{-1}.
\]
Su símbolo congelado es exactamente \(I\), para todo \(y,k\). Sin embargo, como operador,
\[
D_L\psi(x)
 =R\!\left(-\frac{2y}{L}-\frac1{L^2}\right)\psi(x).
\]
Su coeficiente de primer orden es \(-2yJ\), que no está acotado. Además, el resto de
\[
D_L=I-\frac{2y}{L}J+O(L^{-2})
\]
no es uniforme: tomando \(y=L\), su entrada diagonal contiene
\(\cos(2+L^{-2})-1\), que no tiende a cero.

Para cualquier regla base \(W_L^{(0)}\in C\) con monedas de derivadas acotadas, la regla
\[
W_L=D_LW_L^{(0)}
\]
sigue perteneciendo a C y tiene **exactamente el mismo símbolo congelado**. Todas las condiciones 1–5 permanecen intactas. En cambio,
\[
B=B^{(0)}-2yJ.
\]
Eligiendo \(u_-=Ju_+\), la fuente que define U-B resulta
\[
g(y)=g^{(0)}(y)-2y,
\]
y deja de estar acotada.

Esto refuta las afirmaciones uniformes utilizadas en los pasos 0 y 3 de U-B. No refuta por sí solo el teorema: una prueba con localización espacial podría evitar estas cotas globales, pero no está en los documentos.

**Prioridad 1.2 — U-C, paso 3: acción sobre el corrector ancho.**

Bajo las cotas globales de coeficientes que U-B utiliza, la contabilidad es correcta. Escribiendo \(b=g/v_-\),
\[
H_j''=L^{-1}bF_j'+L^{-2}b'F_j-a_j\rho_M'.
\]
Por tanto,
\[
\|H_j''\|_{\rm lat}
 \lesssim L^{-1}w_j^{-1}+L^{-2}
          +L^{-1}\sqrt{w_j}M^{-3/2}.
\]
El término \(L^{-2}\), omitido explícitamente en la fórmula del documento, queda absorbido por \(L^{-1}w_j^{-1}\), porque \(w_j\le M=L\). La derivada adicional necesaria para muestrear tampoco empeora esta escala.

Asimismo,
\[
\|H_j'\|_{\rm lat}
 \lesssim L^{-1}\bigl(1+\sqrt{w_j/M}\bigr)
 \lesssim L^{-1}.
\]
La nueva fuente sobre \(u_+\) está acotada por
\[
CL^{-1}\|H_j\|_{\rm lat}
 \lesssim L^{-2}\sqrt{Mw_j},
\]
y suma \(O(L^{-1}\sqrt{MW})\). No contiene un término independiente de \(H_j\) de tamaño \(L^{-1}\).

La anchura \(M=L\) no introduce un error adicional **cuando las cotas globales existen**. Lo pendiente para C es precisamente justificar esas cotas, que falla en U-B como se acaba de mostrar.

Hay además una cota falsa propia de U-C, paso 1. Se supone únicamente \(\int\rho=1\), pero se afirma \(|K|\le1\). Falta \(\rho\ge0\). Por ejemplo, sean \(\eta_-,\eta_+\) funciones suaves no negativas, de integral uno, soportadas respectivamente en \((-3/4,-1/2)\) y \((1/2,3/4)\). Para
\[
\rho=2\eta_- -\eta_+,
\]
se tiene \(R_M(x)=2\) en \((-M/2,M/2)\). Tomando \(z=M\), allí \(K(x,z)=-2\), de modo que
\[
\|K(\cdot,M)\|_2\ge2\sqrt M>\sqrt{3M},
\]
contradiciendo también la cota escrita \(\sqrt{2M+|z|}\).

Este es el motivo directo del FAIL documental de U-C. Se corrige escogiendo \(\rho\ge0\), o sustituyendo las constantes por otras dependientes de \(\|\rho\|_1\); las escalas posteriores no cambian.

**Prioridad 1.3 — U-B, paso 3: adjunto y gradientes.**

La contabilidad de signos se sostiene. Con \(\varepsilon=L^{-1}\),
\[
K_d(x-d)^\dagger
 =K_d^{\rm fr}(y)^\dagger
  +\varepsilon\bigl(J_d^\dagger-d\,\partial_yK_d^{\rm fr\,\dagger}\bigr)
  +O(\varepsilon^2),
\]
y
\[
\Psi(y-\varepsilon d)=\Psi-\varepsilon d\Psi'+O(\varepsilon^2).
\]
Como
\[
\sum_d dK_d^{\rm fr\,\dagger}=-A_0,
\]
los dos términos relevantes son
\[
-\sum_d d\,\partial_yK_d^{\rm fr\,\dagger}\Psi
 =(\partial_yA_0)\Psi,
\qquad
-\sum_d dK_d^{\rm fr\,\dagger}\Psi'=A_0\Psi'.
\]
Así se obtiene
\[
B+B^\dagger=-\partial_yA_0.
\]

La identidad es válida puntualmente y da exactamente el coeficiente longitudinal \(-\partial_yv/2\). **No controla la parte antisimétrica de \(B\)**. La construcción anterior añade \(-2yJ\), que conserva esta identidad y hace crecer la fuente transversal. Por tanto, la identidad de unitaridad no subsana el problema de cotas.

**Prioridad 1.4 — Signo negativo de \(c_n\).**

La extensión a \(c_n<0\) se sostiene con la corrección explícita
\[
ns\longrightarrow n|s|
\]
en U-A, punto 3. La desigualdad escrita con \(ns\) solo se justifica para \(s\ge0\).

Las cotas ponderadas de órdenes superiores se obtienen derivando
\(p^q e^{isp^n}\widehat f_*\): sus constantes dependen de potencias de \(|s|\). El muestreo de U-A, las cotas de U-B y las cotas \(L^1\) ponderadas de U-C solo necesitan
\[
|s|\le|\tau_*|.
\]
La cancelación de U-C tampoco utiliza el signo de \(c_n\). No encuentro una obstrucción adicional por ese signo.

**Prioridad 2 — Sumabilidad y términos multiplicados por \(\log L\).**

Las sumas que utilizan, explícita o implícitamente, \(m=O(L\log L)\) son las siguientes:

| Lugar | Sumando sin decaimiento geométrico | Suma |
| --- | --- | --- |
| U-B, 2(ii): resto cuadrático de los coeficientes del lift | \(O(L^{-2})\) | \(O(L^{-1}\log L)\) |
| U-B, 2(iii): resto cuadrático de las rutas | \(O(L^{-2})\), **si existe la cota uniforme** | \(O(L^{-1}\log L)\) |
| U-B, 5: \(D^2F\) | \(O(L^{-2})\) | \(O(L^{-1}\log L)\) |
| U-B, 5: derivadas del resto temporal al aplicar \(Q\) | \(O(L^{-2}w^{-a})\), \(a\ge1\), o términos con más decaimiento | No mayor que \(O(L^{-1}\log L)\) |
| U-C, 3: \(L^{-1}\|H_j'\|\) | \(O(L^{-2})\) | \(O(L^{-1}\log L)\) |

El término adicional \(L^{-2}\|H_j\|\) de la expansión de U-C es menor que el ya contabilizado \(L^{-1}\|H_j\|\); puede sumarse geométricamente. Los extremos no introducen otra suma de constantes sobre los pasos: E2 utiliza la suma de defectos ya calculada.

En particular:

1. **U-B, 2(ii).** Las derivadas de los coeficientes del lift se controlan mediante el símbolo y la separación espectral. Su resto \(O(L^{-2})\) es justificable.

   **U-B, 2(iii).** El resto de rutas necesita derivadas de las monedas individuales. La clase congelada no proporciona esa cota. Aquí está la distinción que impide validar ambas estimaciones conjuntamente para C.

2. La cancelación de U-C es algebraicamente exacta:
   \[
   v_-H_j'=L^{-1}gF_j-v_-a_j\rho_M.
   \]
   No queda una copia residual de \(L^{-1}gu_-F_j\). Bajo las cotas requeridas:
   \[
   \sum_j\|v_-a_j\rho_Mu_-\|
      =O(\sqrt{W/M}),
   \]
   \[
   \sum_j\|H_{j+1}-H_j\|
      =O\!\left(L^{-1}\sqrt{MW}
                  +\sqrt M\,\ell^{1/2-n}\right),
   \]
   y
   \[
   \sum_j\|E_j\|
      =O\!\left(L^{-1}\sqrt{MW}+\ell^{-1}
                  +\sqrt W M^{-3/2}+L^{-1}\log L\right).
   \]
   Todos tienden a cero con \(M=L\).

3. La cota temporal concreta es correcta:
   \[
   D^2F=\frac{\kappa^2}{L^2}
       \left(x^2F''+2xF'+\frac14F\right).
   \]
   Las tres normas entre paréntesis están uniformemente acotadas por las cotas ponderadas. Por eso \(\|D^2F\|\lesssim L^{-2}\), también después de muestrear.

4. **No encuentro un término \(L^{-1}\log L\) mal interpretado como \(o(1)\), ni un término \(L^{-1}\) sin corregir en esta contabilidad condicional.** La frase de U-C sobre la ausencia de un \(\log L\) peligroso se sostiene bajo sus cotas de coeficientes. No queda demostrada para toda C porque dichas cotas no están disponibles.

Hay una suma falsa en U-A, punto 5, que explica su FAIL:
\[
\sum_{j<m_L}L^{-1}w_j^{1-d}=O(\ell^{1-d})
\]
se enuncia sin restringir \(d>1\). Para \(d=1\),
\[
\frac{m_L}{L}
=\frac1\kappa
  \left[\left(\frac12-\frac1n\right)\log L-\log\lambda\right]
  +O(L^{-1}),
\]
que no es \(O(1)\). La demostración geométrica también divide por \(d-1\).

**Esta equivocación no introduce un término peligroso en U-B:** allí la suma se aplica a \(q\ge2\). Restringir el punto 5 a \(d>1\) corrige esta parte sin alterar la cadena utilizada.

**Prioridad 3 — Condición 5 para las anclas.**

1. **Separación respecto de Step 0.** Confirmada. El verificador no comprueba cotas uniformes de todas las derivadas en \(y\). El documento 7 dice expresamente que la condición 5 es una deducción, no un ítem certificado por Step 0.

2. **Lo que sí permite deducir el material adjunto.**

   Para ambos perfiles, todas las derivadas están acotadas. Esto se comprueba directamente mediante las fórmulas de \(\tanh y\) y \(y/\sqrt{1+y^2}\). La composición con \(\sqrt t\) y \(\sqrt{1-t}\) conserva esa propiedad porque el rango queda separado de \(0\) y \(1\).

   Las matrices de moneda construidas en el verificador son
   \[
   C(c,s),\qquad C(c^2-s^2,-2cs),
   \]
   por lo que también tienen todas las derivadas acotadas. El símbolo que construye el código es un polinomio de Laurent de grado fijo, con esos coeficientes. **Para ese símbolo parametrizado**, la condición 5 se deduce.

   Los factores añadidos no plantean una dificultad:
   
   - El documento 9 declara \(Q_h\) constante y el factor añadido a \(U_L\) invariante por traslaciones.
   - \(G_\phi\) utiliza matrices constantes.
   - En U3, \(B_q=(4/5)X+(3/5)Z\) y todo el tower \(T4\) son constantes.
   - En U4, \(q=-c_5/16\) y \(r=\sqrt{1-q^2}\) son constantes; tampoco aparece dependencia en \(y\).

   **Dato ausente:** no se adjunta la definición completa de las monedas del \(U_L\) heredado que permita identificarlo con la parametrización concreta de `Usym` y con el producto implementado en el verificador. El documento 9 dice dónde reside la dependencia espacial, pero no da esa identificación matricial. Por ello, la deducción para los símbolos implementados está comprobada; su atribución completa a las anclas heredadas queda INCONCLUSIVE.

3. **Origen del intervalo de \(t\).** La cota no se supone. Las derivadas positivas, los límites \(5/16,7/16\) y la continuidad implican
   \[
   t(y)\in(5/16,7/16).
   \]
   Su clausura está contenida en \((0,1)\), que es lo necesario para controlar las derivadas de las raíces. Además, \(t(0)=3/8\) y la monotonía estricta implican \(v(y)\ne0\) para \(y\ne0\).

**Resto de la revisión por unidad.**

**Step 0 — INCONCLUSIVE para las anclas heredadas; comprobación estática favorable del verificador.**

La lógica del código cubre 0.1–0.4 para los símbolos que construye:

- Las reducciones del anillo respetan las relaciones algebraicas declaradas.
- La extracción de rama fija las pendientes \(0,-2\). El coeficiente lineal \(-2\) utilizado para resolver cada nuevo coeficiente corresponde a la separación de esas pendientes.
- El tower y su inverso están construidos con el orden correcto de los conmutadores.
- La perturbación \(T4=I+(48/5)iZk^5+\cdots\), conjugada por \(Q_h\), añade \(48/5\) a la fase de la rama \(+\), sin modificar los órdenes inferiores. Por tanto,
  \[
  c_5^{(q)}=c_5+\frac{48}{5}
  \]
  y la elección de \(\lambda_q\) iguala correctamente los tiempos efectivos.
- La segunda fórmula para \(c_7\) tiene el signo correcto: con determinante \(e^{-2ik}\), el coeficiente de \(k^8\) de la traza es
  \[
  \frac{2^8}{8!}-2c_7.
  \]
- La integral de dilatación y su versión a tiempo finito son correctas. Aunque el cálculo simbólico declara \(c_n>0\), su extensión a \(c_n<0\) sigue por linealidad.

No he reproducido la expansión numérica de \(c_7\): el intervalo procede de la ejecución adjunta. Tampoco puedo comprobar la identificación con el \(U_L\) heredado, ni las afirmaciones históricas sobre commits, registro y allowlist. La identificación matricial ausente es la que impide el PASS de la obligación completa para las anclas.

**U-A — FAIL por el alcance incorrecto de la suma; resto comprobado.**

La proyección de Riesz, la reducción del radio para definir el logaritmo y la imparidad son correctas. Para justificar las derivadas en \(y\), basta utilizar directamente la condición 5 sobre \(M_y\); no hace falta suponer derivadas globalmente acotadas de cada moneda.

También se sostienen:

- \(c_d(0)=0\) y \(|c_d(y)|\le C|y|\);
- el corolario para \(e_d\);
- las cotas ponderadas;
- el muestreo uniforme respecto del desplazamiento;
- la suma sin logaritmo para \(d>1\).

La igualdad falsa para \(d=1\) está identificada arriba. No queda otra desigualdad pendiente en la obligación de órdenes inferiores una vez restringida esa suma y escrito \(|s|\).

**U-B — FAIL por la expansión global de rutas para C.**

El lift de grado \(n-1\), el truncamiento espacial, el gradiente longitudinal, la linealización \(O(W/L)\) y el resto temporal se sostienen bajo las cotas utilizadas.

La expansión uniforme de rutas y la acotación de la fuente definida en el paso 3 son falsas para la clase escrita, como muestra \(D_LW_L^{(0)}\). Falta una prueba que controle, para toda C y sobre las trayectorias pertinentes,
\[
\sum_{j<m_L}
 \|\text{restos de variación de rutas aplicados a }QF_j\|_{\rm lat}
 \lesssim L^{-1}\log L+\ell^{-1},
\]
sin imponer cotas globales adicionales a las monedas. Tampoco queda acreditada la dependencia declarada de las constantes.

**U-C — FAIL por la cota del núcleo; extensión a C además pendiente.**

Con \(\rho\ge0\), o con una constante dependiente de \(\|\rho\|_1\), el argumento de la primitiva funciona. El balance
\[
\sqrt{W/M}\quad\text{frente a}\quad L^{-1}\sqrt{MW}
\]
y la elección \(M=L\) son correctos. Los tamaños inicial y final también lo son.

Para aplicarlo a toda C siguen faltando las cotas del \(g\) obtenido en U-B y las cotas de rutas necesarias al actuar sobre \(u_-H_j\). La cancelación exacta no proporciona esas estimaciones por sí sola.

**Extremos — INCONCLUSIVE por dependencia de la transferencia; E1–E6 comprobados condicionalmente.**

No encuentro un fallo propio en E1–E6:

- La lectura \(u_+(x/L)\) es coherente con la polarización por sitio. La alternativa constante cuesta \(O(\ell/L)\).
- La normalización y los lifts tienen las escalas declaradas.
- El telescopado utiliza correctamente la unitaridad.
- La desigualdad de probabilidades es válida.
- El error de la suma de Riemann es \(O(W^{-1})\).
- El redondeo temporal produce \(W=\sqrt L(1+O(L^{-1}))\), y el desfase escalar es \(O(L^{1-n/2})\).
- Todos los errores de extremos caben en la tasa final propuesta.

La desigualdad pendiente es la premisa de E2 para toda C:
\[
\sum_{j<m_L}\|\Phi_{j+1}-W_L\Phi_j\|_{\rm lat}
 \le C(L^{-1/4}+L^{-1/n}).
\]
Los documentos no la establecen bajo las hipótesis congeladas.

**Límite escalar — PASS.**

Para el \(f_*\in C_c^\infty\) declarado:

- La cota de Paley–Wiener utilizada se obtiene por integración por partes.
- Con \(\tau\sigma>0\) y \(n\) impar, el término dominante sobre la recta desplazada es negativo en ambos extremos:
  \[
  \operatorname{Re}(i\tau(p+i\sigma)^n)
  \le-c|p|^{n-1}+C.
  \]
- Esa cota domina el crecimiento de \(e^{-i(p+i\sigma)z}\) uniformemente en compactos de \(z\), y permite la extensión entera.
- En los lados verticales, la parte exponencial permanece acotada uniformemente mientras \(\widehat f_*\) decae; ambos lados desaparecen.
- La extensión no es idénticamente nula por Plancherel. Sus ceros en el compacto \([1,2]\) son finitos, y la integral es estrictamente positiva.

Para \(n\) par falla **este desplazamiento horizontal**, porque \(p^{n-1}\) cambia de signo. Eso no demuestra que falle la positividad para órdenes pares; el documento no necesita afirmar tal cosa. No queda un dato pendiente para la conclusión escalar en los órdenes impares declarados.

**Independencia de las pruebas anteriores.**

En los documentos 4–7 no encuentro un uso lógico de la transferencia quíntica no revisada ni de la prueba A/B. El audit de rutas aparece como comparación, no como premisa. El verificador tampoco importa esos scripts.

Sí subsiste una dependencia documental distinta: identificar las monedas heredadas de \(U_L\) con las implementadas en el verificador. La independencia respecto de A/B y de la transferencia quíntica no elimina esa identificación pendiente.