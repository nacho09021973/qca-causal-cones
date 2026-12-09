# Revisión de la casilla de U a anchura L^(1/5)

2026-12-09. Encargo: [borrador fijado en fc46e1e](2026-12-09--dispersive-horizon-U-L15-review-brief.md). **PASS de autorrevisión analítica, no ciega.** Albert redactó los dos informes revisados, por lo que pertenecer a otra familia de modelos que Claude no hace independiente esta revisión. La casilla sigue siendo candidata, fuera del contrato quíntico. No se promueve ningún resultado.

## Documentos cotejados

Versiones en fc46e1eec2f5418980f859dc53fd9eb825cea9b2; SHA256 calculados sobre los contenidos:

- Comparación: 90fa99f2aad3f5c40b8edabe70d0d316fb7f46bd290e940fc5be66cc5f7297ce.
- Auditoría: 3cf47d8ef3782fecaa57e1b21af1bb5ec8a80bd97b60356c19fa5ca1944eb2d6.
- Contrato cúbico: 1d50d9750a393ff3aa3b12cd8afd36815a4d6b3d3884e4fe37a0d20b929e4a43.
- Contrato quíntico: e805f65bd8fb44ee2c342d24c0b1c5f971dd4826d1f12c0e7c758c4c30c91101.

La primera huella tenía el sufijo abreviado transpuesto en el encargo; los documentos examinados son los del commit exacto indicado.

## 1. Regla exacta y pesos — PASS

El cambio a r=L sinh(x/L), con la transformación unitaria de semidensidades, da el transporte exacto −r/(2L) ∂_r−1/(4L), y conjuga ∂_x a r' ∂_r+r''/(2r'). Los momentos en r se controlan mediante las derivadas Fourier del multiplicador con fase s_t p³+b_t p⁵. Cada derivada en p cuesta a lo sumo O(S), donde S=1+sup s_t=O(L^(2/5)); b_t permanece acotado. Con Q_t=w_t S, los pesos de grado h cuestan Q_t^h y las derivadas de orden q cuestan w_t^-q. Cauchy–Schwarz con peso da el factor sqrt(Q_t) en L¹. El muestreo se controla con una derivada física adicional: r'=sqrt(1+(r/L)^2) y Q_t/L=O(L^-1/10) uniformemente hasta la lectura, así que los pesos extra del Jacobiano están controlados.

Las rutas exactas tienen alcance fijo y Taylor uniforme en x/L. La separación uniforme se usa en (S(y,k)-I)/(ik), no en S(y,k). El marco de grado cuatro da resto O(k⁶); el término cúbico lineal en r/L produce i 3s_t p⁵ y se absorbe en b'_t. El resto de esa operación cuesta O(L^-1 w_t^-2). En la expansión del paso exacto, gamma² k⁶ pertenece al resto O(w_t^-6), no a la cota mixta de grados hasta cinco. La suma temporal O(L^-1 S² log L)=O(L^-1/5 log L) es menor que el error dominante de la primitiva. Al inicio, sustituir r por x en el pulso y su semidensidad cambia la muestra en O((ell/L)^2), además del error habitual de normalización y marco.

## 2. Primitiva y término logarítmico — PASS

Con la fuente h_t=(g/v_-)F_t/L, la descomposición ∂_t h_t=∂_x J_t+R_t y el decaimiento de J_t dan T_L(∂_x J_t)=J_t. Se conserva Q_j en los cuatro términos del encargo:

| Término | Cota por paso |
| --- | --- |
| J_j | O(L^-1 (Q_j/L+w_j^-2)) |
| T_L R_j | O(L^-1 sqrt(Q_j/L)) |
| Fuente ancha de media sustraída | O(L^-1 sqrt(Q_j/L)) |
| L^-1 H_j en las rutas | O(L^-1 sqrt(Q_j/L)) |

Para T_L R_t, el núcleo indicador menos acumulada de rho_L tiene norma a lo sumo C sqrt(L)+sqrt(|z|), que combina con la cota L¹ ponderada O(L^-2 sqrt(Q_t)). Al integrar en un paso, w_t/w_j=1+O(L^-1) conserva la misma anchura. En los otros términos la dependencia viene de la masa L¹ de la fuente y del mismo núcleo; no hay que sustituir Q_j por el máximo Q. Las sumas geométricas dan O(Q/L+ell^-2+sqrt(Q/L))=O(L^-1/20), sin logaritmo en la primitiva. El logaritmo temporal de la prioridad 1 no altera el orden dominante.

## 3. Posición y detector — PASS

Con reconstrucción e^(-ipz), el desplazamiento p↦p+t/s_m en la función característica produce fase límite +3tp². La fase quíntica acotada no afecta al límite. La ley de 3P², con densidad de P dada por |fhat_*|², no tiene átomo en cero. Esto da masa uno en el semieje positivo y masa cero en la ventana contraída al reescalar. Dado w_m s_m de orden L^(9/10)=o(L), el cambio de r a x conserva esa ley por tightness y conserva exactamente el signo.

## Veredicto global

PASS de autorrevisión para el protocolo indicado: ventana con probabilidad tendente a cero, semieje exterior con masa tendente a uno y desplazamiento a escala L^(9/10). Pendiente de revisión independiente. El encargo y este informe no cambian el alcance de ningún contrato ni el estado de V₀.
