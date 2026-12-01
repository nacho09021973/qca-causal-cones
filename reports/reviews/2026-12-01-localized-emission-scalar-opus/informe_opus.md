<!-- Procedencia (escrita por ~/herramientas/revision/revision_ciega.sh @ 4a4fccaecc259da07956a30c50ea620f7e21ebd9; lo que sigue a la cabecera es la respuesta sin editar)
script sha256 0bd5b169c5a1662e022af9b3d1a8d816f1dae50a2c2b6a347aa3b19c89bb14e0; biblioteca sha256 af8f09a6b0e93f91a9b34ccbeba6ef48360e8cd5c6971616365fbd9c0528d51c
estado: COMPLETED; salida: 0; motivo de fin: cli_exit_0 (estado operativo, no validación del contenido)
modelo: claude-opus-5-5, esfuerzo: high, vía: claude -p sellado (2.1.333 (Claude Code))
opus.json sha256 7baf9bf00cd1ac228d506f928ae76049ee97d222cc22f6238a673c2b9b42c318
inicio: 2026-12-01T09:09:28Z  fin: 2026-12-01T09:13:04Z
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/reports/2026-12-01--dispersive-horizon-localized-emission-scalar.md ; último commit observado: sin versionar ; sha256 de la copia enviada 75f883614910735e0df6f68a4ab1556d7dc2630b7f93b05f884d24f87b7d33c6
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/theory/DISPERSIVE_HORIZON_LOCALIZED_EMISSION_GATE.md ; último commit observado: 26d0445 ; sha256 de la copia enviada 87eee3439ec43203debfcf67e893a541832dce727d442e69e83eb7823bfc0204
documento: /home/ignac/qca-causal-cones/.worktrees/dispersive-horizon/reports/2026-11-26--dispersive-horizon-three-step-transfer.md ; último commit observado: 8e5b540 ; sha256 de la copia enviada 7e372669d0155b26c26b50e464c33a4c7d6612dcf2d5e791b01d57cda90d63b6
entrada_opus.txt sha256 6a0b5e19d0552bea74a39a77c88a2cca7c8afc1a786bc937ddcc93dad027aa0e
respuesta sha256 6da361643da818fc5b493eed4a586649840d240f33504125ee5875f3e0ff1280
-->

# Independent audit: localized horizon emission, scalar execution

**Verdict: PASS** for the scalar contrast. A, B and B′ are verified, and so are the strengthened fixed-profile positivity and the absence of a uniform lower bound.

I found no mathematical error. Four editorial repairs (R1–R4 below) are mandatory before the record is promoted. They do not change any claim or the verdict, and they need no further review round.

**Basis.** Only the three attachments were used. Two things cannot be checked from them:
- whether Document 2 is byte-identical to the contract at `26d04458…`;
- whether the quoted execution authorization was given.

Both are taken as attested. The derivation of κ = 1/2 and γ = 35/32 from the walk lives in the turning-point conjecture, which is not attached. They are audited here only as frozen parameters.

---

## 1. Contract reading

The contract's §3 contains two occurrences of `<tab>au`. These come from a `\t` escape that ate the backslash in `\tau`. The only consistent reading is τ = n/L, which is already defined in the same section.

The report discloses this reading and does not use it to change any criterion. This is accepted as an erratum reading, not a contract amendment.

## 2. Exact factorization: signs and order

All of the following were checked independently.

**Generators**
- With reconstruction e^{−ipz}, q e^{−ipz} = p e^{−ipz}.
- z q + q z = 2iz∂_z + i. So A = iκ(z∂_z + ½) and iA = −κ(z∂_z + ½). ✔

**Dilation**
- u = e^{−κτ/2}F(e^{−κτ}z) solves ∂_τu = −κ(z∂_z + ½)u.
- It carries z₀ to e^{κτ}z₀, which is outward, as the contract states. ✔
- q D_τ = e^{−κτ} D_τ q, hence D_τ^{−1} q D_τ = e^{−κτ} q. ✔

**Order and cubic time**
- Since D_τ = e^{iτA}, ψ = D_τVF gives V′ = iγλ_j e^{−3κτ} q³ V.
- All instantaneous generators are multiples of q³, so there is no ordering problem.
- e^{iτh_j} = D_τ e^{is_j q³}: the cubic factor acts first and the dilation last. ✔
- s_j = γλ_j(1 − e^{−3κτ})/(3κ) ∈ [0, γλ_j/(3κ)] for every τ ≥ 0.
- γ/(3κ) = (35/32)/(3/2) = 35/48. ✔

**Group law**
- e^{isq³}D_σ = D_σ e^{is e^{−3κσ} q³}.
- This gives s(τ+σ) = s(σ) + e^{−3κσ}s(τ), and the identity checks. ✔

**Fourier cross-check**
- z ↔ −i∂_p and ∂_z ↔ −ip, so −κ(z∂_z + ½) ↔ κ(p∂_p + ½). ✔
- Along characteristics, the phase is γλ_j p³ ∫₀^τ e^{3κ(τ−σ)} dσ = +γλ_j(e^{3κτ} − 1)p³/(3κ).
- This equals s_j e^{3κτ}p³, the Fourier image of D_τ e^{is_j q³}. ✔

**Change of coordinates**
- {x,k} = {z,q} and k = q/ℓ_j, so nH_loc = τh_j with λ_j = L/ℓ_j³.
- This gives λ₁ = 1 and λ₂ = L^{−1/2}. ✔

**Readout**
- τ_L = (1/κ)log(R_L/ℓ₁) − O(1/L) = (⅓)log L − O(1/L) → ∞.
- a_{L,j} = (ℓ₁/ℓ_j)e^{O(1/L)}, so a_{L,1} → 1 and a_{L,2} = L^{−1/6}e^{O(1/L)}. ✔
- The pullback of the window through the unitary dilation is [a, 2a]. ✔

**Rigor note (part of R4).** The report says the product is a strongly continuous unitary group whose derivative on Schwartz data equals ih_j. To identify that group with e^{inH_loc}, one more sentence is needed:
- S is invariant, because e^{isp³} is a smooth multiplier with polynomially bounded derivatives and D_τ preserves S.
- By Nelson's invariant-core theorem, S is a core for the generator.
- So h_j is essentially self-adjoint on S, and the group is e^{iτ h̄_j}.

## 3. A: strong convergence, Airy witness, fixed-profile positivity, no uniform bound

**Strong convergence**
- The unit-modulus multipliers e^{is₁(τ_L)p³} converge pointwise, so they converge strongly by dominated convergence.
- 1_{[a,2a]} → 1_{[1,2]} strongly, because the indicators converge pointwise off a null set.
- ‖P_LU_LF − PUF‖ ≤ ‖U_LF − UF‖ + ‖(P_L − P)UF‖ → 0.
- So M_{L,1} converges to ‖1_{[1,2]}e^{is_*q³}F‖². ✔

**Kernel**
- Substitute p = t/(3s)^{1/3} in (2π)^{−1}∫e^{i(sp³ − dp)}dp.
- With DLMF 9.5.1 this gives K_s(d) = (3s)^{−1/3}Ai(−d/(3s)^{1/3}). The sign is correct.
- With s > 0, the right-moving side d > 0 is the oscillatory Airy region. This matches the group velocity 3γk² > 0. ✔
- Ai is entire and K_s is not identically zero, so zeros are isolated and some d_* ∈ (2,4) has K_{s_*}(d_*) ≠ 0.
- For reference, (3s_*)^{1/3} ≈ 1.298, so the argument range contains the zero −2.338, but zeros are isolated.
- The range of z − y over (1,2) × (−2,−1) is exactly (2,4). ✔

**Witness**
- For f ≥ 0 compactly supported in Y, with K of fixed sign and |K| ≥ c on J × Y, one has |∫K F| ≥ c∫F on J.
- So the limit is at least |J|c²(∫F)² > 0.
- f ∈ C_c^∞((−2,−1)) is admissible. This proved existence class meets the contract's A criterion. ✔

**Fixed-profile positivity**
- G(w) = ∫K_{s_*}(w − y)F(y)dy is entire, because F is L¹ with compact support and K is entire.
- On ℝ, G is bounded and continuous, since Ai is bounded on ℝ, and it represents e^{is_*q³}F.
- A zero limit would make G vanish on [1,2]. The identity theorem then gives G ≡ 0, contradicting norm 1.
- So for every admissible f the limit is strictly positive. ✔
- The step from the oscillatory kernel to a pointwise integral for F ∈ C_c^∞ is standard: regularize by e^{−εp²}, use bounded local convergence, and let ε → 0.

**No uniform lower bound**
- 1_{[1,2]}e^{is_*q³}1_{[−2,−1]} has a bounded continuous kernel on a compact rectangle, so it is Hilbert–Schmidt and hence compact.
- The profiles f_n = φe^{iω_n y}, with ω_n → ∞, are admissible. Each has a fixed modulation, and complex f is allowed through the q₀ clause.
- They are weakly null by Riemann–Lebesgue.
- So the limiting masses tend to 0. The infimum over the class is 0 and is not attained. ✔
- This does not conflict with the PASS criteria, which ask only for existence.

## 4. B and B′: Taylor bounds and momentum tails

**B**
- Since [a, 2a] ⊂ (0,∞), 1_{(0,∞)} commutes past D_τ, and 1_{(0,∞)}F = 0:
  M_{L,2} ≤ ‖1_{(0,∞)}(e^{is₂q³} − 1)F‖² ≤ s₂²‖q³F‖² ≤ (35/48)²L^{−1}‖F‴‖². ✔
- Plancherel integrates over all p, so the momentum tails are fully included. Admissible F has ‖q^{3N}F‖ < ∞ for every N. ✔

**B′**
- In x, the half-line (0,∞) is preserved by the rescaling ℓ_j > 0 and by D_τ.
- So the exterior mass at m_L equals ‖1_{(0,∞)}e^{is₂q³}F‖². ✔

**Higher order**
- (isq³)^nF = s^n F^{(3n)} is supported in supp F, so 1_{(0,∞)} kills the Taylor polynomial.
- For real θ, |e^{iθ} − Σ_{n<N}(iθ)^n/n!| ≤ |θ|^N/N!.
- This gives the bound (35/48)^{2N}L^{−N}‖q^{3N}F‖²/(N!)². ✔
- The bound is uniform in τ ≥ 0, since s₂ ≤ (35/48)L^{−1/2} and the dilation preserves the half-line. ✔
- B′ is proved and implies B. Under the contract's §4 clause, the suppression conclusion therefore extends to the whole scalar exterior. It does not extend to [L, 2L] or to the walk.

**Recorded contrast:** a profile-dependent Θ(1) mass at ℓ₁ against O(L^{−N}) for every N at ℓ₂.

## 5. Lattice sampling and polarization (admission, §2)

**Polarization**
- U(0) = I, so ∂_kU(0) is anti-Hermitian and V(t) is Hermitian.
- The gap is 16t − 4 ≥ 1 on [5/16, 7/16].
- So the eigenprojection, and the parallel-transported u₊, are smooth with bounded t-derivatives on the profile range. ✔

**Derivatives**
- dᵐ/dxᵐ of t_L is O(L^{−m}), and ℓ_j ≤ L.
- By Leibniz, the M-th derivative of the interpolant is C_{M,f}ℓ_j^{−M}N_{L,f}^{−1}. ✔

**Differences**
- Forward differences satisfy Δ^M g(x) = ∫_{[0,1]^M} g^{(M)}(x + Σt_i) dt.
- The support has O(ℓ_j + M) sites.
- With N_{L,f} ∼ ℓ_j^{1/2}‖f‖ from the Riemann sum, ‖Δ^Mψ‖ = O_{M,f}(ℓ_j^{−M}). ✔

**Fourier tail**
- Under the e^{−ikx} reconstruction, Δ ↔ (e^{−ik} − 1).
- On the Brillouin zone, |e^{−ik} − 1| = 2|sin(k/2)| ≥ 2|k|/π.
- So ∫_{ℓ_j|k|>K}‖ψ̂‖² ≤ (πℓ_j/2K)^{2M}‖Δ^Mψ‖² ≤ C_{M,f}(1+K)^{−2M} for K ≥ 1, uniformly in large L. ✔
- The scalar Sobolev tail bound follows the same way. ✔

## 6. PASS criteria and scope

- The PASS criteria are met. A is proved with an existence class and, more strongly, for every profile. B is proved with an explicit rate for every profile. B′ is proved and recorded separately.
- NOVELTY = OPEN is correctly kept. The scalar PASS justifies only *proposing* the discrete phase. The report correctly states that p_L(f) and (C3) are undecided.
- The scope list for the exact walk is incomplete; see R1.

---

## Mandatory repairs (editorial; no re-review needed)

**R1 — Scope.** The open-items list must include every discrete-phase obligation in the contract's §4:
- preparation-to-layer matching of the local linear-velocity and cubic model, up to m_L;
- transport to [L, 2L];
- **control of other channels**, including the incoming IR branch and the k = π/2 Floquet degeneracy and possible species doubling flagged in the three-step transfer report §5;
- **momentum tails under the walk dynamics**;
- predeclaring n_L after estimating arrival time and its spread.

It must also state that the stationary 𝒯_L remains open and is not used.

**R2 — Lattice paragraph.** State that this paragraph verifies admission of the initial state only. It does not control the tails' propagation under U_L.

**R3 — Infimum sentence.** Replace "window masses of the limiting profiles" with: "the L → ∞ limits μ(f_n) → 0, so inf over admissible f of lim_L M_{L,1}(f) = 0, the infimum is not attained, and no f-uniform lower bound exists."

**R4 — Generator identification.** Add the Nelson-core sentence from §2 of this audit, and optionally the one-line regularization justifying the Airy convolution formula.

## Non-mandatory observations

- B′ also holds, without a rate, for every L² datum supported in (−∞, 0], by strong continuity of s ↦ e^{isq³}. Rates are what require H^{3N}.
- Upon applying R1–R4, the evidence label may move from PRELIMINARY to "independently reviewed (one round)". This covers the scalar stage only. κ, γ and the local-model derivation remain outside this audit.

This review round is closed.
