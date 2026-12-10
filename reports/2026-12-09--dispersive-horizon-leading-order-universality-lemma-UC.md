# Leading-order universality gate — Lemma U-C (opposite branch)

Date: 2026-12-09. Gate:
[`DISPERSIVE_HORIZON_LEADING_ORDER_UNIVERSALITY_GATE.md`](../theory/DISPERSIVE_HORIZON_LEADING_ORDER_UNIVERSALITY_GATE.md),
frozen at 8625fbb. Uses
[U-A](2026-12-09--dispersive-horizon-leading-order-universality-lemma-UA.md)
(915c17e) and
[U-B](2026-12-09--dispersive-horizon-leading-order-universality-lemma-UB.md)
(2a2f847). Authorization: «Adelante con el lema U-C» (2026-12-09).

**Author verdict: Lemma U-C PASS (candidate proof), unreviewed.** Written
by a Claude model. It needs review by another family (gate obligation 6).
No computation; no new script.

**Repairs after the Astra review**
(reports/reviews/2026-12-10-leading-order-universality-astra/informe_astra.md,
7379f45: U-C FAIL on 83c1f4ae…; applied by the author, not re-reviewed).
Class C is unchanged.

- **R-C1 (kernel bound, step 1).** |K| ≤ 1 needs ρ ≥ 0; only ∫ρ = 1 was
  assumed. The reviewer's ρ = 2η₋ − η₊ gives K(x, M) = −2 on (−M/2, M/2).
  ρ is a free auxiliary choice, so the statement now takes ρ ≥ 0. Then
  R_M is nondecreasing with values in [0, 1], K ∈ [−1, 1], and the rest of
  step 1 holds as written. No later scale changes.
- **R-C2 (derivative bound, step 1).** The bound on ‖∂^qH_j‖ did not show
  the terms in which derivatives fall on (g/v₋)(x/L). They are
  L^{−1−r}w_j^{1−q+r}, r ≥ 1, and are absorbed because w_j ≤ W ≤ L (the
  reviewer's L⁻² term in H″). The bound is unchanged; the justification is
  added.
- **Not repaired here.** Step 3 uses the route expansion of U-B
  (K_d = K_d^{fr} + L⁻¹J_d + O(L⁻²) with J_d bounded) and the boundedness
  of the U-B source g, through h_j and B. The Astra review gives U-B FAIL
  on exactly these bounds for class C (the D_L construction). Until U-B
  is repaired, U-C holds for the rules of C for which those bounds hold,
  not for all of C.
  **Update (U-B repair R-B1, 8c639c6; not re-reviewed).** U-B now
  carries g = χg₀ with supp χ ⊂ [−2, 2]. Then h_j is supported in
  |x| ≤ 2L, and so is H_j: ρ_M is supported in [−L, L] and
  ∫(h_j − a_jρ_M) = 0. In step 3, W_L(u₋H_j) is supported in
  |x| ≤ 2L + R and evaluates coins only at sites |x′| ≤ 2L + 2R, so at
  |y| ≤ 3 for L ≥ 2R, where the route expansion and the bound on B hold with
  the local constants Λ_k of R-B1. The condition above is met for every
  rule in C, with constants depending on Λ_k, which are not class bounds.
  The same deviation from obligation 2 recorded in U-B R-B1 applies here.

## Statement

With the notation of U-B, let ρ ∈ C_c^∞([−1, 1]) with ρ ≥ 0 and ∫ρ = 1
(R-C1), and
ρ_M(x) = M⁻¹ρ(x/M), M = L. Define

  h_j = L⁻¹ (g/v₋)(x/L) F_j,   a_j = ∫h_j,
  H_j(x) = ∫_{−∞}^x (h_j − a_jρ_M),   Φ_j = QF_j + u₋(x/L)H_j,

where g is the u₋ source of U-B and |v₋| ≥ g_C > 0 is the class gap.
(The source function g and the class gap g_C are different objects.)
Then, at fixed λ,

  Σ_{j<m} ‖Φ_{j+1} − W_LΦ_j‖_lat ≲ √(W/M) + L⁻¹√(MW) + √M ℓ^{1/2−n}
                                 + ℓ⁻¹ + √W M^{−3/2} + L⁻¹ log L
                                 + (U-B terms)
                                 = O(L^{−1/4} + L^{−1/n}).

M = L balances the first two terms, which are both L^{−1/4}. The endpoint
sizes are ‖u₋H_0‖_lat = O(L^{−1/2}ℓ^{1/2}) and ‖u₋H_m‖_lat = O(L^{−1/4}).

## Proof

**0. Tools.** Weighted L¹ bounds, by Cauchy–Schwarz with the weight
(1 + |x|/w)²: ‖x^h∂^qF_t‖₁ ≲ w^{1/2+h−q}. Weighted L² bounds and the cell
inequality are as in U-A and U-B. Geometric sums:
Σ_{j<m}√w_j = O(L√W), Σ_{j<m}w_j^{−p} = O(Lℓ^{−p}), Σ_{j<m}1 = O(L log L).

**1. Mean-subtracted primitive.** H = T_M h with kernel
K(x, z) = 1_{x≥z} − R_M(x), where R_M(x) = ∫_{−∞}^xρ_M. K(·, z) vanishes
for x < min(z, −M) and for x > max(z, M). Since ρ ≥ 0, R_M is
nondecreasing with values in [0, 1], so |K| ≤ 1 (R-C1). So
‖K(·, z)‖_{L²_x} ≤ √(2M + |z|) ≤ √(2M) + √|z|. Hence:
- ‖H_j‖₂ ≤ ∫|h_j(z)|(√(2M) + √|z|)dz ≲ L⁻¹(√(Mw_j) + w_j) ≲ L⁻¹√(Mw_j),
  since w_j ≤ W ≤ M;
- |a_j| ≤ L⁻¹‖g/v₋‖_∞‖F_j‖₁ ≲ L⁻¹√w_j;
- for q ≥ 1, ∂^qH_j = ∂^{q−1}h_j − a_jρ_M^{(q−1)}, so
  ‖∂^qH_j‖₂ ≲ L⁻¹(w_j^{1−q} + √w_j M^{1/2−q}). Here
  ∂^{q−1}h_j = L⁻¹Σ_{r=0}^{q−1}binom(q−1, r)L^{−r}(g/v₋)^{(r)}(x/L)∂^{q−1−r}F_j,
  with norm ≲ L⁻¹Σ_r L^{−r}w_j^{1−q+r} = L⁻¹w_j^{1−q}Σ_r(w_j/L)^r
  ≲ L⁻¹w_j^{1−q}, since w_j ≤ W ≤ L (R-C2).

Lattice norms follow from the cell inequality. In particular
‖H_j‖_lat ≲ L⁻¹√(Mw_j), and the same holds at every shift.

**2. Cancellation of the source.** Using U-B,

  Φ_{j+1} − W_LΦ_j = −R_j − L⁻¹gu₋F_j + u₋(H_{j+1} − H_j)
                     − [W_L(u₋H_j) − u₋H_j].

By step 3 below, W_L(u₋H_j) − u₋H_j = −v₋u₋H_j′ + E_j. Since
v₋H_j′ = v₋h_j − v₋a_jρ_M = L⁻¹gF_j − v₋a_jρ_M, the u₋ source cancels
exactly:

  Φ_{j+1} − W_LΦ_j = −R_j − E_j + u₋(H_{j+1} − H_j) − v₋a_jρ_M u₋.

No division by k is used, only |v₋| ≥ g_C on the whole line.

**3. The walk on a macroscopic corrector.** Expand W_L(u₋H) at the exit
site as in U-B, now to first order only:
- **Frozen routes, frozen u₋:** Σ_dK_d^{fr}u₋[H + dH′ + ∫(1−s)d²H″(x+sd)ds]
  = u₋H − A₀u₋H′ + O(sup_{|d|≤R}‖H″(·+d)‖_lat), and A₀u₋ = v₋u₋.
- **Variation of u₋ and of the routes:** L⁻¹(B − A₀∂_y)u₋H
  + O(L⁻¹‖H′‖_lat + L⁻²‖H‖_lat).

So E_j = O(L⁻¹‖H_j‖_lat + sup_d‖H_j″(·+d)‖_lat + L⁻¹‖H_j′‖_lat). The class
bounds hold uniformly on the whole line, so the width M = L of the
corrector is harmless: the frame, v₋ and the gap are controlled at every
y. Summing:
- Σ L⁻¹‖H_j‖ ≲ L⁻²√M Σ√w_j = O(L⁻¹√(MW));
- Σ‖H_j″‖ ≲ Σ L⁻¹(w_j⁻¹ + √w_j M^{−3/2}) = O(ℓ⁻¹ + √W M^{−3/2});
- Σ L⁻¹‖H_j′‖ ≲ Σ L⁻² = O(L⁻¹ log L).

The u₊ part of L⁻¹(B − A₀∂_y)u₋H is a new source on the outgoing
polarization. It is only O(L⁻¹‖H_j‖) per step and is included in the
first sum; it needs no correction.

**4. Wide source.** ‖v₋a_jρ_Mu₋‖_lat ≲ |a_j|M^{−1/2} ≲ L⁻¹√w_j M^{−1/2}.
The sum is O(√(W/M)).

**5. Temporal variation.** H_{j+1} − H_j = T_M(h_{j+1} − h_j), with
h_{j+1} − h_j = L⁻¹(g/v₋)(F_{j+1} − F_j). By the scalar equation,
sup_{t∈[j,j+1]}‖𝒜F_t‖₁ ≲ √w_j(L⁻¹ + w_j^{−n}), and the same with the
weight √|x| at an extra factor √w_j. Step 1 gives
‖H_{j+1} − H_j‖₂ ≲ L⁻¹√(Mw_j)(L⁻¹ + w_j^{−n}). The derivative needed for
sampling is bounded in the same way. Summing:
O(L⁻¹√(MW) + √M ℓ^{1/2−n}). At ℓ = λL^{1/n}, √M ℓ^{1/2−n} = O(L^{−1/2+1/(2n)}),
which tends to zero for n ≥ 3 (L^{−1/3} at n = 3).

**6. Total.** Add steps 3–5 to the U-B sum. With M = L:
- √(W/M) = L^{−1/4};
- L⁻¹√(MW) = L^{−1/4};
- √M ℓ^{1/2−n} = O(L^{−1/2+1/(2n)});
- ℓ⁻¹ = O(L^{−1/n});
- √W M^{−3/2} = L^{−5/4}.

No log L multiplies a non-decaying term: the only O(L log L)-step sums
have L⁻² summands. ∎

## Scope

- Together with U-B, this gives a trajectory Φ_j approximating the exact
  walk step by step. The sum of defects is O(L^{−1/4} + L^{−1/n}) in the
  full lattice norm, for every rule in C at fixed λ.
- Not covered (next obligations): the endpoints. These are the initial
  lift (QF_0 versus the prepared sample, normalization), the final lift
  (QF_m + u₋H_m versus the sample of u₊F_m), the telescoping by
  unitarity, and the passage from norm to window probability. Also not
  covered: the scalar limit and its strict positivity.
- Dependence: U-A, U-B, Step 0. No use of the unreviewed quintic
  transfer or the A/B proof. After the Astra review, the class-wide
  statement depended on the U-B route bounds. U-B R-B1 (8c639c6) supplies
  them locally, with constants Λ_k (see the update to "Not repaired
  here" above).
