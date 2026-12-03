<!-- Procedencia (escrita por ~/herramientas/revision/revision_ciega.sh @ 4a4fccaecc259da07956a30c50ea620f7e21ebd9; lo que sigue a la cabecera es la respuesta sin editar)
script sha256 0bd5b169c5a1662e022af9b3d1a8d816f1dae50a2c2b6a347aa3b19c89bb14e0; biblioteca sha256 af8f09a6b0e93f91a9b34ccbeba6ef48360e8cd5c6971616365fbd9c0528d51c
estado: COMPLETED; salida: 0; motivo de fin: cli_exit_0 (estado operativo, no validación del contenido)
modelo: gpt-6-astra, esfuerzo: high, vía: codex exec sellado (codex-cli 0.173.0)
inicio: 2026-12-03T15:36:01Z  fin: 2026-12-03T15:38:38Z
documento: /home/ignac/qca-causal-cones/theory/ONSITE_SCALAR_FLAT_BAND_GATE.md ; último commit observado: b2ffcdc ; sha256 de la copia enviada 7db3a4d620e688feafc6916d5d803562f00eed4b0ebdcbc3da2990bdf43b7242
documento: /home/ignac/qca-causal-cones/reports/2026-11-19--onsite-scalar-flat-band.md ; último commit observado: 5a20249 ; sha256 de la copia enviada 4b80b2fb7757e63e6cbc2c6c5c3f86255ef58bf382a6f53522944f3da10dc2f5
documento: /home/ignac/qca-causal-cones/scripts/verify_onsite_scalar_flat_band.py ; último commit observado: 5a20249 ; sha256 de la copia enviada 644b5181ecea1e53431b1c9b268c25cbbe9e48a71a52661ee5f496e2121fd035
documento: /home/ignac/qca-causal-cones/reports/reviews/2026-12-03-onsite-flat-band-astra/ejecucion_verificador.txt ; último commit observado: sin versionar ; sha256 de la copia enviada 7ac9bdb8012fee9539381f15836dbf29c0a1fd9e6a9cfbcf0cf79d7b70c75d28
entrada_astra.txt sha256 07691c0f159373f7e8c3e830a65edcae194b0e19995d46fffa03c96c83864cf2
respuesta sha256 da283e03d0436cf10b645275d3684880719d498e88b0c9636fe27b7ec66404a2
-->

**Veredicto: refutado tal como está enunciado.** El contrato incluye \(\lambda=0\), y en ese caso existen símbolos con los ocho desplazamientos activos, bandas dispersivas e incluso un cono isotrópico. El argumento de bandas planas sí es correcto para **\(T_0\) escalar y no nulo**. La reparación principal es delimitar ese supuesto.

He derivado a mano lo que sigue. Del script y del registro solo he inspeccionado el texto suministrado; no he ejecutado código ni comprobado hashes.

1. **Objeción principal: exclusión injustificada de \(\lambda=0\).** Afecta al contrato §§1, 2(a), 2(d), al informe §§1–2 y al enunciado del script.

   Que la clase sin término en el sitio sea vacía para T3/O3/O4 no permite excluir \(\lambda=0\) del enunciado general, que admite cualquier dimensión interna finita y no exige esas simetrías.

   Hay un contraejemplo explícito con \(s=2\). Sean \(\sigma_x,\sigma_y,\sigma_z\) las matrices de Pauli y
   \[
   P_j^\varepsilon=\frac{I+\varepsilon\sigma_j}{2},
   \qquad \varepsilon\in\{\pm1\}.
   \]
   Definamos
   \[
   U(k)=e^{-ik_x\sigma_x/\sqrt3}
         e^{-ik_y\sigma_y/\sqrt3}
         e^{-ik_z\sigma_z/\sqrt3}.
   \]
   Es unitario por ser producto de unitarios. Su expansión es exactamente
   \[
   U(k)=\sum_{a,b,c=\pm1}
   e^{-i(ak_x+bk_y+ck_z)/\sqrt3}
   P_x^aP_y^bP_z^c.
   \]
   Por tanto, tiene el soporte requerido, \(T_0=0\) y
   \(T_{(a,b,c)/\sqrt3}=P_x^aP_y^bP_z^c\). Los ocho coeficientes son no nulos:
   \[
   \operatorname{tr}(T_h^\dagger T_h)
   =\operatorname{tr}(P_z^cP_y^bP_x^aP_y^bP_z^c)
   =\frac14.
   \]

   Dos comprobaciones directas refutan la conclusión espectral:

   - \(U(0)=I\), mientras que para \(\lambda=0\) el conjunto anunciado sería \(\{i,-i\}\).
   - Sobre \(k=(t,0,0)\), sus autovalores son \(e^{\pm it/\sqrt3}\), que varían con \(t\).

   Además,
   \[
   U(k)=I-\frac{i}{\sqrt3}
   (k_x\sigma_x+k_y\sigma_y+k_z\sigma_z)+O(|k|^2).
   \]
   El logaritmo local tiene autovalores
   \[
   \omega_\pm(k)=\pm\frac{|k|}{\sqrt3}+O(|k|^2),
   \]
   de modo que existe un cono isotrópico con \(c_0=1/\sqrt3\), en el sentido usual de su término lineal.

   **Reparación concreta:** exigir \(T_0\ne0\) en el lema general. Tratar \(\lambda=0\) separadamente para las clases cuya vaciedad esté demostrada. El veredicto `PROVED_UNDER_FROZEN_CONTRACT` no es válido para el contrato suministrado.

2. **La geometría, la fase y la prueba para \(T_0\ne0\) son correctas.**

   Escribamos inicialmente \(T_0=\alpha I\), con \(\alpha\in\mathbb C\). Para \(k\) recorriendo el dominio continuo de Fourier, la independencia de los caracteres da, a partir de \(U^\dagger U=I\),
   \[
   \sum_{h_2-h_1=\ell}T_{h_1}^\dagger T_{h_2}
   =\delta_{\ell0}I.
   \]
   No hay dos vértices de \(N_3\) cuya diferencia pertenezca a \(N_3\): sus diferencias tienen coordenadas pares en las unidades utilizadas, mientras que los vértices tienen coordenadas impares. Para \(\ell=h\), quedan exactamente
   \[
   (h_1,h_2)=(0,h),\quad(-h,0).
   \]
   Así,
   \[
   \overline\alpha\,T_h+\alpha T_{-h}^\dagger=0.
   \]

   Si \(\alpha=\rho e^{i\phi}\ne0\), reemplazar \(U\) y todos sus coeficientes por \(e^{-i\phi}\) veces ellos fija \(T_0=\rho I\), \(\rho>0\). Esta transformación preserva unitariedad, actividad y covariancia, y desplaza uniformemente las cuasienergías. Es legítima para estudiar dispersión. Los autovalores del símbolo original llevan el factor adicional \(e^{i\phi}\).

   En esa fase, escribiendo \(\lambda=\rho\), resulta
   \[
   T_{-h}=-T_h^\dagger.
   \]
   Para \(\lambda=0\), en cambio, la identidad es \(0=0\): no impone esa relación.

   La identidad en \(\ell=0\) proporciona
   \[
   \lambda^2I+\sum_hT_h^\dagger T_h=I.
   \]
   Luego \(0\le\lambda\le1\). Si \(\lambda=1\), la positividad de cada sumando obliga a que todos los \(T_h\) sean cero. Por tanto, **si se exige además \(T_0\ne0\)** y algún salto activo, queda justificado \(0<\lambda<1\). No hace falta que estén activos los ocho para esta conclusión.

3. **Antihermiticidad, identidad cuadrática y unitariedad por un lado: no hay hueco.**

   Para \(0<\lambda<1\),
   \[
   V(k)^\dagger
   =\sum_h e^{ik\cdot h}T_h^\dagger
   =-\sum_h e^{ik\cdot h}T_{-h}
   =-V(k).
   \]
   Por ello \(U+U^\dagger=2\lambda I\).

   Puede obtenerse la identidad cuadrática directamente con la unitariedad por el lado que se utilizó para extraer coeficientes:
   \[
   0=(U+U^\dagger-2\lambda I)U
   =U^2+I-2\lambda U.
   \]
   Esto evita incluso recurrir a \(UU^\dagger=I\). En cualquier caso, para matrices cuadradas de dimensión finita, \(U^\dagger U=I\) implica invertibilidad y \(UU^\dagger=I\).

   Si \(Ux=zx\), con \(x\ne0\), entonces
   \[
   (z^2-2\lambda z+1)x=0,
   \]
   y necesariamente
   \[
   z=\lambda\pm i\sqrt{1-\lambda^2}
    =e^{\pm i\arccos\lambda}.
   \]
   La inclusión espectral es puntual y algebraica; **no necesita continuidad**.

   Como segunda derivación,
   \[
   U^\dagger U=(\lambda I-V)(\lambda I+V)
   =\lambda^2I-V^2=I,
   \]
   de donde \(V^2=-(1-\lambda^2)I\). Ambas vías coinciden.

4. **Schur es correcto bajo la hipótesis de representación unitaria; la aplicación nominal a T3/O3/O4 es condicional.**

   Si \(g0=0\), la covariancia da
   \[
   T_0=R_gT_0R_g^\dagger.
   \]
   Para \(R_g\) unitario, equivale a \(T_0R_g=R_gT_0\). Una representación compleja irreducible tiene conmutante escalar, también cuando es proyectiva: las fases de la ley de composición no alteran este argumento.

   Debe explicitarse **«representación unitaria, lineal o proyectiva»** si no forma parte ya de la definición. Para una representación arbitraria, no puede sustituirse sin más \(R_g^\dagger\) por \(R_g^{-1}\).

   Schur no demuestra que el escalar sea distinto de cero. Tampoco certifica por sí mismo la irreducibilidad de unas clases concretas.

   **[UNVERIFIED]** La irreducibilidad y la vaciedad sin término en el sitio de T3/O3/O4 dependen del documento predecesor, que no está adjunto. Aceptadas esas premisas, la aplicación queda bien: el caso cero se excluye mediante el predecesor y el caso no nulo mediante el lema corregido.

5. **El script respalda las manipulaciones indicadas, pero no certifica el enunciado completo.** Afecta al contrato §3 y al informe §3.

   La inspección concuerda con las comprobaciones anunciadas: pares del soporte, mutación, antihermiticidad impuesta, identidad no conmutativa y factorización del polinomio. No veo un error en esas comprobaciones.

   Sus límites concretos son:

   - La relación \(T_{-h}=-T_h^\dagger\) se **impone** para construir \(V\). El script no verifica la legitimidad de dividir por \(\lambda\), y por eso no detecta el contraejemplo anterior.
   - Las comprobaciones para \(s=2,3\) no constituyen por sí mismas una prueba para todo \(s\). La extensión sí se demuestra a mano, sin depender de esos tamaños. Para cada par, poniendo \(q=e^{-ik\cdot h}\),
     \[
     B=qA-\overline q\,A^\dagger
     \quad\Longrightarrow\quad
     B^\dagger=\overline q\,A^\dagger-qA=-B.
     \]
     Esto vale para cualquier tamaño. El informe reconoce correctamente que esa extensión es externa al script; conviene dar esta identidad como justificación explícita.
   - `lambda` solo se declara positiva, no menor que uno. La comprobación de módulo verifica \(\lambda^2+(1-\lambda^2)=1\); necesita la premisa manual \(0<\lambda<1\) para interpretar la raíz cuadrada como real. Es correcta como comprobación auxiliar condicionada.
   - Comprobar que unas expresiones ya construidas sin \(k\) no contienen \(k\) no aporta una demostración independiente de planitud.

   El registro es compatible con el código mostrado. La ejecución efectiva, su duración y los hashes permanecen **[UNVERIFIED]** en esta revisión. El recuento 14/14 no resuelve el fallo de alcance.

6. **«La pregunta de rigidez no tiene objeto» requiere precisar cuál.** Afecta al contrato §4 y al informe §1.

   Para \(T_0\) escalar no nulo, queda excluida la clase de símbolos con un cono de velocidad positiva. En ese sentido, una pregunta de saturación o rigidez **restringida a esos conos** carece de candidatos.

   Eso no elimina preguntas sobre existencia, clasificación o rigidez de símbolos planos. Tampoco permite extender automáticamente el techo del predecesor a otro soporte.

   **Reparación concreta:** decir «no existen candidatos con \(c_0>0\) para el problema de saturación considerado». Mantener abierta la existencia de símbolos planos es correcto. La irreducibilidad es una vía suficiente para obtener \(T_0\) escalar; el lema también cubre representaciones reducibles cuando \(T_0\) sea escalar no nulo.

El alcance exacto que aceptaría es:

> En dimensión interna finita, sea \(U(k)=\alpha I+\sum_{h\in N_3}e^{-ik\cdot h}T_h\) unitario para todo \(k\), con \(\alpha\ne0\) y algún \(T_h\ne0\). Entonces \(0<|\alpha|<1\) y
> \[
> \operatorname{spec}U(k)\subset
> e^{i\arg\alpha}
> \left\{|\alpha|\pm i\sqrt{1-|\alpha|^2}\right\}
> \]
> para todo \(k\). Sus bandas son planas y no tiene un cono isotrópico con \(c_0>0\). No se afirma existencia. La covariancia mediante una representación unitaria irreducible garantiza la scalaridad de \(T_0\), pero no que sea no nulo.

El fallo real es la inclusión de \(\lambda=0\) en la afirmación universal. No encuentro otro fallo algebraico en la demostración para el caso escalar no nulo.