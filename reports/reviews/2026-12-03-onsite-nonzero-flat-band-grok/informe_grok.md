<!-- Procedencia (escrita por ~/herramientas/revision/revision_ciega.sh @ 4a4fccaecc259da07956a30c50ea620f7e21ebd9; lo que sigue a la cabecera es la respuesta sin editar)
script sha256 0bd5b169c5a1662e022af9b3d1a8d816f1dae50a2c2b6a347aa3b19c89bb14e0; biblioteca sha256 af8f09a6b0e93f91a9b34ccbeba6ef48360e8cd5c6971616365fbd9c0528d51c
estado: COMPLETED; salida: 0; motivo de fin: cli_exit_0 (estado operativo, no validación del contenido)
modelo: grok-4.7, esfuerzo: por defecto del CLI, vía: grok CLI sellado como CIRO de Sanedrín (grok 1.0.34 (3736acbc8658) [stable])
grok.json sha256 663715c278a3c2167c100c7a07a44f138a2b2b7726d912c78fa37f343611533b
llamadas a herramienta intentadas (denegadas): 0
inicio: 2026-12-03T17:32:38Z  fin: 2026-12-03T17:42:50Z
documento: /home/ignac/qca-causal-cones/theory/ONSITE_NONZERO_SCALAR_FLAT_BAND_GATE.md ; último commit observado: 3944083 ; sha256 de la copia enviada acad96362598a551210c9abdff46a1d08876697adbdb171d19c81355c04f83f3
documento: /home/ignac/qca-causal-cones/reports/2026-12-03--onsite-nonzero-scalar-flat-band.md ; último commit observado: 5996966 ; sha256 de la copia enviada 092ab013f0c58409f40115c6726c97642feda4a01179506ec2bef31440cec1a1
documento: /home/ignac/qca-causal-cones/scripts/verify_onsite_nonzero_scalar_flat_band.py ; último commit observado: 5996966 ; sha256 de la copia enviada da78c9c05659f0c76b71c14a5991078dc40bf6587d70760468e18b8336a5ef86
documento: /home/ignac/qca-causal-cones/scripts/verify_onsite_scalar_flat_band.py ; último commit observado: 5a20249 ; sha256 de la copia enviada 644b5181ecea1e53431b1c9b268c25cbbe9e48a71a52661ee5f496e2121fd035
documento: /home/ignac/qca-causal-cones/reports/reviews/2026-12-03-onsite-nonzero-flat-band-grok/ejecucion_verificador.txt ; último commit observado: sin versionar ; sha256 de la copia enviada c1075dd56cea3b74c404f2c6b63c4f111685b5f882d64a5ce9e49fa33526d816
entrada_grok.txt sha256 2010270a294faed55bae1f7157ffa0b5f8c619ee7ebdebb83fa8a9e75fef39f7
respuesta sha256 11f57c2bf27cdda322b30d0610bac09e2350bf25a7622db44c28be8f8ae5d639
-->

**Veredicto: se sostiene.**

El lema para \(\alpha\neq 0\) es correcto para todo \(s\) finito. No hace falta reparación, y no hay contraejemplo dentro de la clase. El \(14/14\) no es la prueba: el script no cierra el paso de los caracteres, ni la conjunción de las hipótesis, ni Schur, ni el testigo. Esas piezas se sostienen por la derivación de abajo. El corolario es solo una reducción; su rama \(\alpha=0\) queda exactamente donde el contrato la deja, citada y no recertificada.

## Derivación

Notación: \(S_0\subset N_3\), soporte real contenido en \(S_0\cup\{0\}\), \(T_h=0\) si \(h\notin S_0\), \(T_0=\alpha I\), \(\alpha=\rho e^{i\varphi}\), \(\rho>0\), \(\varphi\in\mathbb{R}\). Los \(T_h\) son matrices constantes \(s\times s\). Se asume \(U(k)^\dagger U(k)=I\) para todo \(k\in\mathbb{R}^3\).

**(1) Coeficientes y la relación.**  
\(U^\dagger U=\sum_{h_1,h_2}e^{-ik\cdot(h_2-h_1)}T_{h_1}^\dagger T_{h_2}\). Si una suma finita \(\sum_\ell e^{-ik\cdot\ell}C_\ell\) se anula en todo \(\mathbb{R}^3\), cada \(C_\ell\) es nula: el promedio de \(e^{ik\cdot\ell_0}f(k)\) sobre la bola de radio \(R\) aísla \(C_{\ell_0}\) y los términos con \(\ell\neq\ell_0\) se van a \(0\). Vale entrada a entrada. En el toro no hay alias: en coordenadas enteras (el factor común \(1/\sqrt{3}\) no cambia las igualdades) las diferencias caen en \(\mathbb{Z}^3\) y son caracteres distintos de \(\mathbb{R}^3/2\pi\mathbb{Z}^3\).

Para \(\ell=h\in N_3\) no hay tercer par, aunque falten desplazamientos. En coordenadas enteras, la diferencia de dos vectores de \(\{\pm1\}^3\) tiene coordenadas en \(\{0,\pm2\}\), nunca en \(\{\pm1\}\). Luego \(N_3\cap(N_3-N_3)=\varnothing\). Los únicos candidatos son \((0,h)\) y \((-h,0)\); si uno de los dos desplazamientos no está, su término es \(0\), no aparece otro. El coeficiente queda
\[
\bar\alpha\, T_h+\alpha\, T_{-h}^\dagger=0.
\]
Como \(\alpha\neq 0\), \(\bar\alpha/\alpha=e^{-2i\varphi}\), así \(T_{-h}^\dagger=-e^{-2i\varphi}T_h\) y
\[
T_{-h}=-e^{2i\varphi}T_h^\dagger.
\]
Aplicada dos veces vuelve a \(T_h\): el signo y la fase cierran. En particular \(T_h=0\) si y solo si \(T_{-h}=0\). Si \(\alpha=0\) la misma identidad es \(0=0\) y no ata \(T_{-h}\) con \(T_h^\dagger\): ahí entra el producto de exponenciales, que queda fuera de esta clase.

**(2) Fase, antihermiticidad y espectro, sin continuidad.**  
\(A_h=e^{-i\varphi}T_h\) cumple \(A_{-h}=-A_h^\dagger\). Con \(q=e^{-ik\cdot h}\) (\(|q|=1\) porque \(k,h\) son reales),
\[
B=qA_h-\bar q\, A_h^\dagger,\qquad B^\dagger=\bar q\, A_h^\dagger-qA_h=-B,
\]
para cualquier tamaño, porque \(q\) es escalar. \(N_3\) se parte en cuatro pares \(\{\pm h\}\) sin fijos ni solapes; \(V(k)=\sum_h e^{-ik\cdot h}A_h\) es suma de antihermitianas, luego \(V^\dagger=-V\). Con \(W=e^{-i\varphi}U=\rho I+V\),
\[
W+W^\dagger=2\rho I.
\]

Esa igualdad ya es la matriz nula. Multiplicar a la derecha por \(W\) y usar solo \(W^\dagger W=I\) da
\[
0=(W+W^\dagger-2\rho I)W=W^2+W^\dagger W-2\rho W=W^2-2\rho W+I.
\]
No se cancela \(W\): se sustituye \(W^\dagger W\) por \(I\). Para matrices finitas, \(U^\dagger U=I\) ya es unitariedad.

Segunda vía, independiente del lado de la multiplicación: \(W^\dagger=\rho I-V\) conmuta el escalar,
\[
W^\dagger W=(\rho I-V)(\rho I+V)=\rho^2 I-V^2=I,
\]
así \(V^2=-(1-\rho^2)I\). El polinomio minimal de \(W\) divide a \(z^2-2\rho z+1\). Para \(0<\rho<1\) las raíces
\[
\rho\pm i\sqrt{1-\rho^2}
\]
son distintas, luego no hay bloque de Jordan, y
\[
\operatorname{spec} U(k)\subset e^{i\varphi}\bigl\{\rho\pm i\sqrt{1-\rho^2}\bigr\}
\]
en cada \(k\), sin elegir ramas continuas. \(\mathbb{R}^3\) es conexo y los dos valores son distintos, así que cada rama continua es constante y la velocidad de grupo es identicamente nula.

El cono cae por algo más fuerte que la velocidad de grupo. La relación de recurrencia del polinomio da \(W^n=a_n W+b_n I\) con escalares independientes de \(k\), luego el soporte de Fourier de \(U^n\) sigue dentro de \(S\) para todo \(n\). No hay propagación que crezca con el tiempo, aunque los proyectores dependan de \(k\).

**(3) Rango de \(\rho\).**  
El modo \(\ell=0\) solo recibe los pares \((h,h)\):
\[
\rho^2 I+\sum_{h\in N_3}T_h^\dagger T_h=I.
\]
La suma es semidefinida positiva, luego \(\rho\le 1\). Si \(\rho=1\), cada \(T_h^\dagger T_h=0\), así \(\operatorname{tr}(T_h^\dagger T_h)=\sum_{ij}| (T_h)_{ij}|^2=0\) y \(T_h=0\) para todo \(h\), contra la hipótesis. El argumento es para todo \(s\) finito, no solo \(2\) y \(3\). Por tanto \(0<\rho<1\), las dos raíces son distintas y de módulo \(1\) (ahí \(\sqrt{1-\rho^2}\) es real, así que \(\rho\pm i\sqrt{1-\rho^2}\) son conjugadas y su producto es el módulo al cuadrado).

**(4) Corolario.**  
La covarianza \(T_{g\cdot 0}=R_g T_0 R_g^\dagger\) con \(g\cdot 0=0\) dice que \(T_0\) conmuta con todos los \(R_g\). Si \(R\) es irreducible, lineal o proyectiva, el conmutante es \(\mathbb{C}I\): un factor proyectivo no cambia subespacios invariantes. Eso da \(T_0=\alpha I\) y no dice nada sobre \(\alpha=0\). La rama \(\alpha=0\) con los ocho desplazamientos activos es la clase vacía del predecesor, no re-verificada aquí; sin algún \(T_h\) el predecesor no cubre esa rama y sigue abierta, como dice el contrato. La rama \(\alpha\neq 0\) cae en el lema aunque la actividad no sea total. La reducción es correcta; la premisa \(\mathrm{EMPTY\_CLASS}\) no queda probada por estos documentos.

**(6) Testigo de la Sec. 2(e), no reclamado.**  
Leído \(\sigma_+=( \sigma_x+i\sigma_y)/2=\begin{pmatrix}0&1\\0&0\end{pmatrix}\), \(\sigma_-=\sigma_+^\dagger\), \(\varphi=0\) y \(\beta>0\),
\[
U=\rho I+\beta\bigl(e^{-ik\cdot h_0}\sigma_+-e^{ik\cdot h_0}\sigma_-\bigr)
\]
tiene un solo par \(\pm h_0\), \(T_{-h_0}=-T_{h_0}^\dagger\) y \(V^2=-\beta^2 I\). Es unitario si y solo si \(\rho^2+\beta^2=1\). Entra en la clase cuando además \(\rho\neq 0\); con la convención global \(\rho>0\) hace falta \(0<\rho<1\). Si \(\rho=0\) sigue siendo unitario y plano, pero sale de la clase. No es un contraejemplo: la condición \(\alpha\neq 0\) es suficiente para la prueba, no necesaria para la planitud.

## Qué hace cada comprobación

Ninguna es falsa. Varias no prueban lo que un lector apresurado les atribuiría. El informe, en su sección 3, ya separa lo que el script no certifica.

| Comprobación | Qué queda establecido |
| --- | --- |
| 1, soporte lleno | Hecho combinatorio real. Equivalente al modelo escalado por \(1/\sqrt{3}\). |
| 1, las 256 partes | Redundante: un subconjunto no crea pares nuevos. |
| 2, mutación | Control negativo real. Muestra que el enunciado es geométricamente afilado; no prueba el lema. |
| 3, fórmula de fase | Una dirección: esa fórmula resuelve la ecuación. La unicidad es inmediata al dividir por \(\alpha\), y no la ejecuta el script. El paso genérico en \(s=2,3\) sí prueba que la relación implica antihermiticidad de \(e^{-i\varphi}V\) para esos tamaños. El signo opuesto, solo en \(s=2\), es un control negativo real. |
| 4 | Débil, como el informe dice. La daga está escrita a mano; la sustitución no invierte productos y aquí no hace falta, porque cada término es escalar por una letra. \(B+B^\dagger=0\) se cancela en el álgebra libre sin usar \(\|q\|=1\) ni el tamaño. Es verdadero y no deriva la daga. |
| 5 | Identidad no conmutativa real, y vale para todo \(s\): el reordenamiento es \(W^\dagger W-I\). No impone \(W+W^\dagger=2\rho I\) ni \(W^\dagger W=I\). El salto al polinomio nulo es a mano, y es una línea válida. |
| 6 | Real en \(s=2,3\): la traza es la suma de cuadrados de partes reales e imaginarias. No contiene la identidad de \(\ell=0\) ni el caso \(\rho=1\); esos siguen a mano y valen para todo \(s\). |
| 7 | Las dos expresiones son las raíces y no contienen \(k\). \(\rho^2+(1-\rho^2)=1\) es el producto de las raíces; coincide con el módulo al cuadrado solo cuando la raíz es real, es decir dentro del rango ya probado. No ve \(U(k)\). |
| 8 | El término constante del producto de exponenciales es nulo, luego \(\alpha=0\) y está fuera de la clase. No re-prueba que ese símbolo sea unitario ni que su espectro varíe. El cambio \(u=k/\sqrt{3}\) no altera ese término constante: cada factor depende de una sola variable y tiene media cero, así que la integral factoriza. |

Solo argumentado a mano, y correcto: independencia de los caracteres; unicidad de \(T_{-h}\); pegar antihermiticidad con \(W^\dagger W=I\); contención del espectro; \(\rho=1\) para todo \(s\); Schur y la clase vacía citada; el testigo.

## Alcance que acepto

Para todo \(s\) finito: soporte contenido en \(N_3\cup\{0\}\), \(U(k)\) unitaria en todo \(k\) real, \(T_0=\alpha I\) con \(\alpha\neq 0\) y algún \(T_h\neq 0\). Entonces \(0<\rho<1\), el espectro está en esos dos puntos para todo \(k\), las bandas son planas, la velocidad de grupo es nula, el soporte de \(U^n\) no crece con \(n\) y no hay cono de velocidad \(c_0>0\).

Queda fuera: \(\alpha=0\), salvo la cita condicional con los ocho desplazamientos activos; \(T_0\) no escalar; otro soporte; \(d\neq 3\); interacciones; existencia como parte del enunciado. El corolario, solo como reducción a esa cita más Schur más este lema.
