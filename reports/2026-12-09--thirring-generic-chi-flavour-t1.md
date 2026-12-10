# Fixed-coupling Thirring flavour collision — analytic transfer

Preregistration: `632301fb98f75758c89fc16024497f774bf41e2e`,
`theory/THIRRING_GENERIC_CHI_FLAVOUR_GATE.md`. Branch:
`research/thirring-isolated-spectator`. User authorized continuation.
This report records the author analysis of T1 and T3 and the execution
of T2. Evidence level: PRELIMINARY. Independent review is pending.

## 1. Known, question and abandonment

The two-packet flavour gate is promoted at chi = pi/2. The repaired base
packet bridge passed re-review at that coupling (`55f2b43`). The source
scattering solution is available at general chi (1711.03920v1.pdf, p. 3,
Lemma 1 and Eq. (12)). The question is whether the same two carriers and
comparison frames give the declared logical map and vanishing operator-norm
leakage at z = (3−4i)/5. A proved obstruction to that limit closes this
candidate. An unsupported estimate leaves the candidate open.

## 2. Scattering and uniform bounds (T1)

Write A_mu(q) = [sin omega(q) + nu sin q]/mu. With nu² = 1−mu² and
cos omega = nu cos q,

    A_mu(q) = sqrt(1 + b_mu(q)^2) + b_mu(q),
    b_mu(q) = nu sin(q)/mu.

This is positive. Put A_r = A_mu(q_r), A_l = A_mu(q_l). In the mixed sector
the second momentum is q_l + pi and g_-(q_l + pi) = −g_+(q_l).
In both sectors the free plane-wave partners have the same eigenvalue:
shifting both momenta by pi and flipping both bands adds two minus signs.
The contact equation of contract 2, report Sec. 4(i), is
z(b−Tc)=Tb−c for the RL and LR components b,c of the incident spinor
product. It gives

    T_plus  = (A_r + z A_l)/(A_l + z A_r),
    T_minus = (A_r − z A_l)/(z A_r − A_l).

The contact construction and antisymmetric extension use this equation
and the free eigenvalue, with no restriction to z = −i. The displayed
lower-sign formula uses g_+ on the right carrier and g_- on the shifted
left carrier, as in the actual Eq. (12), p. 3. Both ratios have modulus
one: for real A_r,A_l and unit z, each numerator is z times the complex
conjugate of its denominator. As a second check, the two squared
denominator moduli are A_r²+A_l² ± (6/5)A_r A_l, equal to
(A_l ± (3/5)A_r)² + (16/25)A_r².
On the prescribed right support q_r > 0 for small mu, so A_r >= 1. Both
scaled denominators are therefore at least 4/5 in modulus, uniformly.
Their limiting factors are a_l+z a_r and z a_r−a_l.

On every fixed compact Q interval, A_mu(mu Q) and its first two Q
derivatives are uniformly bounded. This follows by differentiating
nu sin(mu Q)/mu and composing with sqrt(1+b²)+b. The same bounds hold
for the ratios and their first two scaled derivatives on the support
box by the denominator bound. Consequently each first and second
momentum derivative is O(mu^(-1)) and O(mu^(-2)), respectively,
including mixed derivatives. Variation from the two centre values is
O(delta/mu) = O(mu^(1/2)). At the centres A_mu(mu Q) = a(Q)+O(mu²),
where a(Q) = sqrt(1+Q²)+Q. The centre-to-limit error in either ratio
is O(mu²).

The two unshifted carrier momenta differ by at least 3mu−2delta, which
is greater than 2mu for sufficiently small mu. For the mixed sector
this is the separation from q_r=q_l, where the shifted and swapped
partners coalesce. The total momenta are −mu+O(delta) and pi−mu+O(delta),
so neither half-total momentum is a multiple of pi/2. To check the
exceptional eigenvalues of Lemma 1 independently, their phases at these
two total momenta are, relative to 0 or pi, ±[q_r+q_l]. The scattering
phases relative to those origins have magnitudes given by
omega(q_r)+omega(q_l) and omega(q_r)−omega(q_l), up to a sign. After
division by mu the exceptional magnitudes tend uniformly to 1. The
scattering magnitudes tend to sqrt(2)+sqrt(5) and sqrt(5)−sqrt(2),
respectively. The first is greater than 1 and the second is strictly
less than 1 by the strict Lipschitz inequality for sqrt(1+Q²) on [1,2].
Thus the spectral distances from the exceptional eigenvalues are
bounded below by a positive constant times mu for sufficiently small mu.

## 3. Packet transfer (T1)

Use contract 2 Sec. 4(ii)–(v) separately on
S = P(phi_r wedge phi_l) and X = P(phi_r wedge Gamma phi_l).
The scattering superposition uses the same Fourier normalization,
orthogonal band spinors, antisymmetric extension and contact factor as
the base construction. The contact factor has unit modulus. The unitarity
identity between the initial mismatch and its evolved mismatch therefore
applies without a coupling-dependent constant. For X the shifted band
has the free motion of Gamma phi_l up to the sign per step. The sign
is part of the free evolution and T is even.

The tail proof uses only the first two momentum derivatives of the
spinors and transmission factors, |omega''| = O(mu^(-1)), and the fixed
envelope. The spinor estimate follows by writing the normalized vector
as (1,A_mu)/sqrt(1+A_mu²), up to phase and the on-site Gamma for the
shifted copy. After q=q_c+delta r, remove the velocity phase. The
remaining phase has uniformly bounded first two r derivatives for
0 <= t <= 4L because t delta²/mu is bounded. Two integrations by parts
on the envelope support, retaining the endpoint derivative terms,
give a C delta^(1/2)(1+delta D)^(-2) amplitude bound at distance D
from the free centre. For a two-particle term with a nonseparable
transmission factor, integrate in the coordinate whose tail is needed,
and use Parseval in the other coordinate before imposing any half-space
restriction. This gives squared tail norm O((delta D)^(-3)) uniformly.

At time zero the incident pair is ordered right carrier first. The
swapped term on that half-line and the contact remainder need a
deviation of at least L from a centre. At T=4L the ordering reverses.
Indeed the limiting free speeds are 1/sqrt(2) and 2/sqrt(5), both
greater than 1/2, in opposite directions. The free centre distances
from the contact ordering boundary therefore stay a positive multiple
of L in the initial and final comparisons. The projected scattering
superposition at time zero matches the incident projected wedge up
to O(mu^(3/4)), since delta L is of order mu^(-1/2). At time T the
wrong-side and contact tails give the same order. For the free comparison
z=1 both transmission factors equal 1 on these supports (the mixed
denominator is nonzero by strict monotonicity of A_mu near the two
centres). Its superposition is the projected free wedge. At time T
the outgoing multiplier differs from its limiting constant by
O(mu^(1/2)) on the Fourier supports. Parseval and spatial restriction
bound the corresponding norm error by O(mu^(1/2)). Thus in the
original comparison convention,

    ||U^T S − T_plus(limit) F^T S|| = O(mu^(1/2)),
    ||U^T X − T_minus(limit) F^T X|| = O(mu^(1/2)).

This comparison uses an exact scattering evolution close to the initial
vector. Any component absent from that approximation, including any
bound-state component, is controlled by the initial norm mismatch
and unitarity.

## 4. Logical compression and position register

The flavour report Secs. 2–3 applies unchanged: the code columns are
orthonormal, AB=S−X and BA=S+X, and AA and BB evolve exactly freely.
The latter equality follows because J acts as the identity on the
same-flavour sector and F preserves that sector as a subspace, even
though it swaps the individual flavours at odd times. This fixes the
global phase relative to the declared comparison frames. The ratios
above give the two odd-block eigenvalues with the phase fixed by the
incoming and free comparisons, and the even block is exactly the identity.

With D_mu = U^T B_mu − B_out V, the AA and BB columns of D_mu vanish
and the two other columns are O(mu^(1/2)). Cauchy–Schwarz bounds the
operator norm by the square root of the sum of the squared column
norms. Left multiplication by B_out* or I−B_out B_out* is contractive.
It follows that

    ||K_mu − V|| <= ||D_mu|| = O(mu^(1/2)),
    ||E_mu||     <= ||D_mu|| = O(mu^(1/2)).

### T3. Crossing in the position-ordered register

Use the decreasing-position convention of A5 Sec. 3. Initially the right
carrier occupies slot 1 and the left carrier slot 2. At T=4L the final free
centres are reversed by Sec. 3, so slot 1 belongs to the left carrier.
The two slots are adjacent because this is the declared two-carrier code.

In the identity-ordered comparison isometry B_out the two output factors
are still written right carrier first. Write c†_(p,f) for creation of the
outgoing mode of carrier p and flavour f. Then

    B_out |a b> = c†_(r,a) c†_(l,b) |vac>,
    B_out,pos |b a> = c†_(l,b) c†_(r,a) |vac> = −B_out |a b>.

The canonical anticommutation relations give the minus sign for every
flavour assignment. With P_swap the two-slot swap, this says
B_out,pos = −B_out P_swap. In the incoming position frame B_in,pos=B_mu,
and the outgoing projection is the same in either frame because the
two isometries have the same range. In particular,

    B_out,pos* U^T B_in,pos = −P_swap K_mu → −P_swap V

in operator norm, with the same leakage bound as for the identity-ordered
frame. The frame change uses the carrier permutation and the fermionic
creation order. The coupling enters V, while the permutation is set by
the declared free comparison geometry. This is the two-slot application
of the A5 sign argument, without an assumption about many-packet dynamics.

In the even parity basis {AA,BB}, the crossing block is −I₂ and its
determinant is 1. In the odd parity basis {AB,BA}, its block is
−[[β,α],[α,β]] with determinant β²−α² = −T_plus(limit)T_minus(limit).
With r=a_r/a_l this equals (z²−r²)/(z²r²−1). Its difference from 1 is
(1+z²)(1−r²)/(z²r²−1). The factors are nonzero: r>1, and
Im(z²)=−24/25. This gives G2, `NON_MATCHGATE_CROSSING`, as the author
verdict. The exact determinant comparisons are recorded in the T2 log
below.

## 5. T2 run record and author balance

The user authorized T2. The verifier and the analytic report were recorded
at `d3ed146` before the first run. Run 1 exited 1, with 35/37 checks
passing. Both failed checks queried SymPy's zero predicate directly on
an unexpanded complex factor. The exchange formula and determinant
identity passed in that run. The [first run log](2026-12-09--thirring-generic-chi-flavour-t2-run-1.log)
is retained.

The correction at `9c1d602` uses exact witnesses: the imaginary part of
z² is −24/25, and 2 < sqrt(5) < 3 gives 0 < A_l < 1 < A_r
(the last inequality uses A_r = 1+sqrt(2)). The [second run log](2026-12-09--thirring-generic-chi-flavour-t2.log)
records **37/37 PASS**, exit 0, with SymPy 1.14.0. Both runs used
`python3 -B scripts/verify_thirring_generic_chi_flavour.py`. The log
records the SHA-256 digests of the executed code and read-only imports.
It verifies the finite exact examples and algebra. The uniform
comparison and register identification are written arguments in
Secs. 2–4.

Author verdicts under the frozen contract, PRELIMINARY:

- G1: `FLAVOUR_GATE_AT_CHI_ESTABLISHED`. The analytic bound is
  O(mu^(1/2)) in operator norm for both compression error and leakage,
  with the exact free same-flavour columns fixing the phase.
- G2: `NON_MATCHGATE_CROSSING`. In the position-ordered register
  det A(−PV) = 1 and det B(−PV) differs from 1.
- Line: `A5_OBSTRUCTION_LIFTED_AT_CHI` for the one declared crossing.

This closes the authorized execution. Composition, F, the interacting
relativistic regime, coexistence and novelty remain OPEN. The next
gate-cycle stage is independent review of the analytic bridge and exact
checks, subject to separate authorization. No external review or promotion
is recorded here.
