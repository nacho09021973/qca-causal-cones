# Baño térmico y margen de Bell de dos sondas de marea

7 de diciembre de 2026. **Nota de cierre, a segundo orden.** Perturbaciones gravitatorias libres y linealizadas sobre Schwarzschild fijo. Este cálculo no da el signo de Unruh frente a Minkowski ni localiza una frontera de gravedad cuántica.

Dos sondas de dos niveles inicialmente en \(|gg\rangle\) se acoplan linealmente a la marea, con perfiles reales de soporte compacto y regiones de interacción estrictamente separadas de tipo espacio. Sea \(P_i\) la excitación local y \(M=\langle ee|\rho|gg\rangle\) la coherencia de doble excitación. Para el estado de Bell \((|gg\rangle-|ee\rangle)/\sqrt2\), el coeficiente a segundo orden del margen sobre \(1/2\) es \(B=-\operatorname{Re}M-(P_A+P_B)/2\); se omite el factor común de acoplamiento al cuadrado.

La diferencia exterior Hartle–Hawking menos Unruh está en los modos entrantes: agrega ocupación térmica sin cambiar los modos que emergen del entorno del horizonte. Véase [Jensen, Mc Laughlin y Ottewill, *One-loop Quantum Gravity in Schwarzschild Spacetime*, § III](https://arxiv.org/abs/gr-qc/9412075). Para el observable real de marea, la diferencia de dos puntos es una covarianza real simétrica positiva: cada modo \(u\) añade \(n(u(x)\overline{u(y)}+\overline{u(x)}u(y))\) con \(n\ge0\). En este cálculo cuadrático se puede representar por una señal clásica aleatoria centrada \(\xi\).

Sea \(z_i\) la integral de \(\xi\) contra el perfil espacio-temporal de la sonda \(i\), con la fase de transición \(e^{i\Omega_i\tau}\). Se obtiene \(\Delta P_i=\mathbb E|z_i|^2\) y \(\Delta M=-\mathbb E[z_Az_B]\), donde \(\Delta=\mathrm{HH}-\mathrm{U}\); la separación de tipo espacio permite quitar el orden temporal de la integral cruzada. Por tanto,

$$
\Delta B=\operatorname{Re}\mathbb E[z_A z_B]-\frac{\mathbb E|z_A|^2+\mathbb E|z_B|^2}{2}
=-\frac12\mathbb E\left|z_A-\overline{z_B}\right|^2\le 0.
$$

Un modo común constante se cancela **en este margen**, no en las excitaciones individuales, si ambos perfiles lo convierten en el mismo \(z\) real (como en el protocolo par y sincronizado). Para el margen optimizado en fase, Cauchy–Schwarz da \(\Delta|M|\le\sqrt{\Delta P_A\Delta P_B}\le(\Delta P_A+\Delta P_B)/2\); tampoco aumenta.

El resultado compara dos estados sobre el mismo fondo. No se afirma a todos los órdenes para sondas con gap y encendido suave: un desplazamiento coherente añade un forzamiento local, pero no se ha mostrado que su efecto total sea solo un unitario local final. Tampoco se aplica la desigualdad a Unruh menos Minkowski, que no es en general la covarianza positiva de un baño añadido.
