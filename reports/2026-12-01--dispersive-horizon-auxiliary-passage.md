# Auxiliary return-layer passage

Branch: research/dispersive-horizon-channels.
Preregistration: `8ef1b2c3f7a04285b75158cf79b2f61d99e69448`.
Author verdict: **OPEN_AFTER_AUXILIARY_SCATTERING_ANALYSIS**.
Channel and solvability arguments below are PRELIMINARY pending review.

## Moving leads and exact scattering

Fix μ > 0 in the charter's positive-frequency regime, set ω = μ/L,
and write η = |v_+(±X_L)|. Then η tends to zero and
ω/η^(3/2) tends to zero. This uses X_L ≫ L^(1/3).
The analytic signed branch E near k = 0 follows from the trace in
[the transfer report, §5](2026-11-26--dispersive-horizon-three-step-transfer.md)
by taking the signed analytic square root of (1 − cos E)/k².
The branch Ω₊ has the expansion v₊k + β(t)k³ + O(k⁵), with
β(3/8) = 35/32 as checked by the transfer audit. After rescaling
k = sqrt(η) p and dividing the equation by η^(3/2), the limiting
polynomials are β(3/8)p³ ± p. Their simple roots give three real
carrier momenta on the left and one real and two nonreal on the right.
The real central root has velocity asymptotic to v₊. The two other
real roots on the left have velocities asymptotic to 2η and opposite
signs of k. Thus the negative-k root is r. The fourth local root,
on Ω₋, has k = −ω/(2+v₊) + O(ω³) and a negative velocity bounded
away from zero. These expansions also distinguish it from the central
Ω₊ root for all sufficiently large L.

At the horizon and ω = 0, the representative E = arccos f in [0,π]
increases strictly on (0,π), since f = C(11−3C²)/8 and
C = cos k. Thus Ω₋ strictly decreases from 0 to −3π and crosses −2π
once, transversely. Odd continuation gives the other negative-velocity
carrier on the negative half-zone. There are no additional carriers of
Ω₊. For π/2 ≤ k ≤ π, E ≥ π/2 gives 2E > k, including the endpoint
where E = π. For 0 < k < π/2, use the identity
8² f² − 32(1+C) = (C−1)²(9C⁴+18C³−39C²−96C−32).
The quartic is negative for 0 ≤ C ≤ 1, so f < cos(k/2) and 2E > k.
Also 2E−k < 2π for k>0. The remaining roots are off the unit circle at
the limiting parameters and stay there by continuity. The two simple
carriers away from k=0 persist with negative velocity.

Consequently the left lead has six propagating modes (two rightward),
and the right lead four (one rightward). Reciprocal-conjugate symmetry
gives three decaying dimensions at the left infinity and four at the
right infinity, counting generalized modes if necessary. There are
five incoming and five outgoing channels across the two leads. For
a unit-norm Bloch spinor the signed flux is its group velocity, by
differentiation of the homogeneous unitary eigenvalue and the cut-current
identity. Divide its transfer vector by sqrt(|velocity|). In particular
the Ω₊ modes approaching the horizon require normalization of order
η^(-1/2), whereas the two v₋ lead vectors have bounded normalization.

Here is a solvability argument that allows a localized kernel. Transport
the lead subspaces to a common cut using the exact invertible recurrence.
Write D_l and D_r for the decaying subspaces and O_l and O_r for the
outgoing propagating subspaces. Set A_j = D_j + O_j on each side.
The certified nondegenerate cut form G is preserved by transfer. In each
lead the decay subspace is isotropic and orthogonal to the propagating
modes. This follows by conservation on iterates towards the corresponding
infinity. Distinct unit-circle multipliers are mutually orthogonal.
Dimension and these orthogonalities give A_j^perp = D_j + I_j, where I_j
is the incoming subspace. At the common cut the left incoming flux is
nonnegative and the right incoming flux nonpositive. Hence
(A_l+A_r)^perp = D_l ∩ D_r. Prescribed incoming data on each side is
orthogonal to this intersection, so the difference of the transported
incoming data belongs to A_l+A_r and matching is solvable. Applying the
opposite flux signs to A_l ∩ A_r gives uniqueness of outgoing amplitudes.
Conservation then makes the square S_aux an isometry and therefore unitary.
This uses the exact G from [the channels report](2026-11-26--dispersive-horizon-channels.md).

## Forced estimate and remaining factor

Let t_x be the clamped parameter. Let u_x be the homogeneous v₋ transfer
eigenvector at (t_x, ω), of signed flux −1, with multiplier λ_x.
A smooth bounded choice with bounded t derivative exists near
(t_h,0) on this branch. Indeed, the homogeneous W(k) has W(0)=I,
and (W(k)−I)/k extends analytically with separated eigenvalues at
k=0 near t_h. Its eigenvectors give smooth Bloch spinors. The v₋ momentum
is analytic by its nonzero velocity. Embedding the spinor in the
six-stage transfer variables and dividing by sqrt(|velocity|) preserves
the bounds. This construction selects the branch before taking ω to zero.

Take Ỹ_x = p_x u_x with p_(x+1) = λ_x p_x and |p_x| = 1. Fix phase
on the right to give unit incidence. Both leads are exact: the right
has only d_in and the left only d_out. Let F_x = Ỹ_(x+1) − M_x Ỹ_x.
Subtract the recurrence with both coins set to t_x. Smoothness of the
exact entries and the embedded eigenvector gives a uniform bound
||F_x|| ≤ C |t_(x+1)−t_x|. In particular the sum in the layer is at most
C X_L/L. For the two edges x = −X_L−1 and x = X_L joining the constant
leads to the endpoint sites, F_x = 0 since both coin values agree there.
If the two steps adjacent on the inside are counted as join terms they
each contribute at most C/L, with the same bound on the layer sum.
This estimate uses the exact auxiliary recurrence and no abrupt coin
jump in the approximate solution.

For each undesired output b, choose an exact test solution Z_b whose
outgoing amplitudes are the unit vector in b. Its incoming amplitudes
are S_aux* e_b and have norm one. The difference Y−Ỹ has zero incident
amplitudes and obeys the forced transfer equation with source −F_x.
Telescoping the polarized cut flux with Z_b gives, in absolute value,
|S_aux[b,d_in]| ≤ Σ_x |Z_b(x+1)* G_(x+1) F_x|.
Indeed the boundary difference equals the outgoing coefficient in b
since outgoing right and outgoing left currents enter that difference
with the same sign. The evanescent terms vanish at infinity. The
identity holds for any representative modulo a localized state.

Writing B_L for the maximum Euclidean cut norm of the four chosen
Z_b over residual sites, boundedness of G and the residual estimate give
sqrt(ε_L) ≤ min(1, C B_L X_L/L).
The exact pairing also allows a bound on just the projections tested
against the source vectors, which could be smaller than B_L. For instance
X_L = floor(sqrt(L)) satisfies the channel and overlap conditions and
would close this bound if B_L = o(sqrt(L)) there. No such bound on the
physical cut norms or relevant projections through the layer has been
established. Unit propagating flux in the leads bounds the incoming
and outgoing coefficients but does not estimate the localized cut
amplitudes or the response at the coalescing roots. Thus the displayed
bound does not establish a vanishing ε_L or a nonvanishing leak.
The exact row estimate |S_aux[d_out,r]| ≤ sqrt(ε_L) follows already.

The join estimate applies to the auxiliary walk alone. Comparison with
the variable profile outside the cuts and convergence of the scalar
outgoing channels remain open. No inference to (C3) for the full tanh
walk is made.
