# Leading-order universality gate — Amendment 1 (post-review, uniformity clauses)

**Status: APPROVED, 2026-12-10** («si», in answer to «¿Apruebas la
Enmienda 1 tal como está …?»), without changes to the draft. Drafted by
Claude Code (Claude Opus 5.5) on 2026-12-10 at the user's instruction
(«elijo 1», choosing a declared amendment over leaving U1 without a
verdict or chartering a new class). Approval of this amendment does not
promote anything.
**Amends:** [`DISPERSIVE_HORIZON_LEADING_ORDER_UNIVERSALITY_GATE.md`](DISPERSIVE_HORIZON_LEADING_ORDER_UNIVERSALITY_GATE.md),
preregistration commit `8625fbb`. **The frozen file is not edited.** This
amendment is a separate document. Where it applies it prevails over the
frozen text, and only there.
**Disclosure: it is written after the result.** Lemmas U-A, U-B and U-C
were written, reviewed by Astra (`7379f45`, FAIL), repaired (`a8f9bf9`,
`8c639c6`, `d96cfc5`) and re-reviewed by Astra (`d199407`, PASS on the
repaired statements, with the uniformity clauses reported as not met).
Following the precedent of `HEX_SUPREMUM_GATE_AMENDMENT_1.md`, a post-hoc
amendment may only **name and declare** what was done. It does not lower
any requirement on what has to be proved for a verdict, and it does not
change any verdict name.

## 0. Pre-step check

- **Known.** The repaired U-B (R-B1, `8c639c6`) localizes the route
  expansion to |x| ≤ 2L. Its constants depend on the class bounds and on
  the local norms Λ_k = max over coin profiles of sup_{|y|≤3}|∂_y^k(profile)|.
  These are finite for every rule in C but are not class bounds. The
  repaired U-C and the corrected endpoints report (`ea313b7`) inherit
  this. Astra's re-review (`informe_astra.md`, point 4) confirms this.
  For the D_L family with coin R(Ay²), every class bound is fixed while
  the first-order source is g₀ − 2Ay. So the class bounds do not bound the
  source uniformly. The same review says this does not show that a
  uniform proof is impossible.
- **Question.** Which frozen clauses does the repaired proof not meet, and
  what may a verdict on U1 claim given that?
- **What would sink this amendment.** If the frozen verdict criterion for
  U1 required uniformity over C, the per-rule proof could not meet it.
  Then this amendment could not supply a verdict without lowering a
  requirement, and U1 would stay OPEN. Section 2 reads the criterion.

## 1. Literal deviations declared

1. **Obligation 2**, last line: "All constants depend on the rule only
   through the class bounds." **Not met.** The constants of U-B also
   depend on Λ_k (U-B R-B1, deviation paragraph).
2. **Obligation 3:** "… all o(1) uniformly in C." **Not met.** The U-C
   remainders are o(1) for each rule. Their constants depend on Λ_k
   through g = χg₀ and the localized route expansion.
3. **Endpoints statement** (`ea313b7`): C and L₀ depend on Λ_k. This is
   consistent with items 1 and 2; it is not a further deviation.

No other clause of the frozen gate is declared as deviated by this
amendment. In particular, the class C, the protocol, the witness, the
window, the time, the scalar comparison and the predictions are unchanged.

## 2. What the frozen verdict criterion requires

The frozen text states:

- Question: "For every rule in the declared class C … does the exact
  probability p_ex converge to the scalar mass p_n(τ_*)".
- U1: "For every rule in C and every fixed λ > 0, p_ex → p_n(τ_*)."
- Verdict: "PROVED_UNDER_FROZEN_CONTRACT for U1 if p_ex → p_n(τ_*) is
  proved for every rule in C."

None of these three requires uniformity over C. They require a limit for
each rule. The uniformity appears only in the method clauses of
obligations 2 and 3. This amendment therefore does **not** lower the
verdict criterion. It declares that the method clauses were not met.

## 3. Rule adopted for U1

1. U1 is assessed on its frozen verdict criterion: a proof, for each rule
   in C and each fixed λ > 0, that p_ex → p_n(τ_*). That proof must still
   be complete, with every obligation 0–6 discharged in its per-rule
   form, including the endpoints and Step 0 items still open after the
   Astra reviews.
2. Any statement of U1 recorded or promoted under this amendment must
   carry, verbatim: "for each rule in C, with constants depending on the
   class bounds and on the local norms Λ_k of the coin profiles on
   [−3, 3]; not uniform over C."
3. **Uniformity over C is OPEN** and is not claimed. Neither are a
   class-uniform rate, or any statement over families of rules with
   unbounded Λ_k. A uniform version needs a new charter. Examples are a
   class with uniform coin-derivative bounds, or a proof that removes the
   Λ_k dependence.
4. The anchors U2, U3 and U4 inherit the per-rule form. Each is one fixed
   pair or rule. The equality of limits in U2 and U3 is a per-rule
   statement and needs no uniformity.

## 4. What this amendment does not do

- It does not assign or promote any verdict. Promotion remains a separate
  user decision with its own commit to `state/CURRENT_STATE.md`.
- It does not discharge the items still open: the endpoints have not been
  re-checked after the repairs, and Step 0 and the condition-5 deduction
  for the anchors still lack the identification of the inherited U_L
  coins (first Astra review, INCONCLUSIVE).
- It does not change class C or any other clause, and it does not review
  any proof.
