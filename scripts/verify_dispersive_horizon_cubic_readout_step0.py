"""Exact verifier for Step 0 of theory/DISPERSIVE_HORIZON_CUBIC_READOUT_GATE.md
(frozen at 9d08b76): sheet, sign and cubic coefficients of the three arms

    V_rho(k) = U(k) Q_h G_{phi_rho}(k) Q_h^dagger,   rho in {0, 1, 2},

at constant t = 3/8, with sin(phi_rho) = (1 - rho) 35/128.

Inherited definitions (reports/2026-11-26--dispersive-horizon-three-step-transfer.md
Sec. 2 and Sec. 4), restated here, not imported:
    C(beta) = exp(-i beta sigma_y),  S(k) = diag(e^{ik}, e^{-ik}),
    L_-(k) = e^{-ik} I,  W = S C(theta) S C(theta) S C(-2 theta),
    U = L_- W^2,  t = cos(theta)^2,  Floquet eigenvalues written e^{+i Omega}.
Gate definitions: S_A(k) = e^{ikA} implemented as e^{ik} P_+^A + e^{-ik} P_-^A
(the conditional shift of S in the eigenbasis of A), B = cos(phi) X + sin(phi) Z,
G_phi = [[S_X, S_B], S_X^{-1}], [A, B] = A B A^{-1} B^{-1},
Q_h = (u_+(0), u_-(0)) with u_pm = C(theta) e_pm (dynamic-defect report).

All symbols are Laurent polynomials in z = e^{ik} with entries in
Q(sqrt(3/8), sqrt(5/8), sqrt(15159)); k-series are exact truncations.
No floating point. Fails closed.

  S1  inherited symbol: W(0) = I; (1/2) tr W(k) = A cos 3k + (1 - A) cos k,
      A = t(2t - 1) (inherited dispersion relation); U unitary.
  S2  first-order eigenproblem at k = 0: U(0) = I (degenerate), V = -i U'(0)
      has simple eigenvalues 0 = 8t - 3 and -2 = -(8t - 1); u_+ = C(theta) e_1
      and u_- = C(theta) e_2 are the eigenvectors; so Q_h = C(theta_h).
  S3  added factor: each S_A unitary of range 1; G_phi unitary, Laurent degree
      at most 10 in z; G_phi(k) = I - 4 i sin(phi) Z k^3 + O(k^4) exactly
      (no k, k^2 terms), for symbolic sin(phi) on the circle and for each arm.
  S4  route 1, characteristic equation: for each arm, Omega_+(k) through k^3
      from lambda^2 - tr(V) lambda + det(V) = 0 with lambda = e^{i Omega},
      branch fixed by Omega_+'(0) = 0 (the other root has slope -2).
      Require coefficients (0, 0, gamma_rho) with gamma = (0, 35/32, 35/16).
  S5  arms agree with U through degree two as matrices: V_rho(k) - U(k) = O(k^3).
  S6  route 2, projection: Delta gamma_rho = -i u_+^dag Q_h G3 Q_h^dag u_+ with
      G3 the k^3 matrix coefficient; equals gamma_rho - 35/32. Off-diagonal
      u_-^dag Q_h G3 Q_h^dag u_+ = 0 (diagonal in the horizon frame).

What it does not certify: anything away from t = 3/8; the variable-profile
walk; the transfer, channel or detector obligations (Steps 1-3 of the gate);
the k^4 and higher terms of G_phi beyond its Laurent degree.
"""
import sys
import time

import sympy as sp
from sympy import I, Matrix, Rational as R, eye, sqrt

T0 = time.perf_counter()
checks = []


def ok(label, cond):
    if not cond:
        raise AssertionError(label)
    checks.append(label)
    print(f'PASS {label}  [{time.perf_counter() - T0:.1f}s]', flush=True)


z, k = sp.symbols('z k')
N = 5                                   # keep terms through k^N
X = Matrix([[0, 1], [1, 0]])
Y = Matrix([[0, -I], [I, 0]])
Z = Matrix([[1, 0], [0, -1]])


def C(c, s):                            # C(beta) with cos beta = c, sin beta = s
    return Matrix([[c, -s], [s, c]])


def simp(M):
    return M.applyfunc(lambda e: sp.radsimp(sp.expand(e)))


def zseries(M):
    """Exact truncation through k^N of a Laurent-polynomial matrix in z = e^{ik}."""
    ez = sum((I * k)**n / sp.factorial(n) for n in range(N + 1))
    ezi = sum((-I * k)**n / sp.factorial(n) for n in range(N + 1))

    def one(e):
        e = sp.expand(e)
        p = sp.Poly(sp.expand(e * z**20), z)
        out = 0
        for (deg,), c in p.terms():
            m = deg - 20
            base = ez**m if m >= 0 else ezi**(-m)
            out += c * base
        q = sp.Poly(sp.expand(out), k)
        return sum(sp.radsimp(q.coeff_monomial(k**n)) * k**n for n in range(N + 1))
    return M.applyfunc(one)


def coeff(M, n):
    return M.applyfunc(lambda e: sp.radsimp(sp.expand(e).coeff(k, n)))


_w = sp.Symbol('w', real=True)          # placeholder so conjugate() leaves it fixed


def adj_z(M):                           # adjoint on the unit circle: conj coefficients, z -> 1/z
    return M.T.applyfunc(lambda e: sp.expand(sp.conjugate(e.subs(z, _w)).subs(_w, 1 / z)))


def is_zero(M):
    return all(sp.radsimp(sp.expand(e)) == 0 for e in M)


# ---------------------------------------------------------------- S1
t = R(3, 8)
ct, st = sqrt(t), sqrt(1 - t)           # cos theta, sin theta, theta in (0, pi/2)
c2, s2 = 2 * t - 1, 2 * ct * st          # cos 2theta, sin 2theta
S = Matrix([[z, 0], [0, 1 / z]])
Ct, Cm2 = C(ct, st), C(c2, -s2)
W = simp(S * Ct * S * Ct * S * Cm2)
U = simp(W * W / z)
ok('S1 W(z=1) = I', is_zero(W.subs(z, 1) - eye(2)))
A = t * (2 * t - 1)
fz = A * (z**3 + z**-3) / 2 + (1 - A) * (z + 1 / z) / 2
ok('S1 (1/2) tr W = A cos 3k + (1-A) cos k  (inherited dispersion relation)',
   sp.expand(W.trace() / 2 - fz) == 0)
ok('S1 U unitary on |z| = 1', is_zero(simp(adj_z(U) * U) - eye(2)))

Uk = zseries(U)
U0, U1 = coeff(Uk, 0), coeff(Uk, 1)
ok('S2 U(0) = I (two sheets degenerate at k = 0)', is_zero(U0 - eye(2)))
V = simp(-I * U1)
up, um = Ct * Matrix([1, 0]), Ct * Matrix([0, 1])
v, vm = 8 * t - 3, -(8 * t - 1)
ok('S2 V u_+ = (8t-3) u_+ = 0', is_zero(simp(V * up - v * up)) and v == 0)
ok('S2 V u_- = -(8t-1) u_- = -2 u_-', is_zero(simp(V * um - vm * um)) and vm == -2)
ok('S2 eigenvalues of V simple (0 != -2)', v != vm)
Qh = Ct
ok('S2 Q_h = (u_+, u_-) = C(theta_h), real orthogonal',
   is_zero(Qh[:, 0] - up) and is_zero(Qh[:, 1] - um) and is_zero(simp(Qh.T * Qh) - eye(2)))


# ---------------------------------------------------------------- S3
def proj(Ah):
    return (eye(2) + Ah) / 2, (eye(2) - Ah) / 2


def S_of(Ah):
    Pp, Pm = proj(Ah)
    return simp(z * Pp + Pm / z), simp(Pp / z + z * Pm)   # S_A, S_A^{-1}


def comm(a, ai, b, bi):
    return simp(a * b * ai * bi)


def G_of(cphi, sphi):
    Bm = cphi * X + sphi * Z
    SX, SXi = S_of(X)
    SB, SBi = S_of(Bm)
    K1 = comm(SX, SXi, SB, SBi)
    K1i = comm(SB, SBi, SX, SXi)             # inverse of [S_X, S_B]
    return simp(K1 * SXi * K1i * SX), (SX, SXi, SB, SBi, Bm)


cs, ss = sp.symbols('c s')
Gsym, (SX, SXi, SBs, SBis, Bs) = G_of(cs, ss)
Gsym_c = Gsym.applyfunc(lambda e: sp.expand(sp.expand(e).subs(cs**2, 1 - ss**2)))
# reduce higher powers of c
Gsym_c = Gsym_c.applyfunc(lambda e: sp.expand(sp.rem(sp.Poly(e, cs), sp.Poly(cs**2 + ss**2 - 1, cs)).as_expr()))
ok('S3 S_X unitary, S_X S_X^{-1} = I, range 1',
   is_zero(simp(SX * SXi) - eye(2)) and is_zero(simp(adj_z(SX) * SX) - eye(2)))
Gk_sym = zseries(Gsym_c)
G1, G2, G3 = (coeff(Gk_sym, n).applyfunc(
    lambda e: sp.expand(sp.rem(sp.Poly(sp.expand(e), cs), sp.Poly(cs**2 + ss**2 - 1, cs)).as_expr()))
    for n in (1, 2, 3))
ok('S3 G_phi(0) = I (symbolic phi)', is_zero(coeff(Gk_sym, 0) - eye(2)))
ok('S3 G_phi has no k and no k^2 term (symbolic phi)', is_zero(G1) and is_zero(G2))
ok('S3 k^3 coefficient of G_phi = -4 i sin(phi) Z (symbolic phi)',
   is_zero(simp(G3 + 4 * I * ss * Z)))

GAMMA = {0: R(0), 1: R(35, 32), 2: R(35, 16)}
arms = {}
for rho in (0, 1, 2):
    sphi = (1 - rho) * R(35, 128)
    cphi = sqrt(1 - sphi**2)
    if rho == 1:
        Vr = U                               # gate: use U_L directly
        G = eye(2)
    else:
        G, (SXr, SXir, SB, SBi, Bm) = G_of(cphi, sphi)
        ok(f'S3 rho={rho}: B Hermitian involution, S_B unitary range 1',
           is_zero(simp(Bm * Bm) - eye(2)) and is_zero(simp(adj_z(SB) * SB) - eye(2)))
        ok(f'S3 rho={rho}: G unitary on |z| = 1', is_zero(simp(adj_z(G) * G) - eye(2)))
        degs = [sp.Poly(sp.expand(e * z**20), z) for e in G if sp.expand(e) != 0]
        maxdeg = max(max(abs(d - 20) for (d,) in p.monoms()) for p in degs)
        ok(f'S3 rho={rho}: Laurent degree of G in z is {maxdeg} <= 10', maxdeg <= 10)
        Vr = simp(U * Qh * G * Qh.T)         # Q_h real orthogonal: Q_h^dag = Q_h^T
    arms[rho] = (sphi, G, zseries(Vr) if rho != 1 else Uk)

# ---------------------------------------------------------------- S4 + S5
a1, a2, a3, a4 = sp.symbols('a1:5')
Om = a1 * k + a2 * k**2 + a3 * k**3 + a4 * k**4


def trunc(e, n=N):
    q = sp.Poly(sp.expand(e), k)
    return sum(q.coeff_monomial(k**j) * k**j for j in range(n + 1))


lam = trunc(sum((I * Om)**n / sp.factorial(n) for n in range(N + 1)))
results = {}
for rho in (0, 1, 2):
    sphi, G, Vk = arms[rho]
    tr = trunc(Vk.trace())
    dt = trunc(sp.expand(Vk[0, 0] * Vk[1, 1] - Vk[0, 1] * Vk[1, 0]))
    res = sp.Poly(trunc(sp.expand(lam**2 - tr * lam + dt)), k)
    cfs = [sp.radsimp(sp.expand(res.coeff_monomial(k**j))) for j in range(N + 1)]
    ok(f'S4 rho={rho}: orders k^0, k^1 vanish identically', cfs[0] == 0 and sp.expand(cfs[1]) == 0)
    r1 = sp.solve(cfs[2], a1)
    ok(f'S4 rho={rho}: order k^2 gives slopes {sorted(r1)} = [-2, 0]', sorted(r1) == [-2, 0])
    s1 = {a1: 0}                              # branch of the + sheet: slope 8t-3 = 0
    e3 = sp.expand(cfs[3].subs(s1))
    r2 = sp.solve(e3, a2)
    ok(f'S4 rho={rho}: order k^3 linear in a2 with unique root', len(r2) == 1)
    s2_ = {a1: 0, a2: sp.radsimp(r2[0])}
    e4 = sp.expand(cfs[4].subs(s2_))
    r3 = sp.solve(e4, a3)
    ok(f'S4 rho={rho}: order k^4 linear in a3 with unique root', len(r3) == 1)
    g = sp.nsimplify(sp.radsimp(r3[0]))
    results[rho] = (s2_[a2], g)
    print(f'     rho={rho}: Omega_+ = 0*k + ({s2_[a2]}) k^2 + ({g}) k^3 + O(k^4)')
    ok(f'S4 rho={rho}: Omega_+ coefficients (0, 0, {GAMMA[rho]})',
       s2_[a2] == 0 and sp.simplify(g - GAMMA[rho]) == 0)

for rho in (0, 2):
    D = arms[rho][2] - Uk
    ok(f'S5 rho={rho}: V_rho(k) - U(k) has no k^0, k^1, k^2 terms',
       all(is_zero(coeff(D, n)) for n in (0, 1, 2)))

# ---------------------------------------------------------------- S6
for rho in (0, 2):
    sphi, G, _ = arms[rho]
    G3r = coeff(zseries(G), 3)
    Gh = simp(Qh * G3r * Qh.T)
    dg = sp.radsimp(sp.expand(-I * (up.T * Gh * up)[0, 0]))
    off = sp.radsimp(sp.expand((um.T * Gh * up)[0, 0]))
    print(f'     rho={rho}: projected Delta gamma = {dg}, off-diagonal = {off}')
    ok(f'S6 rho={rho}: projected Delta gamma = gamma_rho - 35/32 = {GAMMA[rho] - R(35, 32)}',
       sp.simplify(dg - (GAMMA[rho] - R(35, 32))) == 0)
    ok(f'S6 rho={rho}: Q_h G3 Q_h^dag diagonal in (u_+, u_-)', off == 0)

print(f'\nAll {len(checks)} checks passed.')
sys.exit(0)
