# Scripts

## Small fixed Gaussian profile algebra (2026-10-31)

`verify_small_gaussian_profile_algebra.py` accompanies the preregistered
[small Gaussian gate](../theory/H1_SMALL_GAUSSIAN_PROFILE_GATE.md) and its
[execution](../reports/2026-10-31--h1-small-gaussian-profile.md). It runs
21 exact SymPy 1.14.0 checks: Gaussian Fourier moments, resource L1
normalization, channel parity, one abstract noncommuting three-step
quadratic expansion with the single-coin contribution, positive Hessian
factorization, geometric moments and power bookkeeping. This is not a
lattice simulation or finite-N signal scan. The analytic kernel estimate,
general-N remainder and signal survival remain report proofs pending review;
the checks do not certify them. The corrected contract is pinned by SHA256.

```sh
/home/adnac/venvs/torch-gpu/bin/python -B scripts/verify_small_gaussian_profile_algebra.py
```

No scientific script was present at the initial freeze (`44ad178`).

## IR projection leakage algebra (2026-09-22)

`verify_ir_projection_leakage.py` checks exact algebra for the
[projection and conditioning derivation](../reports/2026-09-22--ir-projection-leakage-and-conditioning.md):
rank-two trace norm, conditioning correction, the four original encoders'
boundary coefficients, radial Fourier constants and the sharp-cutoff kernel.
Run `python3 -B scripts/verify_ir_projection_leakage.py` (SymPy 1.14.0).
Fourier/Poisson error estimates remain written, independently unreviewed
arguments; the script does not certify the asymptotics of the PP observable.

## Exact standard Weyl/Dirac battery

`verify_weyl_dirac_gate.py` implements the
[pre-execution contract](../reports/2026-09-14--weyl-dirac-gate-contract.md).
It checks seven standard symbols and their Dirac couplings using exact
SymPy arithmetic, with no scans or fitted tolerances.

Requirements: Python 3.12 and `sympy==1.14.0` (see `requirements.txt`).
Run from the repository root:

```sh
python3 scripts/verify_weyl_dirac_gate.py
python3 scripts/verify_weyl_dirac_gate.py --output reports/2026-09-14--weyl-dirac-verification.md
```

The first command prints the record. The second writes it only after all
checks pass; a failed check exits nonzero and does not replace any earlier
record. Check hashes before treating an existing record as current.

The retained script is the provenance for the generated comparison table.
Interval inequalities and continuum scaling are derived separately in the
[analytic report](../reports/2026-09-14--weyl-dirac-exact-gate.md).
Neither artifact changes the canonical project state automatically.

## Initial scope (historical)

The initial freeze required the first code to implement only the standard
Weyl/Dirac battery. That gate is now PASS for its declared cases.

Its tasks were:

- exact causal-body geometry from a declared neighbor set;
- support function / inradius calculation;
- symbolic or high-precision verification of Bloch eigenphases;
- low-`k` expansion with branch conventions made explicit;
- comparison table for `r_in`, Hamiltonian spatial coefficient, and `ω^2` coefficient.

## Directional causal saturation (2026-09-16)

`verify_directional_saturation.py` is the traced evidence for the
[directional saturation report](../reports/2026-09-16--directional-causal-saturation.md),
covering the two 3D walks of CJWW `sources/2408.02108v1.pdf`, Eqs. (5.12) and (5.15).
It is a verification of a chartered report, not a new gate calculation, and it
changes no canonical state.

Requirements: Python 3.12, `sympy==1.14.0` and `numpy==1.26.4`; numpy is
imported at module level (see `requirements.txt`). Run from the repository root:

```sh
python3 scripts/verify_directional_saturation.py
```

Fourteen of the fifteen checks are exact. The one numerical check — whether the
group-velocity sets fill the tricylinder and the ball — is tagged
`SUPPORTED (numerical)` in its own output and must not be cited as ESTABLISHED.
The script fails closed: any exception counts as a failed check and the exit
status is nonzero.

It also carries the four checks of the `LDP_RADIAL_INTERPRETATION` gate
([contract](../theory/OPERATIONAL_INVISIBILITY_GATE.md)): CJWW Eq. (5.21) at
their stated maximizer, its two slopes `1` and `sqrt(3)`, the three regimes of
the dual transform with their quoted control value, and the declared limitation
that the radial rate function is coarse on the axes. Nineteen checks in total.

Two refinements of the printed source were found while writing it and are
recorded in the report: the trace of the literal product (5.12) is
`ccc + sss`, not the `ccc - sss` printed in (5.13) (the two differ by `p -> -p`);
and for (5.15) the equality set of `|grad omega| = 1` is the full axial lines
through the conical points, not only the tips.

## Narrow-band signalling gate certificate (2026-09-17)

`verify_narrow_band_gate.py` is the exact certificate for the
[narrow-band signalling gate report](../reports/2026-09-17--narrow-band-signaling-gate.md),
which executes the contract
[`NARROW_BAND_SIGNALING_GATE.md`](../theory/NARROW_BAND_SIGNALING_GATE.md)
(preregistered at `817050d`). It was frozen at `778a44a` with its
[independent review](../reports/2026-09-17--narrow-band-signaling-gate-independent-review.md);
see `state/CURRENT_STATE.md` Sec. 8.16. The verdict is
`NO_IR_CONTROLLED_SIGNALING_WITHIN_FROZEN_CLASS`.

It covers steps 0-2 of the contract only: class, chart, pre-choice IR control
and the Sec. 7 encoded-difference test. That test triggers the stop rule, so
no Bob state and no `D_B` is constructed. It reuses the frozen symbol `walk2()`
and the Laurent equality test from `verify_directional_saturation.py`
read-only, and does not modify that reviewed file.

Requirements: Python 3.12, `sympy==1.14.0` and `numpy==1.26.4`, both pinned
in `requirements.txt`. The certificate itself does not use numpy, but
`verify_directional_saturation.py` imports it at module level; without numpy
the import fails before any check runs. Run from the repository root:

```sh
python3 scripts/verify_narrow_band_gate.py
```

It runs 34 exact SymPy checks, with no floating point in any computed quantity,
no quadrature, no lattice truncation and no `Lambda` scan. It fails closed: any
failed check or exception exits nonzero. The count certifies only the
identities and limits marked [V] in the report. The analytic steps listed in
report Sec. 12 are not encoded as checks; the independent review verified them
by hand. These steps are the chart lemma, the flat-spectrum lemma and the
reduction to three dimensions, the two-sided bounds on `s`, the sign
conditions, the upper half of the squeeze, the `R_W` constants and the
`kappa(pi/4)` link.

## Scaled IR signalling gate certificate (2026-09-17)

`verify_scaled_ir_gate.py` is the exact certificate for the
[scaled IR signalling gate report](../reports/2026-09-17--scaled-ir-signaling-gate.md),
which executes the contract
[`SCALED_IR_SIGNALING_GATE.md`](../theory/SCALED_IR_SIGNALING_GATE.md)
(preregistered at `31b5797`). See `state/CURRENT_STATE.md` Sec. 8.17. The
verdict is `OPEN_AFTER_SCALED_IR_ANALYSIS / INDEPENDENTLY_REVIEWED`.

It checks identities supporting geometry, chart, operation algebra, the
ellipse-product polynomials, contour constants, Laurent-block norms and the
sixteen response functionals. It does **not** compute signals, certify
positivity, or encode the analytic steps for `J`, `T_N` or `D_B`. Those were
re-derived in the
[independent review](../reports/2026-09-17--scaled-ir-signaling-gate-independent-review.md).
It reuses `walk2()`, `is_zero`, `PAULI`, `PS` and `exact_blocks` read-only.

Requirements: Python 3.12, `sympy==1.14.0` and `numpy==1.26.4`, both pinned
in `requirements.txt`. The certificate itself does not use numpy, but
`verify_directional_saturation.py` imports it at module level. Run from the
repository root:

```sh
python3 -B scripts/verify_scaled_ir_gate.py
```

It runs 53 exact SymPy checks, with no floating point in any computed
quantity, no quadrature, no lattice truncation and no `N` scan. It fails
closed: any failed check or exception exits nonzero.

## Lower-bound / no-cancellation certificate (2026-09-17)

`verify_lower_bound_no_cancellation_gate.py` is the exact certificate for
the [cancellation-gate report](../reports/2026-09-17--lower-bound-no-cancellation-gate.md),
executing
[`LOWER_BOUND_NO_CANCELLATION_GATE.md`](../theory/LOWER_BOUND_NO_CANCELLATION_GATE.md)
(preregistered at `1717d5e`). See `state/CURRENT_STATE.md` Sec. 8.18. The
verdict is `OPEN_AFTER_CANCELLATION_ANALYSIS / INDEPENDENTLY_REVIEWED`.

It checks unique-path identities, facing-point geometry, the vanishing of
the profiles on the Euclidean spheres, and the Taylor orders of `c_N` and
`s_N`. It does **not** identify a leading amplitude, classify `A`, or
certify vanishing. Those are analytic and remain open. Run from the
repository root:

```sh
python3 -B scripts/verify_lower_bound_no_cancellation_gate.py
```

## Regional directional-asymptotics certificate (2026-09-17)

`verify_regional_directional_asymptotics_gate.py` is the exact certificate
for the
[regional-asymptotics report](../reports/2026-09-17--regional-directional-asymptotics-gate.md),
executing
[`REGIONAL_DIRECTIONAL_ASYMPTOTICS_GATE.md`](../theory/REGIONAL_DIRECTIONAL_ASYMPTOTICS_GATE.md)
(preregistered at `08613d0`). See `state/CURRENT_STATE.md` Sec. 8.19. The
verdict is `OPEN_AFTER_REGIONAL_SADDLE_ANALYSIS / INDEPENDENTLY_REVIEWED`.

It checks the holomorphic trace identity, facing-point algebra, the
`log 2` tilt bound above `J`, tilted mixing `sinh t`, profile Taylor
orders, and the one-dimensional layer critical point. It does **not**
certify `C`, `β`, or remainder control. Run from the repository root:

```sh
python3 -B scripts/verify_regional_directional_asymptotics_gate.py
```

## Regional Laplace-coefficient certificate (2026-09-17)

`verify_regional_laplace_coefficient_gate.py` is the exact certificate
for the
[Laplace-coefficient report](../reports/2026-09-17--regional-laplace-coefficient-gate.md),
executing
[`REGIONAL_LAPLACE_COEFFICIENT_GATE.md`](../theory/REGIONAL_LAPLACE_COEFFICIENT_GATE.md)
(preregistered at `6f520ad`, blob `18d1f65`). See
`state/CURRENT_STATE.md` Sec. 8.20. The verdict is
`PAULI_LEADING_COEFFICIENT_NONVANISHING / INDEPENDENTLY_REVIEWED`.

It checks hermiticity of `S(-i ξ)`, half-period Laurent symmetries,
triviality of plane characters, the closed forms of `P`, `C_*^2`,
`q_n`, `q_t`, the Weyl tail of `r`, the Laplace/Poisson identities of
the discrete layer, the prefactor `\mathcal K`, the algebraic power
count `β = 13/2`, and interval enclosures of the sixteen complete
coefficients `C_{M,M_B}(θ)` (uniform sign in `θ`). It does **not**
certify the analytic remainder lemmas (`N_*`, `C'`). `--diagnostics`
is `SUPPORTED` only and is never used for `β`, `C` or the terminal
state. Run from the repository root:

```sh
python3 -B scripts/verify_regional_laplace_coefficient_gate.py
```

## Current scope

Project status, the active line and any authorized next calculation are
recorded only in [`state/CURRENT_STATE.md`](../state/CURRENT_STATE.md), which
is branch-local on `research/b-infinity-post-s4-gate`. This file does not
restate them. The
[massless rigidity gate](../theory/MASSLESS_INRADIUS_RIGIDITY_GATE.md), which
this section previously named as the only next calculation, is historical: it
was completed by counterexample for the declared `s=4` class (see
[`PROJECT_INSTRUCTIONS.md`](../PROJECT_INSTRUCTIONS.md) Sec. 7).

Rules for any new scientific script:

- Freeze its contract before adding scientific code.
- Preserve completed verifiers and their evidence records.
- Do not change the bytes of an independently reviewed verifier without a new
  review of that file.
- No broad scans, anisotropic detours or new substrate classes.
- Every retained scientific result must have permanent, traced generating
  code; no ephemeral scripts may supply evidence.

## Exploratory IR spectral attribution (2026-09-22)

`ir_precision_N24.py` preserves the original fixed-N record. `ir_cancellation.py`
accepts N (default 24) and optional `--direct --scripts-dir scripts`.
The optional check imports the existing exact blocks and evolves the compact
perturbation in a nonperiodic box. No frozen verifier is modified.
See the [audit and reproduction commands](../reports/2026-09-22--ir-spectral-attribution-audit.md).
These are empirical finite-N diagnostics, not certificates or asymptotic gates.

## c across lattices gate (2026-11-01)

Repaired after the 2026-11-01 reviews: every tabulated value (step sets,
group indices, `r_in`, `c_0`, vertex counts, Gram matrices, `K`) is now
asserted by an exact `record`; 135/135 checks. A negative test that
alters one expected value in memory makes it exit 1. The Part 3 comment
now states the Duhamel identity with its unitary factor.

`verify_c_across_lattices_gate.py` certifies the
[`C_ACROSS_LATTICES`](../theory/C_ACROSS_LATTICES_GATE.md) contract,
preregistered at `30672ba`. Run from the repository root; fail-closed.

Part 1 (22 exact checks): for rows L5a, L5b, L6a, L6c–L6f it builds the
exact Bloch symbol of one complete update from the source equations,
checks unitarity on the unit torus, checks the source identities it uses
(ADMP Eq. (5) C1–C2, JDW printed inverses, the Mlodinow–Brun Clifford
relations for the chosen representation) and prints the composite step set
F with its lattice index. Two ADMP sign issues are certified as recorded
issues (Eq. (8) holds for `alpha=-arccos(sqrt5/3)`; the printed `S` orders
the `tau_i` backwards, `S^{-1}` restores Eq. (7) = Eq. (10)). Row L6b is
reported as not encoded, with its reason.

Part 2 (46 further checks, 68 total): massless node at `k=0` for L1, L2
(from the reviewed `published_symbol`/`fourier_support`, imported
read-only) and the seven new rows: `U(0)=I`, Hermitian linear generators,
no tilt, isotropic cone `{T_a,T_b}=2c_0^2 delta_ab`, exact `C_micro` facets
and vertices, `r_in`, `c_0`, and non-nilpotency of every vertex coefficient
(hence `C_infty^strict = C_micro`, `c_strict^iso = r_in`). Prints Ha/Hb/Hc
per row and asserts Hc where decided.

Part 3 (35 further checks, 103 total): massive rows L5b, L6c–L6f with
mass parameter `theta` (quasienergy gap at `k=0`). Uses the exact identity
`i dU U(0)^dag = X_par + (sin theta/theta) X_perp` for `U(0)=exp(-i theta Q)`
to obtain the linear term of `H = i log U` without a matrix-log series, and
`G=(U+U^dag)/2` for the `omega^2` curvature. It certifies, per row, the
scalar Gram matrix of the linear term (`c_H(n)`), and the exact
decomposition `Hess cos(omega)(0) = -c_0^2 cos(theta) I + sin(theta) K`
with `theta`-independent `K`; isotropy is printed, not assumed. Positive
control: reproduces the reviewed 1D Dirac block (`c_H = c_0 M cot M`,
`K=0`). ADMP's mass (inside `W`) is not encoded (OPEN).

What it does **not** certify: the step-set identifications are printed,
not asserted, except for L5a/L5b (`{±1}^3`); `V_grp^max` is not computed;
the ADMP massive row is not computed; signs of nonzero radicals use SymPy's exact
relational evaluation; the
reading of the source conventions (phase, product order, read-from-
neighbour routing) is a declared choice documented in the script header,
not a theorem. Not independently reviewed.

## Hexagonal ceiling gate (2026-11-01, in progress)

`verify_hex_ceiling_gate.py` certifies part of
[`HEX_CEILING`](../theory/HEX_CEILING_GATE.md), preregistered at `8c56ced`.
18 exact checks: the lattice-grid step of L0 (facet-normal frequencies on
a uniform grid), the T1 algebra symbolic in the pairwise overlaps
(isotropy iff equal overlaps, `c_0^2 = (3/2) l^2 (1-g)`, PSD iff
`g >= -1/2`, hence `c_0/r_in <= sqrt3/2`), an exactly certified walk
attaining `sqrt3/2`, and the ADMP overlaps `g = 1/3` reproducing
`c_0 = 1/2`. Reuses read-only helpers of `verify_c_across_lattices_gate.py`.

T2 minimal support (6 further checks, 24 total): layer structure along
the three facet normals, the layer equations forcing `A_0 = -I/2`, and a
lex Gröbner basis of the unitarity system containing a real quadratic of
discriminant `-1/12` (no real solution); positive control on the square
substrate (consistent system, solved by the known saturating walk).

Does **not** certify: the Bernstein step of L0 and the Bernstein-equality /
Julia step of T2 (prior art, applied in the report), the normal-form
reduction, the reduction of a general `n = 3` antipodal walk to product
form, or T2 beyond minimal support. Not independently reviewed.

`explore_hex_saturation_support.py` is **exploratory, not a certificate**:
it builds the same saturation system for a given support and runs a
grevlex Gröbner basis over `C`. Its docstring records the runs (minimal:
consistent over `C`, 0.5 s; 19-point ball: not finished in 900 s). It
supports no verdict.

## Hexagonal supremum gate, M1 (2026-11-03)

`verify_hex_supremum_gate.py` certifies Stage A and M1-B13 of
[`HEX_SUPREMUM`](../theory/HEX_SUPREMUM_GATE.md), preregistered at
`86573ca`. 12 exact checks: lattice-point counts of the closed hexagons
S7, S13, S19 (7, 13, 19); in S13 the facet-normal layers lie on the grid
`r_in/3` and the layers `+-2 delta` are singletons that together are the
inner ring; a second route (generic coefficients on all 13 points, exact
solve of the layer equations) forcing every inner-ring coefficient to 0;
the surviving `{0} U vert` similar to the T2 configuration; in S19 layer
sizes 3,4,5,4,3 with no intermediate singleton; and a read-only rerun of
`check_T2_minimal` of the reviewed `verify_hex_ceiling_gate.py` (4/4).
Does **not** certify: facet-line rigidity and the normal form (hex-ceiling
report Sec. 3, Steps 1-2), or that the T2 proof is lattice-free (report).
Nothing for S19 or larger supports. Reviewed 2026-11-03: Grok PASS,
Gemini PASS (verifier SHA-256 `ef4b0114…`).

`verify_hex_supremum_b19.py` certifies M1-B19 of the same gate (S19).
Exact: the linear reductions L1 (layer sums, 56 free real parameters),
L2 (first moments, lemma A3, 28) and L3 (off-diagonal first order, lemma
A4, 18), all consistent over `QQ(sqrt3)`; controls (the saturating square
walk satisfies L1-L3, the whole pipeline on the 3x3 square support keeps
it and all reduced equations vanish; unitarity_equations detects a
non-unitary perturbation); the reduced system (18 parameters, 730
quadratics) and an exact infeasibility certificate: rational multipliers
from `data/hex_s19_certificate.json`, Gram matrix of their combination
positive definite by exact elimination (19 positive pivots). About 11
minutes. Does **not** certify the analytic proofs of rigidity, A3, A4 or
the normal form (report). Not independently reviewed.

`explore_hex_s19_reduced.py` (least squares on the reduced system) and
`explore_hex_s19_certificate.py` (search for a positive-definite
combination; wrote `data/hex_s19_certificate.json`) are **exploratory,
not certificates**; runs recorded in `reports/2026-11-03--hex-supremum-b19.md`.

## Dispersion corrections gate (2026-11-02)

`verify_dispersion_corrections_gate.py` certifies
[`DISPERSION_CORRECTIONS_ACROSS_LATTICES`](../theory/DISPERSION_CORRECTIONS_ACROSS_LATTICES_GATE.md),
preregistered at `a7ff5b7`, for the
[execution report](../reports/2026-11-02--dispersion-corrections-across-lattices.md).
81 exact checks, about 11 minutes (79 at the reviewed version; two
added by the review repairs, see the report Sec. 5). Run it with an interpreter that has
`sympy==1.14.0` (here `/home/adnac/venvs/torch-gpu/bin/python -B`). It
imports the thirteen massless symbols read-only from
`verify_weyl_dirac_gate.py`, `verify_c_across_lattices_gate.py`,
`verify_directional_saturation.py`, `cert_Aa_s4_counterexample.py` and
`verify_l6b_triangular_row_gate.py`; those files are unchanged. Importing
them reruns the parent row constructors' own checks, which the script
requires to pass.

Certified per row: the exact Taylor coefficients of the node branch
through relative order `t^4` (`d <= 2`) or `t^2` (`d = 3`), `c_0` against
the parent table, the absence of a linear phase, the walk's symmetry group
by Laurent identities of power traces, the harmonic decomposition, and the
sign of `alpha_0` (for L3s4 symbolic in `a`, with the exact root in
`0 < a < 1`). Cross-checks: L1 exactly linear, L6b equal to L6a scaled by
2/3, 2, 4 and rotated 60°, hand closed forms for L2, L6e, L3, L5a, L5b, L4
and L6a, and the Newton-identity characteristic polynomial against the
full one on L5b.

Does **not** certify: `V_grp^max` (OPEN), the scale of validity in
`d >= 2` (OPEN), terms beyond the stated order, or any reading of the
hypotheses beyond the printed coefficients. The verdicts on Hd, He and Hf
are drawn in the report from the printed values; the script prints them
but asserts none. Not independently reviewed.

## Dispersion L3 row gate (2026-11-04)

`verify_dispersion_L3_row_gate.py` certifies
[`DISPERSION_L3_ROW`](../theory/DISPERSION_L3_ROW_GATE.md), preregistered at
`d3868fa`, for the [report](../reports/2026-11-04--dispersion-L3-row.md).
35 exact checks, about 10 s (`python3 -B`, sympy 1.14.0). It imports
read-only the helpers of `verify_dispersion_corrections_gate.py` and the
symbols of `verify_weyl_dirac_gate.py` (`published_symbol(3, ±1, ·)` and
transposes: cases A+, B+, A−, B−), `verify_directional_saturation.py`
(`walk1`, CJWW (5.12)) and `verify_c_across_lattices_gate.py`
(`row_L5a`); those files are unchanged. The comparison rows (CJWW (5.12),
L5a) are recomputed with the parent's own row setup.

Certified per case: unitarity, `det U = 1`, `tr U = 2(ccc + chi sss)`,
support `{±1}^3`, and the parent's per-row checks (no degree-0/1 terms in
`omega^2`, `c_0 = 1/sqrt3`, no linear phase). Prints the contract row verdict; hypothesis verdicts print «NOT CERTIFIED» if any check fails. Printed, not asserted: `beta`,
`alpha`, their cubic projections, `G_walk`, and the verdicts on HL3b–HL3e.

Does **not** certify: `V_grp^max`, the scale of validity, terms beyond
relative order `t^2`. Reviewed by gpt-6.1-sol (REPAIR_REQUIRED, repairs applied, not re-reviewed).

## PH refutation test on hexagon H25 (2026-11-04)

`verify_ph_refutation_hex_s25_gate.py` certifies
[`PH_REFUTATION_HEX_S25`](../theory/PH_REFUTATION_HEX_S25_GATE.md),
preregistered at `6eb50c1`, for the
[report](../reports/2026-11-04--ph-refutation-hex-s25.md). 14 exact checks,
about 30 s (`python3 -B`, sympy 1.14.0). Imports read-only
`verify_hex_supremum_gate.py`, `verify_hex_supremum_b19.py` and, through
them, `verify_hex_ceiling_gate.py`; those files are unchanged.

Certified: H25 (vertex `2 g1 + g2`) has 25 points, 6 vertices, no lattice
point inside an edge; layers on the grid `r_in/7`; the singleton
intermediate layers are exactly the 18 non-vertex, non-origin points (and
by a second, non-independent route, the exact layer-equation solve forces
them to 0); the same directly on H25′; the surviving support rotates onto
the T2 configuration, whose reviewed check is rerun (4/4); the M1-B19
square controls are rerun (5/5).

Does **not** certify: facet-line rigidity, lemma A1, the normal form, or
the lattice-freeness of the T2 proof (reports). No nonlinear solver.
Review: local cross-family review by Codex (OpenAI), not blind, PASS,
2026-11-05 (`debates/2026-11-05--ph-refutation-hex-s25-review-codex-local/`);
promotion pending. The sealed Astra attempt has no verdict.

`verify_hex_s25_review.py` (review-side supplement, author Codex, SHA-256
`010fa7fb…6ac09b7a`). 13 exact checks, pure integer arithmetic, no project
imports. Recomputes the H25 support (25 points, 6 vertices, exhaustive
enumeration of `[-3,3]^2` justified by `a^2+ab+b^2 <= 7`), the three layer
tables, the 18 singleton-forced points, the H25′ mirror orbit, and the
contract Sec. 2 list of smaller centred lattice hexagons contained in H25
(exactly S7, S13, S19), which the original verifier does not check.
Does **not** certify: facet-line rigidity, lemma A1, the T2 theorem or
its transport to H25. Not itself independently reviewed.

## Aligned hexagons, all m >= 4 (2026-11-05)

`verify_hex_trace_aligned_all_m.py` supports
[`HEX_TRACE_ALIGNED_ALL_M`](../theory/HEX_TRACE_ALIGNED_ALL_M_GATE.md),
preregistered at `689fd30`, for the
[report](../reports/2026-11-05--hex-trace-aligned-all-m.md). 21 exact checks,
about 2 s. Certified: general-m interpolant and residual factor (symbolic m);
slice `p = 2q` identities; slice image of invariant residuals (K-point
constraint, symbolic triangular tops; rank diagnostics m = 3..8 and the m = 3
control are consistency checks only); inequalities giving the explicit
bounded slice solution for all m >= 629, with exact instances m = 629, 630,
1000, a closed-form second route and a negative control.
Does **not** certify: the divisibility step of the general reduction, any
bound off the slice, or the all-m question (OPEN). D3a is closed-form moment
algebra, partly by construction; D2 is the independent Taylor test. Sealed
OpenAI review REPAIR_REQUIRED (documentary), repairs applied (C2c added);
re-review pending.

## Thirring co-moving packets (2026-11-14)

`verify_thirring_comoving_packet.py` supports
[`THIRRING_COMOVING_PACKET_GATE`](../theory/THIRRING_COMOVING_PACKET_GATE.md),
frozen at `dca5ebc`, for the
[report](../reports/2026-11-14--thirring-comoving-packet.md). Imports the
contract-2 and flavour-packet verifiers read-only. Certified: (+,+) and
(+,-) eigenfunctions at one co-moving algebraic pair; reused F1, F3/F4;
supports; rational velocity bounds and the T = 20L geometry; the limiting
gate V(r_co); Part A (Delta = cos chi, Yang-Baxter in R form, braid
relation for P V; matchgate determinants as a diagnostic). Does **not**
certify: the packet/scattering bridge in the co-moving geometry, the U^2
admission, the verdict, physical three-packet factorization.

## Thirring crossing matchgates, A5 (2026-11-14)

`verify_thirring_matchgate_a5.py` supports
[`THIRRING_MATCHGATE_A5_GATE`](../theory/THIRRING_MATCHGATE_A5_GATE.md),
frozen at `915e55f`, tasks T2-T3, for the
[report](../reports/2026-11-14--thirring-matchgate-a5.md). Imports the
co-moving verifier read-only. Certified: in an explicit Jordan-Wigner Fock
model, under the stated formalization of F, a crossing acts on the
position-ordered register as -P v on adjacent slots for generic v,
spectator-independent; three-packet sequences in both time orders; G(r) =
-P V(r) = G(A, B) with A, B in SU(2); Valiant's five matchgate identities;
P V(r) = exp(+i theta (XX+YY)/2), quadratic in JW fermions. Does **not**
certify: F, the adjacency argument, T4.

## Dispersive-horizon transfer matrix audit (2026-11-26)

`verify_dispersive_horizon_transfer_matrix.py` supports the
[audit](../reports/2026-11-26--dispersive-horizon-transfer-matrix-audit.md)
of the author derivation
[`2026-11-26--dispersive-horizon-three-step-transfer.md`](../reports/2026-11-26--dispersive-horizon-three-step-transfer.md)
(commit `8e5b540`). There is no gate charter for this line. 61 exact SymPy
1.14.0 checks, about 45 s.
Certified: the coin order read off the word of W; the 144 entries of the
report's blocks P, Q, R, H against an independent elimination of the raw
stage and closure equations, for general independent angles at x and x+1
(numerators reduced modulo c^2+s^2=1), with two negative controls; the
uniqueness determinant of that linear system; consistency of the auxiliary
b_6(x+1) with row 12 of M_{x+1}; a second route (iterate M with
site-dependent rational coins, apply U from its definition, U psi = z psi
exactly at 21 interior sites, stage vectors matched); det M_x =
cot beta_6(x)/cot beta_6(x+1), z-free; tr W/2 = A cos 3k + (1-A) cos k and
det W = 1; charpoly(M_hom) * (-z A^2) = the report's lambda-polynomial for
symbolic theta; at (z, lambda) = (i, -i) and t = 5/16, 3/8, 7/16, two
independent eigenvectors and algebraic multiplicity exactly 2; support
[-7, 5] with nonzero extreme amplitudes for one site-dependent coin
configuration; the denominators and the six velocity values.
Does **not** certify: the written bijection argument between recurrence
solutions and solutions of U psi = z psi (the script checks its local
ingredients and one exact witness); the analytic steps E'(pi/2) =
-f'(pi/2)/sin E and v = -1 + 2E'; the continuity/compactness argument for
omega_* and k_+(t); anything about channels, flux normalisation, band-edge
Jordan blocks or transmission (OPEN). Author-side audit by Claude; not a
cross-family review.

```sh
python3 -B scripts/verify_dispersive_horizon_transfer_matrix.py
```

`verify_dispersive_horizon_transfer_repairs.py` supports Amendment 1 of the
same audit, after the
[Astra review](../reports/2026-11-26--dispersive-horizon-transfer-matrix-astra-review.md).
It imports the reviewed verifier read-only, which runs its 61 checks first,
then adds 8 exact checks, about 50 s in total.
Certified:
- R1: T3 compares exactly 21 interior sites.
- R2: at t = 3/8 and z = 1, λ = 1 has algebraic multiplicity 4 and geometric
  multiplicity 2 (two explicit eigenvectors and a nonzero 10×10 minor of
  M − I).
- R3: at t = 5/16 and t = 7/16 the same point has multiplicity 2.

Does **not** certify: Astra's k³ coefficient; Astra's argument that the
(i, −i) root is semisimple on the whole profile interval; Astra's written
compactness step for ω*.

```sh
python3 -B scripts/verify_dispersive_horizon_transfer_repairs.py
```

`verify_dispersive_horizon_transfer_amendment2.py` supports Amendment 2 of the
same audit, after the
[Grok review of Amendment 1](../reports/2026-11-26--dispersive-horizon-amendment1-grok-review.md).
It imports the repairs verifier read-only, which itself imports the reviewed
one, so the 61 + 8 earlier checks run first. It then adds 39 exact checks,
about 55 s in total.
Certified:
- G1: at t = 3/8, (z, λ) = (−1, −1) has algebraic multiplicity 4 and geometric
  multiplicity 2.
- G2: at t = 5/16 and t = 7/16, (±1, ±1) has algebraic multiplicity 2 and
  geometric multiplicity 2 (semisimple).
- G3: at t = 3/8, E = k/2 + (35/64)k³ + O(k⁵).
- G4: the zero-velocity polynomial in u = cos²k. At t = 5/16 it is
  (u − 1) × a quadratic proportional to 2625w² + 5w − 16, with exactly one
  root in (0, 1) (Sturm count). At t = 3/8 it has a (u − 1)² factor and no
  root in (0, 1). At t = 7/16 the quotient by (u − 1) has no root in [0, 1];
  the polynomial itself always vanishes at u = 1, the nodes (wording
  repaired in Amendment 3).

Does **not** certify: the written equivalence of v₊ = 0 with the squared
equation; Ω″ ≠ 0 at the t = 5/16 band edge (non-semisimplicity there); the
3 + 1 Jordan partition at the horizon.

```sh
python3 -B scripts/verify_dispersive_horizon_transfer_amendment2.py
```

## Dispersive-horizon asymptotic channels (2026-11-26)

`verify_dispersive_horizon_channels.py` supports
[`DISPERSIVE_HORIZON_CHANNELS_GATE`](../theory/DISPERSIVE_HORIZON_CHANNELS_GATE.md),
frozen at `7a63529`. It imports the reviewed transfer-matrix verifier
read-only, which runs its 61 checks first, then adds 53 exact checks in about
135 s. It uses exact SymPy and exact rational interval arithmetic (Fractions,
integer square roots); no floating point enters any certified quantity.

Certified:
- **C1, flux form.** G_x = M_x^H D M_x − E_77 satisfies
  M_x^H G_{x+1} M_x = G_x for general angles on three sites and |z| = 1.
  - A second route, the operational cut flux taken from the word of U, is
    constant in x and equals Y^H G Y, sesquilinearly, on exact
    site-dependent solutions.
  - In a homogeneous medium, det G = −cot²θ.
- **C2, root structure.** The 1/λ̄ symmetry of P; P = zλ⁶Φ with Φ = −2h on
  the unit circle; Ω₊ + Ω₋ = −2k.
- **C3, thresholds.**
  - The elimination identity and the threshold polynomials.
  - The interior critical points, with exact radicals, certified rational
    enclosures, and the minimal polynomial of Re z_c*.
  - No critical values in the exterior.
  - z0 = (3+4i)/5 lies in I = (arg z_c*, π/2).
- **C4, classification at z0 in both media.**
  - Squarefreeness of P.
  - Propagating roots counted by Sturm in τ = tan(k/2): 4 per medium.
  - Exact group-velocity signs: 1 right-mover and 3 left-movers.
  - 8 evanescent roots, split 4 + 4.
  - The counts on the full line: 4 incoming and 4 outgoing.
- **C5, flux of each propagating Bloch eigenvector.**
  - It is nonzero, has the sign of its group velocity, and flux/(v|q₁|²)
    is enclosed around 1 to better than 1e-20.
  - The operator identity −iU^H U′ = Σ R_j^H σ_z R_j − I.

Does **not** certify (written arguments in the report):
- that the root counts are constant on all of I, which rests on the
  collision analysis;
- the exact equality flux = (dΩ/dk)|q₁|², which follows from the
  Hellmann–Feynman step;
- the evanescent pairing, which follows from det G ≠ 0 and C1;
- the λ = e^{−ik} bijection with the τ-line.

Nothing about transmission, Jost asymptotics or thresholds outside I.

```sh
python3 -B scripts/verify_dispersive_horizon_channels.py
```

`verify_dispersive_horizon_channels_amendment1.py` supports Amendment 1 of the
channels report, after the
[Astra review](../reports/2026-11-26--dispersive-horizon-channels-astra-review.md).
It imports the channels verifier read-only, so the 61 + 53 earlier checks run
first. It then adds 63 exact checks, about 38 min in total. Most of that time
goes to isolating the 24 complex roots of N = P(·, z0) P(·, z̄0), about 11 min
in the interior and 24 min in the exterior.

Certified:
- **H.** The SHA256 of both imported verifiers equals the reviewed values.
- **V, published values.**
  - The counts 4 / 1 / 3 / 8 at z0.
  - The exterior quotient ∝ 343u² − 1211u + 1012.
  - The primitive minimal polynomial of Re z_c* equals the printed quartic.
  - z_c* ∈ (9/10, 1) × (1/20, 1/8).
- **Z.** Printed rational enclosures of the four interior critical values. The
  critical set is closed under conjugation and negation, and the four
  enclosures are disjoint.
- **K, counts on the circle in the eight arcs.** The arcs are cut by
  {±z_c*, ±z̄_c*} and {±1, ±i}, and each is tested at one exact rational
  point, in both media. Each point is regular.
  - Interior near ω ≡ 0 (mod π): 6 propagating (2 right, 4 left).
  - Elsewhere, and in the exterior: 4 (1 right, 3 left).
  - The branch slopes at the collision points are nonzero.
- **E, every root of P(·, z0) in both media,** in isolating rational boxes:
  - 4 with |λ| < 1 and 4 with |λ| > 1, paired one-to-one by 1/λ̄;
  - 4 on the circle, matched with the Sturm roots;
  - v signs −, −, +, − in increasing k.
- **N, each propagating mode.**
  - The τ interval, the kernel row, and enclosures of F, 1/√|F| and the 12
    components of N = Y/√|F|.
  - N^H G N encloses sign(v), and F equals the reviewed C5 run.
- **G.** det G_x = −cot²β₆(x) on a varying rational profile at six sites.

Does **not** certify (written arguments):
- constancy of the counts inside each arc, which rests on the collision
  analysis of C3;
- the general-profile proof of det G_x = −cot²β₆(x) (Astra's written
  argument, spot-checked by G);
- the G-pairing values Y_μ^H G Y_{1/μ̄} ≠ 0, which follow from det G ≠ 0 and
  C1.

Nothing about transmission or Jost asymptotics.

```sh
python3 -B scripts/verify_dispersive_horizon_channels_amendment1.py
```

## Dispersive-horizon heuristic prediction (2026-11-27)

`verify_dispersive_horizon_heuristic_prediction.py` supports
[`DISPERSIVE_HORIZON_HEURISTIC_PREDICTION_GATE`](../theory/DISPERSIVE_HORIZON_HEURISTIC_PREDICTION_GATE.md)
(`35bf83f`, `POST_RESULTS_EXPLORATORY`).
- It was committed before any run (`8453304`). It was fixed after two
  failed runs, at `832f76e` (import harness) and `89f41ab` (π check).
- Run 3 (`face673`): 34/34 after 228 imported checks, exit 0, about 42 min.
- Line candidate: `HEURISTIC_WITHIN_TOLERANCE_AT_DECLARED_POINTS`.
- Report: `reports/2026-11-27--dispersive-horizon-heuristic-prediction.md`.
- `test_heuristic_prediction_harness.py` (`13d83a9`) is a harness test. It
  runs the post-import code on real X values, real calibration T_ret and
  synthetic values, and computes no transmission.
- It needs `fork`, so it does not run on native Windows.

How it runs:
- It checks the SHA256 of the turning-branch verifier (`397f72b3…0676`) and
  imports it read-only.
- That import re-runs the turning-branch verifier and its whole import
  chain, which reproduces the six calibration cases. It takes about 37 min.
- Its `case()` function is then called unchanged for Q1–Q4 and for the
  control Q4′, in up to 4 forked processes. Every check and verdict is made
  in the parent.

What it adds:
- **R0.** The F1 (b)-type discriminant test at each new s, also re-run at
  s = 1/50 and 1/200 as a cross-check. The y* classification is not used.
- Channel counts are recorded as a state, not as an abort.
- A relative-width criterion for T_ret.
- An exact rational enclosure of X:
  - ω from the alternating atan series, since `mpmath.iv` has no atan;
  - π and exp from `mpmath.iv`;
  - a check against the frozen prediction table.
- ρ = T_ret/X, the per-point verdicts, B, the truncation control and the
  line verdict candidate.

Reported only, with no verdict attached: κ_eff, the sign of ln ρ,
monotonicity in L, T_cont, σ², the column, and ρ at the calibration points.

Does **not** certify (written arguments):
- that the k < 0 right-mover meets the fold at the new s (the sector
  argument);
- the regime between the declared points;
- anything about the untruncated tanh profile, or any law in (ω, L);
- the identification of X or α with Sabsovich et al.

```sh
python3 -B scripts/verify_dispersive_horizon_heuristic_prediction.py
```

## Dispersive-horizon turning branch (2026-11-27)

`verify_dispersive_horizon_turning_branch.py` supports
[`DISPERSIVE_HORIZON_TURNING_BRANCH_GATE`](../theory/DISPERSIVE_HORIZON_TURNING_BRANCH_GATE.md)
(`08e0703`, `POST_RESULTS_EXPLORATORY`). Run 1 (`b22fb05`): 38/38, exit 0,
about 37 min on 4 cores in WSL2. It needs `fork`, so it does not run on
native Windows.

`compare_turning_branch_heuristic.py` is orientation only, not a
certificate. It reads the T_ret enclosures from run 1 and evaluates the
charter heuristic 1/(1 + e^{4πωL}) with mpmath. Its output is
`reports/2026-11-27--dispersive-horizon-turning-branch-heuristic.txt`. It
prints the log's SHA256 but does not compare it with a fixed value.

How it runs:
- It checks the SHA256 of the frequency/finite-L verifier and imports it
  read-only. That re-runs the whole of that verifier, single-threaded
  (about 70 min), together with its own imports.
- It then runs the six (s, profile) cases in up to 4 forked processes,
  longest first. All checks are made in the parent, and the results do not
  depend on the number of workers.
- Helpers and the precision rule are reused unchanged.

What it computes, per case:
- **R1.** It identifies the turning branch, k ∈ (−π/2, 0), by the sign of
  the λ box.
- **R2.** It prints the full turning-branch column of |S|², checks that the
  column sums to an enclosure of 1, prints T_ret (decided) and T_cont, and
  checks S^H S ∋ I.
- **R3.** It checks that T_ret + T_cont overlaps the imported σ², and that
  at sharp z₁ T_ret overlaps the reviewed |t₂|².

It also prints the line verdict candidate.

Does **not** certify (written arguments):
- that the k < 0 right-mover is the one that meets the turning point (the
  reviewer's sector argument);
- unitarity in general;
- anything at other s or L, or for the untruncated profile.

```sh
python3 -B scripts/verify_dispersive_horizon_turning_branch.py
```

## Dispersive-horizon frequency and finite L (2026-11-27)

`verify_dispersive_horizon_frequency_finite_l.py` supports
[`DISPERSIVE_HORIZON_FREQUENCY_FINITE_L_GATE`](../theory/DISPERSIVE_HORIZON_FREQUENCY_FINITE_L_GATE.md)
(`204f33b`). It checks the SHA256 of the reviewed transmission verifier and
imports it read-only, so the 61 + 53 + 33 imported checks run first (about
25 min). Run 1 (`fdbbe8a`): 43/43, exit 0, about 70 min in total
(report `reports/2026-11-27--dispersive-horizon-frequency-finite-l.md`).

**Known defect, file unchanged.** The check "declared points classified
against y*" prints PASS whatever the F1 (a) structure. The region labels it
implies are valid only when F1 (a) reports a simple structure. In run 1,
F1 (a) was `OPEN_AFTER_DISCRIMINANT_ANALYSIS`, so those labels are not
justified. Use the F1 (b) per-point results instead.

Method:
- Rational intervals with outward rounding to dyadic grids.
- mpmath `iv` is used only for exp in the tanh enclosure.
- Floating point and plain mpmath supply guesses and preconditioners only.
- Krawczyk certifies the roots; ||I − RA|| < 1/2 with a residual bound
  certifies the solves.
- The precision is the predeclared rule of the charter (F3).

What it computes:
- **F1 (a).** The event polynomials of the critical-value branch over
  A ∈ [A(5/16), A(7/16)]. The verdict is `REGIME_BOUNDARY_CERTIFIED` or
  `OPEN_AFTER_DISCRIMINANT_ANALYSIS`.
- **F1 (b).** The T0-type discriminant test at the six declared points.
- **F2.** T or σ² for the sharp profile at s = 1/4, 1/2, 3/4, 1/200, 1/50
  and 1/30. It is cross-checked against the reviewed enclosures at z₀ and z₁.
- **F3.** σ² for the truncated tanh profile at L = 4 (N = 32) and L = 16
  (N = 128), at s = 1/50 and 1/200.
- Per-point verdicts, and the line verdict candidate.

Does **not** certify (written arguments, to be stated in the report):
- the F1 (a) step from "no events" to "the critical set in the first
  quadrant is (0, arg z_c*]": continuity of the root branch, exit through
  u = 1, and monotonicity of y;
- that the critical-value parametrization covers all real double roots
  (the collisions ±1, ±i come from the reviewed C3);
- unitarity in general (it follows from flux conservation);
- anything about the untruncated tanh profile, or at other z or L.

```sh
python3 -B scripts/verify_dispersive_horizon_frequency_finite_l.py
```

## Dispersive-horizon transmission (2026-11-26)

`verify_dispersive_horizon_transmission.py` supports
[`DISPERSIVE_HORIZON_TRANSMISSION_GATE`](../theory/DISPERSIVE_HORIZON_TRANSMISSION_GATE.md)
(`8eb8be5`). It checks the SHA256 of the channels and matrix verifiers, then
imports them read-only, so their 61 + 53 checks run first. It adds 33 checks,
about 25 min in total.

The method is exact rational intervals. Floating point (numpy, mpmath) only
supplies root guesses and a preconditioner. Certification is a complex
Krawczyk test for roots and ||I − RA|| < 1 with a residual bound for linear
solves.

Certified:
- **S.** P = λ⁵ det(U(λ) − z); rows 1–10 of (M − λ)Y(λ) vanish identically;
  rows 0 and 11 vanish modulo det(U − z) at 9 exact sample points.
- **T0, at z₀.** The discriminant in τ of H_A has no root for
  t ∈ [5/16, 7/16].
- **R, at z₀ and z₁.** The 12 roots in disjoint boxes, classified against
  Sturm; Bloch eigenvectors; flux-normalized modes.
- **T1.** The matching matrix is invertible (the S-matrix exists) and
  S^H S ∋ I.
- **T2.** T at z₀ ∈ [0.995719336841…].
- **T4.** σ² at z₁ ∈ [0.960541344787…].

Reviewed by Astra 6.2 on 2026-11-27: points 1–5 PASS, global REPAIR_REQUIRED
for the report's interpretation only
(`reports/2026-11-27--dispersive-horizon-transmission-astra-review.md`). The
file is unchanged. Its header does not say that the closure rows 0 and 11 are
checked by the program only at the 9 sample points. The general proof is
written (report, Method [A1]). Read the T2/T4 decision lines of a run: the
program can also log an `OPEN` outcome as a passing check.

Does **not** certify (written arguments in the report):
- the eigenvector property in general, which rests on the reviewed bijection;
- unitarity in general, which follows from flux conservation;
- branch continuity from the discriminant;
- anything at finite L.

```sh
python3 -B scripts/verify_dispersive_horizon_transmission.py
```

`verify_dispersive_horizon_transfer_amendment3.py` supports Amendment 3 of the
transfer-matrix audit, after the
[Astra review of Amendment 2](../reports/2026-11-26--dispersive-horizon-amendment2-astra-review.md).
It imports the amendment-2 verifier read-only, so the 61 + 8 + 39 earlier
checks run first. It then adds 10 exact checks, about 60 s in total.
Certified:
- J1: at t = 3/8, dim ker (M − λI)^j = 2, 3, 4, 4 at (±1, ±1), by exact rank
  over ℚ(√6, √10). The Jordan partition is 3 + 1.
- J2: (u − 1)² divides the horizon threshold polynomial and (u − 1)³ does not.
- B1: P_t(u(k)) = sin²E · v(v + 2).
- B2: P_t′(u*) = −(3/1024)(1 − u*)√168025 < 0 and 0 < u* < 1.
- B3: 0 < f(k*) < 1.

Does **not** certify: the differentiation step giving Ω₊″(k*) > 0; the
algebraic multiplicity 2, geometric multiplicity 1 and Jordan block 2 at the
interior edge (written arguments).

```sh
python3 -B scripts/verify_dispersive_horizon_transfer_amendment3.py
```

## Dispersive-horizon cubic readout, Step 0 (2026-12-03)

`verify_dispersive_horizon_cubic_readout_step0.py` supports Step 0 of
[`DISPERSIVE_HORIZON_CUBIC_READOUT_GATE`](../theory/DISPERSIVE_HORIZON_CUBIC_READOUT_GATE.md)
(`9d08b76`). Standalone (restates the inherited symbol, imports nothing),
39 checks, about 20 s. Exact SymPy over Q(√(3/8), √(5/8), √15159); no
floating point. Output:
`reports/2026-12-03--dispersive-horizon-cubic-readout-step0.txt`.

Certified, at constant t = 3/8 only:
- **S1.** The symbol U = e^{-ik}W², W = S C(θ) S C(θ) S C(−2θ), reproduces
  the inherited dispersion relation ½ tr W = A cos 3k + (1−A) cos k; U unitary.
- **S2.** U(0) = I; V = −iU′(0) has simple eigenvalues 0 and −2 with
  eigenvectors u_± = C(θ)e_±, so Q_h = C(θ_h).
- **S3.** G_φ = [[S_X,S_B],S_X⁻¹] unitary, Laurent degree 8 in e^{ik}
  (within the gate's bound 10), G_φ = I − 4i sinφ Z k³ + O(k⁴) for
  symbolic φ.
- **S4.** From the exact characteristic equation, branch fixed by slope 0
  (other slope −2): Ω₊ = γ_ρ k³ + O(k⁴) with γ = (0, 35/32, 35/16) for
  ρ = 0, 1, 2, and zero k, k² coefficients.
- **S5.** V_ρ(k) − U(k) = O(k³) as matrices.
- **S6.** Second route: projection of the k³ matrix coefficient on u₊ gives
  Δγ = ∓35/32; its u₋u₊ entry is 0.

Does **not** certify: anything at t ≠ 3/8 or for the variable profile; the
interband term away from the horizon; Steps 1–3 of the gate (channels,
transfer, detector); the k⁴ and higher terms of G_φ. Not independently
reviewed.

## Dispersive-horizon cubic readout, Steps 1–2 support (2026-12-03)

`verify_dispersive_horizon_cubic_readout_step2.py` supports
`reports/2026-12-03--dispersive-horizon-cubic-readout-transfer.md` under
[`DISPERSIVE_HORIZON_CUBIC_READOUT_GATE`](../theory/DISPERSIVE_HORIZON_CUBIC_READOUT_GATE.md)
(`9d08b76`). Imports the Step 0 verifier read-only (its 39 checks run
first), then 15 checks, about 20 s. Exact SymPy. Output:
`reports/2026-12-03--dispersive-horizon-cubic-readout-step2.txt`.

Certified:
- **K1.** Real-space kernel of Ĝ_ρ = Q_hG_{φ_ρ}Q_hᵀ (z^d ↔ g(x−d)): support
  |d| ≤ 8; Taylor moments (I, 0, 0, ∓(35/32)Ẑ) for ρ = 0, 2.
- **K2.** u₊ᵀẐu₊ = cos 2δ, u₋ᵀẐu₊ = −sin 2δ (symbolic angles).
- **K3.** F = w^{−1/2} g(τ, x/w), τ′ = γw⁻³, g_τ = g_yyy solves the scalar
  equation (generic g).
- **K4.** τ at final width √L tends to 35/48 for ρ = 1, 2; τ = 0 for γ = 0.

Does **not** certify the analytic estimates of the transfer report (defect
bounds, reuse of the A/B proof, endpoint arguments). Not independently
reviewed.

## Dispersive-horizon V₀ surviving term (2026-12-03)

`verify_dispersive_horizon_v0_surviving_term.py` supports
[`DISPERSIVE_HORIZON_V0_SURVIVING_TERM_GATE`](../theory/DISPERSIVE_HORIZON_V0_SURVIVING_TERM_GATE.md)
(`b3202f5`). Imports the cubic Step 0 verifier read-only (39 checks run
first), then 14 checks, about 45 s. Exact SymPy. Output:
`reports/2026-12-03--dispersive-horizon-v0-surviving-term.txt`.

Certified, at t = 3/8 only, for the horizon + sheet (slope 0):
- **C1–C2 (control U).** Ω₊ through k⁷ from the characteristic equation:
  35/32 at k³, −1897/2048 at k⁵, 218161/196608 at k⁷, even orders zero; k⁵
  and k⁷ agree with the series of −k + 2E, cos E = f_{3/8}.
- **P1–P3 (V₀).** Ω₊ through k⁷: zero through k⁴ and at k⁶;
  c₅ = 9793/2048 + 315√25265/16384 (minimal polynomial
  268435456x² − 2567176192x + 3630862711); c₇ ≠ 0. Route 2 (Rayleigh–
  Schrödinger series for A(k) = (V − I)/k) agrees with route 1 through k⁷,
  for V₀ and for U; the route-1 series satisfies the characteristic
  equation through k⁸.
- **V.** Zero/nonzero of c₄…c₇ decided by exact minimal polynomials:
  LEADING_TERM_K5.

Does **not** certify: anything off the horizon or for the variable
profile; any detector statement; orders above k⁷. c₅ depends on the
commutator ordering fixed in the cubic gate. Not independently reviewed.

## Dispersive-horizon V₀ quintic readout, Step 0 (2026-12-03)

`verify_dispersive_horizon_v0_quintic_readout_step0.py` supports Step 0 of
[`DISPERSIVE_HORIZON_V0_QUINTIC_DETECTOR_GATE`](../theory/DISPERSIVE_HORIZON_V0_QUINTIC_DETECTOR_GATE.md)
(`1bbaef4`). Imports the surviving-term verifier read-only (its 14 checks
and the 39 cubic Step 0 checks run first). Exact SymPy. Output:
`reports/2026-12-03--dispersive-horizon-v0-quintic-readout-step0.txt`.

Certified, at t = 3/8 only:
- **F1–F3.** Eigenvector series ψ±(k) of the horizon symbol of V₀ through
  k⁷, with V ψ± = λ± ψ± through k⁷, λ₊ = e^{iΩ₊} with the certified Ω₊
  (c₅ leading), and ψ₋†ψ₊ = 0 through k⁷ for real k. So
  T(k) = (ψ₊, ψ₋) = (u₊, u₋) + O(k) block-diagonalizes the symbol through k⁷.
- **F4.** Records exactly the off-diagonal blocks through k⁶ and the frame
  components u₋ᵀψ₊ through k⁶ (no pass condition beyond exactness).
- **S1.** Sign convention: the symbol factor e^{ick^n} corresponds to the
  generator i c (i∂ₓ)^n; +γ∂ₓ³ for n = 3 (the inherited generator) and
  −c₅∂ₓ⁵ for n = 5.
- **T1.** τ = (2/5)c₅(1 − L^{−3/2}) at ℓ = L^{1/5} with the dilation readout;
  35/48 for the cubic control.

Does **not** certify: Lemmas A–C, the endpoints, the scalar limit or its
positivity, anything off the horizon symbol, any detector statement. Not
independently reviewed.

## Dispersive-horizon septic symbol, review check (2026-12-08)

`check_dispersive_horizon_septic_symbol.py` supports the review
[`2026-12-08--dispersive-horizon-septic-symbol-and-transfer-review.md`](../reports/2026-12-08--dispersive-horizon-septic-symbol-and-transfer-review.md).
Review check, not a gate verifier: no charter exists for the septic
construction. Imports nothing from `scripts/`; needs `mpmath` (installed with
SymPy). 57 checks, under 1 s. Exact rational arithmetic in
Q(i, √6, √10, √15159)(r), r² = 1 − q², series through k⁹; c₇ enclosed with
mpmath `iv` (outward rounding).

Checked, at t = 3/8 only, for W = V_L Q_h T4 Q_h^T (T0 = S_B,
T_{j+1} = [S_X, T_j], q = −c₅/16):
- T4 = I + 16 i q Z k⁵ + O(k⁶).
- For U, V_L, W: det = e^{−2ik} through k⁹, value I at k = 0, X(−k) = conj X(k);
  slopes exactly 0 and −2.
- Controls: U gives 35/32, −1897/2048, 218161/196608 at k³, k⁵, k⁷ (the values
  of the V₀ surviving-term verifier); V_L gives c₃ = 0 and
  c₅ = 9793/2048 + 315√25265/16384.
- W: c₂ … c₆ = 0 and c₈ = 0; c₇ from the characteristic equation equals
  −([z⁸] tr W − 2⁸/8!)/2; 234.79415955 < c₇ < 234.79415957.

Does **not** certify: anything off the horizon or for the variable profile;
any detector or transfer statement (part B of the review); orders above k⁹.
Written by a Claude model; not independently reviewed.

## Dispersive-horizon leading-order universality, Step 0 (2026-12-09)

`verify_dispersive_horizon_leading_order_universality_step0.py` supports
[`DISPERSIVE_HORIZON_LEADING_ORDER_UNIVERSALITY_GATE`](../theory/DISPERSIVE_HORIZON_LEADING_ORDER_UNIVERSALITY_GATE.md)
(frozen at `8625fbb`). Imports nothing from `scripts/`. 46 checks, about
2 s. Exact rationals in Q(i, √6, √10, √15159)(r), series through k⁹; SymPy for
the symbolic profile items and τ_*; mpmath `iv` only for enclosures. Output:
`reports/2026-12-09--dispersive-horizon-leading-order-universality-step0-run-2.txt`
(run 1 failed on a verifier defect, see the Step 0 report).

Certified:
- **0.1** Frozen U symbol is I at k = 0 for every coin angle, with first-order
  velocities 8t − 3 and −(8t − 1). The added factors have no k¹ term. Profiles
  tanh and y/√(1+y²): t(0) = 3/8, κ = 1/2, increasing with limits 5/16 and
  7/16, and t_a − t_b = y³/96 + O(y⁵).
- **0.2** T4(B_q) = I + (48/5) i Z k⁵ + O(k⁶), q = 3/5; V₀^{(q)} has slopes 0
  and −2, c₂ = c₃ = c₄ = c₆ = 0 and c₅^{(q)} = c₅ + 48/5 exactly.
- **0.3** W (septic construction, fresh code): c₂ … c₆ = c₈ = 0, c₇ by two
  routes, 234.79415955 < c₇ < 234.79415957.
- **0.4** τ_* = c_n λ⁻ⁿ/(nκ) and its finite-time form; equal τ_* in U3 after
  λ_q⁵ = c₅^{(q)}/c₅; τ_* = 2c₇/7 in U4.
- Controls: U at k³, k⁵, k⁷ and the established c₅ of V₀.

Does **not** certify Lemmas U-A, U-B, U-C, the endpoints, the scalar limit or
any detector statement, or anything at y ≠ 0 beyond first order in k. The sign
item only evaluates powers of i under the convention fixed by earlier Step 0
verifiers. Not independently reviewed.
