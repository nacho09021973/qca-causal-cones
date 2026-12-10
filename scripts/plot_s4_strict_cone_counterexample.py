"""Visualize the s=4 strict-cone counterexample; illustration, not a new proof.

Run from repository root:
python3 -B scripts/plot_s4_strict_cone_counterexample.py   (needs matplotlib)
Writes PNG, PDF and provenance to reports/figures/s4_strict_cone/.
Known: theory/S4_STRICT_CONE_COUNTEREXAMPLE.md (1dae941), certified by
scripts/cert_Aa_s4_counterexample.py and scripts/review_Aa_s4_exact.py:
C_infty^strict = C_micro, c_strict^iso = 1/sqrt3, c_0(a) = a/sqrt3,
g_ii(0) = (1-a^2)/(6 sin^2 theta), so c_0^2 + 2 sin^2(theta) g_ii = 1/3.
Question: what do these exact quantities look like?
Panels (a) and (c) plot the exact closed forms. Panel (b) diagonalizes the
symbol numerically along k = (k, 0, 0) (float, illustration only).
Stop: fail on unitarity error, on a small-k slope that does not match a/sqrt3,
or if the panel (c) budget does not sum to 1/3.
No fitting, parameter search or external data.
"""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import tempfile

os.environ.setdefault('MPLCONFIGDIR', str(Path(tempfile.gettempdir())/'qca-mpl-cache'))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'reports/figures/s4_strict_cone'
A_PANEL = 0.5            # mixing parameter shown in (a) and (b)
THETA = np.pi/4
S3 = np.sqrt(3)

BLUE, ORANGE, INK, MUTED, GRID = '#257de0', '#f47230', '#191919', '#666666', '#d9d9d9'

sx = np.array([[0, 1], [1, 0]], dtype=complex)
sy = np.array([[0, -1j], [1j, 0]], dtype=complex)
sz = np.array([[1, 0], [0, -1]], dtype=complex)
I2 = np.eye(2, dtype=complex)


def symbol(k, a, theta=THETA):
    b = np.sqrt(1-a*a)
    T = [b*sx+a*sz, b*sy+a*sz, -b*sx+a*sz]
    G = [np.kron(p, t) for p, t in zip((sx, sy, sz), T)]
    W = np.kron(I2, np.diag([np.exp(-1j*theta), np.exp(1j*theta)]))
    U = W.copy()
    for ki, g in zip(k, G):
        q = ki/S3
        U = U @ (np.cos(q)*np.eye(4)-1j*np.sin(q)*g)   # exp(-i q G), G^2 = I
    return U


def quasienergies(k, a):
    U = symbol(k, a)
    err = np.abs(U.conj().T @ U-np.eye(4)).max()
    if err > 1e-12:
        raise SystemExit(f'unitarity error {err}')
    return np.sort(-np.angle(np.linalg.eigvals(U))), err


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    ks = np.linspace(-np.pi*S3, np.pi*S3, 801)
    eps, errs = zip(*(quasienergies((k, 0, 0), A_PANEL) for k in ks))
    eps = np.array(eps)

    # Stop rule: small-k slope of the upper-node bands equals a/sqrt3.
    h = 1e-5
    e_h, _ = quasienergies((h, 0, 0), A_PANEL)
    upper = e_h[e_h > 0]
    slope = np.abs(upper-THETA).max()/h
    if abs(slope-A_PANEL/S3) > 1e-4:
        raise SystemExit(f'slope {slope} != a/sqrt3 = {A_PANEL/S3}')

    plt.rcParams.update({'font.size': 9, 'axes.edgecolor': MUTED, 'axes.labelcolor': INK,
                         'xtick.color': MUTED, 'ytick.color': MUTED})
    fig, ax = plt.subplots(1, 3, figsize=(11.5, 3.8), constrained_layout=True)

    # (a) velocity plane v_z = 0
    r = 1/S3
    t = np.linspace(0, 2*np.pi, 400)
    a0 = ax[0]
    a0.fill([-r, r, r, -r], [-r, -r, r, r], color='#eeeeee', zorder=0)
    a0.plot([-r, r, r, -r, -r], [-r, -r, r, r, -r], color=INK, lw=1.5)
    a0.plot(r*np.cos(t), r*np.sin(t), color=INK, lw=2, ls='--')
    a0.plot(A_PANEL*r*np.cos(t), A_PANEL*r*np.sin(t), color=BLUE, lw=2)
    a0.annotate('C_micro = C_strict\n(corte v_z = 0)', (0, -r), (0, -r-0.17), ha='center',
                color=INK, fontsize=8)
    a0.annotate('c_strict^iso = 1/√3', (r*np.cos(0.8), r*np.sin(0.8)), (0.32, 0.72),
                color=INK, fontsize=8, arrowprops=dict(arrowstyle='-', color=MUTED, lw=0.8))
    a0.text(0, 0, f'c_0 = a/√3\n(a = {A_PANEL:g})', ha='center', va='center',
            color=BLUE, fontsize=8)
    a0.set_aspect('equal')
    a0.set_xlim(-0.85, 0.85)
    a0.set_ylim(-0.85, 0.85)
    a0.set_xlabel('v_x')
    a0.set_ylabel('v_y')
    a0.set_title('(a) Cuerpo causal y velocidad de Weyl', fontsize=9, loc='left')

    # (b) quasienergy bands along k_x
    a1 = ax[1]
    for j in range(4):
        a1.plot(ks, eps[:, j], '.', ms=1.2, color=MUTED)
    kk = np.linspace(-1.2, 1.2, 50)
    for node in (THETA, -THETA):
        for sgn in (1, -1):
            a1.plot(kk, node+sgn*kk/S3, color=INK, lw=1, ls='--')
            a1.plot(kk, node+sgn*A_PANEL*kk/S3, color=BLUE, lw=2)
    a1.set_xlim(ks[0], ks[-1])
    a1.set_ylim(-np.pi, np.pi)
    a1.axhline(0, color=GRID, lw=0.8, zorder=0)
    a1.set_xlabel('k_x  (k_y = k_z = 0)')
    a1.set_ylabel('cuasienergía ε')
    a1.set_title(f'(b) Bandas, a = {A_PANEL:g}, θ = π/4 (numérico)', fontsize=9, loc='left')
    a1.text(0.02, 0.03, 'gris: bandas   azul: pendiente a/√3   negro: 1/√3',
            transform=a1.transAxes, fontsize=7, color=MUTED)

    # (c) exact budget c_0^2 + g_ii = 1/3
    a2 = ax[2]
    av = np.linspace(0, 1, 201)
    c2 = av**2/3
    g = 2*np.sin(THETA)**2*(1-av**2)/(6*np.sin(THETA)**2)   # weighted metric term
    if np.abs(c2+g-1/3).max() > 1e-12:
        raise SystemExit('panel (c) budget does not sum to 1/3')
    a2.fill_between(av, 0, c2, color=BLUE, lw=0)
    a2.fill_between(av, c2, c2+g, color=ORANGE, lw=0, alpha=0.85)
    a2.axhline(1/3, color=INK, lw=1.5, ls='--')
    a2.text(0.02, 1/3+0.01, '(c_strict^iso)² = 1/3', fontsize=8, color=INK)
    a2.text(0.62, 0.06, 'c_0² = a²/3', fontsize=8, color='white')
    a2.text(0.06, 0.24, '2 sin²θ · g_ii(0):\nmezcla entre dobletes', fontsize=8, color=INK)
    a2.axvline(1, color=MUTED, lw=0.8, ls=':')
    a2.set_xlim(0, 1)
    a2.set_ylim(0, 0.4)
    a2.set_xlabel('a  (parte dentro del doblete)')
    a2.set_ylabel('velocidad²')
    a2.set_title('(c) c_0² + 2 sin²θ · g_ii(0) = 1/3 (exacto)', fontsize=9, loc='left')

    for x in ax:
        for s in ('top', 'right'):
            x.spines[s].set_visible(False)
    fig.suptitle('Contraejemplo s=4 a B_∞*: el cuerpo estricto da 1/√3, el cono de Weyl a/√3',
                 fontsize=10, x=0.01, ha='left')
    fig.savefig(OUT/'s4_strict_cone.png', dpi=200)
    fig.savefig(OUT/'s4_strict_cone.pdf')

    me = Path(__file__).read_bytes()
    prov = {
        'script': 'scripts/plot_s4_strict_cone_counterexample.py',
        'script_sha256': hashlib.sha256(me).hexdigest(),
        'git_head': subprocess.run(['git', '-C', str(ROOT), 'rev-parse', 'HEAD'],
                                   capture_output=True, text=True).stdout.strip(),
        'a_panel': A_PANEL, 'theta': 'pi/4',
        'max_unitarity_error': float(max(errs)),
        'small_k_slope': slope, 'expected_slope': A_PANEL/S3,
        'numpy': np.__version__, 'matplotlib': matplotlib.__version__,
        'status': 'illustration; panels (a),(c) closed forms, (b) float diagonalization',
    }
    (OUT/'provenance.json').write_text(json.dumps(prov, indent=2)+'\n')
    print('S4_STRICT_CONE_PLOT: PASS', json.dumps({k: prov[k] for k in
          ('max_unitarity_error', 'small_k_slope', 'expected_slope')}))


if __name__ == '__main__':
    main()
