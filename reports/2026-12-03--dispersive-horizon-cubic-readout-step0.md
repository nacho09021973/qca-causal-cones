# Cubic readout gate, Step 0: sheet, sign and cubic coefficients

Preregistration: 9d08b76 (theory/DISPERSIVE_HORIZON_CUBIC_READOUT_GATE.md).
User authorization: «adelante con el paso 0» (2026-12-03), Step 0 only.
Author verdict: **Step 0 PASS**, unreviewed. Steps 1–3 not started.
NOVELTY = OPEN.

## Result

Verifier: `scripts/verify_dispersive_horizon_cubic_readout_step0.py`,
39 checks, exit 0; output with the script's SHA256 in
`reports/2026-12-03--dispersive-horizon-cubic-readout-step0.txt`.

At constant t = 3/8, in the inherited conventions (C(β)=e^{-iβσ_y},
S(k)=diag(e^{ik},e^{-ik}), L₋(k)=e^{-ik}, eigenvalues e^{+iΩ}):

- The symbol reproduces the inherited dispersion relation, and the + sheet
  is the slope-0 branch of the first-order eigenproblem at the degenerate
  point U(0)=I, with eigenvector u₊=C(θ_h)e₁. Hence Q_h=C(θ_h), real.
- G_φ = I − 4i sinφ Z k³ + O(k⁴) exactly; its Laurent degree is 8, below
  the gate's stated bound of 10.
- Characteristic equation route: Ω₊ = γ_ρk³ + O(k⁴) with
  γ = (0, 35/32, 35/16) for ρ = 0, 1, 2; linear and quadratic coefficients
  are zero in all three arms, and V_ρ − U = O(k³) as matrices.
- Projection route: Δγ = −35/32 (ρ=0), +35/32 (ρ=2); the k³ matrix
  coefficient is diagonal in (u₊(0), u₋(0)).

So the added factor cancels the horizon cubic coefficient in the e^{+iΩ}
convention rather than doubling it, and the ρ=1 arm reproduces the
inherited 35/32 (reports/2026-11-27--dispersive-horizon-low-k-sheet-check.txt)
from the matrix symbol, a route independent of that check's scalar series.
The gate's stop condition for Step 0 is not triggered.

## Limits

- Only t = 3/8. Away from the horizon the cubic coefficient of V₀ is
  γ_orig(x) − (35/32) cos(2(θ_L(x) − θ_h)), not γ_orig(x) − 35/32 as
  first written here and in the gate text (correction after the Codex
  review, R2; see the transfer report, Repair 2). Not computed here.
- Both routes are run by the same program written by the same author
  (Claude); they are not an independent check of each other's inputs.
- Range: the gate's bound "range of U_L plus 10" holds; the computed
  Laurent degree 8 is sharper but is not used.
- Nothing here bears on Steps 1–3 (channels, transfer with H_j, detector).
