# Jacobson–Liberati–Mattingly and the observational line — source check

2026-12-10. Requested by the user («ve por la vía 2, para la línea
observacional»), after asking how the repository relates to Ted Jacobson's
work. Branch `research/thirring-isolated-spectator`. Read in the original
arXiv text through the alphaXiv page-text tool in this session (raw page
text, not the tool's generated summary). This file records literature, not
a comparison: no translation of these bounds to any repository rule is made
here. That needs a successor charter.

Earlier verified bounds for the same line, not repeated here:
`investigaciones/2026-11-09-lorentz-violation-bounds/comprobacion.md`
(LHAASO 2402.06009, Fermi-LAT 1305.3463, Kostelecký–Mewes 1301.5367; all
time-of-flight or birefringence of photons).

## Verified in the original

Source: T. Jacobson, S. Liberati, D. Mattingly, "Lorentz violation at high
energy: concepts, phenomena and astrophysical constraints",
arXiv:astro-ph/0505267v2 (11 Jun 2005).

| Item | Page | What it says |
| --- | --- | --- |
| Parametrization | p. 6, Eqs. (1)–(2); p. 7, Eq. (3) | E² = p² + m² + Δ(p), Δ = Σ η̃_n pⁿ, rotation invariance and analyticity at p = 0 assumed; preferred frame taken as CMB rest frame. η̃_1 = η_1 μ²/M, η̃_2 = η_2 μ/M, η̃_3 = η_3/M, η̃_4 = η_4/M², M = 10¹⁹ GeV. η_n allowed to depend on particle type. |
| Species dependence | p. 9 | No a priori reason for equal LV parameters across species; EFT at first order requires helicity dependence. |
| Dimension-5 operators | p. 10, Eq. (6) | Myers–Pospelov: three rotation- and gauge-invariant dim-5 QED operators (ξ photon, ζ_1, ζ_2 fermion), all CPT-violating; CPT would forbid them. |
| Naturalness | p. 11, Sec. 3.4; p. 12 | With 1/M^{n−2} suppression of n > 4 operators, LV "would feed down to the lower dimension operators and be strong at low energies" unless a symmetry protects them (refs. Collins–Perez–Sudarsky–Urrutia–Vucetich gr-qc/0403053, among others). Euclidean hypercubic symmetry protects dim ≤ 4 rotation invariance; a Minkowski lattice cannot mimic this for boosts. A symmetry between particle types plus rotations would make c equal for all fields; "this mechanism does not work in nature". SUSY is the best prospect discussed. If no protecting mechanism exists, the Eq. (3) parametrization is misleading and current limits "do not significantly constrain the fundamental theory" (p. 12). |
| O(E/M) QED bounds | p. 21, Fig. 1 and text | Assuming EFT: \|ξ\| ≲ 10⁻⁴ (birefringence), \|η_±\| ≲ 10⁻¹ (photon decay); a narrower synchrotron–Čerenkov region applies to one of the pairs (η_±, ξ). |
| Photon decay | pp. 24–25, Sec. 5.4 | 50 TeV Crab photons: \|η_±\| < 6√3 m²M/k_th³ ≈ 0.2 for \|ξ\| < 10⁻⁴. |
| Synchrotron | p. 26, Eq. (23), Sec. 5.7; p. 36, Eq. (A.3) | Negative η gives a maximal electron group velocity below c and a maximal synchrotron frequency; Crab: at least one of ±η_± > −7×10⁻⁸. |
| Two-sided bound | p. 27, Sec. 5.8 | Combining constraints: \|η_±\| < 10⁻² for one of the two parameters. |
| Dim 3–4 | p. 29, Sec. 6.1 | n = 2 threshold constraint weak at multi-TeV; clock comparison gives η_1 ~ 10⁻¹² (μ = 1 GeV); photon birefringence bounds dim-4 coefficients at 10⁻³². |
| O(E²/M²) | pp. 31–33, Sec. 6.3 | η_4 p⁴/M² ≲ m² needs electron energies ~10¹⁷ eV for an order-unity bound on η_4 (Eq. (25)); proton or UHE-neutrino routes could reach η_4 ≲ 10⁻⁵ to 10⁻² under stated conditions. |
| Analogue / discreteness refs. | p. 9 fn. 4; refs. [50], [51] | Dowker–Henson–Sorkin (gr-qc/0311055) and Livine–Oriti (gr-qc/0405085) on discreteness compatible with Lorentz symmetry. Not read. |

The numbers are from 2005. Later bounds (for example LHAASO, already in the
2026-11-09 file) supersede some of them; this file does not update them.

## Located, not verified

- Jacobson, Liberati, Mattingly, Nature 424, 1019 (2003),
  astro-ph/0212190; PRD 67, 124011 (2003), hep-ph/0209264. Cited in the
  review; not read. `[UNVERIFIED]`
- Collins et al., PRL 93, 191301 (2004), gr-qc/0403053 (the fine-tuning
  argument). Cited in the review; not read. `[UNVERIFIED]`
- Corley–Jacobson, hep-th/9709166: verified for the dispersive-horizon
  line (`.worktrees/dispersive-horizon/investigaciones/2026-11-26-dispersive-horizon-prior-art/comprobacion.md`);
  not re-read here.

## Relevance to the repository (not a result)

- **Order of the leading correction.** A rule whose one-particle
  dispersion depends on momentum only through cos k (as the 1D Dirac QCA,
  cos ω = ν cos k) has Δ even in k, so no p¹ or p³ term (author parity
  remark, not certified). Its leading LV term is O(p⁴), the weakly
  constrained n = 4 class of Sec. 6.3. The 2026-11-09 file records that
  some repository 3D rows have order-1 (β) direction-dependent corrections;
  those fall in the n = 3 class, but the review assumes rotation
  invariance, so its bounds do not transfer directly.
- **Naturalness is the conceptual contact point.** The review's
  candidate protecting symmetry — rotations plus a symmetry between
  particle types — is close to the repository's `c_IR` species-universality
  question. Whether a single QCA rule with interactions keeps one `c_IR`
  for all species, or generates species-dependent dim-4 terms, is not
  addressed by any repository result. `OPEN`.
- **EFT premise.** Every bound above assumes EFT. Whether a given QCA's
  low-energy sector is described by the Myers–Pospelov EFT (helicity
  relations, CPT) has to be derived, not assumed.
- Novelty: lattice-induced modified dispersion and its astrophysical
  bounds are prior art. `NOVELTY = OPEN` for any repository use.
