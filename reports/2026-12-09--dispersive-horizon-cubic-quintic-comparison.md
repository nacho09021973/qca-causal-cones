# Matriz de lectura del horizonte: comparación cúbica frente a quíntica

Fecha: 2026-12-09. Base: `8bde7ae`. Nota de trabajo; no promueve resultados ni modifica contratos. La fila crítica cúbica se cita del contrato correspondiente; las dos transferencias a anchura quíntica son candidatas. No es una reivindicación de originalidad.

## Validación del símbolo quíntico

**PASS: validado el símbolo quíntico de \(V_0\) en el horizonte.** Recalculé la traza a partir del producto exacto de matrices, con aritmética exacta y sin ejecutar el verificador del repositorio. El cálculo recupera el cúbico \(35/32\) del paseo original \(U\) y confirma que se cancela en \(V_0\).

En la rama saliente de \(V_0\), la pendiente es cero y la simetría elimina los términos pares. El primer término no nulo es
\[
\Omega_+(k)=\left(\frac{9793}{2048}+\frac{315\sqrt{25265}}{16384}\right)k^5+O(k^7),
\qquad c_5\approx7{,}83771657928.
\]
Coincide exactamente con el [certificado del repositorio](https://github.com/nacho09021973/qca-causal-cones/blob/e3128ab3b9efaa793d59f507351ece4b95d2a3bb/reports/2026-12-03--dispersive-horizon-v0-surviving-term.md).

## Comparación bajo una lectura común

La comparación da un **cruce de lecturas**. Con el mismo pulso interior, la misma ventana \([\sqrt L,2\sqrt L]\) y el mismo tiempo para ambos paseos en cada escala:

| Anchura inicial | \(U_L\), cúbico | \(V_{0,L}\), quíntico |
|---|---|---|
| \(L^{1/3}\) | Límite positivo | Límite cero |
| \(L^{1/5}\) | Límite cero en la ventana; masa exterior total \(\to1\) | Límite positivo en la ventana |

La primera fila está establecida en el [contrato cúbico](https://github.com/nacho09021973/qca-causal-cones/blob/9d08b76bc78bd9a9c0bb8e8eaea3366efc19203c/theory/DISPERSIVE_HORIZON_CUBIC_READOUT_GATE.md). **La segunda fila es candidata**, incluida la casilla nueva de \(U_L\): a esa resolución el pulso cúbico no se queda dentro, sino que sobrepasa la ventana. Su distancia típica es del orden de \(L^{9/10}\), frente a la ventana de orden \(L^{1/2}\).

Esa es la distinción física que importa: **la ventana distingue dónde llega el pulso, no simplemente si cruza el horizonte**. El transporte de primer orden, en cambio, mantiene el pulso dentro en ambas escalas.

## Transferencia candidata para V₀ a escala quíntica

## 1. Del símbolo al autómata exacto

Mantengo el [contrato congelado](https://github.com/nacho09021973/qca-causal-cones/blob/8bde7ae980709c602ef6a3b1d015009f541acdee/theory/DISPERSIVE_HORIZON_V0_QUINTIC_DETECTOR_GATE.md): misma regla \(V_{0,L}\), mismo pulso interior \(f_*\), \(\ell=L^{1/5}\), \(m=\lfloor(3/5)L\log L\rfloor\), y misma ventana. También mantengo la anchura auxiliar \(M=L^{5/6}\) del contrato, en vez de la \(L^{3/4}\) del informe anterior.

Con \(a=x/(2L)\), \(w_t=\ell e^{t/(2L)}\) y \(W\asymp\sqrt L\) la anchura final, defino
\[
F_t(x)=w_t^{-1/2}G_{s_t}(x/w_t),\quad
\widehat G_s(p)=e^{isp^5}\widehat f_*(p),\quad
s_t=\tfrac{2c_5}{5}(1-e^{-5t/(2L)}).
\]
Con la inversa \(e^{-ipz}\), se cumple \(\dot F_t=\mathcal A F_t\), \(\mathcal A=-a\partial_x-a'/2-c_5\partial_x^5\). Como \(s_t\) está acotado, derivar el multiplicador en \(p\) solo da factores polinómicos, y \(G_{s_t}\) tiene cotas uniformes de Schwartz. En particular, \(\|x^h\partial_x^q F_t\|_2\lesssim w_t^{h-q}\), y las cotas pasan a muestras desplazadas por
\[
\|\mathcal S_\delta h\|_2^2\le\|h\|_2^2+2\|h\|_2\|h'\|_2.
\]
Esta última sale comparando \(|h(j+\delta)|^2\) con su media en la celda unidad e integrando la derivada de \(|h|^2\).

**A. El cúbico residual no se acumula.** Si \(\gamma(y)\) es el coeficiente cúbico local, \(y=x/L\), entonces \(\gamma(0)=0\) y \(|\gamma(y)|\lesssim|y|\). La cota ponderada da \(\|\gamma(x/L)\partial_x^3 F_t\|_2\lesssim L^{-1}w_t^{-2}\); su derivada cuesta \(O(L^{-1}w_t^{-3})\). Por muestreo y suma geométrica, su contribución acumulada es \(O(\ell^{-2})=O(L^{-2/5})\).

**B. Expansión de las rutas y corrección de polarización.** Escribo el paseo exacto como \(\sum_d K_{d,L}(y)\psi(x+d)\) con alcance fijo. Cada ruta es un producto de matrices con argumentos \(y+r/L\), \(r\) acotado. Expandir en el sitio de salida da \(K_{d,L}=K_d+L^{-1}J_d+O(L^{-2})\), uniformemente. Si \(A=-\sum_d dK_d\) y \(B=\sum_d J_d\), la unitariedad da \(B+B^\top=-\partial_y A\): sobre una constante, el término de primer orden del adjunto es \(B^\top+\partial_y A^\top\), porque la ruta inversa se evalúa en \(y-d/L\). Así el gradiente sobre \(u_+F\) tiene componente saliente \(-(\partial_y v)/(2L)F\) y componente opuesta \(L^{-1}g(y)F\), con \(g\) suave y acotada.

El cociente \((S(y,k)-I)/(ik)\) tiene en cero las velocidades \(v=\tfrac12\tanh y\) y \(v_-=-2-\tfrac12\tanh y\), separadas por al menos 1. Esto da una proyección analítica uniforme cerca de \(k=0\), sin postular una brecha uniforme para \(S\) mismo. Tomo la columna saliente del marco unitario local, normalizada para \(k\) real, y su Taylor \(P_4\) hasta grado cuatro. Como el error del vector es \(O(k^5)\) y \(S-\lambda_+I=O(k)\),
\[
(S-I)P_4=(\lambda_+-1)P_4+O(k^6).
\]
Al trasladarlo a red, se expanden los desplazamientos hasta grado total cinco. Los restos integrales se controlan con muestras desplazadas. Variar un coeficiente de una parte ya diferenciada del marco cuesta \(O(L^{-1}w^{-1})\); en la parte sin derivadas se conservan los dos gradientes anteriores. Los grados 2 a 4 de \(\lambda_+-1\) se anulan en el horizonte y el grado 5 vale \(ic_5\); las diferencias de coeficiente fuera del horizonte son \(O(|x|/L)\). Se conserva la dispersión de quinto orden y los errores de símbolo, rutas y evolución temporal suman
\[
O\big(L\ell^{-6}+\ell^{-1}+W/L+\log L/L+\ell^{-5}+L\ell^{-10}\big).
\]
Aquí el resto temporal por paso es \(O(L^{-2}+L^{-1}w^{-5}+w^{-10})\), al integrar \(\mathcal A^2F\). Los términos constantes se cuentan sobre \(O(L\log L)\) pasos; para los demás se usa \(\sum_j w_j^{-p}=O(L\ell^{-p})\).

**C. Fuga y control global.** Para cancelar la fuente opuesta, pongo \(h=L^{-1}(g/v_-)F\), \(\mu=\int h\) y \(H'=h-\mu\rho_M\), con \(\rho_M\) suave de integral uno y \(H(-\infty)=0\). El transporte \(-v_-H'\) cancela la fuente y deja \(v_-\mu\rho_M\). No se divide por \(k\): \(|v_-|\ge3/2\).

El núcleo de la primitiva con media sustraída, \(\mathbf 1_{x\ge z}-\int_{-\infty}^x\rho_M\), tiene norma en \(x\) acotada por \(C\sqrt M+\sqrt{|z|}\). De ahí salen \(|\mu|\lesssim L^{-1}\sqrt w\), \(\|H\|\lesssim L^{-1}\sqrt{Mw}\) y \(\|\dot H\|\lesssim L^{-1}\sqrt{Mw}(L^{-1}+w^{-5})\), también en muestras. Para las derivadas se usa directamente \(H'=h-\mu\rho_M\). La fuente restante suma \(O(\sqrt{W/M})\); la evolución y las rutas de la primitiva suman
\[
O\big(L^{-1}\sqrt{MW}+\sqrt M\,\ell^{-9/2}+\ell^{-1}+\sqrt W M^{-3/2}\big).
\]
Con \(M=L^{5/6}\), el término dominante es \(\sqrt{W/M}=O(L^{-1/6})\). El marco corregido y la primitiva son \(o(1)\) en ambos extremos, con error total \(O(L^{-1/6})\) incluido el de normalización. Telescopando por unitariedad en **toda la red** se obtiene
\[
\big\|V_{0,L}^{m}\psi_L-\mathcal S(u_+F_m)\big\|_{\ell^2}
=O(L^{-1/6}).
\]
La norma global controla también cualquier masa omitida en la otra polarización o fuera del sector de bajas frecuencias; no hace falta suponer que no haya otros canales.

## 2. Del autómata al detector

La ventana \(I_L=[\sqrt L,2\sqrt L]\) proyecta sobre ambos espines. Como \(u_+\) tiene norma uno, la cota anterior cambia la probabilidad en \(O(L^{-1/6})\); pasar de la suma a la integral cuesta \(O(w_m^{-1})\) por la variación total de la densidad y los dos bordes. Además, \(w_m/\sqrt L=1+O(L^{-1})\) y \(s_m\to2c_5/5\). Por tanto
\[
\lim_{L\to\infty}p_{\rm ex}(V_0)
=\int_1^2 |G_{2c_5/5}(z)|^2\,dz>0.
\]
La desigualdad es analítica: se desplaza el contorno Fourier a \(p=u+i\eta\), con \(\eta>0\). El factor \(e^{isp^5}\) da amortiguamiento cuártico para \(s>0\), y \(f_*\) es suave de soporte compacto, así que \(G_s\) se prolonga a una función entera. Plancherel le da norma uno; por el principio de identidad no puede anularse en todo \((1,2)\). El transporte de primer orden, en cambio, mantiene el pulso a la izquierda.

**Alcance:** esto conecta el símbolo certificado de \(V_0\) con la lectura de su autómata exacto en el protocolo fijado. No compara los dos autómatas a anchura \(L^{1/5}\), no clasifica escalas más finas y no establece una frontera universal.

## Transferencia candidata para U a la misma escala

### La casilla nueva: \(U_L\) con pulso de anchura \(L^{1/5}\)

No basta extrapolar la prueba cúbica anterior. En esta escala la fase cúbica acumulada crece como \(L^{2/5}\), de modo que usar el ancho del pulso como cota de su distancia al horizonte deja de funcionar. La derivación candidata corrige eso en tres pasos.

**1. Seguir el transporte exacto.** Uso \(r=L\sinh(x/L)\), con la transformación unitaria de amplitud que conserva la norma. Como \(v(x)=\tfrac12\tanh(x/L)\), se cumple \(v(x)\,dr/dx=r/(2L)\): el transporte se convierte exactamente en dilatación. Escribo \(w_t=\ell e^{t/(2L)}\), y en la coordenada \(z=r/w_t\) tomo un perfil con transformada
\[
e^{i(s_t p^3+b_t p^5)}\widehat f_*(p),\qquad
\dot s_t=\gamma_0 w_t^{-3},\qquad \gamma_0=35/32 .
\]
Si \(\gamma_1\) es la derivada del coeficiente cúbico respecto a \(x/L\) en cero y \(c_5^{U}=-1897/2048\), tomo
\[
\dot b_t=c_5^{U}w_t^{-5}+3\gamma_1 s_t/(Lw_t^2),\qquad s_0=b_0=0.
\]
El segundo término sale de \(z\partial_z^3\), que en Fourier actúa como \(\partial_p(p^3\,\cdot)\): al derivar la fase cúbica produce \(i\,3s_t p^5\). No se puede descartar esa contribución por ser localmente pequeña. Su integral es \(O(1)\), como la del quinto término propio de \(U_L\). Así \(b_t\) queda acotado mientras \(s_m\sim(35/48)L^{2/5}\).

**2. Controlar el error en toda la red.** Pongo \(S=1+\sup_{t\le m}s_t=O(L^{2/5})\). Los momentos espaciales de orden \(h\) del perfil se acotan con \((w_t S)^h\) y sus derivadas de orden \(q\) con \(w_t^{-q}\); se ve diferenciando el multiplicador en \(p\). La extensión máxima a controlar es \(Q=O(\sqrt L\,S)=O(L^{9/10})=o(L)\). Con esas cotas y el marco de banda hasta grado cuatro, los restos principales acumulados son:
- Taylor de rutas a partir del grado seis: \(O(L\ell^{-6})\).
- Parte cuadrática en \(r/L\) del coeficiente cúbico y del cambio de coordenadas: \(O(L^{-1}S^2\ell^{-1})\).
- Variación del quinto término: \(O(S\ell^{-4})\).
- Defecto temporal y paso de la fase al operador de un paso: \(O(L^{-1}S^2\log L+L\ell^{-6}+S\ell^{-3})\). Para el término mixto \(S\ell^{-3}\) va un factor \(L^0\): también tiende a cero.

Para la rama opuesta uso la misma primitiva con media sustraída, ahora de anchura auxiliar \(L\). El término distribuido suma \(O(\sqrt{Q/L}\log L)\). Para su variación temporal conviene integrar por partes: la derivada temporal de la fuente se escribe como \(\partial_x J+R\). La primitiva devuelve \(J\) directamente, con suma \(O((Q/L)\log L+\ell^{-2})\); en \(R\) queda una derivada en los coeficientes lentos y su primitiva se suma con la cota \(O(\sqrt{Q/L}\log L)\). Así los restos son \(o(1)\) y el telescopado unitario da la aproximación global. Éste es el paso de la nueva casilla que requiere auditoría, especialmente el muestreo ponderado tras el cambio de coordenadas.

**3. Distinguir ventana y escape.** La ley de la posición reescalada \(r/(w_m s_m)\) converge a la de \(3P^2\), donde \(P\) tiene densidad \(|\widehat f_*(p)|^2\) en convención unitaria. Basta calcular la función característica: el desplazamiento Fourier \(p\mapsto p+t/s_m\) deja la fase límite \(3tp^2\); el término con \(b_m\) desaparece porque \(b_m\) está acotado. La ley límite es positiva y no tiene átomo en cero. Por tanto la masa a la derecha tiende a uno, pero la ventana fija, que en esa coordenada se contrae hacia cero, recibe masa que tiende a cero. Como \(w_m s_m=o(L)\), sustituir \(r\) por \(x\) no cambia este límite.

