# Bounded review by Astra: universality endpoints and U_L coin identification

Prepared 2026-12-10 on research/dispersive-horizon-channels,
base commit 71ced8fbbeb067887e054a6ddfb6dfdf753a4721 (71ced8f). User
instruction: «adelante» (2026-12-10). Sending authorized: «si»
(2026-12-10), after a generation probe in which gpt-6-astra answered.
Context: round 1 (7379f45) left the endpoints INCONCLUSIVE only through
their dependence on U-B/U-C, and Step 0 and the condition-5 deduction
INCONCLUSIVE for lack of the U_L coin definition. Round 2 (d199407) gave
repaired U-A, U-B, U-C PASS per rule. Amendment 1 approved (5f61b2b).
Endpoints constants corrected (ea313b7). Identification note 71ced8f.
Objective: close obligations 0 and 4 and the condition-5 deduction, in
their per-rule form. Expected result: one named verdict per unit. Maximum
rounds: 1. Closes when the report is delivered; anything left open stays
OPEN. Nothing is promoted by this review. Tools: herramientas 4a4fcca.
Only the text between the two lines `---` is sent.

---
# Revisión acotada: extremos e identificación de las monedas de U_L (una ronda)

No tienes herramientas. Usa solo los documentos adjuntos. Si te falta
espacio, da primero la tabla de veredictos.

**Para el revisor.** Actúas como revisor adversarial independiente, de una
familia de modelos distinta de la del autor (Claude). En rondas anteriores,
un revisor de tu familia dejó INCONCLUSIVE:
- los extremos (obligación 4), solo porque dependían de U-B y U-C, que en
  la segunda ronda recibieron PASS para cada regla (documento 12);
- el Step 0 y la deducción de la condición 5 para las anclas, porque
  faltaba la definición de las monedas del U_L heredado.
El autor ha añadido esa definición (documento 3) y una nota que la
identifica con el verificador (documento 2). Intenta refutar antes de
aceptar. Trabaja solo con los documentos adjuntos. Si algo que necesitas
no está en ellos, dilo y marca el punto INCONCLUSIVE; no lo supongas.

La Enmienda 1 (documento 11), aprobada por el usuario, declara que no se
cumplen las cláusulas de uniformidad de las obligaciones 2 y 3, y evalúa
U1 regla a regla. No revises la enmienda: tómala como marco. Los PASS que
des aquí valen en esa forma por regla.

## Documentos adjuntos (SHA256 calculado con `sha256sum` el 2026-12-10, en `71ced8f`)

Bajo revisión:

1. `reports/2026-12-10--dispersive-horizon-leading-order-universality-endpoints-scalar-limit.md`
   `16193628ee24495c6d685ba5f3021d30443497476066b71d677ca8893ab1b1ec`
   — extremos E1–E6 (obligación 4). El límite escalar ya tiene PASS; no lo
   revises.
2. `reports/2026-12-10--dispersive-horizon-leading-order-universality-UL-coin-identification.md`
   `09f249ac250048311d257b5943d38faffd8e19c58220fbbb535fd3b792dc01aa`
   — nota de identificación de las monedas.

Fuentes para la identificación y el Step 0:

3. `reports/2026-11-26--dispersive-horizon-three-step-transfer.md`
   `7e372669d0155b26c26b50e464c33a4c7d6612dcf2d5e791b01d57cda90d63b6`
   — definición primaria de U_L (§2, §4).
4. `scripts/verify_dispersive_horizon_leading_order_universality_step0.py`
   `e09e6ffcb40efa98aa45d1e7584babe267dd4a1ee11b3cc01e9b70ef3b88f223`
5. `reports/2026-12-09--dispersive-horizon-leading-order-universality-step0.md`
   `f71998bbd9a9d887d63f20cee037d61c1f8c6da32b470681293b3f5e4a2050f9`
6. `reports/2026-12-09--dispersive-horizon-leading-order-universality-step0-run-2.txt`
   `35b070fd3c0fb2e877f83f3523f35d29467f058c1a06d2a02675239608875f87`
7. `theory/DISPERSIVE_HORIZON_CUBIC_READOUT_GATE.md`
   `1d50d9750a393ff3aa3b12cd8afd36815a4d6b3d3884e4fe37a0d20b929e4a43`
   — V₀, Q_h y los factores añadidos.

Lo que consumen los extremos:

8. `reports/2026-12-09--dispersive-horizon-leading-order-universality-lemma-UB.md`
   `5c5f6c048e5d92d260ba979674055f9d9e940dff168efea81fc675b67ff14ff9`
9. `reports/2026-12-09--dispersive-horizon-leading-order-universality-lemma-UC.md`
   `31ad13fd1ecac9df3569dcdd0572927fb07d416a62005e0e6781d5af7b959902`

Marco:

10. `theory/DISPERSIVE_HORIZON_LEADING_ORDER_UNIVERSALITY_GATE.md`
    `8b3c1bc2a5405f6265bc429057caf55292f49fda129bce4aad9fa915c68dedc4`
11. `theory/DISPERSIVE_HORIZON_LEADING_ORDER_UNIVERSALITY_GATE_AMENDMENT_1.md`
    `111137f62d09165ad453171d7eef132c451f36ed1eed1136ed6114cecc1e6070`
12. `reports/reviews/2026-12-10-leading-order-universality-repairs-astra/informe_astra.md`
    `9fe87d466c15bc013c8181285055f36274caacbcbbe6e6348e1caa9b7bd4198b`
    — segunda ronda, PASS de U-A, U-B y U-C reparados.

## Qué comprobar

**1. Identificación de las monedas de U_L (documentos 2, 3, 4).**
- ¿Coincide cada fila de la tabla del documento 2 con el documento 3 (§2,
  §4) y con las líneas citadas del verificador (280–293, 187–197, 298)?
  Incluye: C(θ) y C(−2θ) con θ = arccos √t; S(k) = diag(e^{ik}, e^{−ik});
  L₋(k) = e^{−ik}I; el orden de W = S C(θ) S C(θ) S C(−2θ); U = L₋W².
- ¿Es correcta la convención de ondas planas (∝ e^{−ikx}) con la que el
  documento 3 obtiene S(k) y L₋(k)?
- ¿Es Q_h = (u₊(0), u₋(0)) del verificador la del contrato cúbico?
- ¿Es correcto que congelar en y = x/L sustituye la evaluación por sitio
  del §4?

**2. Step 0 (obligación 0).** Con la identificación, ¿cubre el verificador
0.1–0.4 para las anclas heredadas (U2 con los dos perfiles, U3, U4)? Ya
comprobaste en la primera ronda la lógica del código para los símbolos que
construye; ahora se trata solo de si esos símbolos son los de las anclas.

**3. Condición 5 para las anclas (deducción).** ¿Se sigue del documento 2
que todas las entradas de moneda de U_L (√t, √(1−t), 2t−1, 2√(t(1−t)))
tienen derivadas en y acotadas en ℝ, para los dos perfiles con
t ∈ (5/16, 7/16)? ¿Son constantes en y los factores añadidos de V₀, V₀^{(q)}
y W según los documentos 2 y 7?

**4. Extremos (obligación 4), condicionados a U-B y U-C reparados.**
- E1: muestreo, normalización O(ℓ⁻¹), lift y corrector inicial. ¿Es
  correcta la lectura de u₊(x) como u₊(x/L) y su coste O(ℓ/L) en la otra
  lectura?
- E2: telescopado por unitaridad. ¿Consume exactamente la suma de defectos
  de U-B y U-C reparados, con g = χg₀ (U-B R-B1) y H_j soportada en
  |x| ≤ 2L?
- E3: lift final y corrector, O(W⁻¹) y O(L^{−1/4}).
- E4: de norma a probabilidad, incluidos los dos espines.
- E5: suma de Riemann, extremos de la ventana, desfase temporal
  O(L^{1−n/2}).
- E6: total O(L^{−1/4} + L^{−1/n}).
- La frase corregida de las constantes (C y L₀ dependen de Λ_k): ¿es
  coherente con U-B y U-C reparados? ¿Queda algún otro paso de E1–E6 que
  necesite una cota de clase que la prueba reparada no da?

## Entrega

| Unidad | Veredicto |
| --- | --- |
| Identificación de las monedas de U_L | PASS / FAIL / INCONCLUSIVE |
| Step 0 (obligación 0) para las anclas | PASS / FAIL / INCONCLUSIVE |
| Condición 5 para las anclas (deducción) | PASS / FAIL / INCONCLUSIVE |
| Extremos (obligación 4), por regla | PASS / FAIL / INCONCLUSIVE |

- **PASS:** comprobaste el argumento y no encontraste un fallo. Di qué
  comprobaste.
- **FAIL:** solo con contraejemplo explícito o con la igualdad o cota
  concreta que es falsa, y por qué.
- **INCONCLUSIVE:** solo indicando la desigualdad que falta (enunciado
  preciso, escala y lugar) o el dato ausente de los documentos.

No asignes los veredictos del contrato (PROVED_UNDER_FROZEN_CONTRACT,
POSITIVE_SCALAR_LIMIT, PASS por ancla), no evalúes la novedad y no amplíes
el alcance físico.

---
