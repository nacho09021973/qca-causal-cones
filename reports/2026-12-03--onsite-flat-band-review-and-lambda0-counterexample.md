# Scalar on-site flat-band lemma — external review and λ = 0 counterexample

**Date:** 2026-12-03. **Author:** Claude Code (Claude Opus 5.5).
**Contract:** [`ONSITE_SCALAR_FLAT_BAND_GATE.md`](../theory/ONSITE_SCALAR_FLAT_BAND_GATE.md),
preregistration commit `b2ffcdc`.
**Reviewed execution:** [`2026-11-19--onsite-scalar-flat-band.md`](2026-11-19--onsite-scalar-flat-band.md),
commit `5a20249` (report SHA-256 `4b80b2fb…`, verifier `644b5181…`, contract
`7db3a4d6…`; unchanged up to `c4e2f05`).
**Review:** sealed, GPT-6 Astra (OpenAI), effort high, `revision-ciega astra`,
`~/herramientas` `4a4fcca`, codex-cli 0.173.0;
[`reviews/2026-12-03-onsite-flat-band-astra/informe_astra.md`](reviews/2026-12-03-onsite-flat-band-astra/informe_astra.md)
(response SHA-256 `da283e03…`). Earlier Grok attempt gave no report (`401e413`).
**Author verdict:** `COUNTEREXAMPLE_VERIFIED` in the declared class of the
frozen contract (Sec. 4). The 2026-11-19 verdict `PROVED_UNDER_FROZEN_CONTRACT`
is withdrawn. Not promoted.

## 1. Review outcome

Reviewer verdict: refuted as stated. Single substantive objection: the frozen
declaration (Sec. 1) admits `T_0 = λ I` with any `λ >= 0` after phase, and
Sec. 2(a) excludes `λ = 0` only for T3/O3/O4, by the predecessor. The general
statement (any finite `s`, no symmetry required) therefore includes `λ = 0`,
where the identity at `ℓ = h` reads `0 = 0` and does not give
`T_{-h} = -T_h^dagger`.

The reviewer accepts, for `T_0` scalar and nonzero: the pair geometry of
`N_3 ∪ {0}`, the phase reduction, `0 < λ < 1`, `V^dagger = -V`, the quadratic
relation without continuity (also derivable as `(U + U^dagger - 2λI)U = 0`
using one-sided unitarity only), and the Schur step for a unitary
(linear or projective) irreducible `R`. Schur gives a scalar, not a nonzero
one. The irreducibility and λ = 0 emptiness of T3/O3/O4 are marked
`[UNVERIFIED]` by the reviewer, who did not see the predecessor.

Minor points: state "unitary representation" explicitly; give the all-`s`
extension as the identity `B = qA - q̄A^dagger ⇒ B^dagger = -B`; the reviewed
script imposes `T_{-h} = -T_h^dagger` and cannot detect the λ = 0 case;
"the matching question has no object" should read "no candidates with
`c_0 > 0` for the saturation problem".

## 2. Counterexample (proposed by the reviewer, checked here)

`U(k) = exp(-i k_x σ_x/sqrt3) exp(-i k_y σ_y/sqrt3) exp(-i k_z σ_z/sqrt3)`, `s = 2`.

By hand: `exp(-iuσ_j) = e^{-iu} P_j^+ + e^{iu} P_j^-` with
`P_j^ε = (I + εσ_j)/2`, so
`U(k) = sum_{a,b,c=±1} e^{-ik·(a,b,c)/sqrt3} P_x^a P_y^b P_z^c`: support exactly
`N_3`, `T_0 = 0`, eight nonzero `T_h`. `U` is a product of unitaries and
`U(0) = I`, whose eigenvalue 1 is not in `{±i}`, the set the lemma predicts at
`λ = 0`. This is an exact unitary symbol of the declared class with
non-constant spectrum: contract outcome `COUNTEREXAMPLE_VERIFIED`.

Certificate: `scripts/verify_onsite_flat_band_lambda0_counterexample.py`,
SHA-256 `fd76dafb9e3d90fe4fef54c9c65dc196fe9b7b8af7d2642931e2ba27a4973f69`,
Python 3.12, SymPy 1.14.0, from the repository root: **9/9 checks passed**,
exit 0, about 12 s ([run 2](onsite-lambda0/run2.txt)). Run 1 of an earlier
version (SHA-256 `989b2077…`) failed check 7 only: it compared SymPy's
`eigenvals()` roots `cos ± sqrt(cos^2 - 1)` after `simplify` and SymPy did not
reduce them; retained in [run 1](onsite-lambda0/run1_check7_symbolic_eigenvals.txt).
Run 2 replaces that comparison by an exact eigenvector check; the other eight
checks are unchanged. The reviewed verifier `verify_onsite_scalar_flat_band.py`
is not modified.

Not certified: a full Weyl-cone statement or `c_0` value beyond the
first-order term `dU/dk_j(0) = -iσ_j/sqrt3` (check 9; the reviewer's
`c_0 = 1/sqrt3` reading is `[UNVERIFIED]` here). The new script is not
independently reviewed.

## 3. What survives, and what does not

- Withdrawn: the universal claim of Sec. 2(d) for the declared class.
- Not affected: T3/O3/O4 with an on-site term. There `λ = 0` is the
  predecessor class, `EMPTY_CLASS` (promoted `5424771`), and for `λ ≠ 0` the
  argument is accepted by the reviewer. That combination is the
  2026-11-19 report's T3/O3/O4 sentence, but it was not the frozen claim and
  is not promoted by this report.
- Reviewer's acceptable scope (not frozen, not adopted): `T_0 = αI`,
  `α ≠ 0`, some `T_h ≠ 0`, any finite `s` ⇒ `0 < |α| < 1` and
  `spec U(k) ⊂ e^{i arg α}{|α| ± i sqrt(1 - |α|^2)}` for every `k`.

Adopting that scope requires a new contract or an amendment frozen before it
is used, authorized by the user. The contract's abandonment clause ("no
partial version is kept") applies to the present gate.

## 4. Ceilings

Nothing about non-scalar on-site terms, other supports, interactions or
nature. `NOVELTY = OPEN`.
