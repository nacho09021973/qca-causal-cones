# Leading-order universality gate — Step 0

Date: 2026-12-09. Gate:
[`DISPERSIVE_HORIZON_LEADING_ORDER_UNIVERSALITY_GATE.md`](../theory/DISPERSIVE_HORIZON_LEADING_ORDER_UNIVERSALITY_GATE.md),
frozen at 8625fbb. Author verdict: **Step 0 PASS**, unreviewed. Written by a
Claude model; under `CLAUDE.md` this is not an independent review.

## Execution

- Verifier: `scripts/verify_dispersive_horizon_leading_order_universality_step0.py`,
  added before any run (ebbb57f).
- **Run 1** (ebbb57f): exit 1 at the symbolic check "frozen U symbol at
  k = 0 is I". The cause was a defect in the verifier: the substitution
  s² → 1 − c² did not reduce higher powers of s. It was not a property of
  the rule. Log: `2026-12-09--dispersive-horizon-leading-order-universality-step0-run-1.txt`.
- Fix (40d2701): coin angle parametrized as c = √t, s = √(1−t). No other
  change.
- **Run 2** (40d2701, verifier SHA256
  `e09e6ffcb40efa98aa45d1e7584babe267dd4a1ee11b3cc01e9b70ef3b88f223`): 46 checks PASS, exit 0. Python 3.12.3,
  sympy/numpy/mpmath 1.14.0 / 1.26.4 / 1.3.0. Log:
  `2026-12-09--dispersive-horizon-leading-order-universality-step0-run-2.txt`.

## Results (Step 0 items)

- **0.1 Class conditions for U2.**
  - For a symbolic coin angle, the frozen symbol of U is I at k = 0.
  - (U − I)/(ik) at k = 0 has eigenvectors u₊, u₋ with v = 8t − 3 and
    v₋ = −(8t − 1).
  - The added factors have no k¹ term, so V₀, V₀^{(q)} and W inherit the
    first-order symbol of U exactly.
  - Both profiles satisfy t(0) = 3/8, so the horizon coins are identical.
    Both have κ = v′(0) = 1/2, positive derivatives (sech²y/16 and
    1/(16(1+y²)^{3/2})) and limits 5/16, 7/16.
  - Hence t ∈ (5/16, 7/16), v − v₋ = 16t − 4 ∈ (1, 3), |v₋| ∈ (3/2, 5/2),
    and v ≠ 0 off the horizon. This last step is a deduction from the
    checked derivative and limits.
  - t_a − t_b = y³/96 + O(y⁵): the two rules differ from third order in
    y = x/L.
- **0.2 U3.** T4(B_q) = I + (48/5) i Z k⁵ + O(k⁶). For V₀^{(q)}: slopes
  exactly 0 and −2, c₂ = c₃ = c₄ = c₆ = 0 and
  **c₅^{(q)} = c₅ + 48/5 exactly** (≈ 17.4377), as the gate expected.
- **0.3 U4.** Fresh code, not the review check's bytes. For W:
  c₂ … c₆ = 0 and c₈ = 0. c₇ from the characteristic equation equals
  −([z⁸] tr W − 2⁸/8!)/2, and 234.79415955 < c₇ < 234.79415957 (mpmath
  `iv`).
- **Controls.** U gives 35/32, −1897/2048 and 218161/196608 at k³, k⁵, k⁷,
  the values of the V₀ surviving-term verifier. V₀ gives the established
  c₅.
- **Sign.** With k = i∂ₓ, e^{ic_n kⁿ} = e^{i^{n+1} c_n ∂ⁿ}: generator
  −c₅∂⁵ for n = 5 and +c₇∂⁷ for n = 7. This check only evaluates the
  power of i under the stated convention; the convention itself is the
  one the earlier Step 0 verifiers fixed.
- **0.4 τ_*.** The dilation integral gives τ_* = c_n λ⁻ⁿ/(nκ), and the
  finite-time value is τ_*(1 − (ℓ/√L)ⁿ). U3: λ_q⁵ = c₅^{(q)}/c₅ gives
  τ_* = (2/5)c₅ for both rules. U4: τ_* = 2c₇/7.

## Not certified

Lemmas U-A, U-B, U-C, endpoints, the scalar limit and any detector
statement; anything at y ≠ 0 beyond first order in k. These are the
analytic obligations of the gate, still pending.
