#!/usr/bin/env python3
"""T2 for the fixed-coupling flavour gate preregistered at 632301f.

The finite lattice checks are algebraic spot checks. The analytic packet
comparison and all asymptotic error estimates belong to T1.
"""

from functools import lru_cache
from hashlib import sha256
from pathlib import Path

import sympy as sp

import verify_thirring_flavour_packet as flavour


ROOT = Path(__file__).resolve().parents[1]
Z = (3 - 4 * sp.I) / 5
CHECKS = []


def check(label, condition):
    passed = condition in (True, sp.S.true)
    CHECKS.append(passed)
    print(f"{'PASS' if passed else 'FAIL'} {label}", flush=True)


def same(left, right):
    return flavour.iszero(left - right)


def check_eigenfunctions():
    mu, nu = sp.Rational(3, 5), sp.Rational(4, 5)
    right = (4 + 3 * sp.I) / 5
    pairs = {
        "generic": (right, (12 - 5 * sp.I) / 13),
        "opposite": (right, sp.conjugate(right)),
    }
    for label, (right, left) in pairs.items():
        check(f"{label}: distinct unit-circle momentum variables",
              same(abs(right)**2, 1) and same(abs(left)**2, 1)
              and not same(right, left) and not same(right, -left))
        sectors = (
            ("++", flavour.c2.eigenfunction, left),
            ("+-", flavour.eigenfunction_pm, -left),
        )
        for sector, eigenfunction, second in sectors:
            # The reused helpers accept exp(+i chi), conjugated internally.
            raw, eigenvalue, phase = eigenfunction(right, second, mu, nu, sp.conjugate(Z))
            psi = lru_cache(None)(lambda *args: sp.simplify(sp.expand_complex(raw(*args))))
            evolved = flavour.F_op(flavour.J_op(psi, sp.conjugate(Z)), mu, nu)
            sites = [
                (x1, a1, x2, a2)
                for x1 in range(-2, 3) for x2 in range(-2, 3)
                for a1, a2 in flavour.BASIS
            ]
            check(f"{label} {sector}: nonzero eigenfunction",
                  any(not same(psi(*site), 0) for site in sites))
            check(f"{label} {sector}: U psi = lambda psi on the contact stencil and bulk sample",
                  all(same(evolved(*site), eigenvalue * psi(*site)) for site in sites))
            check(f"{label} {sector}: unit transmission", same(phase * sp.conjugate(phase), 1))


def check_denominators():
    # m=sqrt(mu)=1/(4+t), t>=0. The whole right support lies in (0,1).
    t = sp.Symbol("t", nonnegative=True)
    m = 1 / (4 + t)
    check("support: mu-delta > 0", sp.factor(m**2 * (1 - m)).is_positive)
    check("support: mu+delta < 1", sp.expand(sp.fraction(sp.factor(1 - m**2 * (1 + m)))[0]).is_positive)

    # On this support sin(q_r)>0 and nu>0, so b=nu sin(q_r)/mu>=0
    # and A_r=sqrt(1+b^2)+b>=1. T1 derives this scaled expression.
    b = sp.Symbol("b", nonnegative=True)
    root = sp.sqrt(1 + b**2)
    check("support: (sqrt(1+b^2)-1)(sqrt(1+b^2)+1) = b^2",
          sp.expand((root - 1) * (root + 1)) == b**2)
    check("support: A_r >= 1 by the preceding factorization",
          (root + 1).is_positive and (b**2).is_nonnegative and b.is_nonnegative)
    right, left = sp.symbols("A_r A_l", real=True)
    lower = sp.Rational(4, 5)
    for sign, label in ((1, "plus"), (-1, "minus")):
        denom = Z * right + sign * left
        real_part = sp.Rational(3, 5) * right + sign * left
        modulus_squared = sp.expand(denom * sp.conjugate(denom))
        check(f"{label}: squared denominator is a real square plus (4 A_r / 5)^2",
              sp.expand(modulus_squared - real_part**2 - (lower * right)**2) == 0)
    print("Both scaled denominator moduli are >= 4/5 for 0 < mu <= 1/16.")


def check_gate():
    right, left = 1 + sp.sqrt(2), sp.sqrt(5) - 2
    plus = (right + Z * left) / (left + Z * right)
    minus = (right - Z * left) / (Z * right - left)
    check("declared coupling has unit modulus", same(Z * sp.conjugate(Z), 1))
    for label, phase in (("T_plus", plus), ("T_minus", minus)):
        check(f"{label}: centre value has unit modulus", same(phase * sp.conjugate(phase), 1))
        print(f"{label} = {phase}")

    alpha, beta = (plus + minus) / 2, (plus - minus) / 2
    print(f"alpha = {alpha}\nbeta = {beta}")
    flavour.CHECKS.clear()
    flavour.check_F3_F4(*sp.symbols("T_plus T_minus"))
    for result in flavour.CHECKS:
        check(result["name"], result["passed"])
    block = sp.Matrix([[alpha, beta], [beta, alpha]])
    gate = sp.diag(1, block, 1)
    check("V is unitary", all(same(entry, 0) for entry in gate.H * gate - sp.eye(4)))
    beta_numerator = right * left * (Z**2 - 1)
    check("beta has the derived exchange formula",
          same(beta * (left + Z * right) * (Z * right - left), beta_numerator))
    # 2 < sqrt(5) < 3, so 0 < A_l < 1 < A_r. The nonzero imaginary
    # part of z^2 proves both z^2-1 and z^2+1 are nonzero.
    coupling_square_imag = sp.expand(sp.im(Z**2))
    check("beta is nonzero",
          bool(4 < (left + 2)**2) and bool(right > 1) and bool(coupling_square_imag < 0))

    swap = sp.eye(4)
    swap.row_swap(1, 2)
    crossing = -swap * gate
    even = crossing.extract([0, 3], [0, 3]).det()
    odd = crossing.extract([1, 2], [1, 2]).det()
    ratio = right / left
    check("det A(-PV) = 1", same(even, 1))
    check("det B(-PV) = (z^2-r^2)/(z^2 r^2-1)",
          same(odd, (Z**2 - ratio**2) / (Z**2 * ratio**2 - 1)))
    check("det B(-PV) != 1",
          bool((left + 2)**2 < 9) and bool(right > 1) and bool(coupling_square_imag < 0))


def main():
    print(f"Preregistration 632301f; SymPy {sp.__version__}; z = {Z}", flush=True)
    for path in (
        Path(__file__),
        Path(flavour.__file__),
        Path(flavour.c2.__file__),
        ROOT / "theory/THIRRING_GENERIC_CHI_FLAVOUR_GATE.md",
    ):
        print(f"SHA256 {sha256(path.read_bytes()).hexdigest()} {path.relative_to(ROOT)}")
    check_eigenfunctions()
    check_denominators()
    check_gate()
    print(f"Author checks: {sum(CHECKS)}/{len(CHECKS)} PASS.")
    raise SystemExit(0 if CHECKS and all(CHECKS) else 1)


if __name__ == "__main__":
    main()
