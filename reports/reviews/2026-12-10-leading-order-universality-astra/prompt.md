# Cross-family review by Astra of the leading-order universality obligations 0–5

User authorization: «si» (2026-12-10), answering «¿Autorizas enviar este brief
y sus nueve documentos adjuntos a astra (`gpt-6-astra`) con `revision-ciega`?».
Brief: reports/2026-12-10--dispersive-horizon-leading-order-universality-review-brief.md
(4a7546e). The text sent is that brief from «Para el revisor» on, unchanged,
under a title. Base commit 72cd3a4. Generation probe 2026-12-10: gpt-6-astra
answered. Tools: herramientas 4a4fcca.
Objective: obligation 6 of the gate frozen at 8625fbb. Expected result: one
named verdict per unit (PASS / FAIL with counterexample / INCONCLUSIVE with
the missing inequality). Maximum rounds: 1. Closes when the report is
delivered; anything left open stays OPEN. Nothing is promoted by this review.
Only the text between the two lines `---` is sent.

---
# Revisión adversarial independiente: universalidad a orden dominante (una ronda)

No tienes herramientas. Usa solo los documentos adjuntos. Si te falta
espacio, da primero la tabla de veredictos.

**Para el revisor.** Actúas como revisor adversarial independiente, de una
familia de modelos distinta de la del autor (Claude). Todos los documentos
bajo revisión los escribió un modelo Claude y nadie los ha revisado. Intenta
refutar antes de aceptar. Trabaja solo con los documentos adjuntos. Si algo
que necesitas no está en ellos, dilo y marca el punto INCONCLUSIVE; no lo
supongas.

## Documentos adjuntos (SHA256 calculado con `sha256sum` el 2026-12-10, en `72cd3a4`)

Bajo revisión:

1. `scripts/verify_dispersive_horizon_leading_order_universality_step0.py`
   `e09e6ffcb40efa98aa45d1e7584babe267dd4a1ee11b3cc01e9b70ef3b88f223`
   — verificador del Step 0 (obligación 0). Coincide con el hash que el
   informe del Step 0 registra para la ejecución 2. El fichero no cambia
   desde `40d2701`.
2. `reports/2026-12-09--dispersive-horizon-leading-order-universality-step0.md`
   `f71998bbd9a9d887d63f20cee037d61c1f8c6da32b470681293b3f5e4a2050f9`
   — informe del Step 0.
3. `reports/2026-12-09--dispersive-horizon-leading-order-universality-step0-run-2.txt`
   `35b070fd3c0fb2e877f83f3523f35d29467f058c1a06d2a02675239608875f87`
   — salida de la ejecución 2 (46 checks PASS, exit 0).
4. `reports/2026-12-09--dispersive-horizon-leading-order-universality-lemma-UA.md`
   `5d236efbac35850dd5a20a5e3669fada36f772732d120e3bf8b9ef77bb1a972c`
   — Lema U-A (obligación 1).
5. `reports/2026-12-09--dispersive-horizon-leading-order-universality-lemma-UB.md`
   `f49c7171d64a13141fec54176f7c3b8f0f21704cdde0cc08f3d554cde069198b`
   — Lema U-B (obligación 2).
6. `reports/2026-12-09--dispersive-horizon-leading-order-universality-lemma-UC.md`
   `83c1f4ae1f07a374f2a468a77c38144043d049b3ed9f3a4e8144c36dbfc72846`
   — Lema U-C (obligación 3).
7. `reports/2026-12-10--dispersive-horizon-leading-order-universality-endpoints-scalar-limit.md`
   `3b5768270d66c9c7edc2abf81b0b31f11880acb359d00c4eaf047f2113556c7f`
   — extremos y límite escalar (obligaciones 4 y 5).

Contrato y referencia (no bajo revisión):

8. `theory/DISPERSIVE_HORIZON_LEADING_ORDER_UNIVERSALITY_GATE.md`
   `8b3c1bc2a5405f6265bc429057caf55292f49fda129bce4aad9fa915c68dedc4`
   — contrato congelado. Sin cambios entre `8625fbb` y `72cd3a4`. Define la
   clase C, el protocolo, las predicciones U1–U4, el criterio de sumabilidad y
   los veredictos.
9. `theory/DISPERSIVE_HORIZON_CUBIC_READOUT_GATE.md`
   `1d50d9750a393ff3aa3b12cd8afd36815a4d6b3d3884e4fe37a0d20b929e4a43`
   — solo como referencia para la definición de U_L, V₀ = V_{0,L}, Q_h y los
   factores añadidos («Use a constant frame for every added shift»). La
   estructura de monedas de U_L se hereda de documentos que no se adjuntan.
   Lo que el verificador (doc. 1) parametriza con c = √t, s = √(1−t) es lo
   único adjunto sobre esas monedas.

## Afirmación bajo revisión

El documento 7 afirma, como candidata del autor, que para toda regla de la
clase C con orden de horizonte n y todo λ > 0 fijo,

  |p_ex − p_n(τ_*)| ≤ C (L^{−1/4} + L^{−1/n}),  τ_* = c_n λ^{−n}/(nκ),

con C dependiente solo de las cotas de la clase, de f_* y de λ. Afirma además
que p_n(τ) > 0 para todo n impar ≥ 3 y todo τ ≠ 0. La cadena es: Step 0 →
U-A → U-B → U-C → extremos → límite escalar. Los documentos 4–7 dicen no usar
la transferencia quíntica no revisada ni la prueba A/B heredada. Comprueba
también esa independencia.

## Prioridad 1: los cuatro puntos de «Where the chain is thinnest» (doc. 7)

Atácalos primero y en este orden. Para cada uno, identifica la primera
igualdad o cota que no se justifique, o di que se sostiene.

1. **U-B, paso 2(i).** El símbolo truncado [M_yP]_{≤n} se usa en toda la
   recta mediante restos de Taylor en desplazamientos acotados, sin
   localización espectral de F_j. Comprueba que ningún resto esconde un
   factor que no decae con w_j.
2. **U-C, paso 3.** El paseo actúa sobre un corrector de anchura M = L,
   desarrollado solo a primer orden. Comprueba que el resto
   O(sup‖H″‖) y la nueva fuente sobre u₊ son tan pequeños como se afirma.
3. **U-B, paso 3.** La identidad B + Bᵀ = −∂_yA₀ se obtiene de un desarrollo
   a orden L⁻¹ de W_L*W_L. Comprueba la contabilidad de rutas en
   (W_L*ψ)(x) = Σ_d K_d(x−d)†ψ(x−d), incluida la aparición de ∂_yA₀ y de
   A₀Ψ′ en el desarrollo de W_L*.
4. **Cotas ponderadas con c_n < 0.** U-A enuncia 0 ≤ s_j ≤ τ_*. El documento 7
   dice que las cotas de U-A y U-B solo usan |s| ≤ |τ_*|. Comprueba que es así
   en U-A (puntos 3–4), U-B y U-C.

## Prioridad 2: ningún término que no decae multiplicado por log L

El criterio de sumabilidad del contrato dice que un término L⁻¹ sin
decaimiento, sumado sobre m_L ~ (L/κ) log L pasos, da O(log L) y debe
corregirse. Comprueba:

1. Lista todas las sumas que usan Σ_{j<m} 1 = O(L log L) en U-B, U-C y en los
   extremos. Para cada una, verifica que el sumando es O(L⁻²) por paso (o
   decae con w_j) y no O(L⁻¹).
2. La única fuente O(L⁻¹) sin decaimiento declarada es L⁻¹ g u₋ F_j (U-B).
   Comprueba que U-C la cancela exactamente (paso 2) y que lo que queda
   (fuente ancha v₋ a_j ρ_M u₋, variación temporal, E_j) suma a o(1).
3. Comprueba en concreto: los términos O(L⁻²) de U-B pasos 2(ii) y 2(iii);
   ‖D²F‖ ≲ L⁻² en U-B paso 5; Σ L⁻¹‖H_j′‖ ≲ Σ L⁻² en U-C paso 3; y que la nueva
   fuente sobre u₊ en U-C paso 3 es O(L⁻¹‖H_j‖) por paso, sin un L⁻¹ sin
   decaimiento oculto.
4. U-C afirma: «No log L multiplies a non-decaying term». Confírmalo o da el
   término que lo contradice.

## Prioridad 3: la condición 5 de la clase para las anclas es una deducción

El documento 7 (sección «Consequences», «Anchors») dice que la condición 5
(analiticidad uniforme en k cerca de 0, con derivadas en y acotadas
uniformemente) **no es un ítem del Step 0**, sino una deducción: las
entradas de moneda √t y √(1 − t) son funciones suaves de tanh y o de
y/√(1+y²), con t ∈ (5/16, 7/16).

1. Confirma que el Step 0 (docs. 1–3) no certifica la condición 5 y que el
   documento 7 no la presenta como certificada.
2. Comprueba la deducción para cada ancla: V₀ con los dos perfiles (U2),
   V₀^{(q)} (U3) y W (U4). En particular, ¿dependen de y solo las monedas de
   U_L y son constantes los factores añadidos (Q_h, G_φ, T4, …)? Indica qué
   parte de esto está en los documentos adjuntos y qué parte no.
3. Comprueba que la deducción usa t ∈ (5/16, 7/16), y que esa cota viene del
   Step 0 (derivadas y límites) y no se supone.

## Prioridad 4: el resto de la cadena

Después de las prioridades 1–3:

- **Step 0.** ¿Comprueba el verificador lo que el informe dice que comprueba
  (0.1–0.4)? ¿Sostiene la deducción «v ≠ 0 fuera del horizonte» a partir de
  las derivadas y los límites? ¿Es correcta c₅^{(q)} = c₅ + 48/5 y su uso para
  λ_q?
- **U-A.** Rama analítica uniforme (proyección de Riesz), imparidad,
  |c_d(y)| ≤ C|y| para 3 ≤ d < n y su corolario para e_d, cota ponderada,
  versión en red, suma geométrica sin log L.
- **U-B.** Elevación de grado n − 1, gradientes (−v′/2 exacto y fuente u₋),
  linealización O(W/L), paso temporal. ¿Las constantes dependen de la regla
  solo a través de las cotas de la clase?
- **U-C.** Primitiva con media restada, M = L, balance √(W/M) frente a
  L⁻¹√(MW), tamaños en los extremos.
- **Extremos (obligación 4).** E1 (incluida la lectura de u₊(x) como
  u₊(x/L)), telescopado E2, E3, desigualdad de E4, suma de Riemann E5, total
  E6.
- **Límite escalar (obligación 5).** Cota de Paley–Wiener, desplazamiento de
  contorno con σ del signo de τ, extensión entera, lados verticales,
  positividad por ceros aislados. ¿Falla el argumento para n par, como dice
  el documento?

## Entrega

Un veredicto con nombre por unidad, sin prosa en su lugar:

| Unidad | Veredicto |
| --- | --- |
| Step 0 (obligación 0) | PASS / FAIL / INCONCLUSIVE |
| Lema U-A (obligación 1) | PASS / FAIL / INCONCLUSIVE |
| Lema U-B (obligación 2) | PASS / FAIL / INCONCLUSIVE |
| Lema U-C (obligación 3) | PASS / FAIL / INCONCLUSIVE |
| Extremos (obligación 4) | PASS / FAIL / INCONCLUSIVE |
| Límite escalar (obligación 5) | PASS / FAIL / INCONCLUSIVE |
| Condición 5 para las anclas (deducción) | PASS / FAIL / INCONCLUSIVE |

- **PASS:** comprobaste el argumento y no encontraste un fallo. Di qué
  comprobaste.
- **FAIL:** solo con contraejemplo explícito o con la igualdad o cota
  concreta que es falsa, y por qué.
- **INCONCLUSIVE:** solo indicando la desigualdad que falta (enunciado
  preciso, escala y lugar de la cadena) o el dato ausente de los documentos.

Responde además a las prioridades 1–3 punto por punto. Para cada unidad, di
qué no pudiste comprobar. No asignes los veredictos del contrato
(PROVED_UNDER_FROZEN_CONTRACT, POSITIVE_SCALAR_LIMIT, PASS por ancla): eso
lo decide el usuario después de la revisión. No interpretes ni amplíes el
alcance físico, y no evalúes la novedad.

---
