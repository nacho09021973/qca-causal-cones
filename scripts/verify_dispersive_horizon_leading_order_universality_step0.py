"""Exact verifier for Step 0 of
theory/DISPERSIVE_HORIZON_LEADING_ORDER_UNIVERSALITY_GATE.md (frozen at 8625fbb).

Items (gate numbering):
  0.1  Profiles t_a(y) = 3/8 + tanh(y)/16 and t_b(y) = 3/8 + y/(16 sqrt(1+y^2)):
       class conditions 1-3 for V_0 with either profile: M_y(0) = I; first-order
       velocities v = 8t - 3, v_- = -(8t - 1) for symbolic coin angle (the added
       constant factors have no k^1 term); exact ranges t in (5/16, 7/16), hence
       v - v_- = 16t - 4 > 1 and |v_-| = 8t - 1 > 3/2; v(0) = 0, v'(0) = 1/2 for
       both; v(y) != 0 for y != 0; t_a - t_b = y^3/96 + O(y^5).
  0.2  V_0^(q) = V_0 Q_h T4(B_q) Q_h^T, B_q = (4/5)X + (3/5)Z: T4 = I + 16 i q Z k^5
       + O(k^6); slopes 0, -2; c2 = c3 = c4 = 0; c5^(q) = c5 + 48/5 exactly; sign of
       the scalar generator.
  0.3  W = V_0 Q_h T4(B) Q_h^T, q = -c5/16 (septic construction, fresh code):
       c2..c6 = 0, c8 = 0; c7 by the characteristic equation and by
       -([z^8] tr W - 2^8/8!)/2; 234.79415955 < c7 < 234.79415957.
  0.4  tau_* = c_n lambda^-n/(n kappa) from the dilation integral; U3 rescaling
       lambda_q^5 = c5^(q)/c5 gives tau_* = (2/5) c5 for both; U4 tau_* = 2 c7/7.
Control: U at the horizon gives 35/32, -1897/2048, 218161/196608 at k^3, k^5, k^7
(values of verify_dispersive_horizon_v0_surviving_term.py); V_0 gives
c5 = 9793/2048 + 315 sqrt(25265)/16384.

Arithmetic: exact rationals in Q(i, sqrt6, sqrt10, sqrt15159)(r), r^2 = 1 - q^2 for
the septic q, with sqrt25265 = sqrt6 sqrt10 sqrt15159 / 6; series in k through k^9.
SymPy for the symbolic items 0.1 and 0.4; mpmath iv (outward rounding) only for the
c7 enclosure. Imports nothing from scripts/. Fails closed.

Does not certify: Lemmas U-A, U-B, U-C, endpoints, the scalar limit, or any
detector statement; anything at y != 0 beyond first order in k.
"""
import sys
import time
from fractions import Fraction as F
from math import comb

import sympy as sp

T0 = time.perf_counter()
checks = []


def ok(label, cond):
    if not cond:
        print(f'FAIL {label}', flush=True)
        sys.exit(1)
    checks.append(label)
    print(f'PASS {label}  [{time.perf_counter() - T0:.1f}s]', flush=True)


# ===================================================================== ring
# key: (n, ei, ea, eb, ep, er) with n the power of k
N = 9
C5_0, C5_1 = F(9793, 2048), F(315, 16384)          # c5 = C5_0 + C5_1 sqrt25265
QS_0, QS_1 = -C5_0 / 16, -C5_1 / 16                # septic q = QS_0 + QS_1 sqrt25265
R2_0 = 1 - (QS_0 ** 2 + QS_1 ** 2 * 25265)         # r^2 = R2_0 + R2_1 sqrt25265
R2_1 = -2 * QS_0 * QS_1


def _acc(d, key, c):
    if c:
        v = d.get(key, 0) + c
        if v:
            d[key] = v
        else:
            d.pop(key, None)


def _red(n, ei, ea, eb, ep, er, c, out):
    if ei > 1:
        c *= (-1) ** (ei // 2); ei %= 2
    if er > 1:
        m, er = er // 2, er % 2
        for j in range(m + 1):     # r^2 = R2_0 + (R2_1/6) a b p
            _red(n, ei, ea + j, eb + j, ep + j, er,
                 c * comb(m, j) * R2_0 ** (m - j) * (R2_1 / 6) ** j, out)
        return
    if ea > 1:
        c *= F(6) ** (ea // 2); ea %= 2
    if eb > 1:
        c *= F(10) ** (eb // 2); eb %= 2
    if ep > 1:
        c *= F(15159) ** (ep // 2); ep %= 2
    _acc(out, (n, ei, ea, eb, ep, er), c)


def mul(x, y):
    out = {}
    for kx, cx in x.items():
        for ky, cy in y.items():
            n = kx[0] + ky[0]
            if n <= N:
                _red(n, *[kx[i] + ky[i] for i in range(1, 6)], cx * cy, out)
    return out


def add(*xs):
    out = {}
    for x in xs:
        for kk, c in x.items():
            _acc(out, kk, c)
    return out


def sc(c, x):
    return {kk: c * v for kk, v in x.items()} if c else {}


def el(c=1, n=0, ei=0, ea=0, eb=0, ep=0, er=0):
    return {(n, ei, ea, eb, ep, er): F(c)} if c else {}


ONE, ZERO, I_ = el(1), {}, el(1, ei=1)
SQ6, SQ10, SQP, R_ = el(1, ea=1), el(1, eb=1), el(1, ep=1), el(1, er=1)
SQS = sc(F(1, 6), mul(SQ6, mul(SQ10, SQP)))        # sqrt25265
C5 = add(el(C5_0), sc(C5_1, SQS))


def fact(n):
    return 1 if n < 2 else n * fact(n - 1)


COS = add(*[el(F((-1) ** (j // 2), fact(j)), n=j) for j in range(0, N + 1, 2)])
SIN = add(*[el(F((-1) ** ((j - 1) // 2), fact(j)), n=j) for j in range(1, N + 1, 2)])
ISIN = mul(I_, SIN)
EMIK = add(COS, sc(-1, ISIN))


def coeff(x, n):
    return {kk: v for kk, v in x.items() if kk[0] == n}


def at0(x):                     # move a degree-n coefficient to degree 0
    return {(0,) + kk[1:]: v for kk, v in x.items()}


# 2x2 matrices
def mm(A, B):
    return [[add(mul(A[i][0], B[0][j]), mul(A[i][1], B[1][j])) for j in range(2)] for i in range(2)]


def prod(*Ms):
    out = Ms[0]
    for M in Ms[1:]:
        out = mm(out, M)
    return out


def tr_(M):
    return add(M[0][0], M[1][1])


def det_(M):
    return add(mul(M[0][0], M[1][1]), sc(-1, mul(M[0][1], M[1][0])))


def transpose(M):
    return [[M[0][0], M[1][0]], [M[0][1], M[1][1]]]


def mzero(M):
    return all(not M[i][j] for i in range(2) for j in range(2))


def msub(A, B):
    return [[add(A[i][j], sc(-1, B[i][j])) for j in range(2)] for i in range(2)]


def mcoeff(M, n):
    return [[at0(coeff(M[i][j], n)) for j in range(2)] for i in range(2)]


ID = [[ONE, ZERO], [ZERO, ONE]]
X_ = [[ZERO, ONE], [ONE, ZERO]]
Z_ = [[ONE, ZERO], [ZERO, el(-1)]]


def S(A, sign=1):               # exp(i sign k A), A real symmetric involution
    s = ISIN if sign == 1 else sc(-1, ISIN)
    return [[add(mul(COS, ID[i][j]), mul(s, A[i][j])) for j in range(2)] for i in range(2)]


def rot(c, s):                  # first column (c, s)
    return [[c, sc(-1, s)], [s, c]]


def comm(a, ai, b, bi):
    return prod(a, b, ai, bi)


# horizon coins, t = 3/8: cos theta = sqrt6/4, sin theta = sqrt10/4
CT, ST = sc(F(1, 4), SQ6), sc(F(1, 4), SQ10)
Cth = rot(CT, ST)
Cm2 = rot(el(F(-1, 4)), sc(F(-1, 8), mul(SQ6, SQ10)))   # C(-2 theta)
SZ = S(Z_)
inner = prod(SZ, Cth, SZ, Cth, SZ, Cm2)
U = [[mul(EMIK, e) for e in row] for row in mm(inner, inner)]
QH, QHT = Cth, transpose(Cth)

SX, SXi = S(X_, 1), S(X_, -1)
B0 = [[el(F(35, 128)), sc(F(1, 128), SQP)], [sc(F(1, 128), SQP), el(F(-35, 128))]]
SB0, SB0i = S(B0, 1), S(B0, -1)
K = comm(SX, SXi, SB0, SB0i)
Ki = comm(SB0, SB0i, SX, SXi)
G = prod(K, SXi, Ki, SX)                                 # [[S_X,S_B0],S_X^{-1}]
V0 = prod(U, QH, G, QHT)


def tower(Bm):
    T, Ti = S(Bm, 1), S(Bm, -1)
    for _ in range(4):
        T, Ti = prod(SX, T, SXi, Ti), prod(T, SX, Ti, SXi)
    return T, Ti


def bmat(c, s):                 # c X + s Z
    return [[s, c], [c, sc(-1, s)]]


Bq = bmat(el(F(4, 5)), el(F(3, 5)))
T4q, T4qi = tower(Bq)
V0q = prod(V0, QH, T4q, QHT)

QS = add(el(QS_0), sc(QS_1, SQS))
Bs = bmat(R_, QS)
T4s, T4si = tower(Bs)
W = prod(V0, QH, T4s, QHT)


def expser(x):
    out, term = ONE, ONE
    for j in range(1, N + 1):
        term = sc(F(1, j), mul(term, x))
        out = add(out, term)
    return out


def branch(M, NO):
    trM, dM = tr_(M), det_(M)

    def resid(a):
        Om = add(*[mul(a[n], el(1, n=n)) for n in range(1, len(a))])
        lam = expser(mul(I_, Om))
        return add(mul(lam, lam), sc(-1, mul(trM, lam)), dM)
    for x in (0, -2):
        rr = resid([ZERO, el(x)])
        if any(coeff(rr, n) for n in range(3)):
            return None
    if not coeff(resid([ZERO, el(1)]), 2):
        return None
    a = [ZERO, ZERO]
    for n in range(2, NO + 1):
        r0 = coeff(resid(a + [ZERO]), n + 1)
        lin = add(coeff(resid(a + [ONE]), n + 1), sc(-1, r0))
        if lin != {(n + 1, 0, 0, 0, 0, 0): F(-2)}:
            return None
        a.append(sc(F(1, 2), at0(r0)))
    rr = resid(a)
    if any(coeff(rr, n) for n in range(NO + 2)):
        return None
    return a


# ===================================================================== checks
ok('ring: B0^2 = I, B_q^2 = I, B^2 = I (septic)',
   all(mzero(msub(mm(B, B), ID)) for B in (B0, Bq, Bs)))
ok('T4(B_q), T4(B) inverses are exact', mzero(msub(mm(T4q, T4qi), ID)) and mzero(msub(mm(T4s, T4si), ID)))
for name, M in (('U', U), ('V0', V0), ('V0q', V0q), ('W', W)):
    ok(f'{name}: det = e^(-2ik) through k^{N}', not add(det_(M), sc(-1, expser(sc(-2, mul(I_, el(1, n=1)))))))
    ok(f'{name}: value I at k = 0', mzero(msub(mcoeff(M, 0), ID)))
    ok(f'{name}: k^n coefficients in i^n R (W(-k) = conj W(k))',
       all((kk[0] - kk[1]) % 2 == 0 for row in M for e in row for kk in e))

# ---- 0.1 profiles and first-order symbol
ok('0.1 added factors have no k^1..k^2 term (G) and no k^1..k^4 term (T4)',
   all(mzero(mcoeff(G, n)) for n in (1, 2)) and
   all(mzero(mcoeff(T, n)) for T in (T4q, T4s) for n in (1, 2, 3, 4)))
ok('0.1 V0, V0q, W have the same k^1 coefficient as U (first-order symbol inherited)',
   all(mzero(msub(mcoeff(M, 1), mcoeff(U, 1))) for M in (V0, V0q, W)))

z, k = sp.symbols('z k')
t = sp.symbols('t', positive=True)       # t = cos^2 theta in (0, 1)
y = sp.symbols('y', real=True)
c, s_ = sp.sqrt(t), sp.sqrt(1 - t)


def symC(cc, ss):
    return sp.Matrix([[cc, -ss], [ss, cc]])


Sz = sp.Matrix([[z, 0], [0, 1 / z]])
c2, s2 = 2 * c ** 2 - 1, 2 * c * s_
Win = Sz * symC(c, s_) * Sz * symC(c, s_) * Sz * symC(c2, -s2)
Usym = (Win * Win / z).applyfunc(sp.expand)
red = lambda e: sp.simplify(sp.expand(e))
U0 = Usym.subs(z, 1).applyfunc(red)
ok('0.1 frozen U symbol at k = 0 is I for every coin angle', U0 == sp.eye(2))
A1 = (Usym.diff(z).subs(z, 1)).applyfunc(sp.expand)     # dU/dk = i z dU/dz, at z = 1: i * A1
up, um = sp.Matrix([c, s_]), sp.Matrix([-s_, c])
ok('0.1 (U - I)/(ik) at k = 0: u_+ -> (8t - 3) u_+, u_- -> -(8t - 1) u_- with t = cos^2 theta',
   all(red(e) == 0 for e in (A1 * up - (8 * t - 3) * up)) and
   all(red(e) == 0 for e in (A1 * um + (8 * t - 1) * um)))

ta = sp.Rational(3, 8) + sp.tanh(y) / 16
tb = sp.Rational(3, 8) + y / (16 * sp.sqrt(1 + y ** 2))
for nm, tt in (('t_a', ta), ('t_b', tb)):
    d1 = sp.simplify(sp.diff(tt, y))
    ok(f'0.1 {nm}(0) = 3/8 (same horizon coins)', tt.subs(y, 0) == sp.Rational(3, 8))
    ok(f'0.1 {nm}: v = 8t - 3 has v(0) = 0 and kappa = v\'(0) = 1/2',
       (8 * tt - 3).subs(y, 0) == 0 and sp.simplify(8 * d1.subs(y, 0)) == sp.Rational(1, 2))
    ok(f'0.1 {nm}: limits 5/16 and 7/16 at -oo, +oo', sp.limit(tt, y, -sp.oo) == sp.Rational(5, 16)
       and sp.limit(tt, y, sp.oo) == sp.Rational(7, 16))
dta = sp.diff(ta, y)
dtb = sp.diff(tb, y)
ok('0.1 t_a\' = sech^2(y)/16 > 0', sp.simplify(dta - 1 / (16 * sp.cosh(y) ** 2)) == 0)
ok('0.1 t_b\' = 1/(16 (1+y^2)^(3/2)) > 0', sp.simplify(dtb - 1 / (16 * (1 + y ** 2) ** sp.Rational(3, 2))) == 0)
print('     note 0.1: strictly increasing with limits 5/16, 7/16, so t in (5/16, 7/16), '
      'v - v_- = 16t - 4 in (1, 3), |v_-| = 8t - 1 in (3/2, 5/2), v(y) != 0 for y != 0', flush=True)
ok('0.1 t_a - t_b = y^3/96 + O(y^5) (profiles differ at third order)',
   sp.expand(sp.series(ta - tb, y, 0, 5).removeO()) == y ** 3 / 96)

# ---- branches
aU = branch(U, 7)
ok('control U: slopes 0, -2 and series through k^7', aU is not None)
ok('control U: 35/32, -1897/2048, 218161/196608 at k^3, k^5, k^7; even orders 0',
   aU[3] == el(F(35, 32)) and aU[5] == el(F(-1897, 2048)) and aU[7] == el(F(218161, 196608))
   and all(not aU[n] for n in (2, 4, 6)))
aV = branch(V0, 7)
ok('control V0: c2 = c3 = c4 = 0, c5 = 9793/2048 + 315 sqrt25265/16384',
   aV is not None and all(not aV[n] for n in (2, 3, 4)) and aV[5] == C5)

ok('0.2 T4(B_q) k^5 coefficient = 16 i q Z = (48/5) i Z',
   mzero(msub(mcoeff(T4q, 5), [[el(F(48, 5), ei=1), ZERO], [ZERO, el(F(-48, 5), ei=1)]])))
aQ = branch(V0q, 7)
ok('0.2 V0q: slopes exactly 0 and -2', aQ is not None)
ok('0.2 V0q: c2 = c3 = c4 = 0 (cubic still cancelled)', all(not aQ[n] for n in (2, 3, 4)))
ok('0.2 V0q: c5^(q) = c5 + 48/5 exactly', aQ[5] == add(C5, el(F(48, 5))))
ok('0.2 V0q: c6 = 0', not aQ[6])
nn = sp.symbols('n', integer=True)
ok('0.2/0.3 sign: e^{i c_n k^n} with k = i d/dx is e^{i^(n+1) c_n d^n}: -c5 d^5 (n=5), +c7 d^7 (n=7)',
   sp.I ** 6 == -1 and sp.I ** 8 == 1)

aW = branch(W, 8)
ok('0.3 W: slopes exactly 0 and -2', aW is not None)
ok('0.3 W: c2..c6 = 0 (c3 = c5 = 0) and c8 = 0', all(not aW[n] for n in range(2, 7)) and not aW[8])
alt = add(sc(F(-1, 2), at0(coeff(tr_(W), 8))), el(F(2 ** 8, fact(8)) / 2))
ok('0.3 W: c7 (characteristic equation) = -([z^8] tr W - 2^8/8!)/2', alt == aW[7])
ok('0.3 W: c7 has no imaginary part', all(kk[1] == 0 for kk in aW[7]))

from mpmath import iv, mpf      # noqa: E402  (installed with SymPy)
iv.dps = 60
SQ = {2: iv.sqrt(6), 3: iv.sqrt(10), 4: iv.sqrt(15159)}
S25 = SQ[2] * SQ[3] * SQ[4] / 6
RI = iv.sqrt(iv.mpf(R2_0.numerator) / R2_0.denominator + iv.mpf(R2_1.numerator) / R2_1.denominator * S25)


def enclose(x):
    tot = iv.mpf(0)
    for kk, v in x.items():
        term = iv.mpf(v.numerator) / v.denominator
        for idx in (2, 3, 4):
            if kk[idx]:
                term *= SQ[idx]
        if kk[5]:
            term *= RI
        tot += term
    return tot


c7I = enclose(aW[7])
print('     c7 in', c7I, flush=True)
ok('0.3 W: 234.79415955 < c7 < 234.79415957', c7I.a > mpf('234.79415955') and c7I.b < mpf('234.79415957'))
c5I, c5qI = enclose(aV[5]), enclose(aQ[5])
print('     c5 in', c5I, '; c5^(q) in', c5qI, flush=True)
ok('0.2 c5 > 0 and c5^(q) > 0 (enclosures)', c5I.a > 0 and c5qI.a > 0)

# ---- 0.4 tau_*
cn, lam, kap, L, nsym, tt_ = sp.symbols('c_n lambda kappa L n t', positive=True)
ell = lam * L ** (1 / nsym)
w = ell * sp.exp(kap * tt_ / L)
tau = sp.integrate(cn * w ** (-nsym), (tt_, 0, sp.oo), conds='none')
ok('0.4 tau_* = int_0^oo c_n w^-n dt = c_n lambda^-n/(n kappa)',
   sp.simplify(tau - cn / (nsym * kap * lam ** nsym)) == 0)
mL = (L / kap) * sp.log(sp.sqrt(L) / ell)
tauL = sp.integrate(cn * w ** (-nsym), (tt_, 0, mL), conds='none')
ok('0.4 finite-time tau_L = tau_* (1 - (ell/sqrt L)^n) -> tau_* for n > 2',
   sp.simplify(tauL - tau * (1 - (ell / sp.sqrt(L)) ** nsym)) == 0)
c5s, c5qs = sp.symbols('c5 c5q', positive=True)
taus = lambda cc, ll, n: cc / (n * sp.Rational(1, 2) * ll ** n)
ok('0.4 U3: lambda_q^5 = c5^(q)/c5 gives tau_* = (2/5) c5 for both',
   sp.simplify(taus(c5qs, (c5qs / c5s) ** sp.Rational(1, 5), 5) - sp.Rational(2, 5) * c5s) == 0
   and taus(c5s, 1, 5) == sp.Rational(2, 5) * c5s)
c7s = sp.symbols('c7', positive=True)
ok('0.4 U4: tau_* = 2 c7/7 at lambda = 1, kappa = 1/2', taus(c7s, 1, 7) == sp.Rational(2, 7) * c7s)

print(f'{len(checks)} checks PASS', flush=True)
