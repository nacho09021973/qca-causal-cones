# Dispersive-horizon auxiliary passage gate

Status: OPEN. Base: dc9ef320e4bfd295508a8dd03e8bfe98ce0c98e9.
User authorization: «autorizado», following the proposed freeze and execution.

## Known, question and abandonment

The exact 12-dimensional transfer recurrence is given in
[the three-step transfer report, §6](../reports/2026-11-26--dispersive-horizon-three-step-transfer.md).
The [channels gate](DISPERSIVE_HORIZON_CHANNELS_GATE.md) certifies counts and
flux in its declared asymptotic media. Its counts do not certify the moving
endpoints here. [Conjecture (C3), §§3.1 and 5.2b](DISPERSIVE_HORIZON_TURNING_POINT_CONJECTURE.md)
leaves the other sheet's outgoing amplitude open.

For the fixed two-component one-particle rule U = L₋W² and
t_L(x) = 3/8 + tanh(x/L)/16, test whether the slow mode v₋ passes the
return layer with flux 1 − o(1). The target is each fixed μ in (0, μ*)
for some μ* > 0, with ω = μ/L and L → ∞ taken first. A proof for one
explicit fixed positive μ is reportable with that narrower scope.
Constants and the threshold in L may depend on μ. Abandon asymptotically
unit passage in this regime if a fixed μ gives a strictly positive
limsup of the outgoing flux outside the target channel.

## Auxiliary walk

Use integer sections ±X_L with L^(1/3) ≪ X_L ≪ L. A power scale
X_L = floor(L^γ), 1/3 < γ < 1, may be selected by the simultaneous
requirements of channel counting and error control. Evaluate the original
coins at clamp(x, −X_L, X_L) in the auxiliary walk. Use the exact recurrence
with its x and x+1 coin values, including at the joins.

## Tasks and admission

1. Count roots in both moving homogeneous endpoint media at ω = μ/L.
   Determine propagating directions and flux normalizations and impose
   decay for the appropriate evanescent modes on each side. Identify d_in
   as incidence in v₋ from the right, d_out as its outgoing channel on the
   left, and r as the negative-k return incidence from the left. Prove
   physical solvability for all incidences and uniqueness of the outgoing
   propagating amplitudes, allowing a localized kernel. Check unitarity
   of S_aux by flux conservation and equality of channel dimensions.
2. For unit incidence d_in, construct an approximate solution with
   explicit lead conditions. Estimate the layer residual and the mismatch
   at each join separately. Bound the square root of the total undesired
   outgoing flux ε_L by E_approx + K_layer R_layer + K_left R_left
   + K_right R_right, or give an equivalent direct flux estimate.
   E_approx accounts for other outgoing amplitudes in the approximation.
   Include any incidence error. Declare norms and the dependence on L, μ,
   X_L and slow-channel normalization. Control the amplification of the
   residual through the outgoing problem. Justify a scale that makes the
   resulting bound o(1).
3. From column flux obtain 1 − |S_aux[d_out,d_in]|² = ε_L if S_aux is
   unitary. From the d_out row obtain |S_aux[d_out,r]| ≤ sqrt(ε_L).
   With absolute column and row norm-squared defects δ_col and δ_row,
   replace the latter bound by sqrt(ε_L + δ_col + δ_row).

Use analytic estimates first. Reuse existing exact checks within their
documented scope and retain any new result-producing code in scripts/.
A sweep in L does not admit a limiting verdict.

## Closure and scope

- PASS if ε_L = o(1) is proved, stating the frequency scope and hypotheses.
- COUNTEREXAMPLE_VERIFIED if limsup ε_L > 0 is proved at a fixed positive μ
  in scope.
- OPEN_AFTER_AUXILIARY_SCATTERING_ANALYSIS if a solvability condition or
  estimate is open. Report the strongest inequality obtained and the
  factor preventing o(1). A nondecaying upper bound does not certify leakage.

Report one reviewable result, including the join error in the auxiliary
walk. Comparing the frozen leads with the full tanh profile, proving
convergence of the scalar outgoing channels and composing the two outer
transports in compatible flux bases are separate obligations. The effective
model's G < H < π/2 gives conditional non-cancellation. Keep (C3) OPEN
without the bridge to the full walk. Review and promotion are separate.
