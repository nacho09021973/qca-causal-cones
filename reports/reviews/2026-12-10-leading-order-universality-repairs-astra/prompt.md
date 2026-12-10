# Bounded re-review by Astra of the repairs to universality Lemmas U-A, U-B, U-C

Prepared 2026-12-10 on research/dispersive-horizon-channels,
base commit d96cfc52e3932c9e90c555d60808f00d75d13409 (d96cfc5). User
authorization to prepare and to send: «si, autorizado» (2026-12-10, twice),
the second after a generation probe in which gpt-6-astra answered.
Context: first Astra review 7379f45 (U-A, U-B, U-C FAIL; endpoints and
Step 0 INCONCLUSIVE; scalar limit PASS). Author repairs: a8f9bf9 (U-A
R-A1–R-A3, U-C R-C1–R-C2), 8c639c6 (U-B R-B1–R-B2), d96cfc5 (U-C note
pointing to R-B1). Class C unchanged.
Objective: check whether each repair resolves the objection it answers and
introduces no new error. Expected result: one named verdict per repair and a
revised verdict for U-A, U-B, U-C. Maximum rounds: 1. Closes when the report
is delivered; anything left open stays OPEN. Nothing is promoted by this
review. Tools: herramientas 4a4fcca.
Only the text between the two lines `---` is sent.

---
# Re-revisión acotada: reparaciones de los lemas U-A, U-B y U-C (una ronda)

No tienes herramientas. Usa solo los documentos adjuntos. Si te falta
espacio, da primero la tabla de veredictos.

**Para el revisor.** Actúas como revisor adversarial independiente, de una
familia de modelos distinta de la del autor (Claude). En una ronda anterior,
un revisor de tu familia dio FAIL a los lemas U-A, U-B y U-C (documento 4).
El autor ha aplicado reparaciones, marcadas en cada lema con un bloque
«Repairs after the Astra review» y etiquetas R-A1…R-C2 en el texto.
Nadie las ha revisado. Intenta refutar antes de aceptar. Trabaja solo con
los documentos adjuntos. Si algo que necesitas no está en ellos, dilo y
marca el punto INCONCLUSIVE; no lo supongas. La clase C del contrato no se
ha modificado: no propongas cambiarla como reparación.

## Documentos adjuntos (SHA256 calculado con `sha256sum` el 2026-12-10, en `d96cfc5`)

Bajo revisión (versiones reparadas):

1. `reports/2026-12-09--dispersive-horizon-leading-order-universality-lemma-UA.md`
   `b8944b29724f55a9a1f928ef99c2f384eb53e929e6414fa08f361933e29babef`
   (versión revisada antes: `5d236efb…`).
2. `reports/2026-12-09--dispersive-horizon-leading-order-universality-lemma-UB.md`
   `5c5f6c048e5d92d260ba979674055f9d9e940dff168efea81fc675b67ff14ff9`
   (versión revisada antes: `f49c7171…`).
3. `reports/2026-12-09--dispersive-horizon-leading-order-universality-lemma-UC.md`
   `31ad13fd1ecac9df3569dcdd0572927fb07d416a62005e0e6781d5af7b959902`
   (versión revisada antes: `83c1f4ae…`).

Contexto (no bajo revisión):

4. `reports/reviews/2026-12-10-leading-order-universality-astra/informe_astra.md`
   `44d5a90db7a9251b6a2bb3c6c31ed40b53a5bf85bc14e046238bba810296b1f5`
   — informe de la ronda anterior, con la construcción D_L.
5. `theory/DISPERSIVE_HORIZON_LEADING_ORDER_UNIVERSALITY_GATE.md`
   `8b3c1bc2a5405f6265bc429057caf55292f49fda129bce4aad9fa915c68dedc4`
   — contrato congelado (clase C, obligaciones, veredictos).
6. `reports/2026-12-10--dispersive-horizon-leading-order-universality-endpoints-scalar-limit.md`
   `3b5768270d66c9c7edc2abf81b0b31f11880acb359d00c4eaf047f2113556c7f`
   — extremos y límite escalar, sin cambios desde la ronda anterior; solo
   para notación y para ver qué consume de U-B y U-C.

## Qué comprobar

**1. Reparaciones locales.**
- **R-A1.** ¿Queda la suma de U-A punto 5 correctamente restringida a
  d ≥ 2? ¿Usa U-B alguna vez el caso d = 1 a través de U-A?
- **R-A2 y R-B2.** ¿Están todas las cotas de U-A y U-B escritas con
  |s| ≤ |τ_*|? ¿Queda alguna que dependa del signo de s?
- **R-C1.** Con ρ ≥ 0, ¿se sostienen |K| ≤ 1, el soporte de K(·, z) y
  ‖K(·, z)‖₂ ≤ √(2M + |z|)?
- **R-C2.** ¿Es correcta la expansión de ∂^{q−1}h_j y la absorción de los
  términos L^{−1−r}w_j^{1−q+r} usando w_j ≤ L?

**2. R-A3: derivadas en y solo con la condición 5.** Comprueba en U-A
punto 1:
- que la condición 5 da cotas de ∂_y^mA_y(k) en un disco |k| ≤ r₀ por el
  principio del máximo, usando M_y(0) = I;
- que con ρ ≤ min(1, r₀, g/(8C₁)) y |y′ − y| ≤ δ el contorno fijo Γ_y
  separa v(y′) de v₋(y′), con resolvente acotada por 4/g;
- que de ahí salen cotas uniformes de todas las derivadas en y de P, μ,
  Ω₊ y c_d sin usar las monedas.
Si la lectura que hace U-A de la condición 5 (analiticidad en un disco
complejo, con derivadas en y acotadas en él) va más allá de lo que dice el
contrato, dilo.

**3. R-B1: localización.** Es la reparación principal. Comprueba:
- **Región interior.** Para |x| ≤ 2L y L ≥ R, ¿se evalúan todas las
  monedas de K_d(x) en |y| ≤ 3? ¿Valen allí los pasos 1–5 de U-B con las
  constantes locales Λ_k? ¿Es cierto que esos pasos son puntuales en x
  multiplicados por normas de derivadas de F_j, de modo que restringir a
  |x| ≤ 2L solo reduce las normas?
- **Región exterior.** ¿Es correcta la cota ‖K_d(x)‖ ≤ N_R sin derivadas?
  ¿Dan la desigualdad de celda y ‖θ(x/L)∂^aF_j‖₂ ≲ L^{−N}w_j^{N−a} la cota
  ‖1_{|x|>2L}D_j‖_lat ≲ (w_j/L)^N? ¿Es Σ_{j<m}(w_j/L)^N = O(L^{1−N/2})?
- **Fuente.** ¿Es correcto sustituir g₀ por g = χg₀ con un coste que suma
  o(1)? ¿Es puntual la identidad B + Bᵀ = −∂_yA₀ y da −v′/2 exacto en todo
  y?
- **Construcción D_L.** Aplica la reparación a W_L = D_LW_L^{(0)} del
  documento 4, también con moneda R(Ay²). ¿Converge la prueba reparada
  para cada A fijo?
- **Consecuencia para U-C.** ¿Están h_j y H_j soportadas en |x| ≤ 2L? ¿Está
  W_L(u₋H_j) soportado en |x| ≤ 2L + R, con monedas en |y| ≤ 3 para
  L ≥ 2R? ¿Queda así cubierto el paso 3 de U-C?
- **¿Algún término nuevo?** ¿Introduce la localización algún término L⁻¹
  sin decaimiento sumado sobre m_L ~ L log L pasos?

**4. Desviación de la obligación 2.** U-B y U-C declaran que, tras R-B1, las
constantes dependen de Λ_k (normas locales de los perfiles de moneda en
[−3, 3]), que no son cotas de la clase. Dicen que la familia D_L con
R(Ay²) muestra que la fuente de primer orden no está determinada por las
cotas de la clase. Comprueba:
- que esa descripción es exacta;
- si U1, tal como lo enuncia el contrato, necesita uniformidad en la
  regla o solo un límite para cada regla.
No decidas si la obligación 2 queda cumplida: lo decide el usuario. Di
solo qué exige su texto y qué da la prueba.

## Entrega

| Unidad | Veredicto |
| --- | --- |
| R-A1 | PASS / FAIL / INCONCLUSIVE |
| R-A2 | PASS / FAIL / INCONCLUSIVE |
| R-A3 | PASS / FAIL / INCONCLUSIVE |
| R-B1 | PASS / FAIL / INCONCLUSIVE |
| R-B2 | PASS / FAIL / INCONCLUSIVE |
| R-C1 | PASS / FAIL / INCONCLUSIVE |
| R-C2 | PASS / FAIL / INCONCLUSIVE |
| Lema U-A (reparado) | PASS / FAIL / INCONCLUSIVE |
| Lema U-B (reparado) | PASS / FAIL / INCONCLUSIVE |
| Lema U-C (reparado) | PASS / FAIL / INCONCLUSIVE |

- **PASS:** comprobaste el argumento y no encontraste un fallo. Di qué
  comprobaste.
- **FAIL:** solo con contraejemplo explícito o con la igualdad o cota
  concreta que es falsa, y por qué.
- **INCONCLUSIVE:** solo indicando la desigualdad que falta (enunciado
  preciso, escala y lugar) o el dato ausente de los documentos.

Responde además al punto 4 por separado. No asignes los veredictos del
contrato (PROVED_UNDER_FROZEN_CONTRACT, POSITIVE_SCALAR_LIMIT, PASS por
ancla), no evalúes la novedad y no amplíes el alcance físico.

---
