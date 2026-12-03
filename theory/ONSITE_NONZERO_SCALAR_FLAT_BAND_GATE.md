# Nonzero scalar on-site term on N3 ∪ {0}: flat-band lemma

2026-12-03. Author: Claude Code (Claude Opus 5.5). Initial status
**OPEN / NOT EXECUTED**. Drafted at the user's request («redacta el
contrato nuevo con α ≠ 0», 2026-12-03) and frozen by this commit on the
user's choice «1» (option "congelarlo con un commit de prerregistro",
2026-12-03). Freezing authorizes nothing else: execution of Sec. 3 and the
external review (including the choice of reviewer) each need a separate
explicit authorization. The repository pause (`cff4bd9`) stays in force
except for this freezing.

Successor of [`ONSITE_SCALAR_FLAT_BAND_GATE.md`](ONSITE_SCALAR_FLAT_BAND_GATE.md)
(frozen `b2ffcdc`), promoted as `COUNTEREXAMPLE_VERIFIED` at `λ = 0`
(`a80a4f5`). That gate's abandonment clause keeps no partial version: this
contract is a new gate, not an amendment, and reuses nothing from it as
proved.

## Known, question, abandonment

Known (read in this session, with source):
- The predecessor's universal claim fails at `λ = 0`: the s=2 symbol
  `exp(-ik_xσ_x/sqrt3) exp(-ik_yσ_y/sqrt3) exp(-ik_zσ_z/sqrt3)` has support
  `N_3`, `T_0 = 0`, eight nonzero `T_h` and non-constant spectrum
  (`reports/2026-12-03--onsite-flat-band-review-and-lambda0-counterexample.md`;
  certificate `scripts/verify_onsite_flat_band_lambda0_counterexample.py`,
  9/9, `8d1db48`).
- The sealed GPT-6 Astra review (`700763d`,
  `reports/reviews/2026-12-03-onsite-flat-band-astra/informe_astra.md`)
  found no algebraic gap for `T_0` scalar and nonzero, and proposed the
  scope of Sec. 2. That review is AI text: it locates the claim, it does
  not prove it here.
- T3/O3/O4 are `EMPTY_CLASS` on `N_3` with all eight displacements active
  and no on-site term (`theory/IRREDUCIBLE_ISOTROPY_MATCHING_GATE.md`, read
  with `git show 28c686e:<path>`, its Sec. 2 table: "all eight displacements
  active … no on-site term"; promoted `5424771` on
  `research/inverse-gravity-design`).

Question: on a support contained in `S = N_3 ∪ {0}`, with on-site
coefficient `T_0 = αI`, `α ≠ 0`, and at least one nonzero `T_h`, does every
unitary symbol have flat quasienergy bands?

Abandonment: if an exact check of Sec. 3 fails for a reason other than a
documented implementation defect, or the review finds an exact unitary
symbol of the declared class with non-constant spectrum, or a contributing
pair at `ℓ = h ∈ N_3` that Sec. 2(b) omits, the lemma is withdrawn and the
line returns to OPEN. No partial version is kept.

## 1. Frozen declaration

| Item | Declaration |
| --- | --- |
| Geometry | d=3; `N_3 = {(±1,±1,±1)/sqrt3}`; support contained in `S = N_3 ∪ {0}`; at least one `T_h ≠ 0`, `h ∈ N_3` (full activity not required); one complete update per time unit; `U(k) = αI + sum_{h in N_3} e^{-ik.h} T_h` on `C^s`, any finite `s >= 1`; `U(k)` unitary for every real `k` |
| On-site term | `T_0 = αI`, `α ∈ C`, **`α ≠ 0`**. Write `α = ρ e^{iφ}`, `ρ > 0`. No phase is fixed in the statement; Sec. 2 removes it explicitly |
| Route to the scalar (Corollary only) | `G` a group of linear maps of `R^3` fixing `0`, `R` a **unitary** representation (linear or projective) on `C^s`, covariance `T_{gh} = R_g T_h R_g^dagger`. Then `T_0` commutes with every `R_g`; if `R` is irreducible, Schur gives `T_0 = αI`. Schur does **not** give `α ≠ 0` |
| Not covered | `α = 0` (refuted in general, predecessor); non-scalar `T_0`; other supports; d ≠ 3; interactions; existence questions beyond Sec. 2(e) |

## 2. Claim under test (hand derivation, PRELIMINARY)

(a) **Range of ρ.** The `ℓ = 0` coefficient of `U^dagger U = I` gives
`ρ^2 I + sum_h T_h^dagger T_h = I`. Hence `ρ <= 1`, and `ρ = 1` forces
`tr sum_h T_h^dagger T_h = 0`, i.e. every `T_h = 0`, contradicting the
declaration. So `0 < ρ < 1`.

(b) **Vertex identities.** Coordinates of differences within `N_3` lie in
`{0, ±2}/sqrt3`, those of `N_3` in `±1/sqrt3`. For `ℓ = h ∈ N_3` the only
pairs `(h_1, h_2) ∈ S × S` with `h_2 - h_1 = ℓ` are `(0, h)` and `(-h, 0)`
(pairs involving an absent displacement contribute zero). The coefficient
identity `sum_{h_2-h_1=ℓ} T_{h_1}^dagger T_{h_2} = δ_{ℓ0} I` reads
`ᾱ T_h + α T_{-h}^dagger = 0`, i.e. `T_{-h} = -e^{2iφ} T_h^dagger`.
Coefficient identities follow from `U^dagger U = I` for all real `k` by
independence of the characters `e^{-ik.ℓ}`.

(c) **Phase removal.** Put `W = e^{-iφ} U`, `A_h = e^{-iφ} T_h`. Then
`W = ρI + V`, `V = sum_h e^{-ik.h} A_h`, `A_{-h} = -A_h^dagger`. Pairwise,
with `q = e^{-ik.h}`, `qA_h + q̄A_{-h} = qA_h - q̄A_h^dagger = B` and
`B^dagger = -B` for matrices of any size; so `V^dagger = -V` and
`W + W^dagger = 2ρI`.

(d) **Quadratic relation, one-sided.** `(W + W^dagger - 2ρI) W = W^2 + W^dagger W - 2ρW = W^2 - 2ρW + I`,
using only `W^dagger W = I`. So `W^2 - 2ρW + I = 0` for every `k`, and every
eigenvalue of `U(k)` lies in `e^{iφ}{ρ + i sqrt(1-ρ^2), ρ - i sqrt(1-ρ^2)}`,
pointwise in `k`, without continuity. Second route: `W^dagger W =
(ρ - V)(ρ + V) = ρ^2 - V^2 = I`, so `V^2 = -(1-ρ^2) I`.

(e) **Conclusion.** Every symbol of the declared class has flat
quasienergy bands, zero group velocity everywhere, and no isotropic cone
with `c_0 > 0`. Existence is not part of the claim; a non-claimed witness
is noted only as a sanity check: `s = 2`, one pair `±h_0`,
`U = ρI + β(e^{-ik.h_0} σ_+ - e^{ik.h_0} σ_-)`, `ρ^2 + β^2 = 1`, `β > 0`
(not certified, not promoted).

**Corollary (conditional).** For T3, O3, O4 with an on-site term, all eight
displacements active and the unitary irreducible `R` of the predecessor:
`T_0 = αI` by Schur; `α = 0` is the predecessor's `EMPTY_CLASS`
(cited, not recertified); `α ≠ 0` falls under (e). Hence no symbol of those
classes with on-site term has a cone with `c_0 > 0`. The corollary holds
only as far as the predecessor holds; with some `T_h = 0` the `α = 0`
branch is not covered by the predecessor and stays OPEN.

## 3. Execution (authorized only after freezing)

One permanent verifier `scripts/verify_onsite_nonzero_scalar_flat_band.py`,
exact SymPy, fail-closed, run from the repository root. The reviewed
`verify_onsite_scalar_flat_band.py` is not modified; its helpers may be
imported read-only.

1. Support combinatorics on `N_3 ∪ {0}`: for each `ℓ ∈ N_3` the pairs are
   exactly `{(0,ℓ), (-ℓ,0)}`; also for every sub-support containing `0`
   (all `2^8` subsets of `N_3`), no pair other than these appears.
2. Mutation control: one extra displacement creating a third pair is
   detected.
3. Phase step: with symbolic `α = ρe^{iφ}` (`ρ > 0`, `φ` real) and generic
   complex `s × s` entries (`s = 2, 3`), `ᾱT_h + αT_{-h}^dagger = 0` imposed
   as `T_{-h} = -e^{2iφ}T_h^dagger` gives
   `e^{-iφ}V + (e^{-iφ}V)^dagger = 0`; wrong-sign negative control.
4. All-`s` step: for noncommutative symbols `A`, `A^dagger` and `|q| = 1`,
   `B = qA - q̄A^dagger` satisfies `B + B^dagger = 0` as a noncommutative
   identity.
5. One-sided identity: `(W + W^dagger - 2ρ)W - (W^2 - 2ρW + I) = W^dagger W - I`
   as a noncommutative identity.
6. `ρ = 1` case: at `s = 2, 3`, `ρ^2 I + sum_h T_h^dagger T_h = I` with
   `ρ = 1` forces the trace of `sum_h T_h^dagger T_h` to be a sum of
   `|entries|^2` equal to zero.
7. Roots: `z^2 - 2ρz + 1` has roots `ρ ± i sqrt(1-ρ^2)`, modulus 1 for
   `0 < ρ < 1`, no `k`.
8. Counterexample control: the `λ = 0` symbol of
   `verify_onsite_flat_band_lambda0_counterexample.py` violates the
   declaration only through `α = 0` (checked: its `T_0 = 0`), so it is
   outside the class.

Report `reports/YYYY-MM-DD--onsite-nonzero-scalar-flat-band.md`.

## 4. Outcomes

| Outcome | Meaning |
| --- | --- |
| `PROVED_UNDER_FROZEN_CONTRACT` | Sec. 2(a)-(e) hold for the declared class; the Corollary holds conditionally on the predecessor |
| `COUNTEREXAMPLE_VERIFIED` | An exact unitary symbol of the declared class with non-constant spectrum |
| `OPEN_AFTER_LEMMA_CHECK` | A check fails or the review finds a gap; the line stays OPEN |

Ceilings: nothing about `α = 0` outside T3/O3/O4 with full activity,
non-scalar on-site terms, other supports, interactions or nature.
`NOVELTY = OPEN`; the lemma is elementary and may be known; no literature
search is authorized by this contract.

## 5. Review

PRELIMINARY until a sealed review by a model of a different family
(`revision-ciega`), citing the SHA-256 of contract, report and verifier
and the base commit; the reviewer is confirmed by the user before sending.
Because the scope of Sec. 2 was proposed by GPT-6 Astra, an Astra review
of this gate is not independent of its own proposal: prefer another family
(Grok, DeepSeek, Gemini) or a person; if Astra is used, record that
limitation. Promotion to `CURRENT_STATE.md` is a separate commit.
