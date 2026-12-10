# Independent review by Grok of the universality chain, obligations 0–5 (per rule)

Prepared 2026-12-10 on research/dispersive-horizon-channels, base commit
a0f468ffad69f7db26d5268b712555dcc94ba73e (a0f468f). User instruction and
authorization: «otra ronda pero hecha por Grok» (2026-12-10). Generation
probe the same day: grok-4.7 and grok-4.6 answered; the tool default
grok-4.7 is used.
Context: three Astra (OpenAI) rounds — 7379f45 (FAIL on U-A, U-B, U-C),
d199407 (repairs PASS), a0f468f (endpoints, identification, Step 0,
condition 5 PASS) — all by gpt-6-astra. This round adds a second family
(xAI). The Astra reports are deliberately not attached. The repair blocks
inside the lemmas do name the earlier objections.
Objective: an independent per-rule check of obligations 0–5 under
Amendment 1. Expected result: one named verdict per unit. Maximum rounds:
1. Closes when the report is delivered; anything left open stays OPEN.
Nothing is promoted by this review. Tools: herramientas 4a4fcca.
Only the text between the two lines `---` is sent.

---
# Revisión independiente: universalidad a orden dominante, cadena completa (una ronda)

No tienes herramientas. Usa solo los documentos adjuntos. Si te falta
espacio, da primero la tabla de veredictos.

**Para el revisor.** Actúas como revisor adversarial independiente, de una
familia de modelos distinta de la del autor (Claude). Revisa la cadena
completa que pretende probar, **para cada regla fija** de la clase C del
contrato y cada λ > 0 fijo, que p_ex → p_n(τ_*) con error
O(L^{−1/4} + L^{−1/n}), y que p_n(τ) > 0 para n impar ≥ 3 y τ ≠ 0.

Otro revisor, de otra familia, ya revisó estos textos. Sus informes no se
adjuntan a propósito. Los bloques «Repairs after the Astra review» de los
lemas resumen sus objeciones y las reparaciones. No des por buenas esas
reparaciones porque otro revisor las aceptara: compruébalas tú.

Intenta refutar antes de aceptar. Trabaja solo con los documentos
adjuntos. Si algo que necesitas no está en ellos, dilo y marca el punto
INCONCLUSIVE; no lo supongas.

**Marco.** El contrato (documento 1) fija la clase C, el protocolo y los
veredictos. La Enmienda 1 (documento 2), aprobada por el usuario, declara
que no se cumplen las cláusulas de uniformidad de las obligaciones 2 y 3:
las constantes pueden depender de normas locales Λ_k de las monedas.
También establece que U1 se evalúa regla a regla. No revises la
enmienda: evalúa la cadena en esa forma por regla. Si encuentras que algún
paso necesita uniformidad incluso para una regla fija, eso sí es un fallo.

## Documentos adjuntos (SHA256 calculado con `sha256sum` el 2026-12-10, en `a0f468f`)

Marco:

1. `theory/DISPERSIVE_HORIZON_LEADING_ORDER_UNIVERSALITY_GATE.md`
   `8b3c1bc2a5405f6265bc429057caf55292f49fda129bce4aad9fa915c68dedc4`
2. `theory/DISPERSIVE_HORIZON_LEADING_ORDER_UNIVERSALITY_GATE_AMENDMENT_1.md`
   `111137f62d09165ad453171d7eef132c451f36ed1eed1136ed6114cecc1e6070`

Bajo revisión, en el orden de la cadena:

3. `scripts/verify_dispersive_horizon_leading_order_universality_step0.py`
   `e09e6ffcb40efa98aa45d1e7584babe267dd4a1ee11b3cc01e9b70ef3b88f223`
4. `reports/2026-12-09--dispersive-horizon-leading-order-universality-step0.md`
   `f71998bbd9a9d887d63f20cee037d61c1f8c6da32b470681293b3f5e4a2050f9`
5. `reports/2026-12-09--dispersive-horizon-leading-order-universality-step0-run-2.txt`
   `35b070fd3c0fb2e877f83f3523f35d29467f058c1a06d2a02675239608875f87`
6. `reports/2026-12-10--dispersive-horizon-leading-order-universality-UL-coin-identification.md`
   `09f249ac250048311d257b5943d38faffd8e19c58220fbbb535fd3b792dc01aa`
7. `reports/2026-12-09--dispersive-horizon-leading-order-universality-lemma-UA.md`
   `b8944b29724f55a9a1f928ef99c2f384eb53e929e6414fa08f361933e29babef`
8. `reports/2026-12-09--dispersive-horizon-leading-order-universality-lemma-UB.md`
   `5c5f6c048e5d92d260ba979674055f9d9e940dff168efea81fc675b67ff14ff9`
9. `reports/2026-12-09--dispersive-horizon-leading-order-universality-lemma-UC.md`
   `31ad13fd1ecac9df3569dcdd0572927fb07d416a62005e0e6781d5af7b959902`
10. `reports/2026-12-10--dispersive-horizon-leading-order-universality-endpoints-scalar-limit.md`
    `16193628ee24495c6d685ba5f3021d30443497476066b71d677ca8893ab1b1ec`

Fuentes para las anclas:

11. `reports/2026-11-26--dispersive-horizon-three-step-transfer.md`
    `7e372669d0155b26c26b50e464c33a4c7d6612dcf2d5e791b01d57cda90d63b6`
    — definición primaria de U_L (§2, §4).
12. `theory/DISPERSIVE_HORIZON_CUBIC_READOUT_GATE.md`
    `1d50d9750a393ff3aa3b12cd8afd36815a4d6b3d3884e4fe37a0d20b929e4a43`
    — V₀, Q_h y los factores añadidos.

## Qué comprobar, por prioridad

**1. U-B con la localización R-B1** (documento 8, paso 0′). Es el punto más
delicado.
- La clase C acota las derivadas en y del símbolo congelado M_y, no las de
  cada moneda. ¿Evita la prueba usar derivadas de monedas fuera de
  |x| ≤ 2L?
- Región interior: ¿están todas las monedas de K_d(x) en |y| ≤ 3? ¿Son los
  pasos 1–5 realmente puntuales en x, de modo que restringir la norma solo
  la reduce?
- Región exterior: ¿basta ‖K_d(x)‖ acotado y la cola de F_j para dar
  (w_j/L)^N por paso y O(L^{1−N/2}) en suma?
- ¿Da la identidad B + Bᵀ = −∂_yA₀ exactamente −v′/2 en todo y? ¿Está g = χg₀
  bien definida y acotada con sus derivadas?
- Paso 2(i): ¿esconde algún resto de Taylor un factor que no decae con w_j?

**2. U-C** (documento 9). ¿Cancela exactamente v₋H_j′ la fuente L⁻¹gu₋F_j?
Comprueba con M = L: ρ ≥ 0, |K| ≤ 1, ‖K(·, z)‖₂ ≤ √(2M + |z|), el soporte de
H_j en |x| ≤ 2L, la nueva fuente sobre u₊ y el resto O(sup‖H″‖) del paso 3.

**3. Ningún término L⁻¹ sin decaimiento por log L.** Lista todas las sumas
sobre m_L ~ (L/κ) log L pasos en U-B, U-C y los extremos. Comprueba que cada
sumando es O(L⁻²) o decae geométricamente con w_j, y que la suma de U-A
punto 5 solo se usa con d ≥ 2.

**4. U-A** (documento 7). Rama analítica uniforme por proyección de Riesz,
imparidad, c_d(y) = O(|y|), cotas ponderadas con n|s|. Comprueba R-A3: las
derivadas en y se obtienen solo de la condición 5, con el contorno fijo
localmente.

**5. Extremos E1–E6 y límite escalar S1–S5** (documento 10). Telescopado
por unitaridad, paso de norma a probabilidad con ambos espines, suma de
Riemann, desfase temporal. Para S1–S5: cota de Paley–Wiener, desplazamiento
del contorno con σ del signo de τ (n impar), extensión entera, lados
verticales, positividad por ceros aislados.

**6. Anclas** (documentos 3–6, 11, 12). ¿Es el símbolo que construye el
verificador el del U_L heredado y el de V₀, V₀^{(q)} y W? ¿Se deduce la
condición 5 para las anclas sin ser un ítem del Step 0? ¿Es correcta
c₅^{(q)} = c₅ + 48/5 y la elección de λ_q?

## Entrega

| Unidad | Veredicto |
| --- | --- |
| Step 0 (obligación 0), incluida la identificación de U_L | PASS / FAIL / INCONCLUSIVE |
| Lema U-A (obligación 1) | PASS / FAIL / INCONCLUSIVE |
| Lema U-B (obligación 2), por regla | PASS / FAIL / INCONCLUSIVE |
| Lema U-C (obligación 3), por regla | PASS / FAIL / INCONCLUSIVE |
| Extremos (obligación 4), por regla | PASS / FAIL / INCONCLUSIVE |
| Límite escalar (obligación 5) | PASS / FAIL / INCONCLUSIVE |
| Condición 5 para las anclas (deducción) | PASS / FAIL / INCONCLUSIVE |

- **PASS:** comprobaste el argumento y no encontraste un fallo. Di qué
  comprobaste.
- **FAIL:** solo con contraejemplo explícito o con la igualdad o cota
  concreta que es falsa, y por qué.
- **INCONCLUSIVE:** solo indicando la desigualdad que falta (enunciado
  preciso, escala y lugar) o el dato ausente de los documentos.

Responde además a las prioridades 1–3 punto por punto. No asignes los
veredictos del contrato (PROVED_UNDER_FROZEN_CONTRACT,
POSITIVE_SCALAR_LIMIT, PASS por ancla), no evalúes la novedad y no amplíes
el alcance físico.

---
