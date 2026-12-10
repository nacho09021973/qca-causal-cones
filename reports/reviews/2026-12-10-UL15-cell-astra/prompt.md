# Cross-family review by Astra of the U_L cell at width L^{1/5}

Brief: reports/2026-12-09--dispersive-horizon-U-L15-review-brief.md (prepared
at 4941e65, not sent until now). User authorization: «envia el brief»
(2026-12-10), reviewer chosen «Astra» the same day. Base commit 6e5fbaa.
Generation probe: a first attempt hung and was cut by timeout; a second
answered «OK».
The four document hashes in the brief were recomputed on 2026-12-10 and
match. The text sent is the brief's title, its reviewer instruction and
everything from «Documentos adjuntos» on, unchanged; the draft marker and
the preparation note are left out. The cell is a candidate derivation
outside any frozen contract. Maximum rounds: 1. Closes when the report is
delivered; anything left open stays OPEN. Tools: herramientas 4a4fcca.
Only the text between the two lines `---` is sent.

---
# Encargo de revisión adversarial: casilla U_L a anchura L^{1/5}

No tienes herramientas. Usa solo los documentos adjuntos. Si te falta
espacio, da primero los veredictos.

Para el revisor: actúas como revisor adversarial independiente, de una familia de modelos distinta de la del autor (Claude). Intenta refutar antes de aceptar. Trabaja solo con los documentos adjuntos. Si algo no está en ellos, dilo; no lo supongas.

## Documentos adjuntos (con SHA256)

1. `reports/2026-12-09--dispersive-horizon-cubic-quintic-comparison.md` (`90fa99f2…c5f7297ce`): derivación candidata. La casilla bajo revisión es la sección «Transferencia candidata para U a la misma escala».
2. `reports/2026-12-09--dispersive-horizon-cubic-quintic-transfer-audit.md` (`3cf47d8e…a1944eb2d6`): revisión interna (misma familia). La sección relevante es «U a L^(1/5)».
3. `theory/DISPERSIVE_HORIZON_CUBIC_READOUT_GATE.md` (`1d50d975…9e4a43`): contrato cúbico, para la regla U_L, el pulso f_*, la ventana y las convenciones.
4. `theory/DISPERSIVE_HORIZON_V0_QUINTIC_DETECTOR_GATE.md` (`e805f65b…30c91101`): contrato quíntico, para el protocolo a ℓ = L^{1/5}, m = ⌊(3/5) L log L⌋ y el criterio de sumabilidad.

Advertencia de alcance: el contrato quíntico excluye expresamente «the comparison with U at the same ℓ». La casilla de U a L^{1/5} no está cubierta por ningún contrato congelado. Revísala como derivación candidata, no como ejecución de un contrato.

## Afirmación bajo revisión

Mismo protocolo que en la fila quíntica: pulso interior f_* de anchura ℓ = L^{1/5}, ventana [√L, 2√L] sobre ambos espines y tiempo m = ⌊(3/5) L log L⌋. Para el paseo original U_L:

- la probabilidad en la ventana tiende a cero;
- la masa en la semirrecta positiva tiende a uno;
- la posición reescalada r/(w_m s_m) converge en ley a 3P², donde P tiene densidad |f̂_*(p)|²; s_m ~ (35/48) L^{2/5} y la escala espacial es Q = O(L^{9/10}).

## Prioridad 1: expansión congelada de la regla exacta con pesos Q_t

Es el punto que ambos informes señalan como pendiente. El pulso alcanza distancias r ~ Q_t = w_t S, con S = O(L^{2/5}) y Q = O(L^{9/10}). Eso deja solo un margen L^{1/10} respecto de la escala L del perfil. Comprueba, en este orden, e identifica la primera igualdad o cota que no se justifique:

1. **Coordenada.** Con r = L sinh(x/L) y la transformación unitaria de semidensidad, ¿el transporte −v∂ₓ − v′/2 pasa exactamente a −r/(2L)∂_r − 1/(4L)? ¿Es correcta la conjugación de ∂ₓ, r′(x)∂_r + r″/(2r′)?
2. **Momentos.** ¿Está justificado que ‖r^h ∂_r^q F_t‖₂ = O(Q_t^h w_t^{−q}), con «cada derivada en p cuesta O(S)», incluida la fase quíntica b_t p⁵? ¿Valen las cotas L¹ ponderadas con el factor extra √Q_t?
3. **Muestreo.** Revisa la desigualdad de celda ‖S_δ h‖² ≤ ‖h‖² + 2‖h‖‖h′‖ aplicada después del cambio de coordenadas. ¿Es cierto que el Jacobiano no consume ninguna potencia de L?
4. **Coeficiente cúbico local.** γ(r/L) = γ₀ + γ₁ r/L + O((r/L)²). ¿La suma del resto es O(L⁻¹ S² ℓ⁻¹)? ¿Absorbe correctamente b′_t el término i·3s_t p⁵ que sale de γ₁/(L w²) ∂_p(p³ ·)? ¿Es O(L⁻¹ w⁻²) por paso el resto (3p² f̂, p³ f̂′, i 5b_t p⁷ f̂)?
5. **Productos ausentes de λ − 1.** Términos v·γ k⁴, v² k², γ² k⁶ y similares, con v ~ Q_t/L. ¿Es O(L⁻² S² + L⁻¹ S w⁻³) por paso, sumable a o(1)?
6. **Taylor temporal.** ¿Es O((S/L)² + w⁻⁶) por paso? Sobre m ~ L log L pasos debe dar L⁻¹ S² log L = O(L^{−1/5} log L).
7. **Rutas.** ¿Siguen siendo uniformes la expansión de rutas K_{d,L} = K_d + L⁻¹ J_d + O(L⁻²) y el marco de banda de grado cuatro (residuo O(k⁶)) a distancias |x| ~ L^{9/10}? ¿Se mantienen los dos gradientes de primer orden (−v′/2 y la fuente u₋ L⁻¹ g F)?

## Prioridad 2: primitiva de la rama opuesta con anchura auxiliar L

1. **Fuente.** h_t = b(x) F_t / L. ¿Es exacta la identidad ∂_t h_t = ∂ₓ J_t + R_t, con J_t como está escrito? ¿Es correcto T_L(∂ₓ J_t) = J_t? (Requiere que J_t decaiga en ambos extremos.)
2. **Cotas.** ‖J_t‖_lat ≲ L⁻¹(Q_t/L + w_t⁻²); R_t de orden O(L⁻²) en L² y O(L⁻² √Q_t) en L¹ ponderada; T_L R_t de orden O(L⁻² √(L Q_t)).
3. **Suma total.** ¿Es O((Q/L) log L + ℓ⁻² + √(Q/L) log L) = O(L^{−1/20} log L) → 0? ¿Hay algún log L o alguna potencia oculta que impida que tienda a cero, dado el margen pequeño (L^{−1/20})?
4. **Origen del log L (comprobación central).** El log L de la suma sale de acotar cada paso con la anchura máxima Q en lugar de Q_j = w_j S, con S = O(L^{2/5}). Si la cota por paso conserva Q_j, la suma sobre j es geométrica en w_j y daría O(L^{−1/20}) sin logaritmo. Comprueba en qué estimaciones (J_t, T_L R_t, la fuente ancha restante, el término L⁻¹ H_t de las rutas) se puede conservar Q_j y en cuáles no. Si en alguna no se puede, di cuál y por qué. Aquí está la prueba, no en que los exponentes cuadren.

## Prioridad 3: límite en la ventana

1. **Signo.** Con la inversa e^{−ipz} y el multiplicador e^{i s p³}, ¿el desplazamiento dispersivo va hacia z > 0 (fuera del horizonte)?
2. **Ley límite.** Revisa el desplazamiento p ↦ p + t/s_m que da la fase límite 3tp², y que b_m acotado no afecta a la ley. La ley de 3P² no tiene átomo en cero, y Portmanteau da masa cero en la ventana contraída y masa uno en la semirrecta.
3. **Paso de r a x.** Como W s_m = o(L), ¿no cambia el límite?

## Entrega

Para cada prioridad, un veredicto PASS / REPAIR_REQUIRED / INCONCLUSIVE. Indica qué comprobaste, qué no pudiste comprobar y, si procede, la primera igualdad o cota que falla y la reparación mínima. Da un veredicto global para la casilla U_L a L^{1/5}. No interpretes ni amplíes el alcance físico. Un PASS de la ley límite no equivale a un PASS de la transferencia al paseo exacto.

---
