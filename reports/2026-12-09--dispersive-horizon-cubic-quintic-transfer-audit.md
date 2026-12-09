# Revisión analítica de la comparación cúbico–quíntica

Fecha: 2026-12-09. Texto revisado: [comparación y derivaciones](2026-12-09--dispersive-horizon-cubic-quintic-comparison.md), en 8bb247b7c1d4b69205493d0c4e55eedcf4fe7be4. Revisión interna de Albert; no es una revisión independiente ni modifica el estado canónico. No hay simulaciones ni veredictos de novedad.

## Matriz de resultados

| Anchura inicial | U (cúbico) | V₀ (cúbico cancelado) | Estado de esta revisión |
| --- | --- | --- | --- |
| L^(1/3) | Ventana: límite positivo P2 | Ventana: límite cero P0 | Cotejo con el registro del contrato existente; sin promoción nueva |
| L^(1/5) | Ventana: límite cero; semirrecta exterior: masa tendente a uno | Ventana: límite positivo | Cotas internamente comprobadas; ambas entradas siguen candidatas |

En cada fila se usa el mismo f_* y la misma ventana para los dos paseos, con el tiempo fijado por la dilatación (respectivamente floor((L/3) log L) y floor((3L/5) log L)). La primera fila se cotejó con el [contrato cúbico](../theory/DISPERSIVE_HORIZON_CUBIC_READOUT_GATE.md) y el estado de main en 214ac23: P0 es el brazo rho=0 y P2 incluye rho=1, el U original. No se ha repetido una revisión independiente de esa demostración.

## V₀ a L^(1/5)

El término cúbico local se anula solo en el horizonte. Su coeficiente y su derivada espacial cumplen, respectivamente, O(|x|/L) y O(L^-1). Al multiplicar por F''' se obtienen O(L^-1 w^-2) en L² y O(L^-1 w^-3) para la derivada. El muestreo trasladado y la suma geométrica dan O(L^-2/5). El marco de grado cuatro da residuo O(k^6) porque S-lambda I=O(k); los restos de las rutas a orden cinco suman O(L ell^-6). El término de orden L^-1 sin derivadas se divide en el gradiente de transporte -v'/2 y la fuente de la rama opuesta. Se controla esta última con la primitiva de media sustraída, con M=L^(5/6) como exige el contrato. La fuente ancha suma O(sqrt(W/M))=O(L^-1/6), la propagación de la primitiva O(L^-1 sqrt(MW))=O(L^-1/3) y el término temporal dispersivo O(sqrt(M) ell^-9/2)=O(L^-29/60). El resto temporal constante vale O(log L/L), no O(L^-1). De aquí la cota interna O(L^-1/6) en toda la red. La proyección en ambos espines es contractiva; el error de Riemann es O(W^-1), y el límite escalar es positivo por prolongación entera y Plancherel. El análisis sigue pendiente de la revisión formal exigida por el [contrato quíntico](../theory/DISPERSIVE_HORIZON_V0_QUINTIC_DETECTOR_GATE.md).

## U a L^(1/5): control de las dos estimaciones delicadas

Pongo r=L sinh(x/L), W≈sqrt(L), ell=L^(1/5), S=1+sup s=O(L^(2/5)), Q_t=w_t S y Q=max Q_t=O(L^(9/10)). Con v(x)=(1/2)tanh(x/L), el transporte de la semidensidad se transforma exactamente en -r/(2L) ∂_r-1/(4L). La derivada física, conjugada a la coordenada r, es r'(x) ∂_r+r''(x)/(2r'(x)). Se tiene r'=sqrt(1+(r/L)^2) y r''=r/L². Sobre el perfil dado por el multiplicador del informe, para enteros h,q fijos, la norma L² de r^h ∂_r^q es O(Q_t^h w_t^-q). Sale de la regla de Leibniz en Fourier: cada derivada en p cuesta a lo sumo O(S), incluido el factor de fase quíntica, cuyo coeficiente b_t está acotado. Los pesos polinómicos adicionales en r/L son uniformemente controlados, pues Q_t/L=o(1). El mismo argumento y Cauchy–Schwarz con el peso (1+|r|/Q_t)^2 dan las cotas L¹ ponderadas con factor adicional sqrt(Q_t). Para el muestreo se usa la desigualdad de celda de la comparación, aplicada antes de cualquier Taylor integral y con una derivada física adicional. En particular, el Jacobiano no consume una potencia de L.

El coeficiente principal de la derivada cúbica en r difiere de gamma_0+gamma_1 r/L por O((r/L)^2) con, a lo sumo, un peso polinómico en r/L. La suma del resto vale O(L^-1 S² ell^-1); los términos con derivadas en r' ganan al menos L^-1 y una potencia sumable de w^-1. La variación del término quíntico suma O(S ell^-4). En el perfil reescalado la variación lineal cúbica actúa en Fourier como gamma_1/(Lw²) ∂_p(p³ ·). La parte i 3s_t p⁵ se absorbe en b'_t. El resto, incluidos 3p² fhat, p³ fhat' e i 5b_t p⁷ fhat, tiene norma ponderada de escala O(L^-1 w^-2), al ser b_t acotado, y suma O(ell^-2). En la expansión de lambda-1 de orden cinco, los productos ausentes de i Omega contienen dos factores v o un factor v por el cúbico; aportan O(L^-2 S²+L^-1 S w^-3) por paso en el perfil. El Taylor temporal, usando |b'_t|=O(w^-3) porque Sw/L=o(1), cuesta O((S/L)^2+w^-6) en la misma norma por paso. En conjunto estos restos suman o(1).

Para la primitiva, escribo la fuente como h_t=b(x)F_t/L, donde b=g/v_- es un coeficiente lento, distinto de b_t. Denoto por T_L la primitiva con sustracción de la media a anchura L. En variables físicas la ecuación del perfil toma la forma
\[
\dot F_t=-v F'_t-\tfrac12 v'F_t+\sum_{q=0}^{5}d_q(x)\partial_x^q F_t+E_t .
\]
Los coeficientes d_3,d_5 y sus primeras derivadas están acotados por O(1), O(L^-1), respectivamente; los otros surgen al derivar el Jacobiano y ganan al menos L^{-(n-q)} en el término de orden original n=3 o 5. El resto E_t, que viene de la parte de la ecuación en Fourier no absorbida por b'_t, cuesta O(L^-1 w^-2) en norma L² y O(L^-1 w^-2 sqrt(Q_t)) en L¹ con peso de escala Q_t. En consecuencia
\[
\partial_t h_t=\partial_x J_t+R_t,\qquad
J_t=L^{-1}\left(-bvF_t+b\sum_{q\ge1}d_q\partial_x^{q-1}F_t\right).
\]
La regla del producto deja en R_t los gradientes de b, v, d_q, el término d_0 y E_t. Sus normas son O(L^-2) en L² y O(L^-2 sqrt(Q_t)) en L¹ ponderada. Por decaimiento T_L(∂_x J_t)=J_t exactamente. Las cotas de muestreo dan \(\|J_t\|_{\rm lat}\lesssim L^{-1}(Q_t/L+w_t^{-2})\); para T_L R_t, el núcleo indicador menos primitiva de rho_L da O(L^-2 sqrt(L Q_t)) en L², y su derivada se acota usando R_t-(∫R_t)rho_L. Así la suma temporal está acotada por O((Q/L) log L+ell^-2+sqrt(Q/L) log L), y tiende a cero. La fuente ancha restante y el término L^-1 H_t de la expansión de rutas cuestan a lo sumo O(sqrt(Q/L) log L). La segunda derivada de la primitiva se acota directamente a partir de H'=h-(∫h)rho_L, y suma O(ell^-1+sqrt(Q)L^-3/2). No se emplea una brecha uniforme de cuasienergías.

La aproximación final es global por telescopado. Las proyecciones en intervalos tienen error de cuadratura o(1), incluido el semieje, porque \(\int |(|F|^2)'|\le 2\|F\|_2\|F'\|_2=O(W^{-1})\) y los términos de borde son O(W^-1). La prueba de la ley de 3P² usa el desplazamiento p↦p+t/s_m y continuidad de traslaciones en L². La fase b_m permanece acotada y no afecta a esa ley. No hay átomo en cero: por Portmanteau la ventana contraída tiene masa tendente a cero, mientras que la semirrecta positiva tiene masa tendente a uno. La escala espacial W s_m es de orden L^(9/10); al ser o(L), r y x dan la misma ley límite reescalada.

## Decisión

Cotejo favorable para las dos casillas de L^(1/3); revisión analítica interna favorable para las dos de L^(1/5), con las estimaciones explicitadas arriba. Quedan pendientes revisiones independientes, en particular de la expansión congelada con los pesos Q_t en la casilla de U. No se modifica la rama main ni se promueven los dos candidatos.
