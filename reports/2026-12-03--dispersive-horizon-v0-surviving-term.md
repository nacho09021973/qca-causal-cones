# First surviving dispersion term of V₀ at the horizon

Preregistration: b3202f5 (theory/DISPERSIVE_HORIZON_V0_SURVIVING_TERM_GATE.md).
User authorization: «adelante con el paso 0» (2026-12-03).
Author verdict: **LEADING_TERM_K5**, unreviewed. Written with Claude
(Opus 5.5). NOVELTY = OPEN.

## Result

Verifier `scripts/verify_dispersive_horizon_v0_surviving_term.py`: 14 checks
after the 39 of the cubic Step 0, exit 0; output with SHA256 in
`reports/2026-12-03--dispersive-horizon-v0-surviving-term.txt`.

At t = 3/8, horizon + sheet (slope 0), conventions of the cubic gate:

| | k³ | k⁴ | k⁵ | k⁶ | k⁷ |
| --- | --- | --- | --- | --- | --- |
| U (control) | 35/32 | 0 | −1897/2048 | 0 | 218161/196608 |
| V₀ | 0 | 0 | c₅ | 0 | c₇ ≠ 0 |

c₅ = 9793/2048 + 315√25265/16384 ≈ 7.838 (decimal for orientation; exact
minimal polynomial 268435456x² − 2567176192x + 3630862711).
c₇ ≈ −9.669, nonzero by its exact minimal polynomial.

Routes:
- route 1 is the characteristic equation;
- route 2 is a Rayleigh–Schrödinger series for A(k) = (V − I)/k, whose
  k = 0 eigenvalues 0 and −2i are simple. It is a different algorithm and
  agrees through k⁷ for both walks;
- for U, k⁵ and k⁷ also agree with the scalar series of −k + 2E.

## Reading

- The leading horizon term of V₀ is of order k⁵, not k⁴. In the scalar
  reduction its effective time up to the readout is of order L ℓ⁻⁵, so it
  becomes relevant at ℓ ≍ L^{1/5} (scaling statement, not a result).
- At ℓ = L^{1/3} it is irrelevant, consistent with P0.
- |c₅| is about 8.5 times |k⁵ coefficient of U|. The added commutator
  contributes most of it.

## Limits

- c₅ belongs to this construction: the ordering [[S_X,S_B],S_X⁻¹] and
  sin φ = 35/128. Another cubic-cancelling factor would generally give
  another c₅. Nothing here is a statement about walks with γ_h = 0 in
  general.
- Horizon symbol only. Nothing about the variable profile or about
  whether V₀ is opaque or transparent at ℓ ≍ L^{1/5}. At that scale the
  O(w⁻⁴) remainders of the existing transfer proof do not sum to zero
  (gate text), so the existing proof does not carry over.
- Both routes are in one program by one author; review by another
  family is pending and needs the user's permission.
