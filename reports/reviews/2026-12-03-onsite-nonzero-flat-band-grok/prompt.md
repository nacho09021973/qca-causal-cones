# Revisión externa: lema de bandas planas con término en el sitio escalar no nulo en N3 ∪ {0}

Autorización: usuario «mandala a grok y haz push» (2026-12-03). Autor del
texto: Claude Code (Claude Opus 5.5, Anthropic); revisor: Grok (xAI), otra
familia, mediante revision-ciega grok del PATH. Herramientas: ~/herramientas
commit 4a4fcca. Contrato congelado 3944083 (SHA256 acad9636…); ejecución
5996966 (informe 092ab013…, script da78c9c0…). El alcance lo propuso una
revisión previa de GPT-6 Astra; por eso no se usa Astra aquí.
Máximo: una ronda sustantiva. No se autoriza investigación nueva ni promoción.
Cierra el encargo: un informe completo de esta ronda.

---
Revisa adversarialmente esta afirmación: en d=3, con soporte contenido en
S = N3 ∪ {0}, N3 = (±1,±1,±1)/sqrt3, todo símbolo unitario
U(k) = α I + sum_{h in N3} e^{-ik.h} T_h sobre C^s (s finito cualquiera),
con α = ρ e^{iφ} ≠ 0 y algún T_h ≠ 0, cumple 0 < ρ < 1 y
spec U(k) ⊂ e^{iφ}{ρ ± i sqrt(1-ρ^2)} para todo k (bandas planas), y por
tanto no tiene cono isotrópico con c_0 > 0. Corolario condicional: para
T3, O3, O4 con término en el sitio y los ocho desplazamientos activos,
ningún símbolo tiene cono con c_0 > 0 (α = 0 por un resultado anterior
citado, α ≠ 0 por el lema).

Contexto: una versión previa del lema que admitía α = 0 fue refutada con
el contraejemplo s = 2
U(k) = exp(-ik_xσ_x/sqrt3) exp(-ik_yσ_y/sqrt3) exp(-ik_zσ_z/sqrt3).
Tu objetivo es encontrar un error, un supuesto oculto o un hueco real en la
versión α ≠ 0, o explicar por qué se sostiene. Si puedes, busca un
contraejemplo explícito dentro de la clase declarada. No aceptes el
recuento 14/14 como prueba.

Comprueba desde las definiciones:
(1) que de U^dagger U = I para todo k real se siguen las identidades de
    coeficientes, y que en ℓ = h ∈ N3 solo contribuyen (0,h) y (-h,0),
    también si algunos T_h son nulos; que de ahí sale
    T_{-h} = -e^{2iφ} T_h^dagger;
(2) la eliminación de fase W = e^{-iφ}U, la antihermiticidad de V para
    todo s, y la identidad (W + W^dagger - 2ρ)W = W^2 - 2ρW + I usando solo
    W^dagger W = I; que el espectro queda fijado puntualmente sin
    continuidad;
(3) el rango 0 < ρ < 1, en particular el caso ρ = 1;
(4) el corolario: Schur para R unitaria irreducible (lineal o proyectiva),
    que Schur no da α ≠ 0, y que la rama α = 0 solo está cubierta con los
    ocho desplazamientos activos;
(5) si cada comprobación del script prueba lo que el informe dice, cuáles
    son tautológicas o débiles, y qué queda solo argumentado a mano;
(6) si el alcance declarado es correcto o se excede, y si el testigo de
    existencia no reclamado de la Sec. 2(e) del contrato es correcto.

Se adjuntan contrato, informe, script nuevo, el script revisado del que
importa funciones auxiliares, y el registro de ejecución. No tienes acceso
al repositorio ni puedes ejecutar código. Distingue lo que derivas a mano
de lo que solo inspeccionas.

Entrega en español: veredicto (se sostiene / reparación necesaria /
refutado / no decidido), derivaciones críticas, objeciones ordenadas por
gravedad con sección y reparación concreta, y el alcance exacto que
aceptarías. Si no hay fallos, dilo sin inventar objeciones. Ninguna
propuesta de protocolo o búsqueda adicional es necesaria.
---
