<!-- Procedencia (escrita por ~/herramientas/revision/revision_ciega.sh @ 4a4fccaecc259da07956a30c50ea620f7e21ebd9; lo que sigue a la cabecera es la respuesta sin editar)
script sha256 0bd5b169c5a1662e022af9b3d1a8d816f1dae50a2c2b6a347aa3b19c89bb14e0; biblioteca sha256 af8f09a6b0e93f91a9b34ccbeba6ef48360e8cd5c6971616365fbd9c0528d51c
estado: COMPLETED; salida: 0; motivo de fin: cli_exit_0 (estado operativo, no validación del contenido)
modelo: grok-4.7, esfuerzo: por defecto del CLI, vía: grok CLI sellado como CIRO de Sanedrín (grok 1.0.34 (3736acbc8658) [stable])
grok.json sha256 77155702122b3173c469e7f8e01eed07989c51548f14b6e71a526507e144eff5
llamadas a herramienta intentadas (denegadas): 0
inicio: 2026-12-10T12:38:42Z  fin: 2026-12-10T12:45:33Z
documento: /home/ignac/qca-causal-cones/theory/S4_STRICT_CONE_COUNTEREXAMPLE.md ; último commit observado: 1dae941 ; sha256 de la copia enviada bc15165e1acb426884018860a78388facc7b98647eefb914e4f2bb2449f47d7c
documento: /home/ignac/qca-causal-cones/scripts/cert_Aa_s4_counterexample.py ; último commit observado: 1dae941 ; sha256 de la copia enviada 635a24706df763efda1458e6742a1c43763f6a7ff7c22ddc7c6637f78ea5787a
documento: /home/ignac/qca-causal-cones/scripts/review_Aa_s4_exact.py ; último commit observado: aeec462 ; sha256 de la copia enviada 96cbb4733a175d6e1439ac6591c69c0afe73ccaccb5630717a89643394dc4f3c
entrada_grok.txt sha256 51d7bbab76016551f8966ca1321eb52bab4ff1835e86c0a2619fdc414884bb72
respuesta sha256 d08693246edc780318e18ec2db168293f587b72c7d7e6c9a7d9195aabdf3c0fa
-->

**Veredicto: se sostiene.**

La familia, en \(\theta=\pi/4\) y \(0<a<1\), cumple localidad BCC de ocho modos, unitariedad, homogeneidad, covariancia \(D_2\) proyectiva con la acción binaria correcta, irreducibilidad y cuerpo de soporte exacto igual al cubo. La pendiente del nodo es estrictamente menor que el inradio. No hay fallo de cálculo que obligue a reparar el contraejemplo. No ejecuté los scripts; el PASS no entra en el veredicto. Lo que sigue está derivado a mano, salvo donde digo que solo inspecciono código.

## Derivaciones críticas

**(1) Involuciones, soporte, unitariedad.** Con \(a,b\in\mathbb R\) y \(\{\tau_i,\tau_j\}=2\delta_{ij}\),

\[
T_x^2=b^2+a^2+ab\{\tau_x,\tau_z\}=I,
\]

e igual \(T_y^2\) y \(T_z^2\) (el signo menos de \(T_z\) no entra en el anticonmutador). Luego \(\Gamma_i^\dagger=\Gamma_i\) y \(\Gamma_i^2=I_4\). Por tanto

\[
e^{-iq_i\Gamma_i}=e^{-iq_i}P_i^++e^{iq_i}P_i^-,\qquad P_i^\pm=\frac{I\pm\Gamma_i}{2},
\]

con \(q_i=k_i/\sqrt3\). El producto ordenado \(W_\theta E_x E_y E_z\) tiene exactamente ocho modos \(h_s=(s_x,s_y,s_z)/\sqrt3\) y coeficiente \(W_\theta P_x^{s_x}P_y^{s_y}P_z^{s_z}\). Cada eje aporta \(\pm1/\sqrt3\), así que el modo on-site es imposible, no solo nulo. No hace falta que los \(P_i\) conmuten. Cada factor es unitario, luego \(A(k)\) lo es para todo \(k\).

**(2) \(D_2\).** \(R_l=\sigma_l\otimes I\) conmuta con \(W_\theta\). Conjugación: \(R_x\Gamma_x R_x=\Gamma_x\) y \(R_x\Gamma_{y,z}R_x=-\Gamma_{y,z}\), porque \(\sigma_x\sigma_y\sigma_x=-\sigma_y\). Entonces

\[
R_x A(k)R_x^\dagger=A(k_x,-k_y,-k_z),
\]

y cíclico en \(y,z\). Son las rotaciones de \(180^\circ\) en los ejes, y como cada una es involutiva no hay discrepancia entre \(Rk\) y \(R^{-1}k\). En los coeficientes, \(R_x\) cambia \((s_y,s_z)\to(-s_y,-s_z)\) sin reordenar el producto \(P_xP_yP_z\). El cociclo es el espinorial: \(R_x R_y=i R_z\). No puedo contrastar la frase «la misma clase que el walk mínimo de Pavia»: ese texto no está adjunto. La identidad de covariancia pedida sí sale de las definiciones.

**(3) Traza, no nilpotencia, cuerpo.** En \(\prod(I+s_i\Gamma_i)/8\) solo sobreviven, tras multiplicar por \(W_\theta\), el término \(I\) y el triple producto: \(\operatorname{tr}(W_\theta\Gamma_i)=\operatorname{tr}(W_\theta\Gamma_i\Gamma_j)=0\) porque el factor \(\sigma\) es sin traza, mientras \(\sigma_x\sigma_y\sigma_z=i I\). El cálculo del producto da

\[
T_x T_y T_z=2iab^2\,I+b(b^2-a^2)\tau_y+a\tau_z.
\]

De ahí

\[
\operatorname{tr}A_{h_s}=\frac12\Bigl[\cos\theta+s_xs_ys_z\,a\bigl(\sin\theta-2(1-a^2)\cos\theta\bigr)\Bigr].
\]

En \(\theta=\pi/4\),

\[
\operatorname{tr}A_{h_s}=\frac{\sqrt2}{4}\bigl[1+s_xs_ys_z\,a(2a^2-1)\bigr].
\]

Sea \(f(a)=2a^3-a\). Entonces \(f(a)-1=(a-1)(2a^2+2a+1)<0\) en \([0,1)\), y el mínimo en \((0,1)\) es \(f(1/\sqrt6)=-\sqrt6/9\), con \(\sqrt6/9<1\). Luego \(|f(a)|<1\) y las dos paridades tienen traza no nula. Traza no nula implica no nilpotencia en dimensión finita, luego \((A_{h_s})^n\neq0\) para todo \(n\).

El punto \(n h_s\) es extremo coordenada a coordenada: la suma de \(n\) pasos \(\pm1/\sqrt3\) alcanza \(\pm n/\sqrt3\) en las tres coordenadas a la vez solo con la palabra constante \(h_s+\cdots+h_s\). El coeficiente de Fourier es exactamente esa potencia, no nula. Los ocho vértices están en \(S_n/n\), y todo desplazamiento de \(n\) pasos cae en

\[
C_{\rm micro}=\operatorname{conv}\{h_s\}=[-1/\sqrt3,1/\sqrt3]^3.
\]

Por tanto \(\operatorname{conv}(S_n/n)=C_{\rm micro}\) para todo \(n\ge1\), no solo en el límite. El inradio del cubo es la distancia a las caras, \(1/\sqrt3\). Esa es la definición de \(C_\infty^{\rm strict}\) que hace pertinente \(B_\infty^*\): soporte exacto, no frente esencial.

**(4) Irreducibilidad.** Sumar signos desde la derecha colapsa aunque los \(P_i\) no conmuten:

\[
\sum_s A_{h_s}=W_\theta,\qquad\sum_s s_i A_{h_s}=W_\theta\Gamma_i.
\]

Quien conmuta con los ocho coeficientes conmuta con \(W_\theta\) y con los \(\Gamma_i\) (\(W_\theta\) es invertible). Si \(\sin\theta\neq0\), \(W_\theta\) separa los sectores \(\tau_z=\pm1\) y \(X=A_+\oplus A_-\). Con \(T_x=\begin{pmatrix}a&b\\b&-a\end{pmatrix}\) y \(a,b\neq0\), \([X,\Gamma_x]=0\) fuerza \(A_+=A_-\) y que ese bloque conmute con \(\sigma_x\). Entonces \([X,\Gamma_y]=0\) fuerza la conmutación con \(\sigma_y\). El conmutante de \(\{\sigma_x,\sigma_y\}\) es escalar, así que el de los ocho coeficientes es \(\mathbb C I_4\). No es suma directa de dos walks de fibra \(2\).

**(5) Nodo y pendiente.** \(A(0)=W_\theta\), autovalores \(e^{\mp i\theta}\) de rango \(2\), separados por cuasienergía \(2\theta\). En \(\theta=\pi/4\) la separación es \(\pi/2\neq0\pmod{2\pi}\). Como \(\langle+|T_i|+\rangle=a\) para los tres \(i\) (el término en \(b\) es off-diagonal y el signo menos de \(T_z\) también),

\[
P_+\Gamma_i P_+=a\,\sigma_i P_+.
\]

Además \(\partial_{k_i}A(0)=-(i/\sqrt3)W_\theta\Gamma_i\): la no conmutatividad de los \(\Gamma\) entra a orden \(\ge2\). Compresión:

\[
P_+A(k)P_+=e^{-i\theta}\Bigl(P_+-i\frac{a}{\sqrt3}k\cdot\sigma+O(|k|^2)\Bigr),
\]

que es el desarrollo de \(\exp\bigl(-i[\theta I+(a/\sqrt3)k\cdot\sigma]\bigr)\). El complemento está espectralmente aislado, luego la teoría de Kato da holomorfía del proyector de rango \(2\) y el término lineal no recibe corrección del otro doblete (esa mezcla entra a \(O(|k|^2)\) en la cuasienergía). Para cada \(a\in(0,1)\) fijo, \(\varepsilon=\theta\pm(a/\sqrt3)|k|+o(|k|)\). Cono isótropo no degenerado, \(c_0(a)=a/\sqrt3\). En el otro doblete, \(P_-\Gamma_i P_-=-a\sigma_i P_-\) y \(W_\theta\) actúa por \(e^{i\theta}\), así que la orientación lineal se invierte y el módulo de la velocidad es el mismo.

**(6) Métrica, solo como identidad de la familia.** En \(k=0\) el complemento es un solo autovalor \(\mu=e^{i\theta}\), \(\lambda-\mu=-2i\sin\theta\), y

\[
Q(\partial_i P_+)P_+=\frac{Q(\partial_i A)P_+}{\lambda-\mu}.
\]

El bloque off-diagonal de \(T_i\) tiene módulo \(b\) en los tres ejes, \(\|Q\Gamma_i P_+\|_{\rm HS}^2=2b^2\), y \(\operatorname{tr}(\sigma_i\sigma_j)=2\delta_{ij}\) mata los cruces. Con \(g_{ij}(0)=\frac12\operatorname{Tr}(\partial_i P_+\partial_j P_+)\) sale

\[
g_{ij}(0)=\frac{1-a^2}{6\sin^2\theta}\,\delta_{ij}.
\]

Como \(\Delta\varepsilon/2=\theta\) y \(c_0^2=a^2/3\),

\[
c_0^2+2\sin^2(\Delta\varepsilon/2)\,g_{ii}(0)=\frac{a^2+b^2}{3}=\frac13.
\]

En \(\theta=\pi/4\) el peso vale \(1\). Es un álgebra de esta familia (\(a^2+b^2=1\) partido en intra- e inter-doblete). No hace falta leerlo como teorema general; la nota tampoco lo hace.

## Scripts, solo por inspección

No los ejecuté. El primero, en los puntos que muestra, escribe las mismas \(T_i\), el mismo \(W_\theta=\operatorname{diag}(e^{-i\theta},e^{i\theta})\) sobre \(\tau\), la misma traza en \(\theta=\pi/4\), las mismas rotaciones de signos, las sumas que recuperan \(W\) y \(W\Gamma_i\), la compresión \(P_+\Gamma_i P_+\) y la métrica diagonal en tres \(\theta\) con \(a=1/2\). El conmutante que calcula es el de \(\{W,\Gamma_i\}\), no el de los ocho coeficientes; el puente son las sumas, que sí comprueba en esos puntos. La desigualdad \(|f(a)|<1\) y la palabra extrema no están en el código: están en la nota y quedaron rehechas arriba. El panel de seis valores de \(a\) es un chequeo puntual, no una prueba para todo \(a\).

El segundo no importa al primero y no muestrea parámetros: reduce polinomios módulo \(b^2=1-a^2\) y \(c^2+d^2=1\), y esa reducción en un paso es completa. Comprueba las dos convoluciones de unitariedad en las \(27\) diferencias de signos, la traza general \((c+\mathrm{paridad}\,a(d-2b^2 c))/2\), los dos bloques de Weyl, las tres ecuaciones diferenciales del proyector y el tensor métrico completo, no solo la diagonal. Su regla \(a^2/3+2\cdot(\text{métrica escalada})=1/3\) es la misma identidad, porque la métrica escalada es \(\sin^2\theta\,g_{ii}\). Es independiente en método y en texto. No es independiente en origen: transcribe la misma familia. Tampoco prueba el cuerpo asintótico ni el paso de la compresión a \(c_0\); eso es analítico y está arriba. No vi desacuerdo entre las fórmulas escritas en los scripts y las de la nota.

## Objeciones

No hay objeciones de corrección. La cadena traza no nula \(\Rightarrow\) no nilpotencia \(\Rightarrow\) vértice en el soporte exacto para todo \(n\) \(\Rightarrow\) \(\operatorname{conv}(S_n/n)=C_{\rm micro}\) es válida, y la pendiente lineal no se contamina con \(O(|k|^2)\).

## Alcance que acepto

Acepto esto, y solo esto: para cada \(a\in(0,1)\) y \(\theta=\pi/4\), el símbolo \(A_{a,\theta}\) es un walk homogéneo, unitario, de vecindad BCC fija de ocho vértices, covariante bajo el \(D_2\) proyectivo \(R_i=\sigma_i\otimes I\), con álgebra de coeficientes irreducible, tal que

\[
C_\infty^{\rm strict}=[-1/\sqrt3,1/\sqrt3]^3,\qquad c_{\rm strict}^{\rm iso}=1/\sqrt3,\qquad c_0(a)=a/\sqrt3.
\]

Eso refuta \(B_\infty^*\) en la forma declarada en la nota: igualdad entre la pendiente lineal de Weyl del nodo y el inradio del cuerpo de soporte exacto, bajo localidad, unitariedad, homogeneidad y esa \(D_2\), sin restringir la fibra a dimensión \(2\).

No acepto, porque la nota tampoco lo pide, que esto toque el caso clasificado de fibra \(2\); que \(c_0\) sea una velocidad de frente esencial o de Lieb-Robinson (las amplitudes de vértice pueden decaer exponencialmente y el soporte exacto no lo prohíbe); que la identidad de la métrica valga fuera de esta familia; ni que el nodo pueda llevarse a cuasienergía nula. \(A(0)=W_\theta\) tiene dos autovalores distintos, así que no es una fase global. Esas tres limitaciones están escritas en los §§1 y 9. Son el borde del enunciado, no un supuesto oculto que la forma declarada hubiera excluido: multiplicidad \(4\), nodo en \(\pm\pi/4\) y comparar la pendiente de un doblete con el cuerpo del símbolo completo es precisamente el contenido del contraejemplo.
