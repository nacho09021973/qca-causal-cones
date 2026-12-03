"""Exact verifier for Step 0 of theory/DISPERSIVE_HORIZON_V0_SURVIVING_TERM_GATE.md
(frozen at b3202f5): first nonzero coefficient c_n, n >= 4, of the horizon
+ sheet phase Omega_+(k) of V_0 = U Q_h G_{phi_0} Q_h^T at t = 3/8, with U as
control.

Imports scripts/verify_dispersive_horizon_cubic_readout_step0.py read-only (its
39 checks run first) for the exact Laurent symbols U(z), Q_h and G_{phi_rho}(z),
z = e^{ik}; nothing in that file is changed. Exact SymPy, no floating point.
Fails closed.

  C1  control rho = 1, route 1 (characteristic equation): Omega_+ of U through
      k^7, branch slope 0; coefficients of k^2, k^4, k^6 zero, k^3 = 35/32.
  C2  control, route E: Omega = -k + 2E with cos E = A cos 3k + (1-A) cos k,
      E odd, E'(0) = 4t - 1 > 0 (three-step transfer report Sec. 5); the k^5
      and k^7 coefficients agree with C1.
  P1  rho = 0, route 1: Omega_+ of V_0 through k^7; zero through k^3.
  P2  rho = 0, route 2 (independent algorithm): V(k) = I + k A(k), A(0) = iV
      with simple eigenvalues 0 and -2i; Rayleigh-Schrodinger series of the
      eigenvalue mu(k) of A(k) from u_+ (normal A(0), normalization
      u_+^dag psi = 1); lambda = 1 + k mu, Omega = -i log lambda. Must agree
      with P1 through k^7. Same route repeated on the control.
  P3  substitution: the P1 series satisfies the exact characteristic equation
      through order k^8 (truncation consistency).
  V   verdict: first nonzero c_n among n = 4..7 for rho = 0.

What it does not certify: anything at t != 3/8 or for the variable profile;
any detector statement; orders above k^7.
"""
import importlib.util
import pathlib
import sys
import time

import sympy as sp
from sympy import I, Rational as R, eye

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location(
    'cubic_step0', HERE / 'verify_dispersive_horizon_cubic_readout_step0.py')
s0 = importlib.util.module_from_spec(spec)
try:
    spec.loader.exec_module(s0)          # runs the 39 reviewed-path checks
except SystemExit as e:
    if e.code not in (0, None):
        raise

T0 = time.perf_counter()
checks = []


def ok(label, cond):
    if not cond:
        raise AssertionError(label)
    checks.append(label)
    print(f'PASS {label}  [{time.perf_counter() - T0:.1f}s]', flush=True)


z, k = s0.z, s0.k
NK = 8                                   # series kept through k^NK
NO = 7                                   # phase coefficients wanted through k^NO


def rs(e):
    return sp.radsimp(sp.expand(e))


def zser(M):
    """Exact truncation through k^NK of a Laurent-polynomial matrix in z = e^{ik}."""
    ez = sum((I * k)**n / sp.factorial(n) for n in range(NK + 1))
    ezi = sum((-I * k)**n / sp.factorial(n) for n in range(NK + 1))
    pw = {}

    def zpow(m):
        if m not in pw:
            base = ez if m >= 0 else ezi
            acc = sp.Integer(1)
            for _ in range(abs(m)):
                acc = trunc(sp.expand(acc * base))
            pw[m] = acc
        return pw[m]

    def one(e):
        e = sp.expand(e)
        if e == 0:
            return sp.Integer(0)
        p = sp.Poly(sp.expand(e * z**30), z)
        out = 0
        for (deg,), c in p.terms():
            out += c * zpow(deg - 30)
        return trunc(sp.expand(out))
    return M.applyfunc(one)


def trunc(e, n=NK):
    e = sp.expand(e)
    if e == 0:
        return sp.Integer(0)
    q = sp.Poly(e, k)
    return sum(rs(q.coeff_monomial(k**j)) * k**j for j in range(n + 1))


def coef(e, n):
    return rs(sp.expand(e).coeff(k, n))


t = R(3, 8)
U = s0.U
Qh = s0.Qh
up, um = s0.up, s0.um
G0 = s0.arms[0][1]
V0 = s0.simp(U * Qh * G0 * Qh.T)
ser = {1: zser(U), 0: zser(V0)}


# ---------------------------------------------------------------- route 1
def route1(Vk):
    a = sp.symbols(f'a1:{NO + 2}')
    Om = sum(a[n - 1] * k**n for n in range(1, NO + 2))
    lam = trunc(sum((I * Om)**n / sp.factorial(n) for n in range(NK + 1)))
    tr = trunc(Vk.trace())
    dt = trunc(Vk[0, 0] * Vk[1, 1] - Vk[0, 1] * Vk[1, 0])
    res = trunc(lam**2 - tr * lam + dt)
    cfs = [coef(res, j) for j in range(NK + 1)]
    if not (cfs[0] == 0 and cfs[1] == 0):
        raise AssertionError('route 1: orders 0, 1 do not vanish')
    r1 = sp.solve(cfs[2], a[0])
    if sorted(r1) != [-2, 0]:
        raise AssertionError(f'route 1: slopes {r1}')
    sol = {a[0]: sp.Integer(0)}           # + sheet: slope 8t - 3 = 0
    for n in range(2, NO + 1):            # a_n from order k^{n+1}
        en = sp.expand(cfs[n + 1].subs(sol))
        rn = sp.solve(en, a[n - 1])
        if len(rn) != 1:
            raise AssertionError(f'route 1: order k^{n + 1} not uniquely solvable')
        sol[a[n - 1]] = rs(rn[0])
    om = [sp.Integer(0)] + [sol[a[n - 1]] for n in range(1, NO + 1)]
    # P3: substitute back with a_{NO+1} free, residual through k^NK
    back = sp.expand(res.subs(sol))
    resid = [coef(back, j) for j in range(NK + 1)]
    return om, resid


# ---------------------------------------------------------------- route 2
def route2(Vk):
    Vm = [Vk.applyfunc(lambda e: coef(e, j)) for j in range(NK + 1)]
    if not s0.is_zero(Vm[0] - eye(2)):
        raise AssertionError('route 2: V(0) != I')
    A = [Vm[j + 1] for j in range(NK)]    # A(k) = sum A_j k^j
    A0 = A[0]
    mu0 = rs((up.T * A0 * up)[0, 0])
    mum = rs((um.T * A0 * um)[0, 0])
    if not (s0.is_zero(s0.simp(A0 * up - mu0 * up)) and s0.is_zero(s0.simp(A0 * um - mum * um))):
        raise AssertionError('route 2: u_pm not eigenvectors of A(0)')
    gap = rs(mum - mu0)
    mu, psi = [mu0], [up]
    for j in range(1, NK):
        rhs = sp.zeros(2, 1)
        for m in range(1, j + 1):
            rhs += -A[m] * psi[j - m]
        for m in range(1, j):
            rhs += mu[m] * psi[j - m]
        # (A0 - mu0) psi_j = rhs + mu_j psi_0 ; project on u_+ (A0 normal, real frame)
        mj = rs(-(up.T * rhs)[0, 0])
        cm = rs((um.T * (rhs + mj * up))[0, 0] / gap)
        mu.append(mj)
        psi.append(s0.simp(cm * um))
    muk = sum(mu[j] * k**j for j in range(NK))
    lam = 1 + k * muk
    x = trunc(lam - 1)
    logl = trunc(sum((-1)**(n + 1) * x**n / n for n in range(1, NK + 1)))
    Om = trunc(-I * logl)
    return [coef(Om, n) for n in range(NO + 1)], mu0, gap


# ---------------------------------------------------------------- control
om1, res1 = route1(ser[1])
print('     control U:  Omega_+ =', ' + '.join(f'({om1[n]}) k^{n}' for n in range(1, NO + 1)))
ok('C1 control: k^3 coefficient = 35/32', om1[3] == R(35, 32))
ok('C1 control: k, k^2, k^4, k^6 coefficients zero',
   all(om1[n] == 0 for n in (1, 2, 4, 6)))
ok('P3 control: route-1 series satisfies the characteristic equation through k^8',
   all(r == 0 for r in res1[:NK + 1]))

a_, b_, c_, d_ = sp.symbols('e1 e3 e5 e7')
Eser = a_ * k + b_ * k**3 + c_ * k**5 + d_ * k**7
A_ = t * (2 * t - 1)
fser = trunc(A_ * sum((-1)**n * (3 * k)**(2 * n) / sp.factorial(2 * n) for n in range(5))
             + (1 - A_) * sum((-1)**n * k**(2 * n) / sp.factorial(2 * n) for n in range(5)))
cE = trunc(sum((-1)**n * Eser**(2 * n) / sp.factorial(2 * n) for n in range(5)))
eqs = [coef(cE - fser, j) for j in (2, 4, 6, 8)]
sa = [s for s in sp.solve(eqs[0], a_) if s.is_positive]
ok('C2 E\'(0) = 4t - 1 = 1/2 (positive branch)', sa == [4 * t - 1])
solE = {a_: sa[0]}
for sym, eq in ((b_, eqs[1]), (c_, eqs[2]), (d_, eqs[3])):
    r = sp.solve(sp.expand(eq.subs(solE)), sym)
    if len(r) != 1:
        raise AssertionError('C2 E series not unique')
    solE[sym] = rs(r[0])
omE = {1: -1 + 2 * solE[a_], 3: 2 * solE[b_], 5: 2 * solE[c_], 7: 2 * solE[d_]}
print('     control E-route: slope', omE[1], ', k^3', omE[3], ', k^5', omE[5], ', k^7', omE[7])
ok('C2 E-route slope 0 and k^3 = 35/32', omE[1] == 0 and omE[3] == R(35, 32))
ok('C2 control k^5 agrees between routes', sp.simplify(omE[5] - om1[5]) == 0)
ok('C2 control k^7 agrees between routes', sp.simplify(omE[7] - om1[7]) == 0)

om1b, mu0c, gapc = route2(ser[1])
ok('P2 control: route 2 has mu(0) = 0, gap -2i', mu0c == 0 and gapc == -2 * I)
ok('P2 control: route 2 agrees with route 1 through k^7',
   all(sp.simplify(om1b[n] - om1[n]) == 0 for n in range(NO + 1)))

# ---------------------------------------------------------------- primary
om0, res0 = route1(ser[0])
print('     V_0:        Omega_+ =', ' + '.join(f'({om0[n]}) k^{n}' for n in range(1, NO + 1)))
ok('P1 V_0: coefficients through k^3 are zero (consistent with cubic Step 0)',
   all(om0[n] == 0 for n in (1, 2, 3)))
ok('P3 V_0: route-1 series satisfies the characteristic equation through k^8',
   all(r == 0 for r in res0[:NK + 1]))
om0b, mu00, gap0 = route2(ser[0])
ok('P2 V_0: route 2 has mu(0) = 0, gap -2i', mu00 == 0 and gap0 == -2 * I)
ok('P2 V_0: route 2 agrees with route 1 through k^7',
   all(sp.simplify(om0b[n] - om0[n]) == 0 for n in range(NO + 1)))

# ---------------------------------------------------------------- verdict
for n in range(4, NO + 1):
    print(f'     c_{n}(V_0) = {om0[n]}' + (f'  ~ {sp.N(om0[n], 12)} [orientation only]' if om0[n] != 0 else ''))
xx = sp.Symbol('x')
nonzero = {}
for n in range(4, NO + 1):
    mp_ = sp.minimal_polynomial(om0[n], xx) if om0[n] != 0 else xx
    nonzero[n] = (mp_ != xx)
    print(f'     minimal polynomial of c_{n}: {mp_}')
lead = next((n for n in range(4, NO + 1) if nonzero[n]), None)
ok('V zero/nonzero of each c_n, n = 4..7, decided by its exact minimal polynomial',
   all((om0[n] == 0) == (not nonzero[n]) for n in range(4, NO + 1)))
verdict = f'LEADING_TERM_K{lead}' if lead else 'OPEN_AFTER_ORDER_7'
print(f'\nVERDICT (author, unreviewed): {verdict}')
print(f'All {len(checks)} checks passed (after the 39 cubic Step 0 checks).')
sys.exit(0)
