# Nonzero scalar on-site term on N3 ∪ {0}: flat-band lemma — execution

**Date:** 2026-12-03. **Author:** Claude Code (Claude Opus 5.5).
**Contract:** [`ONSITE_NONZERO_SCALAR_FLAT_BAND_GATE.md`](../theory/ONSITE_NONZERO_SCALAR_FLAT_BAND_GATE.md),
preregistration commit `3944083` (SHA-256 `acad9636…`). Execution authorized
by the user «1» (option "autorizar la ejecución de la Sec. 3", 2026-12-03).
**Author verdict:** `PROVED_UNDER_FROZEN_CONTRACT` — **PRELIMINARY**, pending the
different-family review of contract Sec. 5. Not promoted.

## 1. Result

In d=3, for a support contained in `S = N_3 ∪ {0}`, every unitary symbol
`U(k) = αI + sum_{h in N_3} e^{-ik.h} T_h` on `C^s` (any finite `s`) with
`α = ρe^{iφ} ≠ 0` and some `T_h ≠ 0` has `0 < ρ < 1` and
`spec U(k) ⊂ e^{iφ}{ρ + i sqrt(1-ρ^2), ρ - i sqrt(1-ρ^2)}` for every `k`:
flat bands, zero group velocity, no isotropic cone with `c_0 > 0`.
Existence is not claimed.

Corollary (conditional on the predecessor `EMPTY_CLASS`, `5424771`): for
T3, O3, O4 with an on-site term and all eight displacements active, no
symbol has a cone with `c_0 > 0`.

## 2. Proof

Contract Sec. 2(a)-(e), unchanged. In short:

1. `ℓ = 0`: `ρ^2 I + sum_h T_h^dagger T_h = I`; `ρ = 1` makes the trace of
   the sum, a sum of squares (check 6), vanish, so `0 < ρ < 1`.
2. `ℓ = h ∈ N_3`: only `(0,h)`, `(-h,0)` contribute, also on every
   sub-support (checks 1-2), so `ᾱT_h + αT_{-h}^dagger = 0`, i.e.
   `T_{-h} = -e^{2iφ}T_h^dagger` (check 3).
3. `W = e^{-iφ}U = ρI + V` with `V^dagger = -V`, pair by pair and for any
   `s` (checks 3-4).
4. `(W + W^dagger - 2ρ)W = W^2 - 2ρW + I` using only `W^dagger W = I`
   (check 5); eigenvalues are the roots `ρ ± i sqrt(1-ρ^2)` times `e^{iφ}`,
   unit modulus, no `k` (check 7). No continuity argument.

The step from `U^dagger U = I` for all real `k` to the coefficient identities
is independence of the characters `e^{-ik.ℓ}` over distinct `ℓ`; argued, not
executed.

## 3. Certificate

`scripts/verify_onsite_nonzero_scalar_flat_band.py`, SHA-256
`da78c9c05659f0c76b71c14a5991078dc40bf6587d70760468e18b8336a5ef86`.
Python 3.12, SymPy 1.14.0, from the repository root, 2026-12-03:
**14/14 checks passed**, exit 0, about 1.5 s
([run 1](onsite-nonzero/run1.txt)). First and only run.

Not certified by the script: Schur's lemma, unitarity of `R` and the
T3/O3/O4 `EMPTY_CLASS` (Corollary premises, cited); existence of a symbol
in the class (the s = 2 witness of contract Sec. 2(e) is unchecked);
the character-independence step. Check 4 writes the dagger of
`B = qA - q̄A^dagger` by hand, so it records rather than derives that step.
Check 8 confirms the λ = 0 counterexample lies outside the class; it is a
consistency control, not a test of the claim.

## 4. Scope and limits

- Only scalar nonzero `T_0`. `α = 0` is refuted in general (`a80a4f5`) and
  is covered only for T3/O3/O4 with full activity, via the predecessor.
- Only supports inside `N_3 ∪ {0}`.
- Nothing about interactions, other dimensions or nature.
- `NOVELTY = OPEN`; the lemma is elementary and may be known; no literature
  search was made.

## 5. Next step

Contract Sec. 5: sealed review by a model of a different family, citing
this report's SHA-256, the verifier's SHA-256 and the base commit. The
reviewer is chosen by the user; the contract advises against GPT-6 Astra,
which proposed the scope.
