"""Exact check of the septic horizon symbol W = V_L Q_h T4 Q_h^T at t = 3/8.

Review check, not a gate verifier: no charter exists for the septic construction.
Written for the 2026-12-08 review report
reports/2026-12-08--dispersive-horizon-septic-symbol-and-transfer-review.md.
Independent of the repo verifiers (imports nothing from scripts/).

Checks: T4 = I + 16 i q Z k^5 + O(k^6); det = e^{-2ik}, X(0) = I and
X(-k) = conj X(k) for U, V_L, W; slopes 0 and -2; controls U c3 = 35/32 and
V_L c3 = 0, c5 = 9793/2048 + 315 sqrt(25265)/16384; for W c2..c6 = c8 = 0; c7
by the characteristic equation and by -([z^8] tr W - 2^8/8!)/2 (must agree);
enclosure 234.79415955 < c7 < 234.79415957 by mpmath iv (outward rounding).

Exact arithmetic in Q(i, sqrt6, sqrt10, sqrt15159)(r), r^2 = 1 - q^2, using
sqrt25265 = sqrt6 sqrt10 sqrt15159 / 6. Series in k through k^9. Fails closed.

Does not certify: anything off the horizon (x != 0), any detector or transfer
statement (part B of the review), orders above k^9.
"""
from fractions import Fraction as F
import itertools, sys

N = 9
c5_0, c5_1 = F(9793, 2048), F(315, 16384)          # c5 = c5_0 + c5_1 s
q_0, q_1 = -c5_0 / 16, -c5_1 / 16                  # q  = q_0 + q_1 s
# q^2 = q_0^2 + 2 q_0 q_1 s + q_1^2 * 25265
r2_0 = 1 - (q_0 ** 2 + q_1 ** 2 * 25265)
r2_1 = -(2 * q_0 * q_1)                            # r^2 = r2_0 + r2_1 s
SQ = {1: 6, 2: 10, 3: 15159, 4: 25265}             # index in key -> square


def add_to(d, key, c):
    if c == 0:
        return
    v = d.get(key, 0) + c
    if v == 0:
        d.pop(key, None)
    else:
        d[key] = v


def reduce_mono(n, e, c, out):
    """e = [ei, ea, eb, ep, es, er] arbitrary nonneg exponents -> reduced terms."""
    ei, ea, eb, ep, es, er = e
    # i
    if ei >= 2:
        c *= (-1) ** (ei // 2); ei %= 2
    for idx, val in ((1, 6), (2, 10), (3, 15159)):
        pass
    if ea >= 2:
        c *= F(6) ** (ea // 2); ea %= 2
    if eb >= 2:
        c *= F(10) ** (eb // 2); eb %= 2
    if ep >= 2:
        c *= F(15159) ** (ep // 2); ep %= 2
    # s = a b p / 6 (since sqrt6 sqrt10 sqrt15159 = 6 sqrt25265); r^2 = r2_0 + r2_1 a b p / 6
    if es:
        reduce_mono(n, [ei, ea + es, eb + es, ep + es, 0, er], c * F(1, 6) ** es, out)
        return
    if er >= 2:
        from math import comb
        m = er // 2
        for j in range(m + 1):
            reduce_mono(n, [ei, ea + j, eb + j, ep + j, 0, er % 2],
                        c * comb(m, j) * r2_0 ** (m - j) * (r2_1 / 6) ** j, out)
        return
    add_to(out, (n, ei, ea, eb, ep, 0, er), c)


def mul(x, y):
    out = {}
    for kx, cx in x.items():
        for ky, cy in y.items():
            n = kx[0] + ky[0]
            if n > N:
                continue
            e = [kx[i] + ky[i] for i in range(1, 7)]
            reduce_mono(n, e, cx * cy, out)
    return out


def add(*xs):
    out = {}
    for x in xs:
        for kk, c in x.items():
            add_to(out, kk, c)
    return out


def scal(c, x):
    return {kk: c * v for kk, v in x.items()} if c != 0 else {}


def const(c=F(1), ei=0, ea=0, eb=0, ep=0, es=0, er=0, n=0):
    return {(n, ei, ea, eb, ep, es, er): F(c)} if c != 0 else {}


ZERO = {}
ONE = const(1)
Ii = const(1, ei=1)
A_ = const(1, ea=1); B_ = const(1, eb=1); P_ = const(1, ep=1)
S_ = scal(F(1, 6), mul(A_, mul(B_, P_))); R_ = const(1, er=1)
Q = add(const(q_0), scal(q_1, S_))


def kpow(n):
    return const(1, n=n)


def fact(n):
    f = 1
    for j in range(2, n + 1):
        f *= j
    return f


# cos k, sin k, e^{+-ik}
COS = add(*[const(F((-1) ** (j // 2), fact(j)), n=j) for j in range(0, N + 1, 2)])
SIN = add(*[const(F((-1) ** ((j - 1) // 2), fact(j)), n=j) for j in range(1, N + 1, 2)])
EIK = add(COS, mul(Ii, SIN))
EMIK = add(COS, scal(-1, mul(Ii, SIN)))


# 2x2 matrices of series
def mm(Aa, Bb):
    return [[add(mul(Aa[i][0], Bb[0][j]), mul(Aa[i][1], Bb[1][j])) for j in range(2)] for i in range(2)]


def mprod(*Ms):
    out = Ms[0]
    for M in Ms[1:]:
        out = mm(out, M)
    return out


def mscal(c, M):
    return [[mul(c, M[i][j]) for j in range(2)] for i in range(2)]


def madd(Aa, Bb):
    return [[add(Aa[i][j], Bb[i][j]) for j in range(2)] for i in range(2)]


def T(M):
    return [[M[0][0], M[1][0]], [M[0][1], M[1][1]]]


Id = [[ONE, ZERO], [ZERO, ONE]]


def SA(Am, sign=1):
    """exp(i sign k A), A real symmetric with A^2 = I: cos k I + i sign sin k A."""
    s = mul(Ii, SIN) if sign == 1 else scal(-1, mul(Ii, SIN))
    return madd(mscal(COS, Id), mscal(s, Am))


Xm = [[ZERO, ONE], [ONE, ZERO]]
Zm = [[ONE, ZERO], [ZERO, const(-1)]]


def Crot(c, s):
    return [[c, scal(-1, s)], [s, c]]


ct, st = scal(F(1, 4), A_), scal(F(1, 4), B_)       # cos, sin theta(0): sqrt6/4, sqrt10/4
c2, s2 = const(F(-1, 4)), scal(F(1, 8), mul(A_, B_))  # cos 2theta, sin 2theta
Cth = Crot(ct, st)
Cm2 = Crot(c2, scal(-1, s2))
SZ = SA(Zm)
inner = mprod(SZ, Cth, SZ, Cth, SZ, Cm2)
U = mscal(EMIK, mm(inner, inner))
Qh, QhT = Cth, T(Cth)

B0m = [[const(F(35, 128)), scal(F(1, 128), P_)], [scal(F(1, 128), P_), const(F(-35, 128))]]
Bm = [[Q, R_], [R_, scal(-1, Q)]]


def comm(a, ai, b, bi):
    return mprod(a, b, ai, bi)


SX, SXi = SA(Xm, 1), SA(Xm, -1)
SB0, SB0i = SA(B0m, 1), SA(B0m, -1)
K = comm(SX, SXi, SB0, SB0i)
Ki = comm(SB0, SB0i, SX, SXi)
G = mprod(K, SXi, Ki, SX)               # [[S_X,S_B0], S_X^{-1}]
V = mprod(U, Qh, G, QhT)

Tj, Tji = SA(Bm, 1), SA(Bm, -1)
for j in range(4):
    Tj, Tji = mprod(SX, Tj, SXi, Tji), mprod(Tj, SX, Tji, SXi)
T4 = Tj
Wm = mprod(V, Qh, T4, QhT)


def coeffn(x, n):
    return {kk: v for kk, v in x.items() if kk[0] == n}


def is_zero(x):
    return len(x) == 0


def show(x):
    return {kk[1:]: str(v) for kk, v in x.items()}


checks = []


def ok(label, cond):
    if not cond:
        print('FAIL', label); sys.exit(1)
    checks.append(label); print('PASS', label, flush=True)


# sanity: B^2 = I, B0^2 = I
ok('B0^2 = I', all(is_zero(add(mm(B0m, B0m)[i][j], Id[i][j] and scal(-1, Id[i][j]))) for i in range(2) for j in range(2)))
ok('B^2 = I', all(is_zero(add(mm(Bm, Bm)[i][j], scal(-1, Id[i][j]))) for i in range(2) for j in range(2)))
ok('T4 * T4^{-1} = I', all(is_zero(add(mm(T4, Tji)[i][j], scal(-1, Id[i][j]))) for i in range(2) for j in range(2)))

# T4 expansion
for n in range(0, 5):
    target = Id if n == 0 else [[ZERO, ZERO], [ZERO, ZERO]]
    ok(f'T4 k^{n} coefficient = {"I" if n == 0 else "0"}',
       all(is_zero(add(coeffn(T4[i][j], n), scal(-1, coeffn(target[i][j], 0) and {(n,) + kk[1:]: v for kk, v in target[i][j].items()}))) for i in range(2) for j in range(2)))
t5 = mscal(scal(16, mul(Ii, Q)), Zm)
ok('T4 k^5 coefficient = 16 i q Z',
   all(is_zero(add(coeffn(T4[i][j], 5), scal(-1, {(5,) + kk[1:]: v for kk, v in t5[i][j].items()}))) for i in range(2) for j in range(2)))


def det(M):
    return add(mul(M[0][0], M[1][1]), scal(-1, mul(M[0][1], M[1][0])))


def tr(M):
    return add(M[0][0], M[1][1])


def expser(x):
    """exp of a series with zero constant term, truncated at N."""
    out, term = ONE, ONE
    for j in range(1, N + 1):
        term = scal(F(1, j), mul(term, x))
        out = add(out, term)
    return out


E2 = expser(scal(-2, mul(Ii, kpow(1))))
for name, M in (('U', U), ('V', V), ('W', Wm)):
    ok(f'det {name} = e^(-2ik) through k^{N}', is_zero(add(det(M), scal(-1, E2))))
    ok(f'{name}(0) = I', all(is_zero(add(coeffn(M[i][j], 0), scal(-1, Id[i][j]))) for i in range(2) for j in range(2)))
    # conj symmetry: coefficient of k^n is i^n * (real) entrywise
    good = True
    for i in range(2):
        for j in range(2):
            for kk in M[i][j]:
                n, ei = kk[0], kk[1]
                if (n - ei) % 2 != 0:
                    good = False
    ok(f'{name}(-k) = conj {name}(k) (k^n coefficient in i^n R)', good)


def branch(M, NO=8):
    """Omega_+ = sum a_n k^n, slope-0 branch; returns list a[0..NO] (ring elements)."""
    trM, detM = tr(M), det(M)
    # order-2 equation: quadratic in a1: residual with a1=x is  (coefficient) ; test x=0 and x=-2
    def resid(a):
        Om = add(*[mul(a[n], kpow(n)) for n in range(1, len(a)) if a[n]]) if any(a[1:]) else {}
        lam = expser(mul(Ii, Om)) if Om else ONE
        return add(mul(lam, lam), scal(-1, mul(trM, lam)), detM)
    for x in (0, -2):
        rr = resid([ZERO, const(x)])
        ok(f'slope {x}: orders k^0..k^2 of char. eq. vanish', all(is_zero(coeffn(rr, n)) for n in range(3)))
    # third root check: order-2 polynomial in a1 is quadratic with roots 0,-2 -> check a1=1 fails
    rr = resid([ZERO, const(1)])
    ok('slope 1 is not a root (quadratic has exactly roots 0, -2)', not is_zero(coeffn(rr, 2)))
    a = [ZERO, ZERO]
    for n in range(2, NO + 1):
        r0 = coeffn(resid(a + [ZERO]), n + 1)
        r1 = coeffn(resid(a + [ONE]), n + 1)
        lin = add(r1, scal(-1, r0))
        # expect lin == -2 (rational) * k^{n+1}
        keys = list(lin.keys())
        ok(f'a_{n}: coefficient of a_{n} at order k^{n+1} is -2',
           len(keys) == 1 and keys[0] == (n + 1, 0, 0, 0, 0, 0, 0) and lin[keys[0]] == -2)
        # a_n = r0 / 2 (shift key degree to 0)
        an = {(0,) + kk[1:]: v / 2 for kk, v in r0.items()}
        a.append(an)
        # orders < n+1 unaffected
    # final consistency: with a through NO, residual zero through k^{NO+1}
    rr = resid(a)
    ok(f'char. eq. satisfied through k^{NO + 1}', all(is_zero(coeffn(rr, n)) for n in range(NO + 2)))
    return a


print('--- U')
aU = branch(U, 7)
print('U a_n:', {n: show(aU[n]) for n in range(1, 8)})
ok('U: c3 = 35/32 (control vs repo)', show(aU[3]) == {(0, 0, 0, 0, 0, 0): '35/32'})
print('--- V')
aV = branch(V, 7)
print('V a_n:', {n: show(aV[n]) for n in range(1, 8)})
ok('V: c2..c4 = 0', all(is_zero(aV[n]) for n in (2, 3, 4)))
ok('V: c5 = 9793/2048 + 315 sqrt(25265)/16384',
   aV[5] == {(0, 0, 1, 1, 1, 0, 0): c5_1 / 6, (0, 0, 0, 0, 0, 0, 0): c5_0})
print('--- W')
aW = branch(Wm, 8)
print('W a_n:', {n: show(aW[n]) for n in range(1, 9)})
ok('W: c2..c6 = 0 (in particular c3 = c5 = 0)', all(is_zero(aW[n]) for n in range(2, 7)))
ok('W: c8 = 0 (odd phase)', is_zero(aW[8]))
c7 = aW[7]
# hint route: c7 = -([z^8] tr W - 2^8/8!)/2, z = ik  => [z^8] tr = [k^8] tr / i^8 = [k^8] tr
t8 = {kk[1:]: v for kk, v in coeffn(tr(Wm), 8).items()}
alt = {}
for kk, v in t8.items():
    add_to(alt, kk, -v / 2)
add_to(alt, (0, 0, 0, 0, 0, 0), F(2 ** 8, fact(8)) / 2)
ok('c7 from char. eq. equals -([z^8] tr W - 2^8/8!)/2', alt == {kk[1:]: v for kk, v in c7.items()})
print('c7 exact (basis i,sqrt6,sqrt10,sqrt15159,sqrt25265,r):')
for kk, v in sorted(c7.items()):
    print('   ', kk[1:], v)

# rigorous enclosure with mpmath interval arithmetic
from mpmath import iv, mpf
iv.dps = 60
vals = {1: iv.sqrt(6), 2: iv.sqrt(10), 3: iv.sqrt(15159), 4: iv.sqrt(25265)}
rI = iv.sqrt(iv.mpf(r2_0.numerator) / r2_0.denominator + iv.mpf(r2_1.numerator) / r2_1.denominator * vals[4])
tot = iv.mpf(0)
for kk, v in c7.items():
    ei, ea, eb, ep, es, er = kk[1:]
    if ei:
        ok('c7 has no imaginary part', False)
    term = iv.mpf(v.numerator) / v.denominator
    for idx, e in ((1, ea), (2, eb), (3, ep), (4, es)):
        if e:
            term *= vals[idx]
    if er:
        term *= rI
    tot += term
print('c7 enclosure:', tot)
ok('234.79415955 < c7 < 234.79415957', tot.a > mpf('234.79415955') and tot.b < mpf('234.79415957'))
qI = iv.mpf(q_0.numerator) / q_0.denominator + iv.mpf(q_1.numerator) / q_1.denominator * vals[4]
print('q enclosure:', qI, ' r^2 enclosure:', rI ** 2)
ok('|q| < 1 so B is real', abs(qI).b < 1)
print(len(checks), 'checks PASS')
