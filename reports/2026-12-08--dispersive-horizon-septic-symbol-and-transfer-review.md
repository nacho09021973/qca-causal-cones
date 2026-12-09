# Review of the septic horizon symbol and its transfer to the exact walk

Date: 2026-12-08. Branch base: `research/dispersive-horizon-channels` at
`74bb7df`. Antecedent: quintic candidate at `6fda510`
(`reports/2026-12-06--dispersive-horizon-quintic-readout-transfer-candidate.md`).

**Status of this review.** Adversarial review requested by the user on a
specification supplied in chat (septic construction and candidate proof are not
in the repository). Written by a Claude model: under `CLAUDE.md` this is **not**
an independent cross-family review and promotes nothing. No charter exists in
`theory/` for the quintic transfer or the septic construction. The quintic
candidate has no recorded independent review on this branch.

## Specification reviewed (as supplied)

`U = e^{-ik}[S_Z C(θ) S_Z C(θ) S_Z C(-2θ)]^2`, `cos^2 θ = t = 3/8` at the
horizon, `Q_h = C(θ(0))`, `S_A(k) = exp(ikA)`, `[A,B] = A B A^{-1} B^{-1}`.
`V_L = U_L Q_h [[S_X, S_{B0}], S_X^{-1}] Q_h^T`, `B0 = sqrt(1-q0^2) X + q0 Z`,
`q0 = 35/128`. `W_L = V_L Q_h T4 Q_h^T`, `T0 = S_B`, `T_{j+1} = [S_X, T_j]`,
`B = sqrt(1-q^2) X + q Z`, `q = -c5/16`,
`c5 = 9793/2048 + 315 sqrt(25265)/16384`.

## A. Order-seven symbol certificate — PASS (ESTABLISHED at x = 0, pending independent review)

Check: `scripts/check_dispersive_horizon_septic_symbol.py`, SHA256
`79ebfb4da453846aae5d7f7d4e69f6eb4317614b0a9b3e68c3d0cb8c4575b8ea`, run from the
repo root with Python 3.12.3 and mpmath 1.3.0: 57 checks PASS, exit 0. It imports
nothing from `scripts/`. Exact arithmetic in `Q(i, √6, √10, √15159)(r)`,
`r^2 = 1 - q^2`, with `√25265 = √6 √10 √15159 / 6`; series through `k^9`.

- Controls: `U` gives `c3 = 35/32` (the repository value); `V_L` gives
  `c3 = 0` and `c5 = 9793/2048 + 315 √25265/16384` exactly.
- `T4 = I + 16 i q Z k^5 + O(k^6)` exactly (orders 1-4 vanish).
- For `U`, `V_L`, `W`: `det = e^{-2ik}` through `k^9`, value `I` at `k = 0`,
  `k^n` coefficients in `i^n R` (equivalent to `X(-k) = conj X(k)`).
- Slopes exactly `0` and `-2`; at each order the unknown enters with coefficient
  `-2`, i.e. the branches are separated through `(W - I)/k`.
- `W`: `c2 = ... = c6 = 0` and `c8 = 0`. `c7` from the characteristic equation
  equals `-([z^8] tr W - 2^8/8!)/2` as exact field elements, with no imaginary
  part.
- Interval enclosure (mpmath `iv`, 60 digits):
  `c7 ∈ [234.7941595573816865349920062813…, 234.7941595573816865349920062813…]`,
  which confirms `234.79415955 < c7 < 234.79415957`.

Not certified: anything off the horizon (`x ≠ 0`), orders above `k^9`.

## B1. Norm convergence and rate O(L^{-1/7}) — INCONCLUSIVE

The proof text was not supplied; only the step list and the candidate bounds.
No equality or estimate was found to fail. Checked for consistency only:

- Generator: with reconstruction `e^{-ikx}`, `λ - 1 ≈ i c7 k^7` gives `+c7 ∂^7`
  and the multiplier `exp(i s_j p^7)`; integrating `c7 w(t)^{-7}` gives the
  stated `s_j`.
- Step 1: the added factor `Q_h T4 Q_h^T` has constant coefficients and symbol
  `I + O(k^5)` (moments 1-4 vanish) and acts first, so the first-order gradient
  terms (`-v'/2`, the `u_-` source) are those of `U_L`; corrections are
  `O(L^{-1} ∂^5)`.
- Step 2: degree-6 truncation gives an `O(k^8)` residual, `O(w^{-8})` per step;
  `Σ_j w_j^{-8}` is geometric, `O(L ℓ^{-8})`, which is `≤ L^{-1/7}` for
  `α ≥ 1/7`. Linearizing `v` costs `W^2/L^2 = L^{-1}`; time discretization
  `L^{-1} log L`.
- Step 3: with `H'_j = h_j - a_j ρ_R` and `V(u_- H) ≈ u_-(H - v_- H')`, the source
  `L^{-1} g F_j` cancels exactly, leaving `v_- a_j ρ_R` and `H_j - H_{j+1}`.
  `D = 1 + tanh/2` gives `v_- ∈ (-5/2, -3/2)` and gap `2D ≥ 1` on the whole
  profile. With `R = L^{3/4}` the term `√(W/R)` would be `L^{-1/8}`, slower than
  `L^{-1/7}`; with `R = L` the stated bounds give `L^{-1/4}`, `L^{-1/4}`,
  `L^{-3/7}` and `ℓ^{-1} + L^{-5/4}`. All are geometric sums in `√w_j` or negative
  powers of `w_j`; no hidden `log L`.
- Step 4: telescoping by unitarity, initial normalization `O(ℓ^{-1})`,
  probability difference `≤ 2‖ψ - φ‖`, sum-to-integral on `WJ` with error
  `O(W^{-1})`: correct in form.

Not verified: the weighted kernel lemma for the primitive and the bounds on
`‖∂^q H_j‖` with `R = L`; the inherited route/frame audit (`L^{-2}` or
`L^{-1} w^{-1}` factors); uniformity of the band projection of `W_L` off the
horizon; Schwartz-boundedness of `G_s` with `p^7`. All are inherited from the
unreviewed quintic candidate.

Minimum repair: full written proof of B with those lemmas, and cross-family
review of it and of the quintic transfer it relies on.

## B2. Positive limit at α = 1/7, zero for α > 1/7 — INCONCLUSIVE (analytic step passes; depends on B1)

- `α = 1/7`: `s_m → c7/(7κ) = 2c7/7 > 0`, since `(ℓ/w_m)^7 → 0` and
  `w_m = W(1 + O(L^{-1}))`. Contour shift `p = u + iη`, `η > 0`:
  `Im p^7 = 7ηu^6 - 35η^3u^4 + 21η^5u^2 - η^7 > 0` for large `|u|`, including the
  vertical sides with `0 ≤ Im p ≤ η`; with the rapid decay of `f̂` in the strip,
  `G_s` is entire, of norm 1, hence nonzero on every open `J ⊂ (0, ∞)`.
- `α > 1/7` (including `1/5`): `L/ℓ^7 → 0`, `‖G_s - f‖_{H^1} ≤ |s| ‖p^7 f̂‖ → 0`;
  first-order dilation keeps the support in `(-2w, -w)`, disjoint from `WJ`.

A PASS of A is not a PASS of the detector.
