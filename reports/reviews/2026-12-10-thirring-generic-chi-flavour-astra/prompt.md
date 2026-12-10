# Revisión externa: puerta de sabor de Thirring a acoplamiento fijo z = (3−4i)/5

Autorización: usuario «pues pasaloo a Astra» (2026-12-10). Autor del
texto revisado: Claude Code (Claude Opus 5.5, Anthropic); revisor: GPT-6
Astra (OpenAI), otra familia, mediante revision-ciega astra del PATH. El
contrato (Sec. 9) proponía Grok; el usuario eligió Astra; se registra la
desviación. Generación de gpt-6-astra comprobada el 2026-12-10 antes del
envío. Herramientas: ~/herramientas commit 4a4fcca.
Contrato congelado 632301f (SHA256 9ff7c37f…); verificador 9c1d602
(SHA256 80c776c0…); informe y registros 5bde9a8 (informe c01a54a4…,
registro T2 bf52ee77…). Máximo: una ronda sustantiva. No se autoriza
investigación nueva ni promoción. Cierra el encargo: un informe completo de
esta ronda.

---
Revisa adversarialmente esta afirmación del autor (nivel PRELIMINARY): en el
QCA de Thirring U = F J, con ν = sqrt(1 − μ²), a acoplamiento fijo
z = e^{−iχ} = (3 − 4i)/5, con los dos paquetes, el código de sabor y los
marcos de comparación B_μ, B_out = F^T B_μ del contrato de paquete de sabor
(centros +μ y −2μ, a_r = sqrt2 + 1, a_l = sqrt5 − 2), cuando μ → 0:

(G1) ‖K_μ − V‖ → 0 y ‖E_μ‖ → 0 en norma de operador, uniformemente sobre
     las entradas lógicas normalizadas, con K_μ = B_out* U^T B_μ,
     E_μ = (I − B_out B_out*) U^T B_μ y
     V = 1 ⊕ [[α, β], [β, α]] ⊕ 1, α = (T₊ + T₋)/2, β = (T₊ − T₋)/2,
     T₊ = (a_r + z a_l)/(a_l + z a_r), T₋ = (a_r − z a_l)/(z a_r − a_l),
     sin fase global dependiente de μ;
(G2) en el registro ordenado por posición la puerta de cruce es −P_swap V,
     con det A(−PV) = 1 y det B(−PV) = (z² − r²)/(z² r² − 1) ≠ 1,
     r = a_r/a_l, y por tanto no es un matchgate admisible
     (det A/det B ≠ 1).

Veredictos del autor: FLAVOUR_GATE_AT_CHI_ESTABLISHED,
NON_MATCHGATE_CROSSING, A5_OBSTRUCTION_LIFTED_AT_CHI, sólo para esta
instancia. No se afirma universalidad, composición, la premisa F, nada a
otros χ ni coexistencia.

Contexto: el puente paquete/dispersión y la puerta de sabor están revisados
y promovidos sólo a χ = π/2. Allí χ entraba en |T| = 1 y en la cota
inferior del denominador dividido por μ. El contrato exige, para cada paso,
decir si es independiente de χ o dar su sustituto en z = (3−4i)/5, y no
reparar en silencio un paso que falle. Tu objetivo es encontrar un error,
un supuesto oculto o un hueco real, o explicar por qué se sostiene. No
aceptes el recuento 37/37 como prueba de G1: el contrato dice que las
comprobaciones puntuales de T2 no establecen G1 por sí solas.

Comprueba desde las definiciones:
(1) la ecuación de contacto z(b − Tc) = Tb − c y que las fórmulas de T₊ y
    T₋ salen de ella y de la Ec. (12) de 1711.03920 a z general, incluido
    el signo y el uso de g₋(q_l + π) = −g₊(q_l) en el sector mixto;
(2) |T_±| = 1 y la cota uniforme ≥ 4/5 de los denominadores divididos por
    μ sobre los soportes, en particular que A_r ≥ 1 en el soporte derecho
    para μ pequeño y la identidad
    A_r² + A_l² ± (6/5)A_r A_l = (A_l ± (3/5)A_r)² + (16/25)A_r²;
(3) las cotas de derivadas y de variación de fase O(μ^{1/2}), la
    convergencia a los valores límite O(μ²), y el margen de degeneración
    del sector (+,−);
(4) que la estimación de G1 es una cota en norma de operador uniforme sobre
    el código, no por estado de base, y que la normalización de fase
    respecto de las columnas exactas AA y BB, fijadas por la comparación
    libre, elimina la fase global dependiente de μ que el contrato previo
    permitía;
(5) T3: que el argumento de signo de A5 (s = −1, adyacencia, orden de
    creación fermiónico) no usa χ, que la imagen de salida es la misma en
    ambos marcos, y la cuenta de determinantes, incluida
    det B − 1 = (1 + z²)(1 − r²)/(z² r² − 1) con r > 1 e Im(z²) = −24/25;
    que la definición de matchgate usada (Jozsa–Miyake, 0804.4050 eq. (1))
    y la invariancia de det A/det B bajo composición con matchgates
    admisibles son correctas;
(6) si cada comprobación del script prueba lo que el informe dice, cuáles
    son tautológicas o débiles, qué queda sólo argumentado a mano, y si la
    corrección entre la ejecución 1 (35/37) y la 2 (37/37) cambió los
    criterios o sólo los testigos;
(7) si el alcance declarado es correcto o se excede.

Se adjuntan: contrato nuevo; informe y registros de ejecución; script
nuevo; los scripts revisados que importa en modo lectura (paquete de sabor
y paquete de baja energía); contrato e informe de paquete de sabor (marcos
y adaptación); informe del puente de contrato 2 (Sec. 4); informe A5. No
tienes acceso al repositorio ni puedes ejecutar código. Distingue lo que
derivas a mano de lo que sólo inspeccionas.

Entrega en español: veredicto (se sostiene / reparación necesaria /
refutado / no decidido) por separado para G1 y G2, derivaciones críticas,
objeciones ordenadas por gravedad con sección y reparación concreta, y el
alcance exacto que aceptarías. Si no hay fallos, dilo sin inventar
objeciones. Ninguna propuesta de protocolo o búsqueda adicional es
necesaria.
---
