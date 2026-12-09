# Leading-order universality gate — Lemma U-B (corrected trajectory, general n)

Date: 2026-12-09. Gate:
[`DISPERSIVE_HORIZON_LEADING_ORDER_UNIVERSALITY_GATE.md`](../theory/DISPERSIVE_HORIZON_LEADING_ORDER_UNIVERSALITY_GATE.md),
frozen at 8625fbb. Uses Step 0 (5a5f0e7) and
[Lemma U-A](2026-12-09--dispersive-horizon-leading-order-universality-lemma-UA.md)
(915c17e). Authorization: «Adelante con el lema U-B» (2026-12-09).

**Author verdict: Lemma U-B PASS (candidate proof), unreviewed.** Written
by a Claude model. It needs review by another family (gate obligation 6).
No computation; no new script.

## Statement

Let W_L be in class C with horizon order n, ℓ = λL^{1/n} and
m = m_L = ⌊(L/κ) log(√L/ℓ)⌋. Let W = w_m = O(√L) and
a(x) = κx/L. Let F_j be the scalar solution of
∂_tF = 𝒜F, 𝒜 = −a∂ₓ − a′/2 + i^{n+1}c_n∂ₓⁿ, F_0 = ℓ^{−1/2}f_*(x/ℓ).
This is F_j = w_j^{−1/2}G_{s_j}(x/w_j) as in U-A, with c_n = c_n(0).

Let p(y, k) be the analytic + eigenvector of M_y(k), normalized by
⟨u₊(y), p(y, k)⟩ = 1, and P(y, k) = Σ_{a=0}^{n−1} P_a(y)k^a its Taylor
polynomial; P_0 = u₊. Define the lifted state
(QF)(x) = Σ_a P_a(x/L)(i∂ₓ)^aF(x), sampled on ℤ.

Then there is a smooth bounded function g(y) such that

  W_L(QF_j) = QF_{j+1} + L⁻¹ g(x/L) u₋(x/L) F_j + R_j,

  Σ_{j<m} ‖R_j‖_lat ≲ Lℓ^{−(n+1)} + ℓ^{−1} + W/L + L⁻¹ log L
                   = O(λ^{−n−1}L^{−1/n} + λ^{−1}L^{−1/n} + L^{−1/2}).

The constants depend on the rule only through the class bounds (range,
number of factors, gap g, coin-profile derivatives), and on f_* and τ_*.
The u₊ component of the first-order gradient is exactly −v′/2, for every
rule in C.

## Proof

**0. Notation and tools.** W_Lψ(x) = Σ_{|d|≤R} K_d(x)ψ(x+d). Each K_d(x)
is a sum over routes of products of real matrices: coins, and the
projectors of the conditional shifts. Coins are evaluated at sites x + r,
with |r| ≤ R. Freezing them at y = x/L gives K_d^{fr}(y), and the frozen
symbol M_y(k) = Σ_d K_d^{fr}(y)e^{−ikd}. Taylor expansion of each coin
profile about the exit site x gives, uniformly,

  K_d(x) = K_d^{fr}(y) + L⁻¹J_d(y) + O(L⁻²),

with J_d smooth, bounded and **real**. Moments:
Σ_d d^m K_d^{fr} = i^m ∂_k^m M_y(0). With M = I + ikA₀ + O(k²), this gives
Σ_d K_d^{fr} = I and Σ_d d K_d^{fr} = −A₀. A₀(y) is real symmetric
(U-A, point 1), with eigenpairs (v, u₊), (v₋, u₋). So on a smooth Φ,
Σ_d K_d^{fr}(y)Φ(x+d) = M_y(i∂)Φ to any finite order, with an integral
Taylor remainder at shifted points.

Lattice norms are controlled by the cell inequality
‖h|_{ℤ+δ}‖² ≤ ‖h‖² + 2‖h‖‖h′‖ (uniform in δ), applied after Minkowski
to integral remainders. For F_t, ‖x^h∂ₓ^qF_t‖₂ ≲ w_t^{h−q}, by the same
Fourier argument as U-A point 3, with s ≤ τ_*. Sums:
Σ_{j<m}w_j^{−p} = O(Lℓ^{−p}) and Σ_{j<m}w_j = O(LW) are geometric;
Σ_{j<m}1 = O(L log L).

**1. Frozen identity.** M_y − λ₊I = O(k) and P − p = O(k^n), so

  M_y(k)P(y, k) = λ₊(y, k)P(y, k) + O(k^{n+1}),

uniformly in y with all y-derivatives (U-A, point 1, via the Riesz
projection). Write λ₊ − 1 = Σ_{d=1}^{n} e_d(y)k^d + O(k^{n+1}). Here
e_1 = iv, e_d(0) = 0 and |e_d(y)| ≤ C|y| for 2 ≤ d < n, and
e_n = ic_n(0) + O(|y|) (U-A corollary).

**2. Expansion of W_L(QF) at the exit site.** Write
(QF)(x+d) = Σ_a P_a((x+d)/L)(i∂)^aF(x+d) and split into three parts.

*(i) Frozen routes, frozen lift coefficients.*
Σ_d K_d^{fr}(y)Σ_a P_a(y)(i∂)^aF(x+d). Taylor-expand F(x+d) to total
degree n. The result is the operator of the truncated symbol
[M_y P]_{≤n}(y, i∂)F, plus remainders with ∂^{n+1}F at bounded shifts:
O(w_j^{−n−1}) per step, summing to O(Lℓ^{−n−1}). By step 1,
[M_yP]_{≤n} = [λ₊P]_{≤n}, so

  [λ₊P]_{≤n}(y, i∂)F = QF + u₊(−v∂ + i^{n+1}c_n∂ⁿ)F + Σ (lower terms).

The lower terms are of three kinds:
- e_1P_a k^{1+a}, a ≥ 1, with |v| ≤ C|y|;
- e_dP_a k^{d+a}, 2 ≤ d < n;
- (e_n − ic_n)u₊kⁿ.

Each has the form c(x/L)∂^qF with c(0) = 0, c and c′ bounded, and
q ≥ 2. U-A, points 4–5, bound them by L⁻¹w_j^{1−q} per step, summing to
O(ℓ^{1−q}) ≤ O(ℓ^{−1}).

*(ii) Variation of the lift coefficients.*
P_a((x+d)/L) = P_a(y) + (d/L)P_a′(y) + O(L⁻²).
- For a ≥ 1 the first-order term costs O(L⁻¹w_j^{−a}), summing to
  O(ℓ^{−a}).
- For a = 0 it gives L⁻¹(Σ_d dK_d^{fr})u₊′F = −L⁻¹A₀u₊′F, plus
  O(L⁻¹w_j⁻¹) from expanding F(x+d).
- The O(L⁻²) terms cost O(L⁻²) per step and sum to O(L⁻¹ log L).

*(iii) Route variation.* Σ_d(K_d − K_d^{fr})(QF)(x+d)
= L⁻¹(Σ_d J_d)u₊F + O(L⁻¹w_j⁻¹) + O(L⁻²). Write B(y) = Σ_d J_d(y).

Collecting the undifferentiated first-order terms:
L⁻¹(B − A₀∂_y)u₊ F.

**3. The two gradients from unitarity.** For slowly varying φ(y),
expand W_L and W_L* to order L⁻¹. Using
(W_L*ψ)(x) = Σ_d K_d(x−d)†ψ(x−d) and the moments above:

  W_Lφ = φ + L⁻¹(−A₀φ′ + Bφ) + O(L⁻²),
  W_L*Ψ = Ψ + L⁻¹(∂_yA₀ Ψ + B†Ψ + A₀Ψ′) + O(L⁻²).

So W_L*W_Lφ = φ + L⁻¹(B + B† + ∂_yA₀)φ + O(L⁻²). Unitarity gives

  B + B† = −∂_yA₀.

Now project the first-order term on u₊:
- ⟨u₊, A₀u₊′⟩ = v⟨u₊, u₊′⟩ = 0, since u₊ is a real unit vector.
- B is real, so ⟨u₊, Bu₊⟩ = ½⟨u₊, (B + Bᵀ)u₊⟩ = −½⟨u₊, ∂_yA₀u₊⟩
  = −½∂_yv (Hellmann–Feynman).

Since v′(x) = L⁻¹∂_yv, the u₊ component is exactly −(v′/2)F. The u₋
component is L⁻¹g F, with g = ⟨u₋, Bu₊⟩ − v₋⟨u₋, u₊′⟩, smooth and
bounded. For U_L the repository audit found the same structure (−v′/2
and θ_L′) by explicit route computation; here it holds for every rule
in C.

So far:
W_L(QF_j) = QF_j + u₊(−v∂ − v′/2 + i^{n+1}c_n∂ⁿ)F_j + L⁻¹gu₋F_j + R_j^{(1)},
with Σ‖R_j^{(1)}‖ ≲ Lℓ^{−n−1} + ℓ^{−1} + L⁻¹ log L.

**4. Linearization.** v(0) = 0, ∂_yv(0) = κ and ∂_y²v is bounded, so
|v(y) − κy| ≤ Cy² and |∂_yv(y) − κ| ≤ C|y|. No oddness of the profile is
used. Then:
- ‖(v − a)∂F_j‖ ≲ L⁻²‖x²∂F_j‖ ≲ L⁻²w_j;
- ‖(v′ − a′)F_j‖ ≲ L⁻²‖xF_j‖ ≲ L⁻²w_j.

The same bounds hold in lattice norm, by the cell inequality. Summing,
L⁻² Σ_j w_j = O(W/L).

**5. Time step.** 𝒜 does not depend on time, so
F_{j+1} − F_j − 𝒜F_j = ∫_j^{j+1}(j+1−t)𝒜²F_t dt. Split 𝒜 = D + N, with
D = −a∂ − a′/2 and N = i^{n+1}c_n∂ⁿ. The weighted bounds give
‖D²F‖ ≲ L⁻², ‖DNF‖ + ‖NDF‖ ≲ L⁻¹w^{−n} and ‖N²F‖ ≲ w^{−2n}, also in
lattice norm. The sum is O(L⁻¹ log L + ℓ^{−n} + Lℓ^{−2n}).

The lifted target: QF_{j+1} − QF_j = Q(F_{j+1} − F_j). Here
Q(𝒜F_j) = u₊𝒜F_j + Σ_{a≥1}P_a(i∂)^a𝒜F_j, and the second sum costs
O(w_j^{−a}(L⁻¹ + w_j^{−n})). It sums to O(ℓ^{−a} + Lℓ^{−a−n}), and the time
remainder is lifted at the same cost. Combining with steps 3–4 gives the
statement. ∎

## Scope

- Every first-order term on the undifferentiated envelope is accounted
  for. The u₊ part is the amplitude term of the dilation generator. The
  u₋ part, L⁻¹gu₋F_j, sums to O(log L) if left alone: that is the source
  Lemma U-C must cancel with the mean-subtracted primitive.
- The approximation is in the full lattice norm, with no spectral
  localization of F_j and no gap assumption on M_y(k) away from k = 0.
  Contributions from other momenta, the other polarization or band
  mixing are therefore inside R_j or the u₋ source, not assumed absent.
- Rate: at λ fixed, the dominant terms are ℓ^{−1} (lift
  coefficients times the transport velocity) and Lℓ^{−n−1}, both
  O(L^{−1/n}).
- Not covered: the opposite-branch correction (U-C), the endpoints
  (initial and final lift, normalization, detector), and the scalar limit
  and its positivity.
- Dependence: U-A and Step 0 only. It does not use the unreviewed
  quintic transfer, the U_L route audit or the A/B proof. The audit is
  cited only as a consistency check for one rule.
