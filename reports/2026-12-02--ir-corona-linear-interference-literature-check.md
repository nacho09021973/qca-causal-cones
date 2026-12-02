# IR-corona: cotejo bibliográfico del término lineal del corte duro

Fecha: 2026-12-02. Referencias internas: [derivación en dbfe08e](2026-12-02--ir-corona-linear-interference-refinement.md) y [revisión analítica en 35948cd](2026-12-02--ir-corona-linear-interference-analytic-review.md).

## Qué se cotejó

El objeto es el término **bilineal firmado** para el protocolo fijo \(M=\sigma_2,\ M_B=I\) y el proyector \(P=1_{|p|\le N^{-1/2}}\), no la probabilidad total del paseo. La afirmación revisada identifica el coeficiente no nulo \(\mathcal F\) de \(J_>=N^{-7/2}\mathcal F(\sqrt N)+O(N^{-4})\). [C1](2026-09-22--ir-projection-leakage-and-conditioning.md) ya contiene la fuga de norma, [C2a](2026-09-22--c2a-oscillatory-transfer.md) la cota \(O(N^{-7/2})\) y [C2b](2026-09-22--c2b-block-decomposition-candidate.md) el término dominante cuadrático \(N^{-3}\). No se vuelven a reclamar.

## Antecedentes y diferencias

| Fuente primaria | Coincidencia | Diferencia relevante |
| --- | --- | --- |
| [Popov (1998), teoremas 1 y 2](https://www.mathnet.ru/eng/sm342) | Error de inversión de Fourier con corte esférico duro, gobernado por la geometría y la fase estacionaria. Es el antecedente más próximo al mecanismo. | Los enunciados cotejados son para la indicatriz de un dominio en el continuo. No entregan por sustitución el coeficiente de la correlación espinorial, la no anulación ni la transferencia al paseo discreto del protocolo. |
| [Cedzich, Joye y los Werner (2025), §§2 y 5.4](https://arxiv.org/html/2408.02108v1) | Propagación exponencial fuera de la región de velocidades y un ejemplo cúbico Weyl 3D. Es el antecedente más próximo por dinámica. | Su estimación es para probabilidad total fuera de la región balística, no para el término firmado de un sector separado por un corte móvil. |
| [Sunada y Tate, teoremas 1.1, 1.3 y 1.4](https://arxiv.org/pdf/1108.1878) | Expansiones oscilatorias y de gran desviación en un paseo; método de fase estacionaria. | Son probabilidades de transición del paseo unidimensional; no se trata de la frontera del proyector de Fourier de este protocolo. |
| [D'Ariano et al., fórmula de caminos Weyl 3+1](https://arxiv.org/abs/1705.08552) | Propagador explícito de un paseo de Weyl en la red BCC. | La fórmula de caminos para la dinámica sin proyectar no da la expansión del observable con corte móvil. |
| [Liu y Chen (2026), §V](https://arxiv.org/html/2609.01970v1) | Un corte duro de Fourier y una transferencia discreto-continuo en un paseo. | Surge como problema variacional de velocidad cerca del frente, en tiempo continuo sobre una semirrecta; su constante no es un coeficiente de interferencia. |

## Separación entre mecanismo clásico y aportación del protocolo

La analogía con Popov se puede escribir de forma exacta. Para el continuo sea \(g(x)=\int w_0(y)^\dagger(e^{-iH_W(D)}A)(y+x)\,dy\), donde \(e^{-iH_W(D)}\) tiene multiplicador \(e^{-iH_W(q)}\). Entonces \(\widehat g(q)=\widehat w_0(q)^\dagger e^{-iH_W(q)}\widehat A(q)\); por separación de soportes y velocidad finita, \(g\) se anula cerca de \(x=0\). Por tanto, en el continuo el término exterior es el negativo del error firmado de la inversión parcial esférica evaluada en el origen (definiendo aquí la inversión parcial como la inversión truncada menos la función exacta). La analogía no convierte \(g\) en una indicatriz.

De hecho, con el propagador continuo la misma expansión de borde conserva el mismo \(\mathcal F\) y un resto \(O(K^{-8})\): se fija \(t=0\) en fase y proyectores en el argumento del informe, con \(R_0\) y sin imágenes. Al restar ambas expansiones, discreto y continuo difieren en \(O(N^{-4})\) a este orden. **El coeficiente principal no es una firma de la dispersión de la red.** Lo específico es calcularlo, probar que no es nulo y transferirlo con resto controlado al paseo exacto.

## Dictamen

**No se ha identificado un enunciado equivalente en las fuentes cotejadas; prioridad externa no establecida.** Búsqueda focalizada en corte duro, inversión de Fourier esférica, fase estacionaria y paseos Weyl 3D. La recomendación editorial es una proposición secundaria o técnica: agudeza subsecuencial de la cota lineal de C2a, con coeficiente explícito para el protocolo. No presentarlo como mecanismo universal nuevo, como señal física nueva ni como sustituto del término cuadrático dominante. Sin cambios en el manuscrito ni en el estado canónico.
