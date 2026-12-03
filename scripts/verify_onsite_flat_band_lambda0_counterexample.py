#!/usr/bin/env python3
"""Exact certificate of a counterexample to theory/ONSITE_SCALAR_FLAT_BAND_GATE.md
(frozen b2ffcdc) in its declared class, at λ = 0.

The frozen declaration (Sec. 1) admits T_0 = λ I with λ in C, λ >= 0 after a
global phase, all eight T_h nonzero, any finite s. Sec. 2(a) excludes λ = 0
only for T3/O3/O4 (predecessor class). The sealed review by GPT-6 Astra
(reports/reviews/2026-12-03-onsite-flat-band-astra/informe_astra.md) proposed
the s = 2 symbol

    U(k) = exp(-i u_x σ_x) exp(-i u_y σ_y) exp(-i u_z σ_z),  u_j = k_j / sqrt3,

whose expansion is sum_{a,b,c=±1} e^{-i(a u_x + b u_y + c u_z)} P_x^a P_y^b P_z^c,
P_j^ε = (I + ε σ_j)/2: support exactly N3, T_0 = 0, eight nonzero T_h.

Checks:
 1. each factor exp(-i u σ_j), written as cos u I - i sin u σ_j, equals
    e^{-iu} P_j^+ + e^{iu} P_j^-, and is unitary for real u;
 2. the product equals the eight-term character expansion exactly;
 3. frequencies are exactly (a,b,c) in {±1}^3 (N3 after the 1/sqrt3 scale),
    pairwise distinct, none zero: T_0 = 0, i.e. λ = 0;
 4. every T_h is nonzero: tr(T_h^dagger T_h) = 1/4;
 5. U^dagger U = I and U U^dagger = I identically in real u;
 6. U(0) = I, whose eigenvalue 1 is not in {e^{±i arccos 0}} = {±i};
 7. on k = (t,0,0) the eigenvalues are e^{∓ i t/sqrt3} and are not constant;
 8. control: T_{-h} = -T_h^dagger, the relation the lemma derives for λ > 0,
    fails for this symbol (the λ = 0 identity at ℓ = h is 0 = 0);
 9. first-order term: dU/dk_j at k = 0 equals -i σ_j / sqrt3 for j = x,y,z.

Does NOT certify: a full Weyl-cone or c_0 statement beyond the first-order
term of check 9; anything about T3/O3/O4 (their λ = 0 class is empty by the
predecessor, not by this script); the λ > 0 part of the lemma (reviewed
separately in the Astra report). Fails closed: any failed check or exception
exits nonzero.
"""
import itertools
import sys

import sympy as sp

RESULTS = []


def check(name, ok):
    RESULTS.append((name, bool(ok)))
    print(f"{'PASS' if ok else 'FAIL'}: {name}")


def is_zero_matrix(m):
    return all(sp.simplify(sp.expand(sp.expand_complex(e))) == 0 for e in m)


def main():
    I2 = sp.eye(2)
    sig = {
        "x": sp.Matrix([[0, 1], [1, 0]]),
        "y": sp.Matrix([[0, -sp.I], [sp.I, 0]]),
        "z": sp.Matrix([[1, 0], [0, -1]]),
    }
    ux, uy, uz, t = sp.symbols("u_x u_y u_z t", real=True)
    u = {"x": ux, "y": uy, "z": uz}

    def proj(j, eps):
        return (I2 + eps * sig[j]) / 2

    def factor(j, v):
        return sp.cos(v) * I2 - sp.I * sp.sin(v) * sig[j]

    # 1. factors
    ok1 = True
    for j in "xyz":
        f = factor(j, u[j])
        spectral = sp.exp(-sp.I * u[j]) * proj(j, 1) + sp.exp(sp.I * u[j]) * proj(j, -1)
        ok1 &= is_zero_matrix((f - spectral).applyfunc(lambda e: e.rewrite(sp.exp)))
        ok1 &= is_zero_matrix(f.H * f - I2)
    check("exp(-iuσ_j) = e^{-iu}P_j^+ + e^{iu}P_j^- and is unitary, j = x,y,z", ok1)

    U = factor("x", ux) * factor("y", uy) * factor("z", uz)

    # 2. character expansion
    signs = list(itertools.product((1, -1), repeat=3))
    T = {abc: proj("x", abc[0]) * proj("y", abc[1]) * proj("z", abc[2]) for abc in signs}
    expansion = sp.zeros(2, 2)
    for (a, b, c), Th in T.items():
        expansion += sp.exp(-sp.I * (a * ux + b * uy + c * uz)) * Th
    check("U equals sum over (a,b,c) of e^{-i(a u_x+b u_y+c u_z)} P_x^a P_y^b P_z^c",
          is_zero_matrix((U - expansion).applyfunc(lambda e: e.rewrite(sp.exp))))

    # 3. frequencies
    check("frequencies are the 8 distinct vectors of {±1}^3, none zero (T_0 = 0, λ = 0)",
          len(set(signs)) == 8 and (0, 0, 0) not in signs
          and all(all(x in (1, -1) for x in abc) for abc in signs))

    # 4. activity
    check("tr(T_h^dagger T_h) = 1/4 for all eight h",
          all(sp.simplify((Th.H * Th).trace()) == sp.Rational(1, 4) for Th in T.values()))

    # 5. unitarity
    check("U^dagger U = I and U U^dagger = I for real u",
          is_zero_matrix(U.H * U - I2) and is_zero_matrix(U * U.H - I2))

    # 6. U(0)
    U0 = U.subs({ux: 0, uy: 0, uz: 0})
    flat_set = {sp.exp(sp.I * sp.acos(0)), sp.exp(-sp.I * sp.acos(0))}
    check("U(0) = I and its eigenvalue 1 is not in {e^{±i arccos 0}} = {±i}",
          U0 == I2 and set(U0.eigenvals()) == {1} and 1 not in {sp.simplify(z) for z in flat_set})

    # 7. dispersion along k = (t,0,0)
    # (Run 1 compared sympy's eigenvals() roots cos ± sqrt(cos^2 - 1) after
    # simplify and failed to reduce them; replaced by an exact eigenvector check.)
    Ut = U.subs({ux: t / sp.sqrt(3), uy: 0, uz: 0})
    s3 = t / sp.sqrt(3)
    pairs = ((sp.Matrix([1, 1]), sp.exp(-sp.I * s3)), (sp.Matrix([1, -1]), sp.exp(sp.I * s3)))
    eig_ok = all(is_zero_matrix((Ut * v - lam * v).applyfunc(lambda e: e.rewrite(sp.exp)))
                 for v, lam in pairs)
    t1 = sp.sqrt(3) * sp.pi / 2
    nonconst = all(sp.simplify(lam.subs(t, 0) - lam.subs(t, t1)) != 0 for _, lam in pairs)
    check("on k=(t,0,0) (1,±1) are eigenvectors with eigenvalues e^{∓it/sqrt3}; "
          "values differ at t=0 and t=sqrt3·π/2", eig_ok and nonconst)

    # 8. control: lemma relation fails
    fails = any(not is_zero_matrix(T[tuple(-x for x in abc)] + T[abc].H) for abc in signs)
    check("control: T_{-h} = -T_h^dagger fails for this symbol", fails)

    # 9. first-order term
    kx, ky, kz = sp.symbols("k_x k_y k_z", real=True)
    Uk = U.subs({ux: kx / sp.sqrt(3), uy: ky / sp.sqrt(3), uz: kz / sp.sqrt(3)})
    at0 = {kx: 0, ky: 0, kz: 0}
    ok9 = all(is_zero_matrix(sp.diff(Uk, kv).subs(at0) + sp.I * sig[j] / sp.sqrt(3))
              for kv, j in ((kx, "x"), (ky, "y"), (kz, "z")))
    check("dU/dk_j at k=0 equals -i σ_j / sqrt3, j = x,y,z", ok9)

    n_ok = sum(ok for _, ok in RESULTS)
    print(f"\n{n_ok}/{len(RESULTS)} checks passed")
    return 0 if n_ok == len(RESULTS) else 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:  # fail closed
        print(f"FAIL: exception {exc!r}")
        sys.exit(2)
