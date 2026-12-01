<!-- Procedencia (escrita por ~/herramientas/revision/revision_ciega.sh @ 4a4fccaecc259da07956a30c50ea620f7e21ebd9; lo que sigue a la cabecera es la respuesta sin editar)
script sha256 0bd5b169c5a1662e022af9b3d1a8d816f1dae50a2c2b6a347aa3b19c89bb14e0; biblioteca sha256 af8f09a6b0e93f91a9b34ccbeba6ef48360e8cd5c6971616365fbd9c0528d51c
estado: COMPLETED; salida: 0; motivo de fin: cli_exit_0 (estado operativo, no validación del contenido)
modelo: claude-opus-5-5, esfuerzo: high, vía: claude -p sellado (2.1.333 (Claude Code))
opus.json sha256 58447fc7e595235a04e288f28892beb36aa095dd1187ffd5753bf7fad04f8d17
inicio: 2026-12-01T12:30:46Z  fin: 2026-12-01T12:36:44Z
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/reports/2026-12-01--localized-emission-dynamic-defect.md ; último commit observado: sin versionar ; sha256 de la copia enviada 95bc973a874cfe394864ce31ed67ce79ca8fd2bce2e63424b3000b4e76010745
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/theory/DISPERSIVE_HORIZON_DYNAMIC_DEFECT_GATE.md ; último commit observado: aba4388 ; sha256 de la copia enviada ca164f4dc0171a80ba3208f93e11e66691b641c98d1cfe3b07ebb9970a7e3650
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/reports/2026-11-26--dispersive-horizon-three-step-transfer.md ; último commit observado: 8e5b540 ; sha256 de la copia enviada 7e372669d0155b26c26b50e464c33a4c7d6612dcf2d5e791b01d57cda90d63b6
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/theory/DISPERSIVE_HORIZON_LOCALIZED_EMISSION_GATE.md ; último commit observado: 26d0445 ; sha256 de la copia enviada 87eee3439ec43203debfcf67e893a541832dce727d442e69e83eb7823bfc0204
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/reports/2026-12-01--localized-emission-sampling-and-detector-defect.md ; último commit observado: sin versionar ; sha256 de la copia enviada e41a4c017b5119ffcb06bd688ceb0b7aa6ee7472c3b0d06973ef6fe6f8e21920
entrada_opus.txt sha256 21012f5c7217c3e96eb3c655067e98d4a045aee6e6a972dfe3bafe38c59fe438
respuesta sha256 296f0010327053188838d67e4f49250aa58f00b7580f5ef628208adda2f95202
-->

# Audit report: localized emission, cubic expansion of the one-step defect

**Contract:** frozen at `aba4388c5cf3dfb905f94ef98d720aba379246f8` (DISPERSIVE_HORIZON_DYNAMIC_DEFECT_GATE.md)
**Candidate:** `2026-12-01--localized-emission-dynamic-defect.md`
**Method:** independent analytic derivation by hand from the attachments only. No numerics were run.

## Verdict: **PASS** for the local expansion. The detector estimate stays **OPEN**.

Every coefficient the contract names was re-derived independently, and each matches the candidate in value and sign. The Taylor remainder and the scalar-step comparison are controlled in the sampled lattice norm through `m_L` at both scales. The retained-term list is complete. The candidate correctly stops short of any propagation or detection claim.

**There are no mandatory repairs.** Seven non-blocking clarifications are listed at the end.

---

## 1. Spinor frame and velocity

With `C(β) = e^{βJ}` and `s = (−2,−1,0,−2,−1,0)`, I get `R_a^{-1} Z R_a = C(−2 s_a θ) Z`. Since `1 + e^{2iθ} + e^{4iθ} = e^{2iθ}(1 + 2cos 2θ)`, the velocity matrix is

`V = ∑_a R_a^{-1} Z R_a − I = C(θ)(DZ − I)C(θ)^{-1}`, with `D = 2(4t−1) = 8t−2 ≥ 1/2` on the profile.

- `u_+ = (cos θ, sin θ)` is real.
- Because `e_+^T J e_+ = 0`, `u_+^* u_+' = 0`, so `u_+` satisfies the parallel-transport gauge.
- The eigenvalue is `v = D − 1 = 8t − 3`, which agrees with Document 3 §5.
- Only a phase common to `u_±` leaves the `T_{−,pq}` unchanged. The candidate states exactly this.

## 2. Route formula

From Document 3 §2, `(Sψ)(y) = P_+ ψ(y−1) + P_− ψ(y+1)` and `(L_−ψ)(x) = ψ(x+1)`.

- The stage-`a` coin acts at the pre-shift position `x + d_{a−1}`, with `d_{a−1} = d_a − σ_a` and `d_6 = 1`.
- The source is `x + d_0`, with `d_0 ∈ [−5, 7]`. This is consistent with the support `[x−7, x+5]`.
- The coin-increment coefficients are correct: `I`, `a_1 J`, `a_2 J + a_1² J²/2`, `a_3 J + a_1 a_2 J² + a_1³ J³/6`, with `a_h = b_a d_{a−1}^h θ^{(h)}/h!`.
- `T_{+,00} = u_+^* C(∑b_a θ) u_+ = 1` because `∑b = 0`. Also `T_{−,00} = 0`.
- At frozen order, `U(k) = ∑_σ M_σ e^{−ik d_0}`. This gives `T_{+,01} = −v` and `T_{−,01} = 0`.

## 3. First gradient (the key check)

Replace the shifts by `1 − Z∂` and `L_−` by `1 + ∂`. The partial coin products are `R_a` on the right and `R_a^{-1}` on the left, so

`Uψ ≈ ψ + ψ' − ∑_a R_a^{-1} Z ∂(R_a ψ)`.

The total coefficient of `θ'F` is `J u_+ − ∑_a (s_a+1) R_a^{-1} Z R_a J u_+`.

In the spinor frame, `R_a^{-1} Z R_a J e_+ = (−sin 2mθ, −cos 2mθ)` with `m = s_a + 1 ∈ {−1, 0, 1}`, each value occurring twice. This gives:

- `∑ m sin 2mθ = 4 sin 2θ`
- `∑ m cos 2mθ = 0`

So the `θ'F` coefficient is `(4 sin 2θ, 1)`. Therefore:

- **`T_{+,10} = 4 sin 2θ · θ' = −v'/2`.** This is a strong consistency check, because it reproduces the symmetric-ordering term `−a'/2` of the scalar generator.
- **`T_{−,10} = θ'`**, and **`r_{−,j} ∋ −θ' F_j`**.

On the tanh profile, `θ' = −t'/sin 2θ < 0`. At the horizon, `−θ' = 1/(4√15 L)`.

## 4. Complementary quadratic and cubic coefficients

**Commutator route.** `[axis α, axis β] = 2 sin(2(α−β)) J`.
- The within-triplet differences are `−θ, −2θ, −θ`. The cross-triplet sum vanishes by antisymmetry.
- The antisymmetric part of the `k²` coefficient is `BJ`, with `B = 2(2 sin 2θ + sin 4θ) = 8t sin 2θ`.

**Cayley–Hamilton route.**
- `W̃ = ∏(cos k + i sin k Z_a)`, with `Z_1 + Z_2 + Z_3 = (1 + 2cos 2θ)Z` and `Z_1 Z_2 Z_3 = Z`.
- The two-axis sum is `2C(−2θ) + C(−4θ)`.
- This gives `W̃_{−+} = (B/2) cos k sin² k` and `W̃_{+−} = −W̃_{−+}`.
- Using `det W̃ = 1` and `tr W̃ = 2 + O(k²)`: `Ũ_{−+} = Bk² − iBk³ + O(k⁴)`.

**Conversion with `k = i∂_x`:** `T_{−,02} = −B` and `T_{−,03} = −B`. Hence `r_− ∋ +B F'' + B F'''`.

## 5. Positive cubic difference

- The gap is `U_{++} − U_{−−} = 2iDk`.
- The off-diagonal product is `U_{+−} U_{−+} = −B² k⁴`.
- From the exact 2×2 relation: `λ_+ − U_{++} = iB² k³/(2D) + O(k⁴)`.
- Therefore `T_{+,02} = v²/2` and `T_{+,03} = γ(t) − v³/6 − B²/(2D)`.

As a cross-check, I derived `γ(t) = (c⁴ − 1 − 80A)/(12c)` with `c = 4t − 1` and `A = t(2t−1)`. This gives `γ(3/8) = 35/32 = γ_h`.

## 6. Taylor remainder in the sampled norm

The ε-scaled integral remainder has degree `p + q = 4`. Its coefficients are uniformly `O(L^{−p})`. Combining Minkowski in ε with the translated-cell estimate `‖h(·+a)|_ℤ‖² ≤ ‖h‖² + 2‖h‖‖h'‖` and `‖F^{(q)}‖ = w^{−q}‖f^{(q)}‖` gives the per-step bound `C_f ∑_{p+q=4} L^{−p} w^{−q}`. This is correct.

The candidate assumes the cubic times stay in a compact interval. This checks out: in the dilating frame the effective cubic time is `γλ_j(1 − e^{−3κτ})/(3κ) ≤ 35λ_j/48`.

## 7. Scalar step on the full tanh profile

- The generator is `G = −a∂ − a'/2 + γ_h ∂³`, as in Document 4 §3, with `a = κx/L`.
- The time-Taylor bound on `E_j` (via `G²F_{j+ξ}`) is correct.
- The added positive difference `(v−a)F' − a'F/2 − v²F''/2 + (γ_h − γ + v³/6)F''' + E_j` is correct.
- Pairing gives `(v' − a')F/2`.
- The global inequalities hold for all `x`: `|tanh u − u| ≤ |u|³/3`, `|v' − a'| ≤ x²/(2L³)`, `|v| ≤ |x|/(2L)`, and `|γ − γ_h| ≤ C|x|/L`.

## 8. Summability through `m_L ≈ (L log L)/3`

Notation: `∑ w_n^{−q} ≲ L ℓ^{−q}`. Widths at `m_L` are `L^{1/2}` for `ℓ_1` and `L^{2/3}` for `ℓ_2`.

| Term | Per step | Sum at `ℓ_1 = L^{1/3}` | Sum at `ℓ_2 = L^{1/2}` |
|---|---|---|---|
| `r_−`: `−θ'F` | `≍ L^{−1}` | **`(log L)/(12√15)·(1+o(1))`** | same |
| `r_−`: `BF''` | `w^{−2}` | **`L^{1/3}`** | **`O(1)`** |
| `r_−`: `BF'''`; `r_+`: `(B²/2D)F'''` | `w^{−3}` | **`O(1)`** | `L^{−1/2}` |
| Remainder, `q = 4` | `w^{−4}` | `L^{−1/3}` | `L^{−1}` |
| Remainder, `p ≥ 1` | `≤ L^{−1}w^{−3}` | `→ 0` | `→ 0` |
| `(1,1)`, `(1,2)`, `(2,0)`, `(2,1)`, `(3,0)` | `≤ L^{−1}w^{−1}` | `≤ L^{−1/3}` | `≤ L^{−1/2}` |
| `E_j` | `L^{−2} + L^{−1}w^{−3} + w^{−6}` | `→ 0` | `→ 0` |
| `(v−a)F'`, `(v'−a')F` | `w²/L³` | `L^{−1}` | `L^{−2/3}` |
| `v²F''`, `(γ_h−γ)F'''`, `v³F'''` | `L^{−2} + L^{−1}w^{−2} + L^{−3}` | `→ 0` | `→ 0` |

## 9. Retained terms and scope

The retained-term list is complete and correct:

- `r_+`: `(B²/2D) F'''`
- `r_−`: `BF'' − θ'F + BF'''`

The first-gradient term survives with no envelope derivative. The contract's abandonment of derivative-counting summability is therefore triggered.

The candidate correctly treats these bounds as upper bounds only. It defers to a corrected lift or a propagation estimate into `I_L`, and it makes no detector or (C3) claim. This matches the scope of the contract.

---

## Non-blocking clarifications

None of these affects the verdict.

1. **"Route coefficients…", definition of `B_{±,σ,p}`:** `P_σ` is never defined. Add `P_{±1} = (I ± Z)/2`, with spin up moving right, as in Document 3 §2.
2. **Display of `e^{iΩ_+(k;x)}`:** give `γ(t)` explicitly, using the formula in §5 above.
3. **"First gradient…", "Summing these entries gives":** state the combined weight `(s_a + 1)`. Summing with the prefix weights alone gives `(4 sin 2θ, −D)`. The `+(1+D)e_−` contribution from `(I − ∑R^{-1}ZR) J u_+` is needed to reach `(4 sin 2θ, 1)`.
4. **"A direct sum of norms only bounds it by `O_f(log L)`":** sharpen this to the asymptotic `(log L)/(12√15)`, valid because the packet stays where `|x| ≪ L`. Also state the contract's abandonment explicitly rather than leaving it implicit.
5. **"Every retained mixed term…":** tabulate the per-term sums at each scale, for example as in §8 above.
6. **"cubic times stay in a compact interval":** cite the source of the effective-time bound.
7. **Informational:** at the horizon, `B = 3√15/4` and `D = 1`, so `B²/(2D) = 135/32`, which exceeds `γ_h = 35/32`. The compressed cubic coefficient is therefore `−25/8`. This mismatch with the zero-momentum lift is order one, which motivates a corrected lift at `ℓ_1`.

**This round is closed.**
