#!/usr/bin/env python3
"""Exact certificate for theory/ONSITE_NONZERO_SCALAR_FLAT_BAND_GATE.md (frozen 3944083).

Claim: on a support contained in S = N3 ∪ {0} in d=3 (N3 = (±1,±1,±1)/sqrt3),
a unitary symbol U(k) = αI + sum_h e^{-ik.h} T_h with α = ρ e^{iφ} ≠ 0 and some
T_h ≠ 0 satisfies 0 < ρ < 1, T_{-h} = -e^{2iφ} T_h^dagger, and, with
W = e^{-iφ}U, W^2 - 2ρW + I = 0: flat bands, no cone with c_0 > 0.

Checks (contract Sec. 3):
 1. support combinatorics on N3 ∪ {0} and on every sub-support containing 0;
 2. mutation control: an extra displacement creates a third pair, detected;
 3. phase step: T_{-h} = -e^{2iφ}T_h^dagger solves ᾱT_h + αT_{-h}^dagger = 0,
    and gives e^{-iφ}V + (e^{-iφ}V)^dagger = 0 for generic complex entries,
    s = 2, 3, real k (plus a wrong-sign negative control);
 4. all-s step: B = qA - q̄A^dagger has B + B^dagger = 0 (noncommutative A, |q| = 1);
 5. one-sided identity (W + W^dagger - 2ρ)W - (W^2 - 2ρW + I) = W^dagger W - I;
 6. ρ = 1 case: tr sum_h T_h^dagger T_h is the sum of squared real and
    imaginary parts of all entries (s = 2, 3, eight generic T_h);
 7. roots ρ ± i sqrt(1-ρ^2) of z^2 - 2ρz + 1, modulus 1, no k;
 8. counterexample control: the λ = 0 symbol of
    verify_onsite_flat_band_lambda0_counterexample.py has zero constant
    Fourier coefficient (α = 0), so it is outside the declared class.

Reuses read-only the helpers sub, neg, pairs_for of the reviewed
verify_onsite_scalar_flat_band.py (not modified).

Does NOT certify: Schur's lemma, unitarity of R or the T3/O3/O4 EMPTY_CLASS
(cited from the predecessor) used by the Corollary; existence of any symbol
in the class (the s = 2 witness of Sec. 2(e) is not checked); the
independence-of-characters step from U^dagger U = I to coefficient identities
(standard, argued by hand). Fails closed: any failed check or exception exits
nonzero.
"""
import itertools
import sys

import sympy as sp

from verify_onsite_scalar_flat_band import neg, pairs_for, sub

RESULTS = []


def check(name, ok):
    RESULTS.append((name, bool(ok)))
    print(f"{'PASS' if ok else 'FAIL'}: {name}")


def zero_matrix(m):
    return all(sp.simplify(sp.expand(e)) == 0 for e in m)


def generic(tag, s):
    return sp.Matrix([[sp.Symbol(f"{tag}_{p}{q}_r", real=True)
                       + sp.I * sp.Symbol(f"{tag}_{p}{q}_i", real=True)
                       for q in range(s)] for p in range(s)])


def main():
    zero = (0, 0, 0)
    n3 = [tuple(s) for s in itertools.product((1, -1), repeat=3)]
    support = n3 + [zero]

    # 1. support combinatorics
    check("full support: for each ell in N3 the pairs are exactly {(0,ell),(-ell,0)}",
          all(pairs_for(support, ell) == {(zero, ell), (neg(ell), zero)} for ell in n3))
    ok = True
    for r in range(len(n3) + 1):
        for subset in itertools.combinations(n3, r):
            supp = list(subset) + [zero]
            for ell in n3:
                ok &= pairs_for(supp, ell) <= {(zero, ell), (neg(ell), zero)}
    check("all 256 sub-supports containing 0: no other pair for ell in N3", ok)

    # 2. mutation control
    ell = (1, 1, 1)
    check("mutation (2,0,0) adds the pair ((1,-1,-1),(2,0,0)) for ell=(1,1,1)",
          pairs_for(support + [(2, 0, 0)], ell)
          == {(zero, ell), (neg(ell), zero), ((1, -1, -1), (2, 0, 0))})

    # 3. phase step
    rho = sp.Symbol("rho", positive=True)
    phi = sp.Symbol("phi", real=True)
    alpha = rho * sp.exp(sp.I * phi)
    kx, ky, kz = sp.symbols("k_x k_y k_z", real=True)
    k = (kx, ky, kz)
    plus = [h for h in n3 if h > neg(h)]
    if len(plus) != 4 or set(plus) | {neg(h) for h in plus} != set(n3):
        raise RuntimeError("bad split of N3 into ± pairs")

    def phase(h):
        return sp.exp(-sp.I * sum(ki * hi for ki, hi in zip(k, h)) / sp.sqrt(3))

    A2 = generic("t", 2)
    Tm = -sp.exp(2 * sp.I * phi) * A2.H
    check("T_{-h} = -e^{2iφ}T_h^dagger solves conj(α)T_h + α T_{-h}^dagger = 0",
          zero_matrix(sp.conjugate(alpha) * A2 + alpha * Tm.H))
    for s in (2, 3):
        mats = [generic(f"a{j}", s) for j in range(4)]
        V = sp.zeros(s, s)
        Vbad = sp.zeros(s, s)
        for h, A in zip(plus, mats):
            V += phase(h) * A + phase(neg(h)) * (-sp.exp(2 * sp.I * phi) * A.H)
            Vbad += phase(h) * A + phase(neg(h)) * (sp.exp(2 * sp.I * phi) * A.H)
        X = sp.exp(-sp.I * phi) * V
        check(f"e^(-iφ)V + (e^(-iφ)V)^dagger = 0 for generic T_h, s = {s}",
              zero_matrix(X + X.H))
        if s == 2:
            Y = sp.exp(-sp.I * phi) * Vbad
            check("negative control: with +e^{2iφ}T_h^dagger the sum is nonzero",
                  not zero_matrix(Y + Y.H))

    # 4. all-s step (dagger: A <-> Ad, q <-> qb, reverses no products here)
    A, Ad = sp.symbols("A Ad", commutative=False)
    q, qb = sp.symbols("q qb")
    B = q * A - qb * Ad
    Bd = qb * Ad - q * A  # dagger of B: conj(q) A^dagger - q A
    Bd_built = B.subs({A: sp.Symbol("TMP", commutative=False)}).subs({Ad: A}) \
        .subs({sp.Symbol("TMP", commutative=False): Ad}).subs({q: sp.Symbol("TMPq")}) \
        .subs({qb: q}).subs({sp.Symbol("TMPq"): qb})
    check("B = qA - q̄A^dagger: dagger(B) = -B (noncommutative A, any size)",
          sp.expand(Bd_built - Bd) == 0 and sp.expand(B + Bd) == 0)

    # 5. one-sided identity
    W, Wd = sp.symbols("W Wd", commutative=False)
    lhs = (W + Wd - 2 * rho) * W - (W * W - 2 * rho * W + 1)
    check("(W + W^† - 2ρ)W - (W^2 - 2ρW + I) = W^†W - I (noncommutative)",
          sp.expand(lhs - (Wd * W - 1)) == 0)

    # 6. ρ = 1 forces T_h = 0
    for s in (2, 3):
        Ts = [generic(f"h{j}", s) for j in range(8)]
        tr = sp.expand(sum(((T.H * T).trace() for T in Ts), sp.Integer(0)))
        sq = sum((sym**2 for T in Ts for e in T for sym in e.free_symbols), sp.Integer(0))
        check(f"tr sum_h T_h^† T_h = sum of squares of all real/imag parts, s = {s}",
              sp.expand(tr - sq) == 0)

    # 7. roots
    z = sp.Symbol("z")
    mu = sp.sqrt(1 - rho**2)
    roots = [rho + sp.I * mu, rho - sp.I * mu]
    poly = z**2 - 2 * rho * z + 1
    check("ρ ± i sqrt(1-ρ^2) are the two roots of z^2 - 2ρz + 1",
          sp.expand((z - roots[0]) * (z - roots[1]) - poly) == 0)
    check("ρ^2 + (1-ρ^2) = 1: modulus 1 for 0<ρ<1; roots and e^{iφ} contain no k",
          sp.expand(rho**2 + mu**2 - 1) == 0
          and all(not ((r * sp.exp(sp.I * phi)).free_symbols & set(k)) for r in roots))

    # 8. counterexample control
    ux, uy, uz = sp.symbols("u_x u_y u_z", real=True)
    sig = [sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -sp.I], [sp.I, 0]]),
           sp.Matrix([[1, 0], [0, -1]])]
    I2 = sp.eye(2)
    Uc = I2
    for v, sg in zip((ux, uy, uz), sig):
        Uc = Uc * (sp.exp(-sp.I * v) * (I2 + sg) / 2 + sp.exp(sp.I * v) * (I2 - sg) / 2)
    const = Uc.applyfunc(lambda e: sp.integrate(sp.expand(e), (ux, 0, 2 * sp.pi),
                                                (uy, 0, 2 * sp.pi), (uz, 0, 2 * sp.pi))
                         / (2 * sp.pi) ** 3)
    check("λ = 0 counterexample has zero constant coefficient: outside the class (α ≠ 0)",
          zero_matrix(const))

    failed = [n for n, ok in RESULTS if not ok]
    print(f"\n{len(RESULTS) - len(failed)}/{len(RESULTS)} checks passed")
    if failed:
        sys.exit(1)


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:  # fail closed
        print(f"FAIL: exception {exc!r}")
        sys.exit(2)
