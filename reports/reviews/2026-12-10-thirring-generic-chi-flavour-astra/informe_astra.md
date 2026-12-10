<!-- Procedencia (escrita por ~/herramientas/revision/revision_ciega.sh @ 4a4fccaecc259da07956a30c50ea620f7e21ebd9; lo que sigue a la cabecera es la respuesta sin editar)
script sha256 0bd5b169c5a1662e022af9b3d1a8d816f1dae50a2c2b6a347aa3b19c89bb14e0; biblioteca sha256 af8f09a6b0e93f91a9b34ccbeba6ef48360e8cd5c6971616365fbd9c0528d51c
estado: COMPLETED; salida: 0; motivo de fin: cli_exit_0 (estado operativo, no validación del contenido)
modelo: gpt-6-astra, esfuerzo: high, vía: codex exec sellado (codex-cli 0.175.0)
inicio: 2026-12-10T17:10:26Z  fin: 2026-12-10T17:14:24Z
documento: /home/ignac/qca-causal-cones/theory/THIRRING_GENERIC_CHI_FLAVOUR_GATE.md ; último commit observado: 632301f ; sha256 de la copia enviada 9ff7c37f49118d162b4616709fcb6992fa163a86e9d1f1272a914b2508ee7c30
documento: /home/ignac/qca-causal-cones/reports/2026-12-09--thirring-generic-chi-flavour-t1.md ; último commit observado: 5bde9a8 ; sha256 de la copia enviada c01a54a4ffac81dc5ab6b994a0df9f05131f856c00823e16e192fb39d6d4f30a
documento: /home/ignac/qca-causal-cones/reports/2026-12-09--thirring-generic-chi-flavour-t2.log ; último commit observado: 5bde9a8 ; sha256 de la copia enviada bf52ee77acb9eaaa39856be95c2066c985191b463b0af99e7640b3a519f1413c
documento: /home/ignac/qca-causal-cones/reports/2026-12-09--thirring-generic-chi-flavour-t2-run-1.log ; último commit observado: 9c1d602 ; sha256 de la copia enviada e526fb8e8c00602ad47ca87fa27b98f9d12b3d9ff8b8bae4a42729a4234f190f
documento: /home/ignac/qca-causal-cones/scripts/verify_thirring_generic_chi_flavour.py ; último commit observado: 9c1d602 ; sha256 de la copia enviada 80c776c07962c1e9fa2e1b3ffd5218e416d22720b73718c1a7c4c8d819140322
documento: /home/ignac/qca-causal-cones/scripts/verify_thirring_flavour_packet.py ; último commit observado: 8d7e444 ; sha256 de la copia enviada 7e66c30ac95cb3b7f76f195831ec1d742e595dad52994361d44dcdcf8c0af6cd
documento: /home/ignac/qca-causal-cones/scripts/verify_thirring_low_energy_packet.py ; último commit observado: 8b41761 ; sha256 de la copia enviada a1900674990354db197e7daddfdefb46d0a23536ba3b5e0688c2b45250f4d517
documento: /home/ignac/qca-causal-cones/theory/THIRRING_FLAVOUR_PACKET_GATE.md ; último commit observado: d0c59cb ; sha256 de la copia enviada df61430f415eddc5e3186e19bfcd61f5fa15a33299c61a4d9880409f58a22231
documento: /home/ignac/qca-causal-cones/reports/2026-11-14--thirring-flavour-packet.md ; último commit observado: 918f7f4 ; sha256 de la copia enviada 39e595ce17ac1e5f2f0ad6fa3821f5e413e44ed2a0126aa39c4674e58eb8118e
documento: /home/ignac/qca-causal-cones/reports/2026-11-09--thirring-low-energy-packet.md ; último commit observado: 55f2b43 ; sha256 de la copia enviada d5d21b221fc3c70d15dfb6c57cbc40372a51a40c2bda59b14eb7c974546d2f2f
documento: /home/ignac/qca-causal-cones/reports/2026-11-14--thirring-matchgate-a5.md ; último commit observado: e6bcef1 ; sha256 de la copia enviada ad3963dfa5a73839b7d8d7d7d2297cf09a45993a1babf017d0f58819f267248a
entrada_astra.txt sha256 626efd79c00d0faa86b7ab4d7b1f9991e441deb157e571c557f25715cf93a95b
respuesta sha256 028b60d234d5d49bbdfff076aee7c02b21dc51351317de9078991fd63faf9389
-->

**G1: reparación necesaria en la demostración presentada.** Hay un error explícito en la fase espectral del sector mixto y una inconsistencia en la transcripción atribuida a la Ec. (12). Ambos pueden corregirse con las definiciones adjuntas; hecha esa reparación explícita, el argumento sí cierra G1, incluida la norma de operador y la fijación de fase.

**G2: se sostiene.** El cambio de registro y los determinantes son correctos. Su interpretación como puerta físicamente realizada depende de G1, cuya reparación detallo abajo.

He derivado a mano las identidades y estimaciones siguientes e inspeccionado los scripts. No he ejecutado código ni consultado los artículos originales. Los registros de ejecución y las referencias bibliográficas se consideran documentación aportada, no comprobaciones reproducidas.

**Objeciones, ordenadas por gravedad**

1. **Fase espectral incorrecta del sector mixto — documento 2, §2, último párrafo.**

   El informe utiliza \(\omega(q_r)-\omega(q_l)\). Pero el segundo momento del sector mixto es \(q_l+\pi\), y
   \[
   \omega(q_l+\pi)=\pi-\omega(q_l).
   \]
   Por tanto,
   \[
   \lambda_{+-}
   =e^{-i\omega(q_r)}e^{+i\omega(q_l+\pi)}
   =-e^{-i[\omega(q_r)+\omega(q_l)]}.
   \]
   La fase respecto de \(\pi\) tiene magnitud \(\omega(q_r)+\omega(q_l)\), no su diferencia. Su límite dividido por \(\mu\) es
   \[
   \sqrt2+\sqrt5,
   \]
   no \(\sqrt5-\sqrt2\).

   **Reparación concreta:** sustituir ese cálculo y retirar el argumento de Lipschitz utilizado allí. Frente a las fases excepcionales \(\pm(q_r+q_l)\) consideradas en el informe, la separación corregida sigue siendo uniforme:
   \[
   \operatorname{dist}_{\mathbb S^1}(\lambda_{+-},\lambda_{\rm exc})
   \ge c\mu
   \]
   para \(\mu\) suficientemente pequeño y algún \(c>0\), porque
   \[
   \frac{\omega(q_r)+\omega(q_l)-|q_r+q_l|}{\mu}
   \longrightarrow \sqrt2+\sqrt5-1>0
   \]
   uniformemente en los soportes. La reparación conserva la conclusión y no modifica los paquetes, las transmisiones ni los marcos.

2. **Transcripción incompatible de la fórmula de dispersión — documento 1, §1, “Source formula”.**

   Allí aparecen \(g_\pm\) en **ambos** argumentos. El documento 2, el documento 9 y `eigenfunction_pm` utilizan \(g_+\) en el primero y \(g_-\) en el segundo para el sector mixto. Estas expresiones no son intercambiables.

   **Reparación concreta:** escribir la fórmula correspondiente al producto de bandas realmente empleado:
   \[
   T_{+,s}(q_1,q_2)=
   \frac{g_+(q_1)+z\,g_s(q_2)}
        {g_s(q_2)+z\,g_+(q_1)}.
   \]
   Su validez para la construcción adjunta se deriva directamente del contacto, como muestro a continuación. La atribución literal a la Ec. (12) del PDF queda **[UNVERIFIED]** aquí: no se ha adjuntado esa página original.

3. **La explicación exacta del cambio entre ejecuciones no es auditable por completo — documento 2, §5.**

   Los registros mantienen los mismos nombres de comprobación y sólo cambian dos resultados. El script final ofrece testigos suficientes para las dos desigualdades. Sin embargo, no está adjunta la versión del script de la ejecución 1.

   **Reparación concreta:** distinguir «los nuevos testigos prueban las mismas proposiciones» —comprobable aquí— de «únicamente cambiaron esos predicados» o «el fallo fue exactamente una indeterminación de SymPy» —**[UNVERIFIED]** sin aquella versión—. Esto afecta a la trazabilidad del relato, no a las identidades matemáticas finales.

**Contacto, signo y transmisiones**

La convención efectiva del código es que \(J\) multiplica el contacto por \(z^{-1}\): los ayudantes reciben \(\overline z=e^{i\chi}\). La eigenfunción incorpora \(z\) en su componente \(RL\) de contacto. Es consistente con \(U=FJ\).

Para el producto incidente \((a,b,c,d)\), la combinación sin modificar satisface
\[
H_{RL}=2(b-Tc),\qquad H_{LR}=2(c-Tb).
\]
La antisimetría del estado modificado exige
\[
z(b-Tc)=Tb-c.
\]
Despejando,
\[
T=\frac{c+zb}{b+zc}.
\]
Como \(b=-i\mu g_2\) y \(c=-i\mu g_1\), resulta
\[
T=\frac{g_1+zg_2}{g_2+zg_1}.
\]

En el sector \(++\), \(g_1=-i\mu A_r\) y \(g_2=-i\mu A_l\). En el mixto,
\[
g_-(q_l+\pi)
=-i[-\sin\omega(q_l)-\nu\sin q_l]
=-g_+(q_l)=i\mu A_l.
\]
Así se obtienen exactamente
\[
T_+=\frac{A_r+zA_l}{A_l+zA_r},\qquad
T_-=\frac{A_r-zA_l}{zA_r-A_l}.
\]
El signo de \(T_-\) es correcto.

También puede comprobarse la extensión del argumento de contacto sin recurrir a los ejemplos numéricos: las ecuaciones del semiespacio positivo que alcanzan el contacto utilizan \(RL\), donde \(Jf_{RL}=H_{RL}\). La ecuación de contacto para \(LR\) utiliza igualmente ese componente; la de \(RL\) se obtiene por antisimetría. Las cuatro ondas comparten autovalor porque aplicar \(\Gamma\) a ambas partículas introduce dos signos negativos. Ninguno de estos pasos exige \(z=-i\).

**Módulo, denominadores y regularidad**

De
\[
\sin^2\omega(q)=\mu^2+\nu^2\sin^2q
\]
se obtiene exactamente
\[
A_\mu(q)=\sqrt{1+b_\mu(q)^2}+b_\mu(q),\qquad
b_\mu(q)=\frac{\nu\sin q}{\mu}.
\]
En el soporte derecho, para \(0<\mu\le1/16\),
\[
0<\mu-\mu^{3/2}\le q_r\le\mu+\mu^{3/2}<1.
\]
Luego \(b_\mu(q_r)>0\) y \(A_r\ge1\).

Si \(D_+=A_l+zA_r\) y \(D_-=zA_r-A_l\), sus respectivos numeradores son \(z\overline{D_+}\) y \(z\overline{D_-}\). Por tanto, \(|T_\pm|=1\). Además,
\[
|D_\pm|^2
=A_r^2+A_l^2\pm\frac65A_rA_l
=\left(A_l\pm\frac35A_r\right)^2+\frac{16}{25}A_r^2,
\]
y así
\[
|D_\pm|\ge\frac45.
\]
Es la cota para los denominadores escritos con \(g\), **después de dividirlos por \(\mu\)**. No es una cota constante para los denominadores sin escalar.

En compactos de \(Q\),
\[
b_\mu(\mu Q)
=Q-\mu^2\left(\frac Q2+\frac{Q^3}{6}\right)+O(\mu^4).
\]
La composición con \(\sqrt{1+b^2}+b\) y la cota de denominadores proporcionan:

- primeras y segundas derivadas respecto de los momentos: \(O(\mu^{-1})\) y \(O(\mu^{-2})\);
- variación sobre los soportes: \(O(\delta/\mu)=O(\mu^{1/2})\);
- diferencia entre las transmisiones en los centros y sus valores límite: \(O(\mu^2)\).

Las mismas estimaciones controlan localmente sus fases, pues las transmisiones tienen módulo uno. No hace falta elegir una rama global del argumento.

La separación geométrica
\[
|q_r-q_l|\ge3\mu-2\mu^{3/2}>2\mu
\]
también es correcta. Evita la coincidencia entre los compañeros desplazados e intercambiados del sector mixto. Es independiente del error espectral señalado arriba.

**Puente de paquetes, uniformidad y fase global**

Las estimaciones de colas son consistentes con las escalas declaradas. En particular,
\[
\omega''(q)=
\frac{\nu\cos q}{\mu(1+b_\mu(q)^2)^{3/2}}
=O(\mu^{-1}),
\qquad
T\delta^2/\mu=O(1).
\]
Tras extraer la fase de velocidad, las dos integraciones por partes están justificadas: \(h\) se anula en los extremos y deben conservarse los términos de borde de \(h'\). Producen la cota de amplitud indicada y una masa cuadrática de cola \(O((\delta D)^{-3})\). Para \(D\asymp L\), el error en norma es \(O(\mu^{3/4})\).

El tratamiento del multiplicador no separable mediante Parseval en la otra variable es adecuado. La restricción al semiespacio debe aplicarse después, como dice el informe. Los factores de contacto tienen módulo uno y las constantes permanecen uniformes por las cotas anteriores.

La corrección espectral confirma, además, que el compañero desplazado tiene la misma evolución libre salvo el signo por paso. Para \(T=4L\), ese signo desaparece. La geometría inicial y final y las velocidades utilizadas son correctas.

La comparación libre en \(z=1\) fija el multiplicador saliente: allí ambas transmisiones son \(1\), y en la región saliente el coeficiente \(-T_\pm\) se compara con el coeficiente libre \(-1\). El cociente es \(T_\pm\), no \(-T_\pm\) ni \(T_\pm^{-1}\). Se obtiene
\[
\|U^TS-T_+^{(0)}F^TS\|=O(\mu^{1/2}),\qquad
\|U^TX-T_-^{(0)}F^TX\|=O(\mu^{1/2}).
\]
La comparación inicial con una solución exacta y la unitaridad controlan asimismo cualquier componente ligada omitida; no se necesita suponer que está ausente.

El paso a norma de operador es válido. Si los errores anteriores son \(e_S,e_X\), las columnas no nulas de
\[
D_\mu=U^TB_\mu-B_{\rm out}V
\]
son \(e_S-e_X\) y \(e_S+e_X\). Por la identidad del paralelogramo,
\[
\|D_\mu\|^2
\le\|D_\mu\|_{\rm HS}^2
=2\|e_S\|^2+2\|e_X\|^2
=O(\mu).
\]
Esto prueba uniformidad sobre **todas** las entradas lógicas normalizadas. Las contracciones correspondientes dan las dos cotas requeridas para \(K_\mu-V\) y \(E_\mu\).

AA y BB evolucionan exactamente como en el marco libre porque \(F\) preserva \(G=+1\) y \(J\) es identidad allí. Eso fija la fase global. Por sí solo no fijaría una fase relativa arbitraria del bloque impar; esa posibilidad queda excluida por la comparación incidente/saliente anterior. El argumento conjunto sí da convergencia a \(V\), sin fase global residual.

**Registro por posición y matchgates**

La relación entre marcos es exacta:
\[
B_{\rm out,pos}=-B_{\rm out}P_{\rm swap}.
\]
El signo proviene de intercambiar dos creadores fermiónicos, cada uno correspondiente a un modo ocupado, y no depende del sabor ni de \(\chi\). Con dos portadores la adyacencia es inmediata. Además,
\[
B_{\rm out,pos}B_{\rm out,pos}^*
=B_{\rm out}B_{\rm out}^*,
\]
por lo que ambas fugas usan exactamente la misma proyección.

Para \(C=-P_{\rm swap}V\),
\[
A(C)=-I_2,\qquad
B(C)=-\begin{pmatrix}\beta&\alpha\\\alpha&\beta\end{pmatrix}.
\]
Por tanto,
\[
\det A=1,\qquad
\det B=\beta^2-\alpha^2=-T_+T_-
=\frac{z^2-r^2}{z^2r^2-1},
\]
y
\[
\det B-1=\frac{(1+z^2)(1-r^2)}{z^2r^2-1}.
\]
Aquí \(0<a_l<1<a_r\), luego \(r>1\). Como \(\operatorname{Im}(z^2)=-24/25\), el denominador y \(1+z^2\) son no nulos. Así, \(\det B\ne1\).

Como comprobación adicional, al sustituir \(z^2=-1\) se recupera \(\det B=1\), coherente con A5 en \(\chi=\pi/2\).

La condición de igualdad de determinantes de los dos bloques unitarios es la definición de matchgate admisible utilizada en los documentos. La atribución textual a la página original de Jozsa–Miyake no puede comprobarse aquí. Algebraicamente,
\[
\rho(GH)=\rho(G)\rho(H),\qquad \rho(G)=\frac{\det A(G)}{\det B(G)},
\]
para estas puertas que preservan paridad. Componer a izquierda o derecha con matchgates admisibles conserva \(\rho\). Las fases globales y las fases diagonales de una sola línea también tienen \(\rho=1\). Esta parte es correcta.

**Qué prueban las comprobaciones del script**

Las comprobaciones de eigenfunciones prueban identidades exactas en los puntos y sitios examinados, según los registros. La comprobación de no nulidad evita una validación vacía de la función cero. No prueban por sí mismas la identidad para todos los momentos del soporte ni el límite \(\mu\to0\).

Las comprobaciones de denominadores verifican identidades y testigos algebraicos útiles. La conexión con el soporte mediante \(\sin q_r>0\), y algunas inferencias de positividad, se completan a mano. Son suficientes para esta instancia, pero no constituyen una demostración automática integral de la cota uniforme.

F3 verifica correctamente el álgebra del código, una vez justificada la ortogonalidad de los cuatro modos físicos. F4 introduce las imágenes
\[
S\mapsto T_+S,\qquad X\mapsto T_-X
\]
como hipótesis. Su resultado `no-leakage-in-model` es consecuencia de construir esas imágenes dentro del código: **no comprueba la fuga de la evolución física**.

Las comprobaciones de unitariedad, intercambio y determinantes son pertinentes. Los testigos finales de no nulidad son suficientes para las constantes escritas, junto con las identidades y denominadores anteriores. Las etiquetas “centre value” deberían decir “valor límite en los centros”: no se están calculando las transmisiones exactas a \(\mu>0\).

No se ejecutan los `main()` de los verificadores importados; por tanto, el nuevo recuento no incorpora sus comprobaciones antiguas ni sus evaluaciones aproximadas. El script imprime hashes, pero no los contrasta automáticamente con valores esperados.

Las derivadas, las colas, el margen espectral, la comparación de paquetes, la fijación de fase y T3 siguen siendo argumentos escritos. El **37/37 no establece G1**, y el informe final lo reconoce correctamente.

Respecto de las dos ejecuciones, no observo una relajación matemática del objetivo en los testigos finales: siguen probando \(\beta\ne0\) y \(\det B\ne1\). Lo que no puede certificarse con lo adjunto es que esos fueran los únicos cambios de código.

Aceptaría, tras incorporar las dos correcciones matemáticas explícitas, el resultado para **esta única colisión**, con los paquetes, tiempos y marcos declarados:
\[
\|K_\mu-V\|,\ \|E_\mu\|=O(\mu^{1/2}),
\]
y la clasificación de su puerta de cruce como no matchgate admisible. `A5_OBSTRUCTION_LIFTED_AT_CHI` es aceptable únicamente como abreviatura de que **la identificación de cada cruce con un matchgate usada en A5 falla en esta instancia**. No demuestra dificultad de simulación clásica, composición, universalidad, F ni coexistencia.