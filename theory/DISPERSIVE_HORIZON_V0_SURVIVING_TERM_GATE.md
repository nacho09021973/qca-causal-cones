# First surviving dispersion term of the cancelled-cubic walk V₀

**Frozen contract.** Status OPEN. NOVELTY = OPEN.
Branch research/dispersive-horizon-channels.
Base 99496cd663ab8cc81a6f8d6a35efaad9837c7b09 (merged to `main` as 214ac23).
The user authorized freezing (2026-12-03, «AUTORIZO CONTRATO»).
Execution, including Step 0, requires separate authorization.

## Known

- [Cubic readout gate](DISPERSIVE_HORIZON_CUBIC_READOUT_GATE.md) (9d08b76),
  P0 and P2 ESTABLISHED within the frozen protocol (0a48ece). For
  V₀ = U_L Q_hG_{φ₀}Q_hᵀ, sin φ₀ = 35/128, the horizon + sheet has
  Ω₊ = 0·k + 0·k² + 0·k³ + O(k⁴) at t = 3/8
  ([Step 0](../reports/2026-12-03--dispersive-horizon-cubic-readout-step0.md),
  54e0127). Step 0 did not compute any coefficient beyond k³.
- For the inherited walk U, the bands are ω = −k ± 2E(k) with
  cos E = A cos 3k + (1−A) cos k (three-step transfer report §5). E is odd
  in k, so the + sheet has only odd powers. The k⁵ coefficient of U at
  t = 3/8 has not been recorded in the repository.
- The added factor G_φ is not known to be even or odd in k. So V₀ may
  have a k⁴ term.
- Scaling, not a result: in the scalar reduction a horizon term c_n kⁿ has
  effective time of order L ℓ⁻ⁿ up to the readout, so it is relevant at
  ℓ ≍ L^{1/n}. In the transfer proof the per-step remainder O(w⁻⁴) sums to
  O(L ℓ⁻⁴); it vanishes at ℓ = L^{1/3} but not at ℓ ≤ L^{1/4}. Which n
  survives decides at which preparation scale P0 can stop holding.

## Question

At the horizon t = 3/8, what is the first nonzero coefficient c_n,
n ≥ 4, of the + sheet phase Ω₊(k) of V₀, and what is its exact value?
Branch and conventions as in the cubic readout gate: eigenvalues e^{+iΩ},
symbol conventions of the three-step transfer report, Q_h = C(θ_h), the
ordering G_φ = [[S_X,S_B],S_X⁻¹], and the + sheet fixed by slope 0 at the
degenerate point U(0) = I.

## Quantifiers

One spatial dimension, internal dimension 2, constant t = 3/8 (the frozen
horizon symbol only), arm ρ = 0 (primary) and ρ = 1 (control). The + sheet
is the analytic branch through k = 0 with slope 0. No variable profile, no
detector, no other t.

## Step 0 — exact computation (after authorization)

Add a permanent fail-closed verifier
`scripts/verify_dispersive_horizon_v0_surviving_term.py`, with its scope in
`scripts/README.md` and exact allowlist entries. It may import the reviewed
cubic Step 0 verifier read-only and must not change its bytes.

1. **Control (ρ = 1).** Expand Ω₊ of U through k⁷ from the exact
   characteristic equation, branch fixed by slope 0. Require
   35/32 at k³ and zero coefficients at k², k⁴ and k⁶. Cross-check the k⁵
   and k⁷ coefficients against an independent route: the series of
   −k + 2E with cos E = f_{3/8}(k). Stop if the routes disagree.
2. **Primary (ρ = 0).** Expand Ω₊ of V₀ through k⁷ by the same
   characteristic-equation route. Require zero coefficients through k³
   (consistency with the cubic Step 0).
3. **Second route for ρ = 0.** Substitute the resulting series back into
   the exact characteristic polynomial and require vanishing through the
   order used. Also compute the leading nonzero coefficient by projection:
   if it is at order n, perturbation theory with the O(k) splitting gives
   the diagonal element at order n plus second-order terms of order
   2·(lowest off-diagonal order) − 1. Compute both contributions and
   require agreement with route 1.
4. Report c₄, c₅, c₆, c₇ for ρ = 0 exactly, and the order and value of
   the first nonzero one.

Exact SymPy over the same number field as the cubic Step 0. No floating
point in any certified value.

## Verdicts

- **LEADING_TERM_K4** if c₄ ≠ 0 for ρ = 0.
- **LEADING_TERM_K5** if c₄ = 0 and c₅ ≠ 0.
- **LEADING_TERM_K6** or **LEADING_TERM_K7** likewise.
- **OPEN_AFTER_ORDER_7** if c₄ through c₇ all vanish. This does not
  claim that V₀ is dispersionless at the horizon.

Each verdict is a statement about the frozen horizon symbol only. It
says nothing about the variable profile or the detector.

## Abandoning the line

Abandon this computation, with no verdict, if the control (item 1) fails,
or if the two routes for ρ = 0 disagree after a check of the program.
If the computation succeeds, the detector question at the indicated scale
(for example ℓ ≍ L^{1/4} or L^{1/5}) is **not** authorized by this gate.
It needs its own charter, with its own preparation, readout time,
transfer obligations and stop rule. In particular, at ℓ ≤ L^{1/4} the
O(w⁻⁴) remainders of the existing transfer proof no longer sum to zero,
so that proof does not carry over.

## Review

Exact output plus a short report. Review by a family other than the
author's (Claude) before any promotion, with the user's permission.

## What this draft does not cover

- Whether V₀ is opaque or transparent at the new scale.
- Universality of the cubic law against higher-order changes (the earlier
  proposal). At ℓ = L^{1/3} any symbol modification I + O(k⁴) leaves the
  limit unchanged by the existing O(L ℓ⁻⁴) bound, so that test would have
  a predetermined answer.
- The off-horizon cubic coefficients of V₀ (corrected formula in the
  cubic transfer report, Repair 2; values not computed).
