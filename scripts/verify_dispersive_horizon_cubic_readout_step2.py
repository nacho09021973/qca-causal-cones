"""Exact checks supporting Steps 1-2 of theory/DISPERSIVE_HORIZON_CUBIC_READOUT_GATE.md
(frozen at 9d08b76), used by reports/2026-12-03--dispersive-horizon-cubic-readout-transfer.md.

Imports the Step 0 verifier's definitions by re-running it read-only (39 checks
first). Exact SymPy, no floating point. Fails closed.

  K1  real-space kernel of Ghat_rho = Q_h G_{phi_rho} Q_h^T, written
      (Ghat g)(x) = sum_d K_d g(x - d) (z^d <-> g(x - d), since S|x,up> =
      |x+1,up> has symbol e^{ik}): support |d| <= 8, and the Taylor moments
      M_n = sum_d K_d (-d)^n / n! equal (I, 0, 0, -s_rho gamma_h Zhat) for
      n = 0..3, with s_0 = +1, s_2 = -1, Zhat = Q_h Z Q_h^T, gamma_h = 35/32.
      Hence Ghat - I = -s_rho gamma_h Zhat d^3/dx^3 + (fourth-order remainder)
      on smooth samples, and the zeroth through second moments vanish.
  K2  frame overlap: with u_pm(x) = C(theta(x)) e_pm and delta = theta(x) -
      theta_h, u_+^T Zhat u_+ = cos(2 delta) and u_-^T Zhat u_+ = -sin(2 delta)
      (symbolic angles).
  K3  scalar rescaling: F(s,x) = w(s)^{-1/2} g(tau(s), x/w(s)), w = l e^{kappa s/L},
      tau' = gamma w^{-3}, g_tau = g_yyy, solves
      F_s = -(kappa x/L) F_x - kappa/(2L) F + gamma F_xxx  (generic g).
  K4  tau(s) = gamma L/(3 kappa l^3) (1 - e^{-3 kappa s/L}); with kappa = 1/2 and
      gamma_rho l_rho^{-3} = gamma_h / L for rho = 1, 2 (l_rho^3 = rho L), the
      limit of tau at w = sqrt(L) is 35/48 in both arms; for rho = 0, tau = 0.

What it does not certify: the analytic estimates of the transfer report.
"""
import importlib.util
import pathlib
import time

import sympy as sp
from sympy import Rational as R, eye

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location(
    'step0', HERE / 'verify_dispersive_horizon_cubic_readout_step0.py')
s0 = importlib.util.module_from_spec(spec)
try:
    spec.loader.exec_module(s0)          # runs the 39 Step 0 checks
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


z = s0.z
Qh, Zm = s0.Qh, s0.Z
gh = R(35, 32)
Zhat = s0.simp(Qh * Zm * Qh.T)

# ---------------------------------------------------------------- K1
for rho, sgn in ((0, 1), (2, -1)):
    G = s0.arms[rho][1]
    Gh = s0.simp(Qh * G * Qh.T)
    K = {}
    for i in range(2):
        for j in range(2):
            p = sp.Poly(sp.expand(Gh[i, j] * z**20), z)
            for (deg,), c in p.terms():
                d = deg - 20
                K.setdefault(d, sp.zeros(2, 2))
                K[d][i, j] += c
    ok(f'K1 rho={rho}: kernel support within |d| <= 8', max(abs(d) for d in K) <= 8)
    Ms = []
    for n in range(4):
        Mn = sp.zeros(2, 2)
        for d, Kd in K.items():
            Mn += Kd * sp.Integer(-d)**n / sp.factorial(n)
        Ms.append(s0.simp(Mn))
    ok(f'K1 rho={rho}: M_0 = I', s0.is_zero(Ms[0] - eye(2)))
    ok(f'K1 rho={rho}: M_1 = M_2 = 0', s0.is_zero(Ms[1]) and s0.is_zero(Ms[2]))
    ok(f'K1 rho={rho}: M_3 = {-sgn}*(35/32) Zhat',
       s0.is_zero(s0.simp(Ms[3] + sgn * gh * Zhat)))

# ---------------------------------------------------------------- K2
th, thh = sp.symbols('theta theta_h', real=True)


def Cang(a):
    return sp.Matrix([[sp.cos(a), -sp.sin(a)], [sp.sin(a), sp.cos(a)]])


Zh_s = Cang(thh) * Zm * Cang(thh).T
upx, umx = Cang(th) * sp.Matrix([1, 0]), Cang(th) * sp.Matrix([0, 1])
dlt = th - thh
ok('K2 u_+^T Zhat u_+ = cos(2 delta)',
   sp.simplify(sp.expand_trig((upx.T * Zh_s * upx)[0, 0] - sp.cos(2 * dlt))) == 0)
ok('K2 u_-^T Zhat u_+ = -sin(2 delta)',
   sp.simplify(sp.expand_trig((umx.T * Zh_s * upx)[0, 0] + sp.sin(2 * dlt))) == 0)

# ---------------------------------------------------------------- K3
s, x, L, kap, gam, l = sp.symbols('s x L kappa gamma ell', positive=True)
w = l * sp.exp(kap * s / L)
tau = gam * L / (3 * kap * l**3) * (1 - sp.exp(-3 * kap * s / L))
ok('K3 tau(0) = 0 and tau\' = gamma w^-3',
   tau.subs(s, 0) == 0 and sp.simplify(sp.diff(tau, s) - gam * w**-3) == 0)
g = sp.Function('g')
T_, Yv = sp.symbols('T Y')   # T stands for tau(s), Y for x / w(s)
# F_s by the chain rule, with g_T replaced by g_YYY
gY = lambda n: sp.diff(g(T_, Yv), Yv, n)
Fs = (sp.diff(w**R(-1, 2), s) * g(T_, Yv)
      + w**R(-1, 2) * (gY(3) * sp.diff(tau, s) + gY(1) * sp.diff(x / w, s)))
Fx = lambda n: w**R(-1, 2) * w**(-n) * gY(n)
rhs2 = -(kap * x / L) * Fx(1) - kap / (2 * L) * w**R(-1, 2) * g(T_, Yv) + gam * Fx(3)
ok('K3 F = w^{-1/2} g(tau, x/w) with g_T = g_YYY solves the scalar equation',
   sp.simplify(sp.expand(Fs - rhs2)) == 0)

# ---------------------------------------------------------------- K4
for rho in (1, 2):
    lr3 = rho * L
    gr = rho * gh
    tau_end = gr * L / (3 * R(1, 2) * lr3) * (1 - lr3 / L**R(3, 2))   # at w = sqrt(L)
    lim = sp.limit(tau_end, L, sp.oo)
    ok(f'K4 rho={rho}: tau at final width sqrt(L) -> 35/48', lim == R(35, 48))
ok('K4 rho=0: gamma = 0 gives tau = 0 (pure dilation)', tau.subs(gam, 0) == 0)

print(f'\nAll {len(checks)} Step-2 checks passed (after the 39 Step 0 checks).')
