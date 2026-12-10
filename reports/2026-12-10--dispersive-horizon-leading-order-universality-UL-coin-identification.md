# Leading-order universality gate — identification of the inherited U_L coins

Date: 2026-12-10. Gate:
[`DISPERSIVE_HORIZON_LEADING_ORDER_UNIVERSALITY_GATE.md`](../theory/DISPERSIVE_HORIZON_LEADING_ORDER_UNIVERSALITY_GATE.md)
(frozen at 8625fbb; Amendment 1 approved, 5f61b2b). Authorization:
«adelante» (2026-12-10), after the list of open items naming this one.

**Author note, unreviewed.** Written by a Claude model. No computation and
no new script: this is a side-by-side reading of the primary definition
and of the verifier source. It answers the datum that the first Astra
review (7379f45) reported as missing for Step 0 and for the condition-5
deduction on the anchors: «no se adjunta la definición completa de las
monedas del U_L heredado que permita identificarlo con la parametrización
concreta de `Usym` y con el producto implementado en el verificador».

## Sources

- **Primary definition.** `reports/2026-11-26--dispersive-horizon-three-step-transfer.md`
  (8e5b540), §2 (conventions) and §4 (walk). The cubic gate
  (`theory/DISPERSIVE_HORIZON_CUBIC_READOUT_GATE.md`, 9d08b76) writes
  "U_L = L₋W² for the inherited walk with t_L(x) = 3/8 + tanh(x/L)/16"
  without restating the coins. The channels gate
  (`theory/DISPERSIVE_HORIZON_CHANNELS_GATE.md`, 7a63529, "Operator and
  conventions") names this report, §2 and §4, as the source of
  U = L₋W² and of the profile.
- **Verifier.** `scripts/verify_dispersive_horizon_leading_order_universality_step0.py`
  (SHA256 `e09e6ffc…f223`, unchanged since 40d2701): the symbolic
  construction at lines 280–293 and the exact horizon construction at
  lines 187–197.

## Primary definition (§2, §4)

- C(β) = e^{−iβσ_y} = [[cos β, −sin β], [sin β, cos β]].
- S|x,↑⟩ = |x+1,↑⟩, S|x,↓⟩ = |x−1,↓⟩, L₋|x,s⟩ = |x−1,s⟩. On plane waves
  ∝ e^{−ikx}: S(k) = diag(e^{ik}, e^{−ik}), L₋(k) = e^{−ik}I.
- θ_x = arccos √t_x, W = S C(θ) S C(θ) S C(−2θ), U = L₋W². "Each C(·)
  is applied locally at the site where the excitation is at that stage."
- t_L(x) = 3/8 + tanh(x/L)/16.

## Identification

With θ = arccos √t and θ ∈ (0, π/2) for t ∈ (0, 1):
cos θ = √t, sin θ = √(1 − t), cos 2θ = 2t − 1, sin 2θ = 2√(t(1 − t))
= 2cs.

| Primary (§2, §4) | Verifier, symbolic (lines 280–293) | Match |
| --- | --- | --- |
| C(θ) = [[cos θ, −sin θ], [sin θ, cos θ]] | `symC(c, s_)` = [[c, −s], [s, c]], c = √t, s = √(1−t) | yes |
| C(−2θ) = [[cos 2θ, sin 2θ], [−sin 2θ, cos 2θ]] | `symC(c2, -s2)` = [[c2, s2], [−s2, c2]], c2 = 2c² − 1, s2 = 2cs | yes |
| S(k) = diag(e^{ik}, e^{−ik}) | `Sz` = diag(z, 1/z), z = e^{ik} | yes |
| W = S C(θ) S C(θ) S C(−2θ) | `Win = Sz*symC(c,s_)*Sz*symC(c,s_)*Sz*symC(c2,-s2)` | yes, same order |
| U = L₋W², L₋(k) = e^{−ik}I | `Usym = Win*Win/z` | yes |

At the horizon (lines 187–197, exact ring), t = 3/8:
- `CT, ST` = √6/4, √10/4 = √(3/8), √(5/8) = cos θ_h, sin θ_h;
- `Cm2` has first column (−1/4, −√60/8) = (cos 2θ_h, −sin 2θ_h), which
  is C(−2θ_h);
- `S(Z_)` = exp(ikZ) = S(k), and `EMIK` = e^{−ik} = L₋(k);
- `inner` = S C S C S C(−2θ), and U = e^{−ik}·inner² is U(k) at t = 3/8;
- `QH` = `Cth` = (u₊(0), u₋(0)), with u₊ = (c, s), u₋ = (−s, c) (line 298), which is the Q_h of the cubic gate.

So the symbol the verifier certifies is the frozen symbol of the inherited
U_L. The per-site coin evaluation in §4 ("applied locally at the site
where the excitation is at that stage") is exactly what freezing at
y = x/L replaces. The coin sites differ from the exit site by at most the
range, which is the route structure U-B treats.

## Consequence for condition 5 (deduction, not a Step 0 item)

The y-dependent entries of U_L are √t, √(1 − t), 2t − 1 and 2√(t(1 − t)),
with t = t_L(Ly) = 3/8 + tanh(y)/16 for profile (a), or
3/8 + y/(16√(1 + y²)) for profile (b). Step 0 gives t ∈ (5/16, 7/16)
(checked derivatives and limits). On that interval, all four are smooth
functions of t, since t and 1 − t are bounded away from 0. Each profile has
all its y-derivatives bounded on ℝ. So every coin entry of U_L has
bounded y-derivatives of every order on ℝ. Then the frozen symbol, a
Laurent polynomial of fixed degree in these entries, has the same, which
is condition 5. The added factors of V₀, V₀^{(q)} and W are constant in y:
- Q_h is fixed at the horizon;
- G_φ uses constant matrices, as the cubic gate states ("Use a constant
  frame for every added shift");
- T4(B_q) and the septic T4 have constant B.
The first review accepted this last point.

For the anchors, the local norms Λ_k of U-B R-B1 are therefore bounded on
ℝ, not only on [−3, 3]. This does not change Amendment 1, which concerns
class C.

## Scope

- This note identifies definitions. It does not re-run the verifier, and
  it does not certify anything the Step 0 report does not already
  certify.
- It does not review the endpoints or any lemma.
- Unreviewed. It goes with the endpoints re-check to the next
  cross-family round, if the user authorizes one.
