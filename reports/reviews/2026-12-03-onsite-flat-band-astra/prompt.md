# Revisión externa: lema de bandas planas con término en el sitio escalar en N3 ∪ {0}

Autorización: usuario «1» (opción "contrato mínimo, verificador exacto y una
revisión de otra familia", 2026-11-19) y «mandale la revision a codex»
(2026-12-03), tras el intento con Grok del 2026-11-19 que no produjo informe
(commit 401e413). Autor del texto: Claude Code (Claude Opus 5.5, Anthropic);
revisor: GPT-6 Astra (OpenAI) con codex exec, otra familia, mediante
revision-ciega astra del PATH. Herramientas: ~/herramientas commit 4a4fcca.
Resultado revisado: commit 5a20249 (contrato SHA256 7db3a4d6…, informe
4b80b2fb…, script 644b5181…), sin cambios hasta HEAD c4e2f05.
Máximo: una ronda sustantiva. No se autoriza investigación nueva ni promoción.
Cierra el encargo: un informe completo de esta ronda.

---
Revisa adversarialmente esta afirmación: en d=3, con soporte
S = N3 ∪ {0}, N3 = (±1,±1,±1)/sqrt3, todo símbolo unitario
U(k) = λ I + sum_{h in N3} e^{-ik.h} T_h con término en el sitio escalar y los
ocho T_h no nulos tiene autovalores en {e^{±i arccos λ}} para todo k (bandas
planas), y por tanto ningún cono isotrópico con c_0 > 0. Por Schur, esto se
aplica a cualquier representación interna irreducible de un grupo que fija
el origen (en particular las clases T3, O3, O4 con término en el sitio).
Tu objetivo es encontrar un error, un supuesto oculto o un hueco real, o
explicar por qué se sostiene. No aceptes el recuento 14/14 como prueba.

Comprueba desde las definiciones:
(1) que la identidad de unitariedad en ℓ = h ∈ N3 recibe exactamente los
    pares (0,h) y (-h,0), y por tanto T_{-h} = -T_h^dagger (con λ > 0 tras
    fijar una fase global); si la reducción de fase es legítima;
(2) que V^dagger = -V, U + U^dagger = 2λ I y U^2 - 2λU + I = 0, y que esto
    fija el espectro sin argumento de continuidad;
(3) los casos λ = 0 y λ = 1, y si 0 < λ < 1 queda bien justificado;
(4) el paso de Schur: que una representación proyectiva irreducible de un
    grupo que fija el origen obliga a T_0 = λ I bajo la covariancia
    T_{gh} = R_g T_h R_g^dagger;
(5) si el uso de unitariedad por un lado (U^dagger U = I, identidades de
    coeficientes) basta para todo lo que se usa, incluido U U^dagger = I;
(6) correspondencia del script con lo que el informe dice que comprueba, y
    el argumento de que s = 2, 3 cubre todo s;
(7) si el alcance declarado (solo T_0 escalar, solo N3 ∪ {0}, sin
    afirmación de existencia) es correcto o se excede; y si la conclusión
    "la pregunta de rigidez no tiene objeto" es la lectura correcta.

Se adjuntan contrato, informe, script y registro de ejecución. No tienes
acceso al repositorio ni puedes ejecutar código. Distingue lo que derivas a
mano de lo que solo inspeccionas.

Entrega en español: veredicto (se sostiene / reparación necesaria /
refutado / no decidido), derivaciones críticas, objeciones ordenadas por
gravedad con sección y reparación concreta, y el alcance exacto que
aceptarías. Si no hay fallos, dilo sin inventar objeciones. Ninguna
propuesta de protocolo o búsqueda adicional es necesaria.
---
