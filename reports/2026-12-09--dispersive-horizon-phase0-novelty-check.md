# Phase 0 — focused novelty check: cubic → quintic shift of the operational boundary

Date: 2026-12-09. Branch `research/dispersive-horizon-channels`, base `e7a0dd1`.
Requested by the user («adelante 3 de la fase 0»), following
`state/ROADMAP_2026-12-03.md` §0. Tools: alphaXiv (`discover_papers`,
`answer_pdf_queries`, full arXiv text); `~/herramientas` at `4a4fcca` (not used
for sending anything). No external review, no computation. Written by a Claude
model; deductions are marked as such. NOVELTY stays `OPEN`.

## Question (from the roadmap)

Is there already a result that changes the dispersive order of an exact dynamics
while keeping its relativistic limit, and proves that an operational boundary
moves, with a readout lower bound and transfer control?

Abandonment criterion (roadmap §0): if an existing theorem covers the exact
comparison and the transfer by direct application, record
`NOVELTY_INSUFFICIENT`.

## Sources read in the original

| Source | Read (page, equation) | Relevance |
| --- | --- | --- |
| Coutant, Parentani, Finazzi, «Black hole radiation with short distance dispersion, an analytical S-matrix approach», arXiv:1108.1821v3 (PRD 85, 024021) | **p. 7, Eq. (16)–(17):** v = −1 + κx, linear region −D_lin^L ≲ κx ≲ D_lin^R. **p. 24, Eq. (91):** validity requires Δ_p = (Λ/κ)(D_lin)^{3/2} ≫ 1; the threshold D_lin «should scale as (κ/Λ)^{2/3}», confirmed numerically (p. 25, Fig. 5). **p. 25, Eq. (93):** relative spectral deviation O(P(ω/κ)/Δ_p^L). **p. 26, Eq. (94)–(95):** general superluminal F = p + p^{2n+1}/Λ^{2n}, mode phase p^{2n+1}/((2n+1)Λ^{2n}κ). **p. 27, Eq. (97)–(98):** deviations governed by Δ_{p,n} = (Λ/κ)(D_lin^L)^{(2n+1)/(2n)}, error O(κ/(Λ D_lin^{(2n+1)/2n})). Method: WKB plus saddle point, with error terms tracked but not as a theorem for the full problem. | **Main prior art.** Gives the dependence of the dispersive near-horizon scale on the order r = 2n+1 of the leading dispersive term, for any n, in a continuum model. |
| Coutant, Parentani, «Hawking radiation with dispersion: the broadened horizon paradigm», arXiv:1402.2514v2 (PRD 90, 121501) | **p. 2, Eq. (6)–(7):** quartic case, d_br = (2κ)^{−1/3}Λ^{−2/3}, ω-independent. **p. 3, Eq. (11a):** corrections negligible for \|x\| ≫ d_br. **p. 5:** spectrum recovered when d_br ≪ x_lin; background details below d_br are washed out. Analytic plus numerical, not rigorous. | Names the scale («broadened horizon») for r = 3. |
| Del Porro, Liberati, Schneider, arXiv:2604.24861v1 | **p. 3, Eq. (11)–(14):** even, convex, polynomially bounded F. **p. 6–7, Eq. (38)–(40):** effective-horizon shift with exponent γ = (n−1)/n. **p. 21, Eq. (131)–(133):** first correction O(Ω²/Λ²) to T_eff. Analytic (WKB, low-Ω, adiabatic), no error bounds. | Same physics, quartic leading case; no cancellation of the leading term. |
| Maeda, Suzuki, «Continuous limits of linear and nonlinear quantum walks», arXiv:1902.02017v2 | **p. 6, Thm 1.14:** for position-dependent coins, ‖walk − Dirac‖_{H^s} ≲_{T,L} δ uniformly for mδ ≤ T, **fixed T**. **p. 7, Remark 1.16:** they know of no earlier rigorous estimate beyond one step (Arrighi–Nesme–Forets). | Rigorous transfer for DTQW, but on fixed macroscopic time, first order, no horizon, no growing time, no breakdown scale. |
| Erkul, Leonhardt, «Dispersion in Analogue Gravity», arXiv:2510.02542v2 | Review essay, pp. 1–8: no theorem, no order-dependent scale. | Not relevant beyond orientation. |

Earlier verified sources (same line, `investigaciones/2026-11-26-dispersive-horizon-prior-art/comprobacion.md`)
are not repeated: Corley–Jacobson lattice black holes (hep-th/9709166), Maertens
et al. (2204.06583), Richard–Suzuki–Tiedra (1801.02779), Tiedra de Aldecoa
(1912.04960), Fedotov–Klopp (1810.04918), Geronimo (0905.1684), Belgiorno et al.
(Universe 10, 412).

## Searches with no matching result

alphaXiv `discover_papers`, three queries on 2026-12-09: (i) broadened horizon
versus order of dispersion; (ii) rigorous continuum limits of DTQW with error
bounds over long times; (iii) engineered cancellation of the leading
dispersive term at an analogue horizon; plus (iv) DTQW/QCA horizon with rigorous
or engineered dispersion. No paper found that cancels the cubic term of an exact
lattice dynamics at a horizon, nor one with a rigorous readout bound at a
growing time L log L. A search that finds nothing does not prove absence.

## Deductions (Claude, not from the sources)

1. **The scaling law is prior art.** CPF Eq. (95) with px ~ 1 and
   p^{2n+1}/(Λ^{2n}κ) ~ 1 gives x ~ κ^{−1/r}Λ^{−(r−1)/r}, r = 2n+1 (for n = 1
   this is d_br up to 2^{1/3}). The roadmap's balance L c_r/ℓ^r ~ 1, with
   L = 1/κ and c_r ↔ Λ^{−(r−1)}, gives the same ℓ_crit ~ (c_r/κ)^{1/r}. So «the
   boundary is set by the first nonvanishing dispersive order, at
   (b_r/κ)^{1/r}» is already in the continuum literature (2012), as a scaling
   law with approximate error control. It must not be claimed as new. The
   roadmap already forbade claiming the 1/r power (§0); this check finds the
   explicit source.
2. **What CPF do not do.** Their observable is the stationary Hawking spectrum,
   not a wave-packet readout; their breakdown parameter is the size of the
   linear region D_lin at fixed Λ/κ, not the packet width; their dynamics is a
   continuum PDE with a prescribed F; the leading term is the one kept, never
   cancelled; error control is WKB/saddle-point, not a theorem for the full
   evolution.
3. **No covering theorem found.** No source gives the exact comparison plus
   transfer for a discrete unitary walk at times ~ L log L. So the abandonment
   criterion `NOVELTY_INSUFFICIENT` is **not** met.
4. **Residual novelty, narrow.** At most: (a) a rigorous transfer for an exact
   QCA up to growing times with an operational lower bound (the A/B, P0/P2 line
   already does this at r = 3); (b) an explicit exact walk V₀ with the same
   first-order (relativistic) limit as U but r = 5, and a proof that the
   operational boundary moves accordingly. (b) is a rigorous discrete instance
   of a scaling CPF predict; its physical content is not new, its mathematical
   content may be.

## Verdict

`NOVELTY = OPEN`, residual = rigorous discrete transfer (deduction 4), physical
scaling = prior art (CPF 2012, Eq. (97)). Not `NOVELTY_INSUFFICIENT`.

Consequence for the user's question («the scale where relativity fails and
quantum mechanics does not»): within this testbed, the answer at the level of
scaling is already known — ℓ_crit ~ (b_r/κ)^{1/r}, set by the first
nonvanishing dispersive order, and therefore tunable by the microscopic rule.
What this line can add is proof, not a new law.

## Pending `[UNVERIFIED]`

- Finazzi–Parentani 1012.1556 and 1202.6015 (two regimes, broadened horizon),
  Unruh–Schützhold gr-qc/0408009, Schützhold–Unruh 1308.2159: cited by the
  sources above, not read here.
- The precise definition of Δ_n(x) in CPF Eq. (96) was not read; deduction 1
  uses Eq. (95) only.
