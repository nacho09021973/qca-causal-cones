# Revisión externa: contraejemplo s=4 a B_infty^* (cono estricto)

Autorización: usuario «sí, lanza la revisión ciega con Grok» (2026-12-10).
Motivo: la revisión de 2026-09-15 (aeec462) no registra qué modelo o persona
la hizo, así que no consta como revisión de otra familia. Autor del texto:
no registrado (commits 1dae941 y aeec462 sin trailer de coautoría; familia del
modelo [UNVERIFIED]); revisor: Grok (xAI), mediante revision-ciega grok del
PATH. Herramientas: ~/herramientas commit 4a4fcca.
Revisados: theory/S4_STRICT_CONE_COUNTEREXAMPLE.md (1dae941, SHA256
bc15165e1acb4268…), scripts/cert_Aa_s4_counterexample.py (1dae941,
635a24706df763ef…), scripts/review_Aa_s4_exact.py (aeec462, 96cbb4733a175d6e…).
Ambos scripts dieron PASS al ejecutarse en esta sesión (2026-12-10).
Máximo: una ronda sustantiva. No se autoriza investigación nueva ni promoción.
Cierra el encargo: un informe completo de esta ronda.

---
Revisa adversarialmente el contraejemplo adjunto a la afirmación fuerte
B_infty^*: c_0 = c_strict^iso, donde c_strict^iso es el inradio del cuerpo
causal estricto asintótico C_infty^strict (definido por el soporte exacto de
Fourier de A^n, n -> infinito) y c_0 es la pendiente lineal de Weyl en el
nodo. La familia es, en C^4 = C^2_sigma ⊗ C^2_tau, con 0<a<1, b=sqrt(1-a^2):
T_x=b tau_x+a tau_z, T_y=b tau_y+a tau_z, T_z=-b tau_x+a tau_z,
Gamma_i=sigma_i ⊗ T_i, A(k)=W_theta prod_i exp(-i k_i Gamma_i/sqrt3),
W_theta=I ⊗ exp(-i theta tau_z), theta=pi/4. Veredicto del autor:
C_infty^strict=C_micro=[-1/sqrt3,1/sqrt3]^3, c_strict^iso=1/sqrt3, pero
c_0(a)=a/sqrt3 < 1/sqrt3; la familia es irreducible y D2-covariante con
R_i=sigma_i ⊗ I. Tu objetivo es encontrar un error, un supuesto oculto o un
hueco real, o explicar por qué se sostiene. No aceptes los PASS de los
scripts como prueba.

Comprueba desde las definiciones:
(1) T_i Hermíticas e involutivas; descomposición en ocho coeficientes BCC
    A_h = W P_x^{s_x} P_y^{s_y} P_z^{s_z}, sin término on-site; unitariedad;
(2) covariancia D2: R_l A(k) R_l^† = A(l k), incluido que la acción sobre k
    es la correcta para las rotaciones binarias;
(3) la fórmula de la traza de los coeficientes de vértice y que no se anula
    para 0<a<1 en theta=pi/4; si traza no nula implica no nilpotencia, y si
    el argumento «n h_s solo se alcanza con la palabra h_s+...+h_s» da
    conv(S_n/n)=C_micro para todo n; si la definición de C_infty^strict
    usada es la que hace relevante la afirmación B_infty^*;
(4) el argumento de irreducibilidad (conmutante común escalar), incluidas
    las sumas con signo que recuperan W y W Gamma_i;
(5) nodos en k=0: dos dobletes de rango dos en e^{∓i theta}, compresión
    P_+ Gamma_i P_+ = a sigma_i P_+, y que de ahí sale un cono isótropo no
    degenerado de velocidad a/sqrt3 (y que la teoría de perturbaciones de
    primer orden es válida con dobletes separados en cuasienergía);
(6) la métrica cuántica g_ij(0)=(1-a^2)/(6 sin^2 theta) delta_ij y la
    identidad c_0^2 + 2 sin^2(theta) g_ii = 1/3, y que se presenta solo
    como identidad de la familia;
(7) si el contraejemplo refuta realmente la forma fuerte declarada
    (localidad, unitaridad, homogeneidad, covariancia D2 discreta en la
    vecindad BCC fija) o si depende de algo que esa forma excluía
    implícitamente (p. ej. nodo a cuasienergía no nula, W no global,
    multiplicidad interna, comparación de c_0 de un doblete con el cuerpo
    del símbolo completo de dimensión 4);
(8) correspondencia de los dos scripts con el documento, y si el segundo es
    realmente independiente del primero.

Se adjuntan el documento analítico y los dos scripts. No tienes acceso al
repositorio ni puedes ejecutar código. Distingue lo que derivas a mano de lo
que solo inspeccionas. No afirmes haber leído PDFs no adjuntados.

Entrega en español: veredicto (se sostiene / reparación necesaria /
refutado / no decidido), derivaciones críticas, objeciones ordenadas por
gravedad con sección y reparación concreta, y el alcance exacto que
aceptarías. Si no hay fallos, dilo sin inventar objeciones. Ninguna
propuesta de protocolo o búsqueda adicional es necesaria.
---
