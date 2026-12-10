# Transferencia quíntica al paseo exacto V₀

6 de diciembre de 2026 · Base de GitHub: 04379ee · **Demostración candidata, pendiente de revisión independiente.** No es un contrato congelado en el repositorio ni una promoción. No hay barrido numérico ni reivindicación de prioridad.

## 1. Enunciado y datos

Se usa el V₀ fijado en el repositorio, no una variante conjugada de su factor añadido: en la notación del contrato cúbico, \(V_L=U_L Q_h [[S_X,S_B],S_X^{-1}]Q_h^\dagger\), con \([A,B]=ABA^{-1}B^{-1}\), el factor constante actuando primero y cancelación cúbica en \(x=0\). El perfil es \(t_L(x)=3/8+\tanh(x/L)/16\). Sean \(D=8t_L-2,\ v=D-1,\ v_-=-D-1,\ \kappa=1/2\), y \(u_\pm(x)\) los polarizadores locales del contrato. La convención es \(q=i\partial_x\) y reconstrucción con \(e^{-ikx}\).

Sea \(f\in C_c^\infty((-2,-1))\) fijo y de norma unitaria, incluido \(f_*\). La preparación \(\psi_L\) es la muestra normalizada de \(\ell^{-1/2}f(x/\ell)u_+(x)\). Se fijan \(\ell=L^\alpha\), \(1/5\le\alpha<1/2\) fija, la ventana de ambos espines en los sitios enteros de \(I_L=[\sqrt L,2\sqrt L]\) y una única lectura a \(m_\alpha=\lfloor (L/\kappa)(1/2-\alpha)\log L\rfloor\). Así el ancho dilatado final es \(\sqrt L(1+O(L^{-1}))\). En particular, \(m_{1/5}=\lfloor(3L/5)\log L\rfloor\). No se varía el perfil testigo con \(L\).

**Resultado candidato.** A escala crítica, la probabilidad exacta converge a
\[
p_5(f)=\big\|\mathbf1_{[1,2]} \mathcal F^{-1}\!\left[e^{i(2c_5/5)p^5}\widehat f(p)\right]\big\|_2^2>0,
\qquad c_5=9793/2048+315\sqrt{25265}/16384.
\]
El comparador de primer orden da cero. Para cada \(1/5<\alpha<1/2\) fija, el estado exacto al tiempo emparejado converge en norma de red a la muestra de la dilatación escalar de primer orden, en la polarización local. Esto implica lectura cero en el límite para el paseo exacto. No se afirma control uniforme sobre \(f\), ni resultados para \(\alpha<1/5\).

Referencias de partida: [hoja de ruta](https://github.com/nacho09021973/qca-causal-cones/blob/04379ee0c578252ba70218b845e0e88dfcc783f4/state/ROADMAP_2026-12-03.md), [regla V₀](https://github.com/nacho09021973/qca-causal-cones/blob/04379ee0c578252ba70218b845e0e88dfcc783f4/theory/DISPERSIVE_HORIZON_CUBIC_READOUT_GATE.md), [coeficiente revisado](https://github.com/nacho09021973/qca-causal-cones/blob/04379ee0c578252ba70218b845e0e88dfcc783f4/reports/2026-12-03--dispersive-horizon-v0-surviving-term-codex-review.md), [auditoría de rutas y gradientes](https://github.com/nacho09021973/qca-causal-cones/blob/04379ee0c578252ba70218b845e0e88dfcc783f4/reports/2026-12-03--cubic-readout-inherited-estimates-audit.md), [transferencia A/B](https://github.com/nacho09021973/qca-causal-cones/blob/04379ee0c578252ba70218b845e0e88dfcc783f4/reports/2026-12-01--localized-emission-intermediate-readout.md).

## 2. Evolución escalar

Con \(a(x)=\kappa x/L\) y \(w(t)=\ell e^{\kappa t/L}\), se escoge el generador real
\( \mathcal A=-a\partial_x-a'/2-c_5\partial_x^5\).
El signo del quinto término viene de \(i(i\partial)^5=-\partial^5\). Comutar la dilatación con \(q^5\) da
\[
F(t,x)=w(t)^{-1/2}G_{s(t)}(x/w(t)),\quad
G_s=\mathcal F^{-1}(e^{isp^5}\widehat f),\quad
s(t)=\frac{c_5 L}{5\kappa\ell^5}\big(1-e^{-5\kappa t/L}\big).
\]
Para los exponentes declarados, \(s(t)\) permanece acotado y la familia \(G_s\) está acotada en Schwartz. Derivadas de orden \(q\) tienen norma \(L^2\) de orden \(w^{-q}\); en \(L^1\), con peso \((1+|x|/w)^p\), de orden \(w^{1/2-q}\). Estas cotas ponderadas se trasladan a las muestras usando \(\|g|_{\mathbb Z+b}\|_2^2\le\|g\|_2^2+2\|g\|_2\|g'\|_2\), válida para cualquier \(b\). Sea \(W=\sup_{0\le t\le m_\alpha+1}w(t)=O(\sqrt L)\). Para \(q>0\), \(\sum_j w_j^{-q}=O(L\ell^{-q})\) y \(\sum_jw_j^{q}=O(LW^q)\).

En el instante de lectura, \(s\to 2c_5/5\) en el caso crítico, y \(s\to 0\) en el grueso. En el caso crítico se desplaza el contorno Fourier a \(p=u+i\eta\), \(\eta>0\) fija: \(\Im(p^5)=5\eta u^4-10\eta^3u^2+\eta^5\). Para \(s>0\), el amortiguamiento cuártico hace entera a \(G_s\) en la posición compleja. En los lados verticales, \(\Im(p^5)\ge0\) para \(|\Re p|\) grande y \(0\le\Im p\le\eta\); el decaimiento rápido de \(\widehat f\) en la franja justifica el paso. La unitariedad y el principio de identidad excluyen una ventana de masa cero. Las proyecciones de los intervalos reescalados convergen fuertemente a \(\mathbf1_{[1,2]}\). La dilatación de primer orden mantiene el soporte interior; también lo hace el transporte de primer orden con el perfil \(v\), pues \(v(0)=0\) y la ecuación de características tiene unicidad.

## 3. Comparación de un paso: tramo saliente

Escribimos la regla como suma exacta de desplazamientos de alcance fijo, \(V_Lg(x)=\sum_d M_d(x)g(x+d)\); congelar las monedas en \(x\) da \(M_d^{\rm fr}(x)\). Cada diferencia es \(O(L^{-1})\) y las derivadas espaciales de orden \(p\) de los perfiles son \(O(L^{-p})\). Sea \(M(x,k)=\sum_d M_d^{\rm fr}(x)e^{-ikd}\). Como \(M(x,0)=I\), \((M-I)/k\) se prolonga analíticamente a \(0\); sus autovalores son simples allí por la separación \(2D\ge1\). La banda \(+\) admite un autovector analítico con entrada superior uno en el marco local, uniforme en el rango compacto de la moneda, y derivadas de coeficientes de orden \(p\) de tamaño \(O(L^{-p})\). Esto se obtiene por la proyección espectral de la raíz simple y división por su entrada superior, que vale uno en cero.

Sea \(P(x,k)\) su Taylor en el marco físico, hasta grado cuatro, con \(P(x,0)=u_+(x)\). Se usa el operador \(QF=P(x,i\partial_x)F\), con los coeficientes a la izquierda. Si \(\lambda=e^{i\Omega_+}\), entonces
\[
(M-I)P=(\lambda-1)P+O(k^6).
\]
En efecto, \(P\) difiere del autovector por \(O(k^5)\) y \(M-\lambda I=O(k)\). Esto es una identidad de Taylor, no una restricción espectral de la preparación ni una hipótesis sobre colas dinámicas.

Para aplicar la identidad, se congela primero el coeficiente de cada término del lift en \(x\), y se desarrolla la envolvente desplazada hasta grado total cinco. Para términos que ya contienen una derivada, congelar las matrices de ruta y el coeficiente del lift cuesta \(O(L^{-1}w^{-1})\) por paso; el Taylor residual cuesta \(O(w^{-6})\) en norma de muestra, con desplazamientos acotados. Sobre \(u_+F\) sin derivar se retienen los gradientes de orden uno sobre \(F\) (sin derivadas). Para \(U_L\) son \(-u_+v' F/2+u_-\theta_L' F\), ver la auditoría de rutas. Para \(V_L\) son iguales: el factor constante añadido tiene momento cero \(I\) y momento uno nulo, de modo que sobre la extensión de \(u_+\) su Taylor a primer orden es la identidad en cada sitio intermedio. Los otros términos por variación de ruta o marco tienen al menos un factor \(L^{-2}\) o \(L^{-1}w^{-1}\). Esta expansión se hace en el sitio de salida y sólo usa Taylor integral en un número finito de traslaciones; aplica en norma global, no sólo dentro de \(I_L\).

En el horizonte, \(\lambda-1=ic_5 k^5+O(k^6)\): los coeficientes de los grados dos a cuatro son cero allí y el coeficiente lineal es \(iv(x)\) en todo el perfil. La dependencia suave de los coeficientes implica que, al expandir \((\lambda-1)P\) hasta grado cinco, cada coeficiente de grado \(2,\ldots,5\) menos su valor en el horizonte es \(O(|x|/L)\), excepto que en el término de grado cinco se conserva \(ic_5 u_+(x)\). La misma cota sigue al restar ese coeficiente con el polarizador local, ya que el marco es suave. Los restos ponderados resultantes cuestan \(O(L^{-1}w^{-1})\) o menos por paso. Por tanto
\[
V_L QF_j=QF_j+u_+\mathcal AF_j+u_-\theta_L'F_j+R_j,\qquad
\sum_{j<m_\alpha}\|R_j\|_{\rm lat}
 \lesssim_f L\ell^{-6}+\ell^{-1}+L^{-1}\log L+W^2/L^2 .
\]
Aquí se usaron \(|v-a|\lesssim |x|^3/L^3\), \(|v'-a'|\lesssim |x|^2/L^3\) y la suma geométrica. No se supuso que la dispersión cúbica se anule fuera del horizonte.

Además, \(QF_{j+1}-QF_j=u_+\mathcal AF_j\) salvo errores sumables. El Taylor temporal en la parte sin derivadas cuesta \(O_f(L^{-2}+L^{-1}w_j^{-5}+w_j^{-10})\), integrando \(\mathcal A^2F\) entre pasos y aplicando muestreo. En las partes diferenciadas del lift, integrar \(\partial_t\partial_x^n F\) cuesta \(O_f(L^{-1}w_j^{-1}+w_j^{-6})\) o menos, para \(1\le n\le4\).

## 4. Rama complementaria y cierre global

Usar \(M_*=L^{3/4}\), una función suave compacta \(\rho\) de integral uno y \(\rho_{M_*}(x)=M_*^{-1}\rho(x/M_*)\). Sea
\[
h_t=(\theta_L'/v_-)F(t),\quad b_t=\int h_t,\quad
H_t(x)=\int_{-\infty}^x(h_t(y)-b_t\rho_{M_*}(y))\,dy .
\]
\(v_-\) está separado de cero. El argumento de la primitiva con media sustraída, mediante el núcleo indicador menos primitiva de \(\rho_{M_*}\), da
\[
|b_t|\lesssim_f L^{-1}\sqrt w,\quad
\|H_t\|_{\rm lat}\lesssim_f L^{-1}\sqrt{M_*w},\quad
\|\partial_x^q H_t\|_2\lesssim_f L^{-1}(w^{1-q}+\sqrt w\,M_*^{1/2-q})\quad(1\le q\le3).
\]
Para la temporal, la ecuación escalar da \(\|\partial_tF\|_{1,\mathrm{pond}}\lesssim_f\sqrt w(L^{-1}+w^{-5})\), y su análoga con una derivada para muestreo. Aplicar el mismo núcleo a \(\partial_t h\) y sumar da
\[
\sum_j\|H_{j+1}-H_j\|_{\rm lat}\lesssim_f L^{-1}\sqrt{M_*W}+\sqrt{M_*}\,\ell^{-9/2}.
\]
En \(u_-H_j\) basta congelar a orden uno: \(V_L(u_-H_j)=u_-(H_j-v_-H'_j)\) más un error en norma acotado por \(O(L^{-1}\|H_j\|_{\rm lat}+\sup_{|d|\le R}\|H_j''(\cdot+d)\|_{\rm lat})\), siendo \(R\) el alcance fijo. La cota anterior incluye el factor añadido, porque su primera derivada de símbolo es nula. Sumando, ese error cuesta \(O_f(L^{-1}\sqrt{M_*W}+\ell^{-1}+\sqrt W M_*^{-3/2})\).

Así, para \(\Phi_j=QF_j+u_- H_j\), la contribución \(+u_-\theta_L'F_j\) en el paso de \(QF_j\) se cancela con \(-u_-v_-H_j'\) en el paso de la primitiva. La fuente ancha restante cuesta \(O_f(L^{-1}\sqrt{w_j/M_*})\) en norma por paso y \(O_f(\sqrt{W/M_*})\) en suma. Todos los otros sumandos anteriores también tienden a cero: por ejemplo \(L\ell^{-6}\le L^{-1/5}\), \(\sqrt{M_*}\ell^{-9/2}\le L^{-21/40}\) y \(\sqrt{W/M_*}=O(L^{-1/8})\). En conjunto \(\sum_j\|\Phi_{j+1}-V_L\Phi_j\|_{\rm lat}=O_f(L^{-1/8})\) en el protocolo declarado. Esta cota es una estimación asintótica de transferencia, no una predicción del tamaño de la señal en una simulación finita.

Al inicio, el error de normalizar la muestra y el lift cuestan \(O_f(\ell^{-1})\), y la primitiva es \(o(1)\). Al final, el lift sobre \(u_+F\) y la primitiva son \(o(1)\). Por unitariedad y telescopado, el paseo exacto acaba a distancia \(O_f(L^{-1/8})\) de la muestra de \(u_+F(m_\alpha)\). El detector es una proyección contractiva, y la sustitución de la suma por la integral sobre \(I_L\) tiene error \(O_f(w(m_\alpha)^{-1})\): se controla por la variación total de \(|F|^2\) y los dos bordes. Esto da el límite crítico. En el caso grueso, \(\|G_{s}-f\|_{H^1}\le |s|\|p^5\widehat f\|_{L^2((1+p^2)dp)}\); muestreo da la misma convergencia para el estado y no sólo para el detector.

## 5. Qué revisar antes de promover

1. Taylor a grado total cinco de las rutas en el sitio de salida, incluida la conservación de ambos gradientes.
2. Uniformidad de la proyección de banda y orden seis del residuo tras el lift de grado cuatro.
3. Variación temporal y muestreo de la primitiva y extremo de suma hasta \(m_\alpha\).
4. Signo del quinto término, redondeo de la ventana y cuantificadores. Este resultado, si se valida, localiza una frontera operacional del paseo fijado por arriba y en la escala crítica; no clasifica resoluciones más finas ni da una frontera universal de la gravedad.
