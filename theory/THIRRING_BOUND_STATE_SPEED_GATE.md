# Thirring bound-state speed gate: species universality of c_IR

Drafted 2026-12-10 by Claude Code (Claude Opus 5.5).
Branch `research/thirring-isolated-spectator`.

- **Status:** OPEN / NOT EXECUTED. Drafted at the user's request («b»,
  2026-12-10), after the source check
  `investigaciones/2026-12-10-jacobson-liv-observational/comprobacion.md`
  (`eee364a`). Frozen 2026-12-10 by the user («autorizo congelacion»).
  Execution, verifier implementation, external transmission, review and
  promotion require separate authorization.
- **Scope of reopening.** Branch-local; this contract only. The repository
  pause remains in force otherwise.
- **Budget:** one contract. A balance is mandatory on closure. No further
  contract follows automatically.

## 1. Known (read this session, with source)

- **Naturalness problem** (`astro-ph/0505267v2`, p. 11, Sec. 3.4, read
  this session). If Lorentz violation exists in the UV, it feeds into the
  low-dimension operators unless a symmetry protects them. A symmetry
  between particle types plus rotations would give one common c. The review
  says this mechanism "does not work in nature". O(E²/M²) corrections are
  weakly bounded (p. 32, Eq. (25)).
- **The interaction does not change the one-particle dispersion.**
  1711.03920v1, p. 2, Eq. (2) (read this session): U₂ = W₂ V₂(χ) with
  V₂(χ) = e^{iχ δ_{y,0}(1−δ_{α₁,α₂})}, an on-site, number-preserving phase
  that acts only when both particles sit on the same site in different
  components. So the one-particle sector evolves by W alone (author
  inference from that definition). In this model a second species with a
  possibly different `c_IR` can only be a composite.
- **The composite exists.** 1804.08508v1, Sec. 5.2, p. 10 (read this
  session): for each (χ, p), e^{iχ} ∉ {±1}, U₂(p) has exactly one eigenvector
  in the point spectrum, given by T₊ = 0 or T₋ = 0 at complex k with
  k_I < 0. So there is one bound band over the half total momentum p.
- **The P² coefficient at χ = π/2 is already derived**
  (`reports/2026-11-09--thirring-two-particle-ir.md`, Secs. 3.2–3.3).
  - cos M_b = ν², M_b/μ → √2.
  - ω_b² = M_b² + c_b² P² + O(P⁴), with c_b² = M_b ν²/(√2 C₀ μ) and
    C₀ = sqrt((1+ν²)/2).
  - c_b² → 1, and c_b² − c_f² = −μ²/3 + O(μ⁴), where
    c_f² = ν asin(μ)/μ is the one-particle value.
  - Grok reviewed this, one sealed round. It found no false identity,
    series or limit and derived the series by hand
    (`reports/reviews/2026-11-09-thirring-two-particle-ir-grok/informe_grok.md`,
    lines 53, 71). The label and wording were repaired and not re-reviewed.
    Status PRELIMINARY, not promoted (`state/CURRENT_STATE.md`:319–335).
  - **Scope caveat** from that review (line 80): this takes P → 0 at fixed
    μ before μ → 0. "It is not the scaling function."
- **Velocity definitions** (`theory/THREE_VELOCITIES.md`:44–69). For
  massive bands c_H and c_{ω²} differ at fixed m. Here c² means c_{ω²}²,
  the P² coefficient of ω², for both species. No other velocity is
  identified with it.

## 2. Question

With χ fixed and μ → 0, momenta scaled as P = μQ:

- **(S1, scaling function at χ = π/2.)** Does
  ω_b(μQ)/μ → sqrt(m̂_b² + Q²) uniformly on compact Q sets, with
  m̂_b = √2? That is: is the composite a relativistic particle with the
  same c as its constituents over the whole low-energy window, not only
  at its P² coefficient?
- **(S2, other couplings.)** At z = (3−4i)/5, the coupling of
  `theory/THIRRING_GENERIC_CHI_FLAVOUR_GATE.md`: does the bound band stay
  at the low-energy scale (M_b/μ → m̂_b(χ) ∈ (0, 2))? If so, does
  c_b² → 1, and what is the coefficient s(χ) in
  c_b² − c_f² = s(χ) μ² + O(μ⁴)?

**What each outcome would mean, and only that.**

- **Universal.** In this exactly solvable two-particle sector, the
  composite and its constituents share c_IR at leading order. Their speeds
  differ only at O(μ²), which in Planck units is the weakly constrained
  O(E²/M²) class.
- **Split.** A limit c_b ≠ c_f, or a non-relativistic scaling function,
  would be a concrete QCA instance of the naturalness problem: one local
  rule giving species-dependent c_IR at low energy.

Neither outcome says anything about many-body sectors, other models,
d > 1, or nature.

## 3. Abandonment

- **Hypothesis under test:** "one Thirring QCA rule keeps a single c_IR
  for constituent and composite at leading order".
- **It is refuted at a declared χ** by a proved O(1) difference
  (lim c_b² ≠ 1) or a proved non-relativistic limit in S1. That outcome is
  recorded as `COUNTEREXAMPLE_VERIFIED`, a first-class result.
- **No composite species at a χ.** If the bound band leaves the
  low-energy scale (m̂_b = 0, m̂_b ≥ 2, or M_b/μ unbounded), there is no
  composite species at that χ. This is recorded, not repaired.
- **Missing estimates.** If the uniformity in S1 cannot be proved, or the
  branch equation at general z has no tractable exact form, the verdict
  is `OPEN_AFTER_BAND_ANALYSIS`. Missing estimates leave the question
  OPEN; they do not close it.

## 4. Instance (declared)

- **Rule.** U = F J, ν = sqrt(1 − μ²), the same convention as the
  flavour-packet contract; fermionic two-particle sector.
- **Couplings.** z = −i (χ = π/2) for S1 and S2. z = (3−4i)/5 for S2.
  These are the only two.
- **Band.** The unique point-spectrum branch of 1804.08508, Sec. 5.2,
  continued from p = 0. At χ = π/2 this is the branch at k_R = π of the
  two-particle IR report, Sec. 3.2. The sign of χ fixes which threshold
  carries it (report, Sec. 3.3).

## 5. Tasks

- **T0 (prior art).** Read 1804.08508 Sec. 5.2 and 1711.03920 for any
  stated bound-band dispersion or effective mass. Check whether the
  composite's speed is already discussed there or in their citing papers.
  Record this in the report.
- **T1 (S1, written).** Derive ω_b(p) on a neighbourhood of p = 0 that
  scales as μ, from Re X = Im X (report, Sec. 3.2), and prove the uniform
  scaling limit or give the obstruction.
- **T2 (S2, written).** Write the branch equation T_± = 0 at z = (3−4i)/5.
  Obtain M_b(μ), c_b²(μ) and their limits, or state why not.
- **T3 (exact checks).** A new verifier committed before its run. It
  certifies:
  - the closed forms at the declared couplings;
  - the limits and series coefficients, as exact algebraic or series
    identities in μ;
  - pointwise lattice eigenvector checks at two rational μ for z = (3−4i)/5;
  - c_f² from cos ω = ν cos k.

  Floating point is allowed only as labelled illustration. The existing
  two-particle IR verifier is reused read-only, with its SHA256 recorded.

## 6. Verdicts

- **S1:**
  - `COMPOSITE_RELATIVISTIC_AT_LEADING_ORDER`;
  - `COUNTEREXAMPLE_VERIFIED` (non-relativistic or split limit);
  - `OPEN_AFTER_BAND_ANALYSIS`.
- **S2, per coupling:**
  - `SPEED_UNIVERSAL_AT_LEADING_ORDER`, with s(χ) recorded;
  - `COUNTEREXAMPLE_VERIFIED`;
  - `NO_LOW_ENERGY_COMPOSITE`;
  - `OPEN_AFTER_BAND_ANALYSIS`.
- **Line, on closure:**
  - `SPECIES_UNIVERSAL_IN_DECLARED_SECTOR`;
  - `SPECIES_SPLIT_IN_DECLARED_SECTOR`;
  - `OPEN`.

## 7. Not claimed (in any case)

- Many-body or finite-density sectors, where Bethe-ansatz failure is
  noted in 1711.03920; radiative corrections in any EFT sense; d > 1;
  other models or couplings.
- That the continuum limit is the massive Thirring QFT.
- Any astrophysical bound or comparison. The Planck-unit reading in
  Sec. 2 is interpretive.
- Coexistence, F, universality. All remain OPEN.
- Novelty: OPEN. The bound states are from 1711.03920 and 1804.08508. The
  naturalness problem and lattice-induced dispersion are prior art.

## 8. Method and admission

- Exact algebra only in certified quantities. Verifier committed before
  its single recorded run; failed runs retained.
- Reviewed verifiers reused read-only with SHA256 checks.
- Written steps are listed in the report as not machine-checked.

## 9. Review planned

- One sealed cross-family review after execution; reviewer to be chosen
  by the user. Verify generation first. External transmission requires
  separate authorization.
