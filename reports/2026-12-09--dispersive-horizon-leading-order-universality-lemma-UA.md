# Leading-order universality gate — Lemma U-A (lower odd orders)

Date: 2026-12-09. Gate:
[`DISPERSIVE_HORIZON_LEADING_ORDER_UNIVERSALITY_GATE.md`](../theory/DISPERSIVE_HORIZON_LEADING_ORDER_UNIVERSALITY_GATE.md),
frozen at 8625fbb. Step 0: author PASS (5a5f0e7). Authorization for this
lemma: «Adelante con el lema U-A» (2026-12-09).

**Author verdict: Lemma U-A PASS (candidate proof), unreviewed.** Written
by a Claude model. Under `CLAUDE.md` and gate obligation 6 it needs review
by another family before promotion. No computation; no new script.

**Repairs after the Astra review**
(reports/reviews/2026-12-10-leading-order-universality-astra/informe_astra.md,
7379f45: U-A FAIL on 5d236efb…; applied by the author, not re-reviewed).
Class C is unchanged.

- **R-A1 (sum, point 5).** The sum Σ_{j<m_L} L⁻¹w_j^{1−d} = O(ℓ^{1−d}) was
  stated without restricting d. For d = 1 it is m_L/L ~ (1/κ)(½ − 1/n)log L,
  not O(1), and the proof divides by d − 1. Point 5 is now stated for
  d ≥ 2 only. U-B applies it only with q ≥ 2 (step 2(i)), so the chain is
  unaffected.
- **R-A2 (sign of s, point 3).** The bound had ns, valid only for s ≥ 0.
  It now reads n|s|, with |s| ≤ |τ_*|. s_j has the sign of c_n
  (endpoints report, Notation), so the range 0 ≤ s_j ≤ τ_* covered only
  c_n > 0. Every constant depends on s only through |s| ≤ |τ_*|.
- **R-A3 (y-derivatives, point 1).** The proof bounded the y-derivatives
  of c_d through bounds on the coin profiles and their derivatives. Class
  C does not bound coin derivatives; condition 5 bounds the y-derivatives
  of the frozen symbol M_y. The argument now uses condition 5 only, with
  the contour held fixed locally in y (see point 1). The constants depend
  on the condition-5 bounds, not on coin derivatives.

## Statement

Let W_L be in class C with horizon order n (odd, ≥ 3), and let Ω₊(y, k) be
the + branch phase of the frozen symbol M_y(k), y = x/L. Write
λ₊(y, k) = e^{iΩ₊(y,k)} and e_d(y) for the k^d Taylor coefficient of
λ₊ − 1. Let F_j(x) = w_j^{−1/2} G_{s_j}(x/w_j), with
G_s = 𝓕⁻¹[e^{isp^n} f̂_*], w_j = ℓe^{κj/L}, |s_j| ≤ |τ_*| (R-A2).

1. There is ρ > 0, uniform in y, such that Ω₊(y, ·) is analytic on
   |k| < ρ. It is odd in k for every y, and every coefficient
   c_d(y) = ∂_k^dΩ₊(y, 0)/d! is smooth in y, with all y-derivatives
   bounded uniformly in y.
2. For 3 ≤ d < n: c_d(0) = 0 and |c_d(y)| ≤ C_d|y| for all y.
   **Corollary used by U-B:** for 2 ≤ d < n, e_d(0) = 0 and
   |e_d(y)| ≤ C′_d|y|.
3. For every d ≥ 1: ‖x ∂ₓ^d F_j‖_{L²} ≤ K_d w_j^{1−d}, with K_d depending
   only on f_*, n, d and τ_*.
4. **Lattice version.** For every shift δ ∈ ℝ,
   ‖(c(·/L) ∂ₓ^d F_j)|_{ℤ+δ}‖_{ℓ²} ≤ K L⁻¹ w_j^{1−d}, where c is any
   smooth function with c(0) = 0 and c, c′ bounded (in particular c_d or
   e_d).
5. **Sum.** For d ≥ 2, Σ_{j<m_L} L⁻¹ w_j^{1−d} = O(ℓ^{1−d}), which tends
   to zero at ℓ = λL^{1/n}. For 3 ≤ d it is O(ℓ⁻²). For d = 1 the sum is
   m_L/L, of order log L (R-A1).

## Proof

**1. Uniform analytic branch.** M_y(k) is a trigonometric polynomial of
fixed degree R. Its matrix coefficients are sums, over finitely many
paths, of products of coin entries, so they are bounded by a constant
depending only on the number of factors. Hence A_y(k) = (M_y(k) − I)/(ik)
(condition 1) is entire in k, and ‖∂_k^j A_y(k)‖ ≤ C_j for |k| ≤ 1,
uniformly in y.

M_y(k) is unitary for real k. Expanding M†M = I to first order gives
A_y(0) = A_y(0)†. Real coins make A_y(0) real, so it is real symmetric:
normal, with eigenvalues v(y), v₋(y) at distance ≥ g (condition 2).

Take ρ ≤ min(1, g/(4C₁)). Then ‖A_y(k) − A_y(0)‖ < g/4 for |k| < ρ.
Since A_y(0) is normal, on the circle Γ_y = {|ζ − v(y)| = g/2}
the resolvent of A_y(0) is bounded by 2/g. A Neumann series bounds the
resolvent of A_y(k) by 4/g there. So the Riesz projection
P(y, k) = (2πi)⁻¹∮_{Γ_y}(ζ − A_y(k))⁻¹dζ has rank one and is analytic in
|k| < ρ. The eigenvalue μ(y, k) = tr(A_y(k)P(y, k)) is analytic there and
uniformly bounded, with μ(y, 0) = v(y).

λ₊ = 1 + ikμ. Shrinking ρ so that |kμ| < 1/2 makes
Ω₊ = −i log λ₊ analytic and uniformly bounded. Cauchy estimates bound
each c_d(y) uniformly.

*y-derivatives (R-A3).* By condition 5 there are r₀ > 0 and constants
D_m with ‖∂_y^mM_y(k)‖ ≤ D_m for |k| ≤ r₀ and all y. Since M_y(0) = I for
every y, ∂_y^mM_y(0) = 0 for m ≥ 1, so ∂_y^mA_y(k) = ∂_y^m(M_y(k) − I)/(ik)
is analytic and, by the maximum principle on |k| = r₀, bounded by D_m/r₀
for |k| ≤ r₀. In particular |v′(y)| ≤ ‖∂_yA_y(0)‖ ≤ D₁/r₀. Take
ρ ≤ min(1, r₀, g/(8C₁)) and δ > 0 with δD₁/r₀ ≤ g/8. For |y′ − y| ≤ δ and
|k| < ρ, ‖A_{y′}(k) − A_y(0)‖ < g/8 + g/8 = g/4, so the resolvent of
A_{y′}(k) on the fixed circle Γ_y is bounded by 4/g, and Γ_y separates
v(y′) from v₋(y′). Hence P(y′, k) = (2πi)⁻¹∮_{Γ_y}(ζ − A_{y′}(k))⁻¹dζ on
|y′ − y| ≤ δ, with the contour fixed. Differentiating the resolvent,
∂(ζ − A)⁻¹ = (ζ − A)⁻¹(∂A)(ζ − A)⁻¹ and its iterates, bounds every
y-derivative of P, μ and Ω₊ on |k| < ρ by constants depending only on g,
C₁, r₀ and the D_m. Cauchy estimates then bound every y-derivative of c_d
uniformly. No bound on the coins or their derivatives is used.

*Oddness.* Real coins give M_y(−k) = conj M_y(k) for real k. Then
conj λ₊(y, −k) is an analytic eigenvalue branch with the same slope as
λ₊ at k = 0: conj(1 + iv(−k)) = 1 + ivk. Eigenvalues of A_y(0) are simple,
so it is the same branch: λ₊(y, −k) = conj λ₊(y, k). With Ω₊(y, 0) = 0
and continuity, Ω₊(y, −k) = −Ω₊(y, k), so all even c_d vanish for every
y. (Step 0 checked this exactly at y = 0 for the anchors.)

**2. Vanishing and linear growth.** c_d(0) = 0 for 3 ≤ d < n is class
condition 4. With sup_y |c_d′| < ∞ from point 1, the mean value theorem
gives |c_d(y)| ≤ (sup|c_d′|)|y| on all of ℝ.

*Corollary.* Expand e^{iΩ₊} − 1. The k^d coefficient e_d, d < n, is a
polynomial in c₁ = v, c₃, …, c_d. Every monomial contains at least one
factor from {v, c₃, …, c_{n−2}}, and each such factor vanishes at y = 0
with bounded derivative (v(0) = 0 is condition 3). The other factors are
bounded. So e_d(0) = 0 and |e_d(y)| ≤ C′_d|y|. For d = n the term ic_n(0)
survives at y = 0, and e_n(y) − ic_n(0) = O(|y|) by the same argument.

**3. Weighted bound.** By scaling,
‖x∂ₓ^dF_j‖₂ = w_j^{1−d}‖z∂_z^dG_{s_j}‖₂. With the inverse kernel
e^{−ipz}, z ↔ −i∂_p and ∂_z ↔ −ip. By Plancherel, up to the fixed
normalization constant,

  ‖z∂_z^dG_s‖₂ = ‖∂_p(p^d e^{isp^n}f̂_*)‖₂
              ≤ d‖p^{d−1}f̂_*‖₂ + n|s|‖p^{d+n−1}f̂_*‖₂ + ‖p^d f̂_*′‖₂.

f_* ∈ C_c^∞, so f̂_* is Schwartz and every term is finite. With
|s| ≤ |τ_*|, this gives K_d (R-A2). No support assumption on G_s is used: its
spreading is inside the weighted norm.

**4. Lattice version.** Use the cell inequality, valid for every δ:
‖h|_{ℤ+δ}‖² ≤ ‖h‖² + 2‖h‖‖h′‖. It follows from comparing |h(j+δ)|² with
its mean over a unit cell and integrating (|h|²)′. Apply it to
h = c(x/L)∂ₓ^dF_j. By point 3 and |c(y)| ≤ C|y|,
‖h‖ ≤ CL⁻¹K_d w_j^{1−d}. Also
h′ = L⁻¹c′(x/L)∂ₓ^dF_j + c(x/L)∂ₓ^{d+1}F_j. Since
‖∂ₓ^dF_j‖ = w_j^{−d}‖∂_z^dG_{s_j}‖, this gives
‖h′‖ ≤ CL⁻¹(w_j^{−d} + K_{d+1}w_j^{−d}). So
‖h|_{ℤ+δ}‖² ≲ L⁻²w_j^{2−2d}(1 + w_j⁻¹), hence point 4, uniformly in δ.

**5. Sum.** Let d ≥ 2. Σ_{j≥0} w_j^{1−d} = ℓ^{1−d}/(1 − e^{−(d−1)κ/L})
≤ ℓ^{1−d}(L/((d−1)κ) + 1). Multiplying by L⁻¹ gives O(ℓ^{1−d}), with no
log L: the sum is geometric, not over m_L ~ L log L constant terms. For
d = 1 every term equals L⁻¹ and the sum is m_L/L ~ log L (R-A1). ∎

## What this lemma does and does not give

- It controls, in lattice norm and summed over the readout, any per-step
  term of the form c(x/L)∂ₓ^dF_j with c(0) = 0, d ≥ 2. This covers the
  lower-order phase coefficients c_d (3 ≤ d < n) and, via the corollary,
  the coefficients e_d of λ₊ − 1 (2 ≤ d < n) that Lemma U-B must subtract.
- It does not build the corrected trajectory, the band lift, the route
  expansion or the opposite-branch primitive (Lemmas U-B, U-C). It does
  not show that these coefficients enter the exact one-step defect only
  in the form above. That is part of U-B.
- Constants depend on the rule only through R, the number of factors, g,
  the condition-5 bounds (r₀, D_m) on M_y and |τ_*| (R-A3). They
  depend on the witness only through f_*. This is consistent with the
  gate's requirement that U-B constants depend only on class bounds.
- It does not use the unreviewed quintic transfer or the A/B proof.
