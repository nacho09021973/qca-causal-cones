# CURRENT_STATE

**Date:** 2026-11-14

**A5 crossing-matchgate result promoted — 2026-11-14:** user «promociona
el resultado, autorizado». Contract `915e55f`, report
`reports/2026-11-14--thirring-matchgate-a5.md`:
`MATCHGATE_SIMULABLE_UNDER_F`, promoted in its frozen scope only and
labelled ESTABLISHED **conditional on the declared premise F** (F itself
is not promoted and stays OPEN). Content: under F, in the flavour code at
chi = pi/2 with product flavour inputs, final flavour readout and no
ancilla, intermediate/adaptive measurement, postselection or control,
each crossing acts on the position-ordered register as -P V(r) on adjacent
slots, an allowable matchgate G(A, B) with A, B in SU(2); the circuit is
generated uniformly from rational (K_p, x_p(0)); the probability of one
queried assignment on any subset and sampling are classically
polynomial-time in the exact arithmetic model (Valiant pp. 118-121;
Terhal-DiVincenzo pp. 3-4), and <Z_k> to m digits in poly(n, m)
(Jozsa-Miyake Thm 1, p. 2); an efficient universal construction from these
crossings would imply BQP in P. Reviews: Astra REPAIR_REQUIRED (algebra
PASS; R1-R5), re-review (R2 open), second re-review PASS (`2b3809e`); one
reviewing family (OpenAI). Human review (2026-11-14): the repository owner (the user, who also
chartered and authorized this work) reports having reviewed the report and
the verifiers personally on `3dc6193` and found everything correct («yo lo
he revisado personalmente y lo veo todo correcto»; scope «ambos, informes y
verificadores, sobre 3dc6193»). Recorded as stated; no written review
document. Items listed as not promoted or OPEN are unchanged. Not promoted: F; uniqueness at
>= 4-fold coincidences; finite-precision error propagation for many-line
outputs; anything at chi not congruent to pi/2 mod pi, other codes or
resources; an unconditional separation; a Thirring no-go. NOVELTY = OPEN.
Coexistence remains OPEN; no contract is open and no further work is
authorized by this entry.

**A5 crossing-matchgate gate executed — 2026-11-14:** drafting, Q-a
(F a declared premise), Q-b (sources) and freezing authorized by the user;
contract frozen at `915e55f`; sources at `7fa79e7`, `a1cfd20` (Jozsa-Miyake,
Terhal-DiVincenzo, Knill, Valiant STOC 2001); T2-T4 authorized
sequentially. Verifier committed before running (`eae7876`), one run,
26/26 exact. [Report](../reports/2026-11-14--thirring-matchgate-a5.md).
Verdict **`MATCHGATE_SIMULABLE_UNDER_F`** (author, PRELIMINARY): under F,
each crossing acts on the position-ordered register as -P V(r) on adjacent
slots (sign derived in a Jordan-Wigner Fock model for generic V, not
assumed); -P V(r) = G(A, B), A, B in SU(2), Valiant's identities hold;
P V(r) = exp(+i theta (XX+YY)/2) with the repo sign of alpha. With product
flavour inputs and final flavour readout, outcome probabilities on any
subset and sampling are classically polynomial-time (Valiant pp. 118-121;
Terhal-DiVincenzo pp. 3-4; Jozsa-Miyake Thm 1, p. 2); an efficient
universal construction from crossings would imply BQP in P. Conditional on
F, chi = pi/2, this code and resources; mu -> 0 only; not a Thirring no-go.
Sealed Astra review (user-authorized; gpt-6-astra, on 3fa82c8, archived
`47ea467`): REPAIR_REQUIRED, algebra PASS; R1-R5 applied (user «si»),
verifier unchanged. Bounded re-review (`e3413e3`): R1, R3-R5 PASS, R2
still open (pair orientation, adjacency-preserving tie rule, field of
alpha, costs in n); completed in the report (`030e585`); second bounded
Astra re-review: PASS, no mandatory repair. Promotion is a separate user
decision. No promotion; contract closed; coexistence OPEN.

**Co-moving packet result promoted — 2026-11-14:** user «promociona el
resultado, autorizado». Thirring co-moving packet code (contract
`dca5ebc`, report `reports/2026-11-14--thirring-comoving-packet.md`):
`COMOVING_PACKET_GATE_SAME_FAMILY`, promoted in its frozen scope only and
labelled ESTABLISHED in that scope: fast (K = 3) and slow (K = 1) flavour
packets moving the same way, chi = pi/2, T = 20L, mu -> 0, act by
V(r_co) = 1 (+) [[alpha, beta], [beta, alpha]] (+) 1, r_co = a(3)/a(1),
beta = (3 + 2 sqrt5)/11, alpha = i sqrt(92 - 12 sqrt5)/11, leakage -> 0.
Part A, as exact algebra only: V(r) satisfies Yang-Baxter in R form and
P V the braid relation; Delta = cos chi where defined (r != 1).
Reviews: Astra 2026-11-14 REPAIR_REQUIRED (bridge blocks PASS; R1, R2
documentary), repairs applied, Astra bounded re-review PASS (`4e192ca`).
One reviewing family (OpenAI). Human review (2026-11-14): the repository owner (the user, who also
chartered and authorized this work) reports having reviewed the report and
the verifiers personally on `3dc6193` and found everything correct («yo lo
he revisado personalmente y lo veo todo correcto»; scope «ambos, informes y
verificadores, sobre 3dc6193»). Recorded as stated; no written review
document. Items listed as not promoted or OPEN are unchanged. The co-moving bridge
adaptation rests on the contract-2 and flavour bridges promoted earlier.
Not promoted: three-packet factorization, graded tensor structure,
composability, universality, the A5 matchgate/simulability reading
([UNVERIFIED], prior art not read), other packets, couplings or times.
NOVELTY = OPEN. Coexistence remains OPEN; no contract is open and no
further work is authorized by this entry.

**Co-moving packet gate executed — 2026-11-14:** drafting/freezing
authorized («si redacta el contrato y luego congelas»), contract frozen at
`dca5ebc`; execution authorized («autorizado»). Verifier committed before
running (`2685635`), one run, 52/52 passed (50 exact, 2 numerical
positivity checks closed by hand).
[Report](../reports/2026-11-14--thirring-comoving-packet.md). Verdict
**`COMOVING_PACKET_GATE_SAME_FAMILY`** (author, PRELIMINARY): fast (K = 3)
and slow (K = 1) flavour packets moving the same way, T = 20L, mu -> 0,
give V(r_co), r_co = a(3)/a(1), beta = (3 + 2 sqrt5)/11, leakage -> 0.
Rests on the reviewed contract-2 / flavour bridges plus a written,
unreviewed co-moving adaptation. Part A (exact): Delta = cos chi
independent of r; V(r) satisfies Yang-Baxter in R form and P V the braid
relation. A5 diagnostic: at chi = pi/2, P V (the gate in position order)
meets the matchgate determinant condition; the simulability consequence
is [UNVERIFIED] (prior art not read). Not established: three-packet
factorization, graded structure, universality. NOVELTY = OPEN. Sealed Astra
review (user «autorizado para enviar a Astra»; gpt-6-astra, herramientas
2a7342b, on e81a719, archived `091f3b8`): REPAIR_REQUIRED, bridge blocks
PASS; R1 (r = 1 exception in the A2/A5 "iff") and R2 (count qualified)
applied in the report text (user «si»), verifier unchanged; bounded
Astra re-review on `583868e`: PASS, no mandatory repair. Promotion is a
separate user decision. No promotion; contract closed; no automatic further contract;
coexistence OPEN.

**Two results promoted — 2026-11-14:** user «autorizado, te autorizo todos
los pasos» (re-review of the contract-2 bridge, then promotion if PASS).
Bridge re-review: Astra `gpt-6-astra` (generation probed the same day),
sealed, one round, on `918f7f4`, archived at `55f2b43`: PASS, all seven
repairs resolved, no mandatory repair. Promoted, each in its frozen scope
only, labelled ESTABLISHED in that scope:

1. Thirring low-energy packet code (contract `715096f`, report
   `reports/2026-11-09--thirring-low-energy-packet.md`):
   `NO_ENTANGLER_IN_DECLARED_PACKET_CODE`. Reviews: Astra 2026-11-09
   (repairs), Astra re-review 2026-11-14 PASS. Not promoted: any Thirring
   no-go, other codes, resources, couplings or frames.
2. Thirring flavour-packet code (contract `d0c59cb`, report
   `reports/2026-11-14--thirring-flavour-packet.md`):
   `FLAVOUR_PACKET_EXCHANGE_GATE_IN_DECLARED_CODE`, V = 1 (+) [[iy, x],
   [x, iy]] (+) 1, x = (sqrt10 - 2)/6, leakage -> 0, chi = pi/2, the two
   declared packets, mu -> 0, carriers admitted under U^2 by the user's Q2-A
   decision. Reviews: Grok 2026-11-14 PASS; its bridge is item 1's. Not
   promoted: universality (flavour number conserved; single crossings in
   1D), composability, an interacting relativistic QFT limit, other packets
   or couplings.

Both reviews are by agents of other families (one per result plus the
shared bridge), not by a person. NOVELTY = OPEN. Coexistence remains OPEN;
no contract is open and no further work is authorized by this entry.

**Flavour-packet gate executed — 2026-11-14:** user «AUTORIZO SU
EJECUCION». Verifier committed before running (`b49bf18`); run 1 no SymPy
(environment), run 2 one check failed at a degenerate test point
(q_l = q_r), retained, point replaced (`8d7e444`); run 3 32/32 exact.
[Report](../reports/2026-11-14--thirring-flavour-packet.md). Verdict
**`FLAVOUR_PACKET_EXCHANGE_GATE_IN_DECLARED_CODE`** (author, PRELIMINARY):
in the flavour basis V = 1 (+) [[iy, x], [x, iy]] (+) 1 with
x = (sqrt10 - 2)/6, y = sqrt(1 - x^2), leakage -> 0; AA and BB evolve
exactly freely (G = +1); the exchange amplitude vanishes iff chi in
{0, pi}; concurrence of V|AB> = 2xy ~ 0.380. Depends on the contract-2
packet bridge (written, not re-reviewed), reused for (+,+) and adapted in
writing for (+,-). Gate conserves flavour number; not universality,
composability or an interacting QFT limit. NOVELTY = OPEN. User
authorized Grok review: one sealed round (grok-4.7, herramientas 2a7342b)
on 24b78e9, [unaltered review](../reports/reviews/2026-11-14-thirring-flavour-packet-grok/informe_grok.md):
PASS on all six blocks, no mandatory repair; ceiling remains the
contract-2 bridge. No promotion. Contract closed; no automatic further
contract; coexistence OPEN.

**Flavour-packet gate chartered — 2026-11-14:** after the read-only
coexistence evaluation, user «me gusta tu plan, adelante, autorizado»; new
explicit authorization for one Thirring contract (not a budget reset).
Q2-A decided by the user: a definite-flavour packet (Gamma = sigma_z
(-1)^x) counts as a low-energy carrier under U^2. [Contract](../theory/THIRRING_FLAVOUR_PACKET_GATE.md),
frozen at `d0c59cb`: does the mu -> 0 collision of two flavour packets act
on the flavour code as a unitary with vanishing leakage, and non-diagonally
(exchange amplitude nonzero)? Candidate H_flav OPEN. Status OPEN /
NOT_EXECUTED; no computation, verifier or result yet. Coexistence OPEN.

**Thirring, conceptual correction — 2026-11-14 (PRELIMINARY):** user
decision, reading only (sources/1711.03920v1.pdf Lemma 1, p. 3, Eq. (12);
P2/P4 of `scripts/verify_thirring_low_energy_packet.py`); no contract, no
new verifier. A candidate obstruction to universality proposed in session
(pair collisions diagonal and commuting in the flavour basis of Gamma =
sigma_z (-1)^x; never recorded in the repo before this entry) is
withdrawn: it is not demonstrated. The Gamma sector structure stands
(Gamma W Gamma = -W, J commutes with each Gamma_i, so U^2 conserves the
flavour numbers), and Lemma 1 leaves no momentum channel beyond the swap
and its pi-shifted partner. The candidate phases
T_+ = (a1 + z a2)/(a2 + z a1) and T_- = (a1 - z a2)/(z a1 - a2)
(z = e^{-i chi}, a1, a2 > 0) differ generically: equality iff z^2 = 1.
Identifying their joint action with an XXZ-type logical gate on flavours
requires checking the momentum conventions, the antisymmetrization, the
fact that the two waves sit in total-momentum sectors P and P+pi, and the
logical code. No universality and no new obstruction are established.
The Thirring line stays stopped by budget; coexistence remains OPEN.
Criterion to reconsider Thirring (user): first identify a physically
well-defined logical operation, not only two different scattering phases.

**Work priority — 2026-11-14:** user decision. S13 consolidated
(`GAP_PROVED_IN_CLASS`). The hexagonal line M1 remains `OPEN` but is
parked: no new calculations, support extensions or contracts are
authorized in this line. The main objective remains the coexistence of
universal quantum computation and an interacting relativistic regime under
one fixed rule. This is a work-priority decision, not a mathematical
result.

**Bounded result promoted — 2026-11-14:** S13 uniform gap (Sec. 14,
addendum, user instruction «adelante» after the review): for `X_13`
(walks of `W_hex^sym` with `F within S13` and `conv F = conv S13`)
`GAP_PROVED_IN_CLASS`, qualitative: `c_0/r_in <= 1 - eps_13` with
`0 < eps_13 <= 1 - sqrt3/2`, no value of `eps_13`. Compactness plus
M1-B13 plus a vertex-loss bound from Lemma B (`c_0 <= 1/2`); class
nonempty in `W_hex^sym` (T1 walk, ratio `sqrt3/2`); `X_13 cap W_hex`
undecided. [Addendum](../reports/2026-11-03--hex-supremum.md) Sec. 8
(`cdda6e4`); one sealed Grok `grok-4.7` review PASS, no mandatory repair.
Not promoted: S19, larger supports, `s > 2`, any value of `eps_13`.
Identified obstacle (not a result): for larger hexagons a vertex loss
may keep `r_in` with a non-regular hull outside `W_hex^sym`. No
calculation of `eps_13` or S19 extension is authorized.
Worked on a local clone at `7cadad6` that lacked the 2026-11-09
commits; integrated by rebase on 2026-11-14. The 2026-11-09 reframing
(coexistence question; hexagonal line parked) is unchanged by this entry.

**Multi-source orientation — 2026-11-09:** user «2» then «SI BUSCALAS».
Contract dd9ab5c; sky positions verified in GCN 9339 (GRB 090510) and GCN
32632/32635 (GRB 221009A = Swift J1913.1+1946); verifier 2464e1a committed
before running; single run 4/5 (failing check = D2 certification, outcome
OPEN, allowed). [Report](../reports/2026-11-09--multi-source-orientation.md).
3D rows only. Exact: on coordinate planes the order-2 group-speed term
vanishes for L5a/L5b/L4, and any <=3 sources fit those planes, so these rows
`ESCAPES_ALL_SOURCES` under D1 (Hm1 CONFIRMED); under D2 with the four
Kostelecký–Mewes GRBs the min over orientations was not certified (Hm2
OPEN; sampled diagnostic 0.0099 with +-0.5 deg positions). L3s4 has no blind
directions for a^2 < x_c: `EXCLUDED_ROBUST` under H_min for every
orientation for a < 0.7731 (D1) and a^2 < x_c minus a sliver (D2). L3
`ALLOWED_ROBUST`. Line `ORIENTATION_INDEPENDENT_EXCLUSION_UNDER_HMIN_L3s4`.
User asked for Codex review: one sealed revision-ciega astra round
(gpt-6-astra, herramientas 97292a9) on 630bd6e,
[unaltered review](../reports/reviews/2026-11-09-multi-source-orientation-astra/informe_astra.md):
«reparación necesaria». Applied: the order-2 cancellation holds for
wave-vector directions only; for observed propagation directions the
coefficient is 3alpha - (3/2)|grad_S beta|^2 = -(2/3) r1^2 r2^2 on planes
(re-derived), so L5a/L5b/L4 escape the linear term only, and the quadratic
residual (ell >~ 8.6e-28 m) does not reach H_min: not excluded by the two
TOF sources; D2 OPEN with the escape-plausibility argument withdrawn; L3s4
boundaries are exact roots a(q), single-source failure does not mean "not
excluded", D2 boundary a(q_2), cluster-sign mapping [UNVERIFIED]. Not
re-reviewed. PRELIMINARY, no promotion.

**Dispersion data comparison — 2026-11-09:** user «adelante». Contract
ad445aa (photon dictionary H_gamma with D1 non-birefringent / D2
birefringent, frozen); verifier 6b0e049 committed before running, 9/9.
Only bounds verified in the original
([source check](../investigaciones/2026-11-09-lorentz-violation-bounds/comprobacion.md):
LHAASO 2402.06009 Table I; Kostelecký–Mewes 1301.5367 Table III).
[Report](../reports/2026-11-09--dispersion-data-comparison.md). Route
`DATA_SEPARATE_ORDER1_FROM_ORDER2_ROWS`: at the most sensitive direction,
order-1 (super-c) rows need ell ≤ ~0.3-0.57 ell_P under D1 (clock ≳ 6e43 Hz)
and ≤ ~2e-14 ell_P under D2; order-2-only rows (incl. L2, L3) allow
ell up to ~1.4-4.6e-27 m (~1e8 ell_P, clock ≳ 1e35 Hz). Hi, Hk
`CONFIRMED_IN_DECLARED_ROWS`. Limits: zero-coefficient directions are
unconstrained at leading order; lattice orientation unknown; dictionaries
are assumptions. User asked for Codex review: one sealed revision-ciega
astra round (gpt-6-astra, herramientas 97292a9) on 121f679,
[unaltered review](../reports/reviews/2026-11-09-dispersion-data-comparison-astra/informe_astra.md):
«reparación necesaria»; matching factors, suprema and arithmetic agree.
Applied: result restated as a sensitivity comparison at the direction of
maximal coefficient (not a bound for unknown orientation; no row excluded
for unknown orientation); L3s4 zeros only for a^2 >= x_c, sup S(a), numbers
are envelopes; on beta zero directions the order-2 term is
3alpha + |grad_S beta|^2/2, cancelling for L5a/L5b/L4 on n3=0 (no
fall-back to order 2); "nothing outruns c" proved only for L2, L3; D2
frequencies given as formulas. Not re-reviewed. PRELIMINARY, no promotion;
no claim about our universe. MINIMAL_LENGTH_EXCLUSION (130cdbc, frozen, not
executed) inherits the sensitivity reading.

**Observational signature of saturation — 2026-11-09:** user «si, congélalo
y ejecútalo». Contract 21af1dd (conditional dictionary H_gamma; no claim
about our universe); verifier 658845a committed before running.
[Report](../reports/2026-11-09--observational-signature-saturation.md).
One-step isotropic ceiling rows: L2, L3 have V_grp^max = c_0 exactly
(product form + multilinear bound); L5a, L5b, L4 have super-c excitations
near the node (exact beta sign), so Hg `REFUTED_BY_ROW_L2`: being at the
ceiling does not guarantee c is unbeatable. Converse OPEN (L6c/d/f only
lack witnesses on declared rays). Unbeatable does not imply S_max (L2, L3).
Hh `REFUTED_BY_ROW_L3s4` for the upper-sign cluster with a^2 < x_c. Route
`DISCRIMINATING_SIGNATURE_IN_DECLARED_ROWS`, partial and conditional on
H_gamma. User asked for Codex review: one sealed revision-ciega astra round
(gpt-6-astra, herramientas 97292a9) on f9a638e,
[unaltered review](../reports/reviews/2026-11-09-observational-signature-astra/informe_astra.md):
«reparación necesaria»; applied: independence claim withdrawn, interval
points downgraded to unaudited supporting values (existence rests on exact
beta signs), method change instead of "impossibility", L3s4 boundary and
isotropic case at a^2=1/2, one-step ceiling wording, count qualified; not
re-reviewed. PRELIMINARY, no promotion; no comparison with data.

**Low-energy packet gate executed (contract 2 of 2) and Thirring coexistence line closed — 2026-11-09:**
user «si a ambas preguntas» (push contract 715096f, execute it). Exact
verifier and labelled diagnostic committed before running (75b33c3); first
run one failure retained (velocity constant 0.555 -> 0.55); 39/39 exact at
8b41761. [Report](../reports/2026-11-09--thirring-low-energy-packet.md).
Verdict **`NO_ENTANGLER_IN_DECLARED_PACKET_CODE`**: lim ||E_mu|ab>||^2 =
|T_ab-1|^2/4 = 1/3 (00), (sqrt10+1)/(2(sqrt10+2)) (01,10), 4/9 (11); same
limit for the outgoing doubler content Q_D. Mechanism: only the
Gamma1Gamma2=-1 half interacts (J = 1 on the other half, exact); it gets the
rapidity-difference phase T while the other half evolves freely, so the
cancelled doubler components reappear. Written packet bridge (exact
four-plane-wave eigenfunctions certified, unitarity, tail O(mu^{3/4}) and
phase-variation O(mu^{1/2}) estimates written, not machine-checked).
Diagnostic at mu=1/11 (decides nothing): leakage 0.331/0.402/0.443 vs
prediction 0.332/0.402/0.443 (estimator). User asked for review by Codex
(other family): one sealed revision-ciega astra round (gpt-6-astra,
herramientas 97292a9) on b4ac949,
[unaltered review](../reports/reviews/2026-11-09-thirring-low-energy-packet-astra/informe_astra.md):
«reparación necesaria»; verdict holds once the proof is completed. Applied: missing 1/(2pi), uniform
tail bounds with spinor/T derivatives, |omega'| sign, general contact
derivation separated from point checks, universal closing remark withdrawn,
diagnostic labelled an estimator, 39/39 qualified; not re-reviewed.
Contract drafted by Codex (same family as reviewer). PRELIMINARY, no promotion.
**Closing balance:** contract 1 OPEN; contract 2 negative for this packet code
only (not a Thirring no-go); budget exhausted, so the Thirring coexistence
line stops by the 2026-11-09 decision; coexistence question remains OPEN;
no automatic third contract.

**Low-energy packet gate chartered — 2026-11-09:** user «hazlo» to the
proposal to devote the remaining contract to low-energy carriers.
[Contract 2 of 2](../theory/THIRRING_LOW_ENERGY_PACKET_GATE.md) freezes a
positive-band two-fermion momentum-bin code, chi=pi/2, packet widths,
separation, time and free output frame. Requires vanishing uniform leakage
and a nonvanishing entangling logical limit. A physical outgoing doubler
projector replaces coefficient-based interpretations for this contract only.
Status OPEN / NOT_EXECUTED; no result, independent review or promotion.
Contract 1 remains closed OPEN. Mandatory operational balance on closure
of contract 2; no automatic third contract.

**Thirring two-particle low-energy preflight (coexistence (c), contract 1 of 2) — 2026-11-09:**
user «adelante con el preflight de (c)». Contract 6d24fb8; verifier 5c484d7
committed before running; four failed runs retained (tooling / check
construction, no expectation changed); 34/34 exact at 68e1a55.
[Report](../reports/2026-11-09--thirring-two-particle-ir.md). Family chi=pi/2,
0<mu<1, two-fermion carrier sector, rule only. O1: T=1 gate D holds for
every mu (lattice-scale code states). O2: c_f^2=asin(mu)nu/mu -> 1. O3: no
bound branch in the frozen window (+,+) near +2omega0. O4 OPEN (frozen
definition does not separate doubler content from transfer). With an empty
window (R) rests on O2 and O4, so **verdict `OPEN_AFTER_BOUNDED_EXACT_ATTEMPT`**.
Outside the window, the unique bound branch at -2omega0 has cos M_b=nu^2,
M_b/mu -> sqrt2, c_b^2 -> 1 (P^2 coefficient only); not part of (R).
User asked for Grok review: one sealed round (grok-4.7, herramientas 97292a9)
on 3500cbc, [unaltered review](../reports/reviews/2026-11-09-thirring-two-particle-ir-grok/informe_grok.md):
«reparación necesaria», no identity/series/limit found false; verdict label
(originally `IR_BOUND_BRANCH_RELATIVISTIC / DOUBLER_CHANNEL_OPEN`), Sec. 5
coexistence wording, E(p) definition and Gamma/P identification repaired;
not re-reviewed. PRELIMINARY, no promotion. Contract 1 of 2 closed OPEN;
one contract of the budget remains.

**Coexistence quantifiers and line budget decided — 2026-11-09:** after
committee brief `reports/comite/comite_decision_002_rumbo-tras-cierre-aproximado-thirring.md`
(verdict RECOMMEND_PROCEED_WITH_CAVEATS; all members Claude, one voice), the
user adopted the options note
[coexistence quantifiers](../reports/2026-11-09--coexistence-quantifiers-options.md)
with corrections. Binding on every coexistence contract: coexistence at the
same points of a family declared before computing, with the property kept in
the limit stated (Q1-B); regime of the code's carriers (Q2-A); frames and
times fixed in advance, independent of the logical input, not using the full
evolution to force recovery (Q3-A; F^T B admitted); rule-only resources for
the next contract (Q4-A). A demonstrated negative discards only the declared
family and sector, not the Thirring model. Operational budget: two further
contracts, mandatory closure and balance after the second; partial positives
do not reset the count; otherwise stop as OPEN unless an exclusion is
demonstrated in scope. The three results promoted today are labelled
ESTABLISHED in frozen scope, one cross-family review each (labelling, not a
new review). Committee files (`comite/contexto.md`, guardrail
NO_SCOPE_BROADENING, physicist and guardian anchors) aligned with the
coexistence question. **No contract chartered by this entry**; the committee
recommends a single exact two-particle preflight for option (c), subject to
a separate user authorization.

**Project question reframed in README — 2026-11-09:** user decision
(«este es un objetivo mucho más exacto y concreto que el objetivo inicial»):
README now leads with the coexistence question of the roadmap — whether one
finite-range QCA with one fixed rule admits both universal quantum
computation and a relativistic low-energy regime of the same rule, stated
per code, resources and parameters. The original c_IR-from-causal-geometry
question and its results are kept as inherited results. Documentation
decision only: no gate, status or scope of any result changed.
Same day, by user approval, `PROJECT_INSTRUCTIONS.md` §1/§7 and `CLAUDE.md`
were aligned: coexistence question stated, original lines kept as
inherited, interacting QCA in scope one declared model/code/resource set
per charter (as authorized 2026-11-06). No new gate authorized.

**Bounded results promoted — 2026-11-09:** by direct user instruction
(«promociona los tres resultados»), on `research/schur-stability-audit`,
each in its frozen scope only. Each has one sealed cross-family review
(Grok `grok-4.7`, «se sostiene», no objections); no Lean, no novelty claim.

1. Thirring approximate recovery (contract `61a8215`, report `ad01e20`,
   review `d0f1ae1`): `APPROXIMATE_RECOVERY_EXCLUDED`. Promoted: for the
   M=1 code, U=FJ, mu=3/5, nu=4/5, z=i, infinite line and output frame
   F^T B, liminf_T ||E_T|00>||^2 >= c > 0, so no subsequence, phase or
   matrix V gives approximate recovery. Not promoted: a value of c, input
   11, other codes/resources/parameters, any Thirring-QCA no-go.
2. s=4 general U(4) coin (contract SHA256 a817034f…, hash recorded before
   execution, no Git preregistration; review `9996725`):
   `NO_DIFFERENT_UNTILTED_ISOTROPIC_SPEED_AT_ORIGIN_FOR_GENERAL_U4_COIN`.
   Promoted: for U(k)=W prod exp(-i k_i sigma_i tensor tau_i/sqrt3), any W
   in U(4), every separated rank-two node at k=0 with untilted
   nondegenerate isotropic linear cone has c=1/3. Not promoted: the
   reviewer's extra corollary (no tilted isotropic cone) and witness, other
   shifts, dimensions, nodes, ranks or anisotropic cones.
3. s=4 cyclic realization (contract SHA256 c065cb8c…, same preregistration
   caveat; review `9996725`): `REALIZED_WITH_ACTUAL_SUPPORT`. Promoted: the
   explicit finite-range unitary with scalar commutant, D2, C=VK, cyclic S,
   two nodes at phases ±pi/4 with isotropic linear speeds cP=cQ=1/3, real
   support the regular tetrahedron (r_in=1/3). Not promoted: the
   eight-nonzero-step variant (OPEN), the local protection argument of its
   Sec. 6, any strict asymptotic body, law
   c=r_in, selection or physical value of c, membership in the class of
   1708.00826.

The entries below keep their execution records; their «no promotion»
lines are superseded by this entry for the promoted statements only.

**Approximate recovery of the microscopic Thirring code — 2026-11-09:**
user chose the approximate-recovery option of the roadmap («Contrato
aproximado»). Contract 61a8215; verifier dd4e547 committed before running,
first run 14/16 retained (wrong zero-overlap expectations for on-site
inputs 01/10), corrected f5c0d16, 16/16 exact.
[Report](../reports/2026-11-09--thirring-approximate-recovery.md): at
p=pi/4, exp(2ip)=z, the compact two-particle vector of 1711.03920v1
Eq.(14) p.4 is an exact eigenvector of the fiber U(p), isolated from the
continuous spectrum since nu^2 != 1. Input 00 has fiber weight 16/25 on it;
Riesz continuity gives positive bound-state weight c, which never returns
to the free frame (absolutely continuous free fibers, Riemann-Lebesgue).
liminf ||E_T|00>||^2 >= c > 0: `APPROXIMATE_RECOVERY_EXCLUDED` for this
code, rule and parameters; no numerical value of c. Not a Thirring-QCA
no-go; other codes/resources not addressed. PRELIMINARY author proof.
User asked for Grok review: one sealed revision-ciega round (grok-4.7,
herramientas 97292a9) on ad01e20, [unaltered review](../reports/reviews/2026-11-09-thirring-approximate-recovery-grok/informe_grok.md):
«se sostiene», no objections; it rederived steps 1-6, inspected but did not
run the script. One cross-family review; no promotion, no Lean. Contract cutoff reached; the
roadmap's Lean option was not executed.

**Handoff for tomorrow — 2026-11-08:** user requested push and a roadmap.
[Roadmap for 2026-11-09](ROADMAP_2026-11-09.md) records the exact closure,
review limitations, and a proposed bounded analytic question on approximate
recovery with the same code/rule. Lean is a separate certification option.
Planning only: no new experiment, calculation, external review or promotion.

**Claude review of arbitrary-time exact recovery — 2026-11-08:** user
explicitly requested Claude. One sealed revision-ciega opus round,
herramientas ce09890, on report 0828861; [unaltered review](../reports/reviews/2026-11-08-thirring-exact-recovery-opus/informe_opus.md).
Verdict: proof holds; no invalidating objection. Two minor requested
clarifications incorporated: explicit antisymmetric isometry and A's
support 1-t<=x_A(t)<=t from initial chirality. Particle/component wording
also corrected. No formulas, scientific code or output changed. Reviewer
inspected code without execution, did not check PDFs or Lean. Post-review
clarifications not sent for a second round. One external cross-family
review, no automatic promotion; all-time Lean and approximate recovery
remain outside this result. Review task closed.

**Exact later recovery in the microscopic Thirring code — 2026-11-08:**
user authorized the arbitrary-time exact recovery question. Contract
0212df6 records that the manual ray idea preceded the freeze; permanent
verifier committed before execution at 578607b.
[Report](../reports/2026-11-08--thirring-exact-recovery.md): for the same
M=1 code, fixed rule and exact free output F^T B, no matrix V satisfies
U^T B=F^T B V at any integer T>=2. Four extreme free rays force V=D;
the earliest additional contact emits a nonzero relative-edge amplitude
that later contacts cannot cancel. Input 01 has strictly positive leakage
at every such finite time. An explicit lower bound decays with T and
therefore does not exclude approximate recovery at long times.
80/80 author checks at the frozen selected times, exact integer propagation
on Z plus full antisymmetric propagation at T<=4. The arbitrary-time claim
rests on the written proof, not finite sampling. PRELIMINARY author proof,
no independent review or promotion; not formalized in Lean. The previous
Lean certificate remains a two-step result. First-step exact entangler
retained; approximate recovery and other codes/resources remain OPEN.
Contract cutoff reached; no further search or protocol opened.

**Option b: Lean statement correspondence audit — 2026-11-08:** user
explicitly authorized reading the certificate before further Thirring work.
[Audit](../reports/2026-11-08--thirring-lean-statement-audit.md) maps all nine
propositions to the report, verifies Gaussian-integer operations, code
indexing, FJ order, 25/625 denominators, K2 and Gram defect normalization.
No mismatch found in the declared finite calculation. Coverage wording
clarified: FirstGate checks four columns, with superposition by written
linearity; NoWrap is final support, with causal no-wrap argument outside Lean.
Clean lake rebuild passed including all axiom guards. Challenge/Solution
hashes match existing 3/3 mutation record; no Lean sources or physical
outputs changed. Author audit, not independent review or promotion.
Option b completed; no recovery-time experiment or option c executed during
that audit. The separately authorized exact-recovery follow-up is above.

**Two consecutive microscopic contacts, exact/Lean check — 2026-11-08:**
user asked whether composition could be checked alone or with Lean.
[Report](../reports/2026-11-08--thirring-two-contacts.md); contract d2279da
records that the manual leakage formula preceded its computational freeze.
Same M=1 code, fixed U=FJ and free output F^2 B:
K2=[I+(exp(i chi)-1)mu^2 P]D, P an orthogonal rank-two projector.
Worst leakage is 2mu^2nu^2(1-cos chi)=288/625=0.4608 at frozen parameters.
Thus the second consecutive contact is not a deterministic closed gate
in this output code; first-step exact gate remains valid.
44/44 exact/numerical author checks; independent full antisymmetric
propagator matches the Gaussian-integer reduced calculation.
Lean 4.31 core certificate checks nine finite exact identities (matrix,
Grams, projector, witness, support). Eight theorems use no axioms, one
only propext; all guarded. Canonical lean-mutar, herramientas ce09890:
3/3 false-sign/coefficient/sorry controls rejected, final clean build passes.
The Fock/reduced-model bridge and generic norm theorem are written
derivations, not claimed as fully Lean-formalized. PRELIMINARY physical
interpretation, no external review/promotion. This closes only two
consecutive contacts with no additional resources, not all architectures.

**Growing-time Thirring with exact free output — 2026-11-08:** user
authorized the proposed growing-time experiment. Contract 61a180a;
[report](../reports/2026-11-08--thirring-growing-time.md).
Same fixed rule and initial code; output B_T=F^T B, not the fixed-support
alternating frame. Exact positive result: M=1,T=1 implements
diag(1,exp(i chi),exp(i chi),1) without leakage, maximally entangling
at chi=pi/2. Microscopic one-step resource only; composition unproved.
Existing telescoping bound excludes a finite entangling effect when
T=o(M^(1/4)). For frozen schedules T=M and M^2, M=1,2,4,8,16,
no controlled gate limit established; at M=16,T=256 worst leakage
is 0.964616 and full polar-unitary error 1.274278.
Exact opposite-Gamma reduction checked against full antisymmetric
propagation for M=1,2,T<=4; strict light-cone boundaries for all samples.
123/123 author controls after squared-polar-error stability repair;
first failed run retained. PRELIMINARY, no independent review/promotion.
EXACT_MICROSCOPIC_ONE_STEP_ENTANGLER_AT_M1 /
SUBQUARTER_POWER_TIME_ROUTE_CLOSED /
LINEAR_QUADRATIC_LIMIT_NOT_ESTABLISHED /
GENERAL_GROWING_TIME_ROUTE_OPEN. No claim of asymptotic impossibility
from finite samples, no interacting relativistic limit or universality proof.
Frozen experiment completed; no further time/mass/profile sweep executed.

**Massive preflight free-bound proof repair — 2026-11-08:** following a
review observation supplied by the user, report Sec.5 now proves the
2T delta_M bound explicitly: exact and ideal one-particle maps, including
their errors, remain in opposite Gamma eigenspaces. The normalized exterior
embedding from their tensor product is isometric, so no extra sqrt(2) occurs.
All four JSON provenance hashes match current files; primary equation
locations rechecked (1711 pp.1–2; 1804 pp.5–6 for Eq.8).
No code/data changes or new experiment. Author repair, no independent
re-review or promotion; bounded-duration/code/frame scope unchanged.

**Massive Thirring algebra preflight — 2026-11-08:** user authorized
the proposed symmetry-compatible code filter. Contract cbfae56;
[report](../reports/2026-11-08--thirring-massive-preflight.md).
C_plus=(R f_even,L T f_even), C_minus=(R T f_even,L f_even);
two qubits use opposite Gamma sectors, total Q=0. The mass yields an
exact first-step logical rotation from C_plus to C_minus; the reverse
step has envelope error nu sqrt(2/M). Same-sign Gamma pairs never contact.
Instantaneous opposite-sector contact compresses to diag(1,c,c,1),
c=1+(exp(i chi)-1)/M, with leakage 2(M-1)(1-cos chi)/M^2.
F and J are not independently available controls. Telescoping bounds show
the actual fixed-rule evolution approaches local free rotations for every
bounded duration as M grows; positive ballistic-edge leakage at finite M
closes bounded-duration entangling gates for this code and output frame.
MASS_LOGICAL_MIXING_AVAILABLE /
BOUNDED_DURATION_ENTANGLING_GATE_CLOSED_FOR_DECLARED_CODE /
GROWING_TIME_SCATTERING_OPEN. Author verifier 140/140, mu=3/5,chi=pi/2,
M=1,2,4,8,16,T=1,2. PRELIMINARY, no independent review or promotion.
Preflight cutoff reached; no long-time scattering or relativistic
interacting-limit calculation executed. General massive-model universality
and growing-time protocols remain OPEN.

**Author check of Claude O1–O9 — 2026-11-08:** user requested verification.
[Audit](../reports/2026-11-08--thirring-claude-check.md), bounded charter
and permanent script preregistered at 45b933f; author verifier 28/28.
Useful scope objections confirmed: unitary non-density is not a complexity
classification, ancilla and geometry quantifiers need precision, structural
checks and repeated grams are not independent physical evidence.
Reviewer claims corrected: overlapping-support leakage is not 15/32 for every
T (at chi=pi/2 it is 0 at T=0, 3/8 at T=1, 15/32 for T>=4);
fixed minus-sign regional parity holds in the one-particle sector, not all Fock;
massive alternating charge restricts to a component-signed sum of node X,
not an unqualified sum. Transfer to pi does not refute the two-node code.
Primary 1711.03920v1 pp.1–2 acquired/read; both originals use schematic
local interaction notation. No new counterexample to ordered full-collision
closure or code unitary non-density. PRELIMINARY author adjudication, no
independent re-review of this audit or promotion. Full details qualify below.

**Claude re-review of two-node Thirring — 2026-11-08:** user authorized
sending repaired version cfeb548 to Claude. Sealed claude-opus-5-5, high,
via revision-ciega (herramientas ce09890), one round, completed.
[Report](../debates/2026-11-08--thirring-two-node-rereview-opus/informe_opus.md).
Reviewer marks R1–R4 RESOLVED and accepts the algebraic core, with new
mandatory objections O1–O9 on scope, geometry, ancilla quantifiers,
verification taxonomy, source domain and provenance. No code executed.
O1–O9 remain OPEN / AUTHOR_CHECK_PENDING: reviewer derivations and
counterexamples are not adopted as verified results. No global PASS,
promotion or new experiment. This supersedes the pending-re-review status below.

**Two-node Thirring review repairs — 2026-11-08:** user requested repairs.
Sealed Grok review (grok-4.7; herramientas ce09890; archived 66e6bc2)
gives blocks 1–4 PASS, blocks 5–6 REPAIR_REQUIRED.
[Author responses R1–R4](../reports/2026-11-08--thirring-two-node.md):
the node qubit is not established as an infrared or low-quasienergy qubit;
c_IR=a/tau refers to each free envelope after carrier removal.
Verifier output distinguishes 222 finite numerical contrasts, 6 illustrations
and algebra-only general consequences. Hadamard was not executed by U.
Antisymmetric propagation covers two bodies; three packets use labeled
trajectories. Partial-crossing leakage 0.46875 maximizes over code inputs
only at M=4,T=17,chi=pi/2. Rerun: 228/228, unchanged numerical residuals.
R1–R4 RESPONDED_BY_AUTHOR, not independently resolved; no re-review,
global PASS or promotion. This supersedes the initial no-review wording below.

**Two-node Thirring experiment — 2026-11-08:** user authorized the complete
code/collision/composition/relativistic-sector experiment;
[contract](../theory/THIRRING_TWO_NODE_GATE.md), preregistration `fd1ef6c`;
[report](../reports/2026-11-08--thirring-two-node.md).
For mu=0 and fixed on-site contact phase, the node qubit (f, Pi f) closes
exactly after a full crossing: S=exp(i chi/2) exp(i chi XX/2).
At chi=pi/2 it maximally entangles; completed crossings compose.
Conserved trajectory parities obstruct a universal unitary gate set in
this code, including independent ancillas without intermediate measurement.
TWO_NODE_COLLISION_CLOSED_AND_ENTANGLING /
MASSLESS_NODE_CODE_NOT_UNITARILY_UNIVERSAL. The two free nodal envelopes
have c_IR=a/tau after removing the pi-node Floquet carrier; no interacting
relativistic QFT limit, absolute clock frequency, or universal processor proved.
Author verifier 228/228, including direct trajectories and antisymmetric
two-fermion propagation; PRELIMINARY, no independent review/promotion.
This massless coding experiment is closed. Massive Thirring, other encodings
and the general coexistence question remain open; other gates unchanged.

**Next-session worksheet — 2026-11-07:** prepared on November 6 at user
request; [worksheet](../reports/2026-11-07--work-plan-interacting-review-repairs.md).
Priority is to resolve Claude's review objections before further model
work: scope, Hartree/Dyson conventions, symmetry/operator checks,
numerical precision and quantitative feasibility. Planning only; no
future calculation, new external review, promotion or merge executed.
Today's artifacts remain uncommitted; check working tree when resuming.

**Blind Claude review — 2026-11-06:** explicitly authorized by user;
[status and open repairs](../reports/2026-11-06--interacting-chain-review-status.md),
[sealed report](../debates/2026-11-06--interacting-chain-review-opus/informe_opus.md).
Claude Opus 5.5 via canonical revision-ciega, herramientas ce09890.
One cross-family agent review, not human review: blocks 1 and 3 PASS,
block 4 PASS for frozen effective ODE; blocks 2,5,6 REPAIR_REQUIRED.
No FAIL; no numerical execution by reviewer. Two canonical wording
overclaims corrected below; other objections and reviewer-proposed
derivations remain open for author checking. No global PASS, promotion
or microscopic QCA proof. Conditional main fusion remains inactive.

**Critical tuning/cutoff/IR control — 2026-11-06:** user requested all
three pending obligations; [contract](../theory/YUKAWA_CRITICAL_CUTOFF_IR_GATE.md),
[report](../reports/2026-11-06--yukawa-critical-cutoff-ir.md).
Derived and numerically evaluated static one-loop tadpole/scalar-curvature
counterterm candidates; no full critical-surface proof or certified
quadrature. Wilson permits additional relevant odd scalar terms, which
must also be controlled. Derived occupation-moment cutoff bounds and a
counterexample showing bounded first moment alone does not suppress CCR
boundary defect. Conditional schedule T=L,M=L²,delta=L^-12 controls
the finite-circuit error if parameter/moment bounds hold. This is a
varying circuit family, NOT fixed-QCA infrared control. PRELIMINARY,
no independent review/promotion. Critical tuning, uniform state moments,
cutoff-state convergence and fixed-QCA matching remain OPEN; conditional
main fusion not activated.

**Frozen one-loop Yukawa ODE solved, linear velocity differences and equal reference couplings — 2026-11-06:** user requested
proof, with commit/push/main fusion conditional on obtaining it.
[Contract](../theory/YUKAWA_JOINT_FLOW_GATE.md),
[report](../reports/2026-11-06--yukawa-joint-flow-proof-scope.md).
Checked Fei et al. original pp.2–5, N=8. In frozen one-loop ODE at
c=1, u'=-14u²/(16pi²), lambda/u tends to 16/3 from positive ratios.
Linear velocity modes decay with powers -1/21 and -13/21 of
1+14u0 ell/(16pi²). EFFECTIVE_ONE_LOOP_LINEAR_ATTRACTION_SOLVED /
MICROSCOPIC_QCA_THEOREM_NOT_PROVED. PRELIMINARY author proof, no review
or promotion. Critical tuning, cutoff convergence, uniform circuit
matching and exact infrared control remain OPEN. Conditional main
fusion not activated; effective equations are not a QCA proof.

**Shared Yukawa mediator bridge — 2026-11-06:** user «haz las tres»;
[contract](../theory/YUKAWA_MEDIATOR_BRIDGE_GATE.md),
[report](../reports/2026-11-06--yukawa-mediator-bridge.md).
Two-flavor extension of checked one-loop velocity beta functions gives
local linear attraction modes with generator eigenvalues 0,1,13 for
equal reference Yukawa couplings. Unequal positive couplings admit a
weighted dissipation identity. Asymptotic equality requires sufficient
integrated coupling; marginal running can meet it conditionally.
Explicit finite-cutoff scalar/Wilson Hamiltonian and finite-depth unitary
Strang circuit defined, with Trotter error bound at fixed volume and
bosonic cutoff; no cutoff-convergence error bound established.
PRELIMINARY author derivation, no review or promotion. Joint coupling
trajectory, scalar/fermion critical tuning, cutoff convergence and
microscopic critical matching remain OPEN. No QCA velocity-universality
result, global attraction or novelty claimed.

**Low-energy circuit attempt — 2026-11-06:** user requested all three
steps; [contract](../theory/LOW_ENERGY_INTERACTING_CIRCUIT_GATE.md),
[report](../reports/2026-11-06--low-energy-interacting-circuit.md).
New cubic Wilson two-species model, v1=1/3,v2=2/3, contact interaction:
explicit finite-depth Strang circuit, finite-volume/time approximation
bound, and half-filled Hamiltonian ground state with a sufficient
finite-volume weak-g gap bound. Not an exact stationary circuit state.
Canonical RG gives contact dimension -2 and no first-order slope
correction. Gaussian fixed family retains distinct velocities;
no common-speed attractor established. PRELIMINARY author analysis,
no review or promotion. Two-loop coefficients/sign, mass tuning and
thermodynamic/long-time control remain OPEN. BCC results unchanged.

**Memory decay analytic audit — 2026-11-06:** continued on «adelante»;
[contract](../theory/OCCUPIED_MEMORY_DECAY_GATE.md),
[report](../reports/2026-11-06--occupied-memory-decay-audit.md).
Derived overlap/pointwise-propagator bounds and the exact six-variable
momentum representation of the force memory. A global nondegenerate
stationary-phase estimate would suffice conditionally, but branch
crossings and the full stationary set have not been controlled.
GLOBAL_DISPERSIVE_ESTIMATE_REQUIRED / REAL_FREQUENCY_LIMIT_NOT_PROVED.
The infinite-temperature state does not isolate the IR cone; a local
cone approximation alone cannot justify removing the Abel regulator.
PRELIMINARY author audit, no independent review or promotion. No proof
of divergence, linewidth or velocity equalization; no larger numerical
scan claimed as a substitute for the missing global estimate.

**Abel memory sums with temporal bounds — 2026-11-06:** continued on
«adelante»; [contract](../theory/OCCUPIED_ABEL_MEMORY_GATE.md),
[report](../reports/2026-11-06--occupied-abel-memory.md).
Evaluated r<=24 memory matrices and momentum derivatives at the nodal
frequencies, rho=0.5,0.65,0.8. Analytic uniform coefficient bounds give
explicit geometric temporal-tail bounds for each fixed rho<1; bounds
exclude floating-point errors. Prior r<=8 reproduced within 1.72e-16.
ABEL_MEMORY_SUM_WITH_TEMPORAL_TAIL_BOUND / REAL_FREQUENCY_LIMIT_OPEN.
PRELIMINARY author result, no independent review or promotion. Bounds
diverge as rho->1; no real-frequency pole, linewidth or velocity
equalization established. No extrapolation from finite resolution.

**Occupied memory evaluated — 2026-11-06:** user chose option 1;
[contract](../theory/OCCUPIED_MEMORY_KERNEL_GATE.md),
[report](../reports/2026-11-06--occupied-memory-kernel.md).
Force-correlation reduction and numerical evaluation of the second-order
memory at delays r=1..8 for the fixed two walks, including matrices and
first physical momentum derivatives at zero. Nonzero, species-dependent
memory; two alias-free grids agree to 2.64e-16 and the first delay is
checked by direct coefficients. PRELIMINARY author result, no independent
review or promotion. MEMORY_KERNEL_REDUCED_AND_EVALUATED_R1_R8 /
LONG_TIME_SELF_ENERGY_OPEN. No temporal tail bound, linewidth, pole or
velocity attraction established. Earlier unevaluated wording below is
superseded only for this finite delay window.

**Occupied second-order partial calculation — 2026-11-06:** on «adelante»,
[contract](../theory/OCCUPIED_SECOND_ORDER_GATE.md),
[report](../reports/2026-11-06--occupied-second-order.md).
Exact one-step response multiplier K=(1-p+p exp(-i chi))^4; at p=1/2,
K=exp(-2i chi)cos^4(chi/2). Centered contraction begins at chi²/2.
Nine exact identities checked. An exact projection recurrence identifies
the temporal memory term B_1 D_0^j C_1 at the same perturbative order;
it has NOT been evaluated for the fixed walks. Status
SECOND_ORDER_INSTANTANEOUS_TERM_EXACT / TEMPORAL_MEMORY_NOT_EVALUATED.
PRELIMINARY author result, no review or promotion. No linewidth, long-time
pole or velocity equalization inferred from single-step contraction.

**Occupied stationary response — 2026-11-06:** continued on «adelante»;
[contract](../theory/STATIONARY_OCCUPIED_RESPONSE_GATE.md),
[report](../reports/2026-11-06--stationary-occupied-response.md).
The fugacity ensemble exp(-lambda_1 N1-lambda_2 N2)/Z is exactly
stationary for the number-conserving collision circuit. This occupied
mixed state is not a relativistic low-energy vacuum. Its retarded
single-particle response has only a scalar Hartree phase at first order
in chi at fixed time; no first-order slope correction. PRELIMINARY
author derivation, no independent review or promotion. Long-time poles,
second-order density correlations and spectral widths remain unproved;
no velocity equalization or RG bridge established.

**Interacting extension authorized and first filter executed — 2026-11-06:**
user granted autonomous continuation including needed extensions.
[Contract](../theory/INTERACTING_VELOCITY_BRIDGE_GATE.md),
[report](../reports/2026-11-06--interaction-vacuum-sector.md).
For the specified number-conserving density-collision QCA, the vacuum
one-particle propagator is exactly free at every coupling: interaction
vanishes on that invariant sector. `VACUUM_ONE_PARTICLE_ROUTE_CLOSED /
MANY_BODY_STATE_REQUIRED`. PRELIMINARY author proof, no promotion.
Next obligation is a stationary occupied reference state and response
observable; finite-density equalization has not been calculated.
This authorization supersedes earlier statements that an interacting
extension is unauthorized, without promoting its unproved hypotheses.

**Selection-mechanism literature filter — 2026-11-06:** user requested
the search («adelante busca el mecanismo»);
[report](../reports/2026-11-06--velocity-selection-mechanism-search.md).
`LITERATURE_MECHANISM_IDENTIFIED: INTERACTION_DRIVEN_RG_ATTRACTION`:
Anber–Donoghue arXiv:1102.0789v2, PDF pp.2–4 and 7–10, supplies an
explicit one-loop interacting fermion–scalar example with an IR-attractive
equal-velocity line. This is running of effective parameters with energy
scale, not temporal adaptation of QW coins. Common value is not fixed;
convergence can be logarithmically slow. `QW_TRANSFER_NOT_ESTABLISHED`:
no interacting finite-range QCA constructed or authorized, no anisotropy
selection proved, no microscopic selection rule specified for current
free QWs. Documentary interpretation PRELIMINARY, no independent review
or promotion. Stops at one identified mechanism; further transfer needs
a separate interacting-class charter. Earlier results and parked
hexagonal priority unchanged.

**Independent-pairs symmetry preflight — 2026-11-06:** user authorized
option 2 («adelante»). Fixed s=8 local filter, sigma/tau/rho factors;
[contract](../theory/INDEPENDENT_PAIRS_SYMMETRY_PREFLIGHT.md),
[report](../reports/2026-11-06--independent-pairs-symmetry.md).
`LOCAL_EXCHANGE_INSUFFICIENT / TWO_GENERATORS_FORCE_IDENTICAL_COPIES`:
an internal rho_x exchange permits a local isotropic splitting term;
adding conserved rho_z forces U=A tensor I_rho. Disjoint nodal phase
sets cannot be exchanged by a commuting unitary symmetry at k=0.
An exact non-scalar internal commuting F already supplies constant
invariant sectors and excludes scalar-commutant global irreducibility.
These are standard representation/algebra consequences; cutoff reached,
no new constructor, novelty claim or successor search. Author verifier
37/37; PRELIMINARY, no independent review or promotion. The local
splitting is NOT a realized Laurent perturbation or a microscopic QW
counterexample. No general no-go for other symmetry actions or for
universality. Selection and scale unresolved; previous work unchanged.

**Bounded cyclic realization attempt — 2026-11-06:** user authorized
option 1 (exact microscopic realization); separate frozen
[contract](../theory/CYCLIC_COMMON_CONE_REALIZATION_ATTEMPT.md) and
[report](../reports/2026-11-06--cyclic-common-cone-realization.md).
One s=4 ordered xyz candidate on N3, a=3/5, common T, with fixed
R_j, C and cyclic S: `CANDIDATE_FAILS_CYCLIC_COVARIANCE`.
Exact author checks 139/139 include unitarity, full eight-point support,
PHS, D2, scalar commutant and two isotropic cones c_P=c_Q=sqrt3/5.
The full update fails cyclic covariance in all eight coefficients;
an independent exact momentum section gives a nonzero order-two defect.
PRELIMINARY, not independently reviewed or promoted, no novelty claim.
The candidate is outside the enlarged symmetry class, so its robustness
obligation is not reached. Stops under its contract: no factor/order,
support or representation changes and no successor search. General
Laurent realization remains OPEN, not disproved. Selection and physical
scale unresolved; hexagonal work stays parked.

**Symmetry-plan premise audit — 2026-11-06:** user requested continuation
of today's work. Stages 1 and 2 of the saved plan were executed;
[audit](../reports/2026-11-06--symmetry-common-cone-premise-audit.md).
Manual rederivation retains the provisional D2+C normal form and its
conditional nodal nondegeneracy. Primary passages of Asboth, P17 and
Arrighi–Facchini were checked. The local conditional combination of PHS
pairing and spatial covariance forcing an invariant isotropic quadratic
form is recorded as `STANDARD_SYMMETRY_COROLLARY`; its novelty candidacy
is closed by the plan's stage-2 cutoff. PRELIMINARY author audit, no
independent review or promotion. No additional microscopic symmetry
contract or realization executed (stages 3–4 not entered). Existence of
an irreducible finite-range realization with the enlarged fixed symmetry
remains a named obligation, not an impossibility result.
`SELECTION_MECHANISM_NOT_SPECIFIED`; common physical scale and universality
between independent pairs remain unresolved. Hexagonal work stays parked;
previous results keep their scope. This bounded cutoff does not abandon
all symmetry research or authorize a successor search.

**Parallel premise audit — 2026-11-06 (recorded 2026-11-09):** a second,
independent Codex execution of the same stages 1–2 (and stage-5 diagnosis)
existed only in a local checkout; kept verbatim as
[parallel run](../reports/2026-11-06--symmetry-common-cone-premise-audit-parallel-run.md).
Same verdicts (`STANDARD_SYMMETRY_COROLLARY`,
`SELECTION_MECHANISM_NOT_SPECIFIED`); the entry above and its report remain
canonical. Same model family: not an independent review. The three entries
below come from that same local line and were reconciled on 2026-11-09.

**General U(4) coin viability — 2026-11-06:** user authorized the minimal
coin-family extension; [contract](../theory/S4_GENERAL_COIN_VIABILITY.md),
[proof](../reports/2026-11-06--s4-general-coin-viability.md).
For fixed G_i=sigma_i tensor tau_i and unit tetrahedral steps, any isolated
rank-two nodal eigenspace at k=0 with an untilted nondegenerate isotropic
linear cone has c=1/3, for arbitrary W in U(4). Rank-one compressed
tetrahedral channels force this value; no C, D2 or cyclic covariance is
assumed. Two author derivations and 55/55 exact auxiliary checks.
Outcome `NO_DIFFERENT_UNTILTED_ISOTROPIC_SPEED_AT_ORIGIN_FOR_GENERAL_U4_COIN`;
**PRELIMINARY, no independent review, promotion or novelty claim**.
This closes the declared minimal extension: no unequal-speed starting
pair, no coupling scan. General alignment remains unevaluated; no change
of shifts, dimension or node conditions is authorized by this closure.
Grok review requested by the user 2026-11-09: one sealed round (grok-4.7,
herramientas 97292a9) on 170910b, [unaltered review](../reports/reviews/2026-11-09-s4-general-coin-viability-grok/informe_grok.md):
«se sostiene», no objections. Its extra corollary (no tilted isotropic cone)
is the reviewer's, not adopted. One cross-family review; no promotion.

**s=4 cyclic realization — 2026-11-06:** user explicitly requested an
exact realization attempt; [contract](../theory/S4_CYCLIC_REALIZATION_ATTEMPT.md),
[report](../reports/2026-11-06--s4-cyclic-realization.md).
Outcome `REALIZED_WITH_ACTUAL_SUPPORT`: G_i=sigma_i tensor tau_i,
W=I tensor exp[-i*pi*(tau_x+tau_y+tau_z)/(4sqrt(3))], fixed D2+C and
simultaneous cyclic rotation of both Pauli factors. Exact finite-range
unitary, scalar coefficient commutant, two conjugate rank-two nodes and
isotropic linear speeds cP=cQ=1/3 in the declared units. Four of eight
allowed N3 coefficients cancel: actual support is the negative-parity
unit tetrahedron, r_in=1/3, NOT the full eight-point cubic hull.
The exact-eight-nonzero-coefficient variant remains OPEN. Author verifier
143/143 exact checks, including coefficient covariance, both Laurent
unitarity identities, commutant and axial eigenphase cross-checks.
**PRELIMINARY, no independent review, promotion or novelty claim.** No
strict asymptotic-body result or physical value of c; selection remains
parked. This explicit request reopens the realization attempt only.
Grok review requested by the user 2026-11-09: one sealed round (grok-4.7,
herramientas 97292a9) on 170910b, [unaltered review](../reports/reviews/2026-11-09-s4-cyclic-realization-grok/informe_grok.md):
«se sostiene», no objections; 1708.00826 not read by the reviewer.
One cross-family review; no promotion.
Not the same object as the "Bounded cyclic realization attempt" entry
above (contract CYCLIC_COMMON_CONE_REALIZATION_ATTEMPT.md): that entry
tests a different s=4 candidate (ordered xyz, a=3/5, full eight-point
support, c_P=c_Q=sqrt3/5) under its own contract. Its
`CANDIDATE_FAILS_CYCLIC_COVARIANCE` and this
`REALIZED_WITH_ACTUAL_SUPPORT` refer to different candidates, so they
do not contradict each other and neither supersedes the other.

**Selection documentary decision — 2026-11-06:** user-authorized bounded
reading of Anber–Donoghue completed;
[decision](../reports/2026-11-06--selection-rg-documentary-decision.md).
The examined mechanism runs effective parameters with energy scale, not
microscopic update rules with time. The Yukawa example assumes spatial
isotropy; its common-speed fixed line does not select a unique physical c.
No concrete interacting-QCA bridge was established in this reading.
Outcome: `DOCUMENTARY_SELECTION_ROUTE_PARKED`; no successor calculation
charter opened. `SELECTION_MECHANISM_NOT_SPECIFIED` remains for the current
free-walk class; question A and the exact s=4 spatial-symmetry realization
remain OPEN. No impossibility or novelty claim, new scientific calculation,
external review or promotion.

**Next-session plan — 2026-11-06:** user requested a work plan based on
the symmetry-selection intuition; see
[plan](../reports/2026-11-06--work-plan-symmetry-common-cone.md), written
2026-11-05. First audit the current premises and primary-source novelty;
then freeze one additional symmetry condition before any calculation.
Protection, isotropy, selection dynamics and physical scale remain
separate obligations. Planning only: no future calculation executed or
external review sent; no scientific status promoted by this entry.

**Local symmetry normal form — 2026-11-05:** continued by user instruction;
[contract](../theory/COMMON_CONE_LOCAL_SYMMETRY_NORMAL_FORM.md),
[report](../reports/2026-11-05--common-cone-symmetry-normal-form.md).
For fixed s=4, R_j=sigma_j tensor I and C=(sigma_y tensor tau_y)K,
the local Hermitian derivatives necessarily have
J_i=sigma_i tensor (v_i.tau), without assuming a shift-product ansatz.
The two conjugate nodal doublets share the linear dispersion in magnitude;
isotropy still requires equal squared axial coefficients. D2 alone permits
an extra d_i sigma_i tensor I term; C forbids it. Author auxiliary checks
279/279. **PRELIMINARY, not independently reviewed or promoted; no novelty
claim, no value of c fixed, no universality between unrelated species.**

**Local antiunitary test — 2026-11-05:** user instruction to search for
a local symmetry relating the two cones; separate
[contract](../theory/LOCAL_PARTICLE_HOLE_TWO_CONES_ATTEMPT.md) and
[report](../reports/2026-11-05--local-particle-hole-two-cones.md).
At a=3/5, theta=pi/4, the original three-shift model admits
C=(sigma_y tensor tau_y)K, C²=+I, exchanging its nodal doublets and
satisfying V U(k)* V†=U(-k). Coefficient intertwiner rank 15 (kernel 1).
For the double-shift model the rank is 16 (kernel 0): no symmetry of that
fixed local form. Author exact verifier 22/22. **PRELIMINARY, not reviewed
or promoted; no novelty or physical charge-conjugation claim.** Does not
establish cone survival or universality between unrelated species.

**Five-point extension — 2026-11-05:** user authorized a table of further
cone pairs in the double-shift architecture; separate
[contract](../theory/TWO_CONES_PARAMETER_TABLE_ATTEMPT.md) and
[report](../reports/2026-11-05--two-cones-parameter-table.md).
For a=1/5,1/3,1/2,3/5,4/5, exact author checks pass 415/415, with the same
27-point support and scalar commutant. Ratios: 3/2,2,3,4,9. In this family
c_P=(1+a)/(2sqrt3), c_Q=(1-a)/(2sqrt3); sqrt3/15 is parameter-specific,
while their sum is 1/sqrt3. **PRELIMINARY, not independently reviewed or
promoted; no universality or novelty claim.** Ends at this five-point table.

**Bounded exploratory attempt — 2026-11-05:** by user instruction to try
another pair of cones and another structure, the double-shift s=4
[contract](../theory/TWO_CONES_DOUBLE_SHIFT_ATTEMPT.md) and
[report](../reports/2026-11-05--two-cones-double-shift.md) record
`TWO_UNEQUAL_CONES`, **PRELIMINARY, not promoted**. Fixed rational point:
two isotropic untilted rank-two Floquet nodes, c_P=4sqrt3/15 and
c_Q=sqrt3/15 (ratio 4), globally irreducible, D2-covariant unitary with
normalized support {-1,0,1}^3/sqrt3. Author verifier 165/165 exact checks;
no external review or novelty claim. Different support/architecture from
the preceding three-involution attempt; not a perturbation counterexample
at fixed N3. No continuation beyond this fixed example is authorized by
the attempt; earlier frozen gates and promoted results are unchanged.

**Work priority — 2026-11-05:** user approval («adelante») to park the
hexagonal line and complete the documentary loose ends of the main
`c`/substrate line. Hexagonal results keep their promoted scope; the
all-m problem and whole class remain OPEN. No continuation is authorized.
This is a work-priority decision, not a mathematical refutation. The
stopping rationale is retrospective: the slice route has closed within
its stated scope; a two-dimensional argument would need a new charter.

**Bounded result promoted — 2026-11-05:** hexagonal trace/scalar line
(Sec. 16), m=3 only: `SCALAR_INFEASIBLE_M3` on the aligned 37-point
hexagon, with its two-parameter reduction at m=3 and the trace bridge to
walk-level non-attainment (s=2, scalar node, traceless isotropic linear
term, exact radius-one hull; pointwise, no uniform gap). Reviewed by Claude
Opus 5.5 and Grok `grok-4.7`. Not promoted: the general aligned-m
reduction, the S19 alternative proof, other radii or orientations; M1 class
OPEN.

**Gate chartered — 2026-11-05:** aligned hexagons, all m >= 4 (Sec. 16),
frozen at `689fd30`; scalar incompatibility for every m >= 4 (analytic
proof or exact certificate with universal quantifiers) or an exact
globally bounded compatible candidate; one session of at most 90 minutes. Executed
2026-11-05 (see «Gate executed» below).

**Bounded result promoted — 2026-11-05:** PH refutation test on H25
(Sec. 17, chartered `6eb50c1`): H25 `PROVED_FOR_S25` (no s=2 walk in
`W_hex^sym`, hence `W_hex`, with `conv F = H25` or H25′ reaches `r_in`),
(PH⇒) `NOT_REFUTED_ON_H25`, HX2 `CONFIRMED_FOR_S25`. Sealed Grok review PASS
plus local Codex review PASS. Qualitative gap only; (PH) not proved;
hexagonal class OPEN.

**Bounded result promoted — 2026-11-05:** aligned all-m gate (Sec. 16,
executed `1154fad`): `OPEN_AFTER_ALIGNED_ALL_M_ANALYSIS`. Promoted: for every
m >= 629 no certificate supported on the vertex-direction slice `p = 2q`
can prove scalar incompatibility (route closure only). Not promoted: any
compatible candidate, any m in 4..628, the all-m question (OPEN). Reviewed
by OpenAI `gpt-6-astra` (maths PASS, documentary repairs) and Grok
`grok-4.7` (re-review PASS).

**Gate chartered — 2026-11-03:** substrate saturation, phase 0 (Sec. 15),
frozen at `9bf3019` after two Grok rounds; a definitional audit of the
provisional statement (PH) on the promoted rows, with no confirmatory
value. OPEN; frozen, **execution not authorized**; nothing done.

**Partial result promoted — 2026-11-03:** M1 hexagonal supremum (Sec. 14,
frozen at `86573ca`, Amendment 1 at `208e1b1`): M1-B19 `PROVED_FOR_S19` (no
s=2 walk with support in the 19-point hexagon reaches `r_in`, in
`W_hex^sym`), reviewed by Grok (repair applied) and by the user; M1-B13
`PROVED_FOR_S13` promoted earlier the same day. Both bounded stages of the
contract end with a gap and no witness; whole class OPEN; S25 not
authorized.

**Novelty candidacy dropped — 2026-11-02:** by direct user instruction
(«regístralo»), after the primary-source comparison
[`reports/2026-11-02--s4-family-vs-arrighi-facchini.md`](../reports/2026-11-02--s4-family-vs-arrighi-facchini.md),
the s=4 family (Sec. 4.1) is **not pursued as a novelty candidate**.
Arrighi–Facchini is a structural antecedent (speed by compression of an
involution, Eq. (27); operator splitting; continuum cone inside the
lattice cone, Sec. V), not an identification; published hexagonal walks
already realise `c_0 < c_strict^iso` (Sec. 11). The counterexample to
strong `B_infty^*` in the declared s=4 class, its certificate and its
review are unchanged. Next candidate compared, the IR-corona theorem of
`papers/ir-corona/`: [check](../reports/2026-11-02--ir-corona-prior-art-check.md)
found neither prior prefactor asymptotics outside the propagation region
in `d >= 2` (CJWW 2024, p. 13: only two 1D studies) nor an ACSV theorem
yielding the result directly (degenerate-point theory concerns
coefficients of a fixed rational function; the signal is a sum with
N-dependent non-analytic profiles). Candidacy stands, `NOVELTY = OPEN`;
targeted search, unreviewed; ACSV monograph (2nd ed.) not read. Third
candidate, the hexagonal ceiling (Sec. 12):
[check](../reports/2026-11-02--hex-ceiling-prior-art-check.md) found no
prior speed bound, 120° optimum or non-attainment statement for
triangular/hexagonal walks; P17 (Fig. 1, p. 6) excludes isotropic `s = 2`
walks on the triangular lattice in its sense, so the ceiling concerns a
class P17 does not cover. Not refuted, `NOVELTY = OPEN`, weight low (L0
Bernstein, T1 elementary, T2 restricted, whole class OPEN). Step 4 of the
work plan (2026-11-03, user authorization, scoped to forward citations of
ADMP, JDW, P17 and arXiv:1812.02601; same report, Sec. 4):
`NOT_FOUND_IN_SCOPED_SEARCH`; closest statement JDW's forced time step
`Δt = (3/2) ε` for one construction method, not equivalent; originality
not claimed; unreviewed.

**Synthesis written — 2026-11-02:** by user instruction («redacta la
respuesta»), [`reports/2026-11-02--c-across-substrates-answer.md`](../reports/2026-11-02--c-across-substrates-answer.md)
collects the promoted answer to "how much is c on different substrates"
in the declared classes: the substrate fixes the ceiling `c_0 <= r_in`,
the walk fixes `c_0` below it, and whether the ceiling is reached depends
on the substrate (reached on line, square, BCC, cube; not by any declared
hexagonal walk; hexagonal whole class OPEN). No new computation; changes
no evidence level; the synthesis itself is unreviewed (PRELIMINARY).

**Line abandoned — 2026-11-02:** by direct user instruction («abandona
H1»), after the line review
[`reports/2026-11-02--research-lines-known-question-abandonment.md`](../reports/2026-11-02--research-lines-known-question-abandonment.md)
found that H1 has no open question serving the repo's goal (`c` across
substrates) and that its abandonment result was already met (the L2 stop
`B / OPEN_BLOCKED_METHOD`, a method obstruction). Line status:
**H1 LINE_ABANDONED_BY_USER_DECISION.** Scientific status of H1 and H1c is
unchanged: **OPEN** (unresolved), neither proved nor refuted. Every
promoted H1-line result keeps its frozen scope (Schur physical bridge,
small Gaussian profile, the Sec. 9 gate records); nothing is demoted. No
H1 work may be resumed without a new charter and user authorization.
Every "paused" wording about H1 below is superseded by this entry.

**Gate promoted — 2026-11-02:** by direct user instruction («si,
promuévelo», after the two PASS re-reviews were reported with
`PROMOTION_PENDING`), `DISPERSION_CORRECTIONS_ACROSS_LATTICES` (Sec. 13,
[`theory/DISPERSION_CORRECTIONS_ACROSS_LATTICES_GATE.md`](../theory/DISPERSION_CORRECTIONS_ACROSS_LATTICES_GATE.md))
is promoted on `research/schur-stability-audit` in its frozen scope:
`CORRECTIONS_TABLE_PARTIAL_VALIDITY_SCALE_AND_VGRP_OPEN`; Hd
`REFUTED_BY_ROW_L1` (also by L3s4 for `a < a*`), He
`CONFIRMED_IN_DECLARED_ROWS`, Hf `REFUTED_BY_ROW_L6e`. Evidence: two
houses — Gemini PASS on all six blocks; Grok REPAIR_REQUIRED (three
repairs, two in the report prose, one constant-`True` record), all
accepted and applied with no value or verdict changed; bounded re-review
of the repairs Gemini PASS and Grok PASS on R1–R4, identical input. Not
human review. Declared rows only, no general QCA law, no physical
interpretation, no novelty; scale of validity in `d >= 2` and
`V_grp^max` stay OPEN; the observational Phase 2 stays deferred without
a charter. Chartered the same day by user instruction («haz lo que
consideres, estás autorizado»); executed on «si»
([report](../reports/2026-11-02--dispersion-corrections-across-lattices.md),
verifier 81/81 after repairs, SHA256 `b7c451e2…`);
[reviews](../reports/2026-11-02--dispersion-corrections-across-lattices-review.md).
Previous status: PRELIMINARY, INDEPENDENT_REVIEW_PASS_TWO_HOUSES,
PROMOTION_PENDING. Sec. 11, L6b and Sec. 12 stay promoted as below.

**Gate promoted — 2026-11-02:** by user instruction («haz lo que
consideres, estás autorizado», after the two PASS reviews were reported
with `PROMOTION_PENDING`), `L6B_TRIANGULAR_ROW`
([`theory/L6B_TRIANGULAR_ROW_GATE.md`](../theory/L6B_TRIANGULAR_ROW_GATE.md)),
a revision of `C_ACROSS_LATTICES` restricted to row L6b, is promoted on
`research/schur-stability-audit` in its frozen scope: row L6b
`L6B_PARTIAL_VGRP_OPEN` with `s = 6`, `r_in = sqrt3/2`, `c_0 = 1/3`,
`c_strict^iso = 1/sqrt3`; parent Hb `REFUTED_BY_ROW_L6b` (first declared
row where `c_strict^iso < r_in`), Hc `CONFIRMED_IN_DECLARED_ROWS`, Ha
unchanged. Evidence: two houses, Gemini and Grok, PASS on all six blocks,
no repairs; Grok did not rerun the verifier. Not human review. One row
of a declared list, no general QCA law, no novelty; ADMP massive row and
`V_grp^max` stay OPEN. Chartered the same day by direct user instruction
(«vamos con L6b»; «sí, apruébalo y empieza»). Massless row only; it
decides parent Hb/Hc only. The parent
verifier is not modified. **Executed 2026-11-02**
([report](../reports/2026-11-02--l6b-triangular-row.md), verifier 64/64):
`L6B_PARTIAL_VGRP_OPEN`. The text fixes the labelling (6 admissible, all
equivalent); `s = 6`, not the parent's `s = 2`; `r_in = sqrt3/2`,
`c_0 = 1/3`, `c_strict^iso = 1/sqrt3` (normalised), identical for both
colourings and both coin readings; source coefficient `sqrt3/6` and the
three-update equivalence with L6a (up to a 60° rotation) reproduced. Promoted
as stated above: parent Hb `REFUTED_BY_ROW_L6b`, Hc
`CONFIRMED_IN_DECLARED_ROWS`, Ha unchanged. [Reviews](../reports/2026-11-02--l6b-triangular-row-review.md)
2026-11-02: Gemini (gemini-4-argon) PASS on all six blocks, Grok
(grok-4.7) PASS on all six blocks, identical input without Fig. 1, no
mandatory repairs. Previous status: PRELIMINARY,
INDEPENDENT_REVIEW_PASS_TWO_HOUSES, PROMOTION_PENDING.

**Gate promoted — 2026-11-02:** by direct user instruction («si,
promuévelo»), `HEX_CEILING` (Sec. 12) is promoted on
`research/schur-stability-audit` in its frozen scope: L0
`PROVED_IN_REPO` (`c_0 <= r_in` on `W_hex`, Bernstein proved in-repo);
T1 `GAP_PROVED_IN_CLASS` (`sup c_0/r_in = sqrt3/2` in the `n = 3`
antipodal subclass, attained at coplanar 120° coin axes); T2
`PROVED_FOR_MINIMAL_SUPPORT` (no s=2 walk with `F within {0} U vert(H)`
reaches the ceiling) and `OPEN_AFTER_MINIMAL_SUPPORT_ANALYSIS` in general.
Evidence: two houses — Gemini PASS (first round and re-review), Grok
REPAIR_REQUIRED then PASS on the repairs. Not human review. No general
QCA law, no claim for `s > 2` or other lattices, no novelty. HX2 in
general stays OPEN; no front is chartered beyond this.

**Gate promoted — 2026-11-01:** by direct user instruction («1»: promote
now rather than wait for Grok), `C_ACROSS_LATTICES` (Sec. 11) is promoted
on `research/schur-stability-audit` as
**TABLE_PARTIAL_L6B_UNENCODED_ADMP_MASS_VGRP_OPEN — PROMOTED IN THE
DECLARED ROWS**. Evidence: Gemini PASS (first round and bounded
re-review of the repaired snapshot); Grok PASS on the five physics blocks
and REPAIR_REQUIRED on scope/code, repairs applied but Grok's acceptance
of them **not on record** (Grok ausente, 402). Not human review. No
general QCA law, rigidity or novelty is promoted. It remains the active
front; the H1 line stays paused.

**Current update — 2026-11-01:** by direct user instruction («promocionada
9.8»), the small fixed Gaussian profile result of Sec. 9.8 is promoted on
`research/schur-stability-audit` to
**SMALL_GAUSSIAN_PROFILE_SURVIVAL_PROVED_UNDER_FROZEN_CONTRACT**. Scope:
`vartheta(X)=epsilon exp(-|X|^2)`, encoder sigma_2, detector I, fixed W,
the current two-channel functional; conditional on the promoted Schur bridge
and the frozen flat sigma_2/I theorem. Evidence: two blind cross-family
agent reviews (Claude Opus 5.5, Grok grok-4.7) PASS on identical input, no
mandatory repairs; verifier counts reproduced. Not human review. No general
H1/H1c, other profile/pair, E0, POWER_13/2_STABILITY, E/AdS or novelty
result is promoted. `Q_N != 0`, the full nonzero-epsilon coefficient and
effective `epsilon_0, N_0` remain OPEN and are **not chartered**. The H1
line stays paused: on 2026-11-01 the user redirected the project to
comparing `c` across QCA lattices and neighbourhoods (draft charter
pending, not authorized).

**Earlier update — 2026-10-31:** by direct user instruction («1 y despues 3»),
the Schur physical bridge of Sec. 9.7 is promoted on
`research/schur-stability-audit` to **SCHUR_PHYSICAL_BRIDGE_PASS_UNDER_B_F_FIXED_W**.
The completed cross-family review and bounded clarification re-review leave
no mandatory repairs for the reviewed snapshot. This supersedes pending-review
language and the older endpoint obstruction only within that bridge's F and
fixed-W scope; B alone retains its weaker conclusions. No signed nonzero
leader, general H1/H1c or E/AdS result is promoted. H1 remains OPEN and paused
at this consolidation step. The separately selected small-profile next step
requires its own preregistered contract before execution. The long status
summary below retains historical gate descriptions; where it conflicts with
this update, this update and the revised Sec. 9.7 prevail.

**Small-profile execution — 2026-10-31:** the selected next step has now
been preregistered and executed in Sec. 9.8. Status:
`SMALL_PROFILE_SURVIVAL_PROOF_WRITTEN / INDEPENDENT_REVIEW_PASS_TWO_HOUSES /
PROMOTION_PENDING`, superseded on 2026-11-01 by the promotion above.
Claude Opus 5.5 (2026-10-31) and, blind to it, Grok grok-4.7 (2026-11-01)
reviewed the exact candidate on identical input and each returned PASS on
all six blocks, no mandatory repairs. Only that
one-profile/one-pair subproblem is reopened;
the broad H1/H1c localization program stays paused. No H1 PASS is promoted.
**Status:** STANDARD WEYL/DIRAC EXACT GATE: PASS; strong `B_infty^*` REJECTED IN DECLARED s=4 CLASS; point-(3) ceiling PROVED UNDER FROZEN CONTRACT, one independent review PASS; flat CJWW (5.15) operational IR-corona result CLOSED in its frozen class; flat absolute-scale gate 4B CLOSED as `NO_ABSOLUTE_SCALE_DERIVABLE` (Sec. 8.21, within that frozen class); **H1-only extension: TWO_DISTINGUISHABLE_CHANNELS frozen by explicit model assumption** (Sec. 9.6): H1c-0a CLOSED, H1c-0b FIXED_BY_EXPLICIT_ASSUMPTION, primary observable `(L_+, L_-)`; physical realization/justification for H1 OPEN; Volterra/asymptotic localization PAUSED. H1-SR proved under frozen beta contract, H1a/H1b proof written/unreviewed, layer absolute-mass bound PASS, G-insertion and final-Q-leakage PASS_IN_LOCAL_WINDOW retain their prior scope; H1c localization and H1 remain unproved/OPEN. Exploratory sequence: T1 `PASS` with independent adversarial review for the frozen model and admissible fixed W; T2 `TRACE_COMPLETE / BOUND_NOT_TRANSFERRED`; T3 `STOPPED_NO_SIGNED_TERM`. Physical reconstruction norm audit: `PRELIMINARY: BOUNDS_TRANSFERRED / NO_SIGNED_LEADING_TERM`, the operator norm bound is direct; the L^2 stability `||t_j||_2 = O_{W,Theta}(1)` (Sec. 9.7) was repaired and has `SCHUR_STABILITY_PASS` with independent review (DeepSeek, GPT/Grok), scope `||t_j||_2` only; the vector/piece bounds that use it remain PRELIMINARY (not expressly reviewed). Physical transfer of the flat endpoints (Sec. 9.7 addendum): `ENDPOINT_TRANSFER_PARTIAL — PRELIMINARY` (Alice `O(N^-3)` transfers; no `O(N^-3)` for Bob at `vartheta != 0`; gaps L1/L2/L3; `PASS_WITH_REPAIRS`, repaired version not re-reviewed). No `E_6` or dominance claim. L2 stop gate: `B / OPEN_BLOCKED_METHOD` (PRELIMINARY decision audit; partial external review + source bounds reproduced by Claude; B structural to norm-based method, not evidence against H1; H1 OPEN and paused). The present physical stay-remainder bounds do not reach `o(N^-13/2 e^{-K_*N})` without the still-open H1c localization machinery; this is a method obstruction, not an H1 refutation. See Sec. 9.7. No H1/H1c promotion. E0 and POWER_13/2_STABILITY remain OPEN_AT_STOP; E/AdS remains STOPPED_UNPROVEN. IR spectral-attribution front (Sec. 10.1): C1 PASS, C2a PASS for sigma2/I (one independent agent review), C2b PASS for sigma2/I (B4_PRIME_PASS separately; one independent agent review), C2c structural scope C2C_PASS for the frozen 16-pair scope, C3 conditioning C3_PASS for the frozen four-encoder `M_B=I` scope.

**Branch provenance.** Earlier reconciliation was on
`research/b-infinity-post-s4-gate`; those records reached `main` through
PR #10. The promotions dated 2026-10-31 to 2026-11-02 above were made on
`research/schur-stability-audit`. On 2026-11-02 `main` (`0ee2564`, PRs #11
and #12) was merged into that branch (`ac19f4d`) to resolve the conflict in
PR #13; the 2026-09-28 checkpoint and the 4B closure below come from that
merge. By direct user instruction («fusiona el PR a main»), PR #13 was
merged into `main` on 2026-11-02 as `0e52d90`, so these promotions are now
on `main` with the same frozen scopes. The later promotions of
`L6B_TRIANGULAR_ROW` and `DISPERSION_CORRECTIONS_ACROSS_LATTICES`
(2026-11-02) were made on the same branch and, by direct user instruction
(«FUSIONAMOS main»), integrated into `main` through PR #15 with the same
frozen scopes. The later 2026-11-02 records on the same branch (per-line
known facts and abandonment results, the H1 abandonment by user decision,
the PRELIMINARY answer on c across substrates, the s=4 family dropped as a
novelty candidate, and the IR-corona and hexagonal-ceiling prior-art
checks) were, by direct user instruction («fusiona con main»), integrated
into `main` through PR #16 without any change of evidence level. The
next-session work plan (`reports/2026-11-02--work-plan-next-session.md`,
planning only) followed through PR #17 («fusiona con main»), and its
repository closure criterion (user decision) through PR #18.
Repository integration does not by itself promote an evidence level.

## Reading guide and synchronization — 2026-09-28

*Checkpoint imported from `main`. Where it conflicts with the 2026-10-31 to
2026-11-02 updates above, those updates prevail.*

This is a documentation-only checkpoint requested by the user before further
research. Its remote baseline is `main@0ad333fb645200a409733642cfccc7dd2fec8f48`.
It inventories existing evidence and imports one preliminary report; it does
not promote a scientific result, close a gate, or authorize a new calculation.

| Front | Recorded status and scope | Where to resume |
| --- | --- | --- |
| Central question: c and the substrate | Strong matching rejected in the declared s=4 class; standard Pavia equality retained; additional matching hypotheses and species universality OPEN | Sections 4–7 |
| Flat CJWW corona | CLOSED in the frozen model/protocol; this is not evidence of a natural substrate | Section 8.20; [authoritative manuscript](../papers/ir-corona/ir-corona.tex) |
| Spectral attribution | C2c PASS for the sixteen frozen pairs; C3 PASS for four encoders with M_B=I, limited to the conditioning correction | Section 10.1 |
| Physical realization / absolute scale (4B) | September 25 execution records NO_ABSOLUTE_SCALE_DERIVABLE with PRELIMINARY / PARTIAL_EXTERNAL_REVIEW evidence and a scoped September 26 review; terminal closure by user decision on September 28, recorded 2026-09-30 (PR #12) | Section 8.21; [September 25 execution](../reports/2026-09-25--physical-realization-absolute-scale-gate.md); [September 28 report](../reports/2026-09-28--physical-realization-absolute-scale-gate.md) |
| Engineered implementation (4A) | User authorization recorded, separate contract still missing | Section 8.21 addendum; no implementation opened here |
| H1 / inhomogeneous extension | OPEN; line ABANDONED by user decision 2026-11-02 (not refuted); L2 B / OPEN_BLOCKED_METHOD is a method limitation, not a refutation | Section 9.7, later repair and L2 addenda; abandonment entry at the top |
| E0 / power stability / E–AdS | OPEN_AT_STOP / OPEN_AT_STOP / STOPPED_UNPROVEN | Existing Section 9 records; no reopening |
| Independent-use discrimination cost | PRELIMINARY, independent review pending: fixed-detector Theta(delta_N^-2); uniform one-particle lower bound Omega(N^-4 exp(K_* N)) for independent uses in the same regions | [September 28 supplied report](../reports/2026-09-28--iid-message-discrimination-cost.md) |

**Local history reconciled (update 2026-09-30).** The local commits
`16c4f0f` and `13d398a`, not retrievable when this checkpoint was written,
reached `main` through PR #12 (merge `442cade`). The chronology conflict in
Section 8.21 was resolved there by user decision: the September 25 execution
and authorization record stays canonical; the September 28 report is cited as
the later terminal closure, and its account of authorization is superseded by
that record. This checkpoint adds no further 4B closure or evidence-level
promotion.

**Next step before new research.** Independently review the imported
discrimination-cost report, including its declared baseline `13d398a` (now in
main) and inherited sixteen-pair asymptotic. The manuscript at `3a44725`
keeps the algebraic asymptotics for all sixteen pairs but restricts the
operational claim to the twelve Pauli pairs; the four M=I pairs are
reference controls, and the review must keep that distinction. Until then the
cost remains PRELIMINARY. A universal operational boundary at c, viable
communication inside it, other geometries, correlated uses, and stability
under perturbations remain unproved and are not opened by this checkpoint.


**Repository:** `nacho09021973/qca-causal-cones`

**Evidence baseline:** `2c7c2c9433e5817763fbeb8e400580f54a9dbeb0`.
Canonical promotion is recorded in
[`2026-09-14--standard-gate-promotion.md`](../reports/2026-09-14--standard-gate-promotion.md).
**Only point (3), the strict-cone ceiling, is chartered and authorized by
direct user instruction** (Sec. 7.2). The full C gate is not ratified.

**Correction (2026-09-14):** `B*` as a comparison against the one-step
inradius `r_in(C_micro)` is superseded by `B_infty^*`, a comparison against
the strict asymptotic isotropic speed `c_strict^iso`. See
[`B_STAR_HYPOTHESIS.md`](../theory/B_STAR_HYPOTHESIS.md) and
[`MASSLESS_INRADIUS_RIGIDITY_GATE.md`](../theory/MASSLESS_INRADIUS_RIGIDITY_GATE.md)
Sec. 0. New baseline-specific certificate: for the
standard Pavia Weyl family in d=3, `C_infty^strict = C_micro` exactly, so
`c_strict^iso = r_in(C_micro) = 1/sqrt(3)`; see
[`2026-09-14--strict-asymptotic-pavia-baseline.md`](../reports/2026-09-14--strict-asymptotic-pavia-baseline.md).
This baseline-specific certificate did not by itself close the gate; the
later s=4 counterexample completed it for the declared s=4 class.

**Integration (2026-09-15, branch-local):** an explicit irreducible `s=4`
family on the same `N_3`, with the same `D2` action, has
`C_infty^strict = C_micro` and `c_strict^iso = 1/sqrt(3)`, but
`c_0(a) = a/sqrt(3)` for every `0 < a < 1`. This is `COUNTEREXAMPLE_VERIFIED`
in the sense of the
[gate charter](../theory/MASSLESS_INRADIUS_RIGIDITY_GATE.md) Sec. 5 for the
declared `s=4` class (Sec. 4.1 below). It does not refute the standard Pavia
`s=2` certificate above. Evidence:
[analytic note](../theory/S4_STRICT_CONE_COUNTEREXAMPLE.md) and
[freeze record](../reports/2026-09-15--s4-strict-cone-counterexample-freeze.md)
(`1dae941`), [independent review](../reports/2026-09-15--s4-independent-review.md)
(`aeec462`), [prior-art audit](../reports/2026-09-15--s4-family-prior-art-audit.md)
(`f74018f`). **NOVELTY = OPEN.**

## 1. Purpose

The project asks whether the relativistic propagation speed seen in the low-energy effective theory of a finite-range QCA is determined by the causal geometry of the microscopic substrate.

The original slogan — “`c` is the maximum speed of the substrate” — has been split into precise statements. Its literal strong form does **not** survive generically in finite-range lattice QCA for spatial dimension `d >= 2`.

## 2. Frozen objects

Let the one-step displacement set be `N` (dimensionless lattice displacements unless scale is explicitly restored).

### Microscopic causal body

`C_micro := conv(N)`.

With lattice spacing `a` and time step `Δt`, physical velocities are obtained by the corresponding scale factor.

For a unit vector `n̂`, define the support function

`h_C(n̂) := sup_{v in C_micro} n̂·v`.

Define

`r_in(C_micro) := min_{||n̂||=1} h_C(n̂)`

and

`V_causal^max := max_{||n̂||=1} h_C(n̂)`.

### Spectral propagation

For Bloch eigenphases `exp[-i ω_s(k) Δt]`, define

`V_grp^max := sup_{s,k} ||∇_k ω_s(k)||`.

In one dimension, finite range and unitarity give the classical Bernstein-type bound

`V_grp^max <= r a / Δt`.

In more than one dimension the correct primitive object is directional support, not a single scalar causal speed.

### Relativistic low-energy speed

`c_IR` is the speed parameter of the relativistic effective theory.

- For a gapless branch, it may be read from the linear slope at the relevant low-energy node.
- For a massive relativistic sector, `|∇ω(0)| = 0`, so `c_IR` must be read from the low-energy Hamiltonian/EFT structure, not from the slope at the origin.
- At finite lattice mass, the spatial coefficient of the interpolating Hamiltonian and the coefficient inferred only from the `k^2` term of `ω^2` need not coincide exactly because lattice corrections contribute at the same order.
- In the verified standard Dirac couplings they differ for every `0 < m < 1`.
  Name the extraction `c_H` or `c_{ω^2}`; do not use an unspecified finite-lattice
  `c_IR` as though those coefficients were interchangeable.

## 3. Established status

### 3.1 Bernstein

**Status: CLASSICAL / NOT NOVEL**

Bernstein gives a clean route from finite Fourier/Laurent range to a derivative bound. The scalar equality theory is prior art. It is background, not the main project claim.

### 3.2 Three distinct levels

**Status: FROZEN**

Do not identify:

`C_micro`, `V_grp^max`, and `c_IR`.

### 3.3 Old strong hypotheses

Define:

- `B_max`: `c_IR = V_causal^max`;
- `B_full`: the isotropic IR velocity ball equals `C_micro`;
- `B_touch`: the isotropic IR ball is tangent to `∂C_micro`.

For an isotropic IR ball contained in a convex microscopic causal body,

`c_IR <= r_in(C_micro) = min h_C <= max h_C = V_causal^max`.

If `C_micro` is anisotropic, then `min h_C < max h_C`, hence `B_max` is impossible.

For a finite-range lattice QCA in `d >= 2`, `C_micro` is a polytope. A nondegenerate Euclidean ball is not a polytope, so exact `B_full` is impossible.

`B_touch` is weaker and is equivalent to the candidate equality

`c_IR = r_in(C_micro)`

when the IR cone is isotropic and centered in the same velocity coordinates.

Therefore:

- `B_max`: **REJECTED generically for anisotropic finite-range lattice QCA in d >= 2**;
- `B_full`: **GEOMETRICALLY IMPOSSIBLE for exact isotropic IR ball vs finite polytope in d >= 2**;
- `B_touch`: **NOT equivalent to “c is the maximum substrate speed”**.

## 4. Canonical hypothesis status

### A — IR universality

Why do distinct low-energy species share the same effective relativistic cone/speed?

**Status: OPEN**

### B_infty^* — strict asymptotic matching (supersedes B* / inradius matching)

Candidate:

`c_0 = c_strict^iso`, `c_strict^iso = min_{n̂} h_infty(n̂)`,

with `h_infty` the strict asymptotic support function of
[`CAUSAL_BODY_GEOMETRY.md`](../theory/CAUSAL_BODY_GEOMETRY.md) Sec. 6.
Interpretation: `c` would match the exact long-run isotropic propagation
speed of the same dynamics, not necessarily the inradius of the one-step
body `C_micro` — the two satisfy `c_strict^iso <= r_in(C_micro)` in general,
with equality only where separately certified (see the d=3 row below).

| Claim | Status and scope |
| --- | --- |
| A — IR universality | **OPEN** |
| B_max | **REJECTED** under isotropic containment in an anisotropic causal body, d >= 2 |
| B_full | **REJECTED / GEOMETRICALLY IMPOSSIBLE** for a nondegenerate isotropic ball equaling a finite lattice polytope, d >= 2 |
| Exact finite-mass B* | **REJECTED IN STANDARD DIRAC FAMILY**, for both specified extractions, every 0 < m < 1 (comparison against `r_in(C_micro)`, unaffected by the B_infty^* correction) |
| B*_0 (linear order, `c_0=r_in`) | **VERIFIED FOR STANDARD WEYL FAMILY / GENERALITY OPEN** |
| B*_cont | **VERIFIED FOR STANDARD DIRAC COUPLINGS / GENERALITY OPEN** |
| B_infty^*, d=3 Pavia baseline (`C_infty^strict=C_micro`, full nonlinear order) | **CERTIFIED for the standard Weyl family `A+,B+,A-,B-`** (`s=2`): `c_0 = c_strict^iso = 1/sqrt(3)`; d=1,2 not checked; unaffected by the s=4 result |
| Strong B_infty^* (`c_0 = c_strict^iso` forced by locality, unitarity, homogeneity and D2 covariance at fixed `N_3`) | **REJECTED IN DECLARED s=4 CLASS** — explicit counterexample, Sec. 4.1; false for any class containing that family |
| B_infty^* in the published minimal `s=2` class (P17, including its Eq. (2)) | **NOT REFUTED by the s=4 result.** Origin-node matching follows conditionally from P17's classification and the standard certificate. Transport across all of P17's equivalences remains unchecked (Q-b). The separate frozen `(V4, Pauli)` class is proved rigid without assuming Eq. (2) on `research/inverse-gravity-design`, as recorded below |
| B_infty^* for `s=2` without P17 Eq. (2) | **RESOLVED IN THE DECLARED FAMILIES P AND F on `research/inverse-gravity-design`.** `(V4, tetrahedron, Pauli)` has `RIGIDITY_PROVED_FOR_FROZEN_CLASS` and `SATURATION_PROVED_FOR_CLASS`, with `c_0 = c_strict^iso = 1/sqrt(3)` at every admissible node. All other classes in those families are empty. Promoted at `b67ea83`, `014753e`, `ea3f401`. Other settings remain OPEN |
| B_infty^* with an irreducible internal symmetry representation `R` for `s>2` | **EMPTY_CLASS, ESTABLISHED IN THE DECLARED CLASSES T3/O3/O4 on `research/inverse-gravity-design`**, promoted at `5424771`. Under `D2` there is no projective irreducible `R` with `s>2`. The T/O result concerns full `N_3` without an on-site term and makes matching vacuous there. Other groups and supports remain OPEN |
| Novelty of the s=4 family and its strict-support statement | **CANDIDACY CLOSED** (user decision 2026-11-17, «cierra la candidatura s=4»; supersedes the restricted-claim candidacy of the same day and «not pursued», 2026-11-02). Reason: the family is exactly a homogeneous AF (3+1) walk in AF's architecture under the explicit-map gate (`AF_EQUIVALENT_VIA_ANSATZ`, reading R1-R3, unreviewed), the mechanism is AF's, and the general phenomenon (substrate does not fix c_0) is published (1906.04483, 2601.15885); the remaining claim (DEP-isotropic, s=4, continuous c_0) was judged too narrow to pursue. Not pursued further: independent review of the explicit map, write-up. Mathematical results, reviews and promotions unchanged |

The restricted statements are established for the declared cases below.
There is no general rigidity theorem, proof of A, or novelty claim.

**Cross-branch reconciliation — 2026-11-19.** The former blanket OPEN row
omitted completed work on `research/inverse-gravity-design`. The rows above
now refer to its recorded outcomes. Source snapshot is
`28c686ee59366995246d7342e6b05a5ae09a1955`, inspected with `git show`.
This is a documentary reconciliation of existing branch-local statuses.

- Irreducible matching contract `theory/IRREDUCIBLE_ISOTROPY_MATCHING_GATE.md`,
  preregistration `d112bb0`: T3/O3/O4 EMPTY_CLASS, promoted at `5424771`.
  Report `reports/2026-10-28--irreducible-isotropy-step01.md` and sealed
  reviews by Gemini (ACCEPT), Grok and DeepSeek (ACCEPT_WITH_REPAIRS) are on
  the source branch. Grok's final wording repairs were applied at `5bb09df`
  and were not re-reviewed. Reviewers did not execute the certificates.
- Minimal `s=2` contract `theory/MINIMAL_S2_RIGIDITY_GATE.md`, preregistration
  `785565c`: stage (a), 4b-1 and 4b-2 promoted at `b67ea83`, `014753e` and
  `ea3f401`. Reports `reports/2026-10-29--minimal-s2-step00.md`,
  `reports/2026-10-29--minimal-s2-step4b1.md` and
  `reports/2026-10-29--minimal-s2-step4b2.md` record the frozen families and
  review limits. The linear `2O` irrep E and scalar full-active-support case
  were uncovered by the earlier T3/O3/O4 gate, but were subsequently
  excluded within these families. Q-b transport remains open.
- The `s=3` contract `58ea188` has an executed determinant-parity result in
  `reports/2026-10-29--s3-parity-step0.md`, PRELIMINARY with review pending.
  Its declared result is for `s=3`. Extension to other odd dimensions is
  reserved for a separate charter by that report.

All these contracts use `N_3` without an on-site term. Reflections, other
supports and reducible representations outside the declared classes retain
their existing coverage limits. The referenced artifacts remain on the
source branch and are accessible by `git show <source-snapshot>:<path>`.
No new calculation, verifier change, successor charter or execution follows
from this reconciliation. The repository pause remains in force.

### 4.1 Declared s=4 counterexample class

**Status: COUNTEREXAMPLE_VERIFIED for this class; independent review PASS;
NOVELTY: candidacy closed (user decision 2026-11-17; see the Sec. 4
table).**

**Cross-family review (2026-12-10, user «sí, lanza la revisión ciega con
Grok»):** the 2026-09-15 review (`aeec462`) does not record which model or
person performed it, so it did not count as a different-family review.
Sealed blind review by Grok (`grok-4.7`, `revision-ciega grok`,
`~/herramientas` `4a4fcca`) of the analytic note and both certificates as of
`1dae941`/`aeec462`, unchanged since: **se sostiene**, no correctness
objections. Grok re-derived by hand the vertex trace (including
`|a(2a^2-1)| < 1` on `(0,1)`), `conv(S_n/n) = C_micro` for every `n`,
irreducibility, `P_+ Gamma_i P_+ = a sigma_i P_+` and the metric identity, and
judged that multiplicity 4, Floquet-shifted nodes and comparing one doublet
with the full symbol's body are the content of the counterexample, not a
hidden assumption excluded by the strong form. It notes that the two
certificates are independent in method but not in origin, and that neither
certifies the asymptotic body or the passage from compression to `c_0`
(analytic). [Brief and unaltered report](../reports/reviews/2026-12-10-s4-strict-cone-counterexample-grok/informe_grok.md)
(`3be231e`). Status unchanged; this adds the cross-family review. Illustration
(not a certificate): [figure](../reports/figures/s4_strict_cone/s4_strict_cone.png),
`scripts/plot_s4_strict_cone_counterexample.py` (`823ba34`).

| Item | Declaration |
| --- | --- |
| Geometry | d=3, `N_3 = {(+/-1,+/-1,+/-1)/sqrt(3)}`, all eight modes active, no on-site coefficient, one complete update per time unit, phase `exp(-i k.h)` |
| Internal space | `s=4 = C^2_sigma (x) C^2_tau`; parameter `0<a<1`, `b=sqrt(1-a^2)` |
| Symbol | `A_a(k) = W exp(-i q_x Gamma_x) exp(-i q_y Gamma_y) exp(-i q_z Gamma_z)`, `q_i=k_i/sqrt(3)`, `W = I (x) exp(-i pi tau_z/4)` |
| Isotropy | D2 half-turns acting on `N_3`; `R_i = sigma_i (x) I_2` — two copies of the Pauli projective class, hence a **reducible** representation; full cubic symmetry not assumed; at `theta=pi/4`, isotropic in the sense of Definition 1 of arXiv:1708.00826 with homogeneity condition (2), for every `0<a<1` — ESTABLISHED in that scope, promoted 2026-11-17 ([report](../reports/2026-11-17--s4-dep-isotropy.md)) |
| Irreducibility | Dynamics irreducible: scalar joint commutant of all eight Fourier coefficients |
| Gapless sector | `k=0`; two isolated rank-two clusters at quasienergies `+/-theta`, `theta=pi/4`; isotropic, untilted cones measured from each cluster's node |
| Result | `C_infty^strict = C_micro` exactly (all vertex traces nonzero, so no vertex coefficient is nilpotent); `c_strict^iso = 1/sqrt(3)`; `c_0(a) = a/sqrt(3)` |
| Coverage | One particular product ansatz, not a classification of four-component walks |

Scope limits, all retained:

- **Procedure.** The class table above was written at the freeze and review,
  after the construction, not before solving as charter Sec. 2 requires. This
  limits which classes the example speaks to; it does not affect the
  mathematical validity of the certified inequality.
- **Strict means exact support.** Vertex amplitudes may decay exponentially.
  No ballistic, essential or Lieb-Robinson front statement is made.
- **Floquet-shifted nodes.** `A(0) = W` is not a global phase.
- **Family identity only.** For `0<theta<pi/2`,
  `c_0^2 + 2 sin^2(Delta eps/2) g_ii(0) = 1/3`, where `Delta eps = 2 theta`
  and `g` is the projector quantum metric. It comes from the
  intra/inter-sector split `a^2 + b^2 = 1` of the involutions `Gamma_i`.
  Equating `1/3` with `(c_strict^iso)^2` additionally needs vertex survival,
  which is certified at `theta=pi/4`, or, for fixed `a`, on an open
  neighbourhood where all vertex traces remain nonzero. This is not a
  general QCA theorem.
- **Prior art.** Product-of-projector walks (MB18, BM25), four-component Weyl
  mixing (BB94), shifted Floquet Weyl nodes, adjustable continuum velocity,
  and involution block completion (AF16/17) are antecedents and must be
  attributed. Raynal's explicit s=4 Dirac family is excluded as an
  identification. The most useful open equivalence check is AF16/17's
  homogeneous paired-walk specialization.
- **Certificates.** `scripts/cert_Aa_s4_counterexample.py` and
  `scripts/review_Aa_s4_exact.py` both return PASS (SymPy 1.14.0, zero
  tolerance), and `scripts/verify_weyl_dirac_gate.py` still returns PASS
  (375 checks), on this branch.

## 5. Completed standard Weyl/Dirac exact gate

**Status: PASS — 247 exact checks, zero tolerance, specific negative controls.**

Evidence is the committed
[contract](../reports/2026-09-14--weyl-dirac-gate-contract.md),
[analytic derivation](../reports/2026-09-14--weyl-dirac-exact-gate.md),
[verification record](../reports/2026-09-14--weyl-dirac-verification.md), and
[permanent verifier](../scripts/verify_weyl_dirac_gate.py) at `2c7c2c9`.
Source provenance and the published sign/dagger issues are recorded there.
The analytic proof establishes the open mass interval and continuum scaling;
the check count alone is not their justification or a formal proof certificate.

### Declared family and coordinates

The cases are d=1 A; d=2 A, B; d=3 A+, B+, A-, B-, with the standard d=2
on-site rotation parameter fixed to zero. The d=1 Dirac reduction also covers
the minimal two-component blocks. The seven symbols are not seven independent
geometries: transposes/chiralities within a dimension share support, inradius
and linear speed. There are three dimension-specific geometries in this battery.

Use Cartesian Euclidean coordinates dual to unit-length neighbors and one
complete update per time unit:

`N_d = {(+/-1, ..., +/-1)/sqrt(d)}`,

`C_micro = [-1/sqrt(d), 1/sqrt(d)]^d`,

`r_in = 1/sqrt(d)`, `V_causal^max = 1`.

### Massless equality

For d=1,2,3 in this family, at the declared zero node,

`m = 0: c_0 = r_in = 1/sqrt(d)` — **EXACT**.

This is equality of the linear IR coefficient, not exact finite-momentum
relativistic dispersion or a theorem about every admissible symbol.

### Fixed nonzero lattice mass

For `U_k = [[n A_k, i m I], [i m I, n A_k^†]]`,
`0 < m < 1`, `n = sqrt(1-m^2)`, use `U = exp(-i H)` and the logarithm branch
continuous from the identity near the massless zero node. Then

`cos ω_D(k) = n cos θ(k)`, `M = ω_D(0) = arcsin(m)`,

`F(m) = arcsin(m) sqrt(1-m^2) / m = M cot M`, with `0 < F < 1`,

`c_H = r_in F < c_{ω^2} = r_in sqrt(F) < r_in` — **EXACT**.

Exact finite-mass B* is refuted in the standard family under either extraction.
This result is no longer PRELIMINARY.

The quadratic mass-direction Hamiltonian term `b |k|^2 β` reconciles the two
expansions: `b = r_in^2 n (1-F)/(2m)` and
`c_H^2 + 2 M b = c_{ω^2}^2`. Their discrepancy is a lattice correction,
not a failure of the exact spectrum or an inconsistent calculation.

The endpoint m=1 is separate: actual hopping vanishes, active support becomes
`{0}`, and its inradius and spatial coefficients are zero. It is not covered
by the strict inequalities for `0 < m < 1`.

### Small-mass / continuum matching

For each standard coupling in d=1,2,3,

`lim_{m -> 0+} c_H(m) = lim_{m -> 0+} c_{ω^2}(m) = r_in`.

**VERIFIED FOR STANDARD DIRAC COUPLINGS.** Matching is asymptotic in m;
the equality of the limits is established analytically. The joint scaling
of momentum, dimensionless mass, neighbor length and time step is specified
in the report. Its continuum statement is local at fixed rescaled momentum
and mass, not a full propagator convergence theorem on arbitrary states.

## 6. Current scientific interpretation

**Superseded as the active line by Sec. 8 (2026-09-16).** This section records
the `B_infty^*` reading of the project and remains valid where proved, but its
scalar summaries must be read under the scope correction in Sec. 8.6.

The live idea is no longer:

`c = maximum microscopic speed`,

nor, unqualified, `c_massless = r_in(C_micro)`. The corrected comparison is
`B_infty^*`: `c_0 = c_strict^iso`, the exact strict asymptotic isotropic
speed of the same dynamics (Sec. 4). Its strong form is rejected in the
declared s=4 class (update below). `r_in(C_micro)` remains a provable
upper bound (`c_strict^iso <= r_in(C_micro)`), and is known to be exactly
attained — `c_strict^iso = r_in(C_micro)` — for the standard Pavia Weyl
family in d=3, by an explicit vertex non-nilpotency certificate, not merely
by the linear-order Taylor coefficient.

**Update (2026-09-15, branch-local).** Locality, unitarity, homogeneity and
D2 covariance at fixed `N_3` do **not** force `c_0 = c_strict^iso` once the
internal dimension is enlarged. The s=4 family (Sec. 4.1) keeps the whole
strict body, `C_infty^strict = C_micro`, while its Weyl slope varies
continuously below `1/sqrt(3)`. The strict causal body alone therefore does
not fix the Weyl speed. In this family the missing speed is exactly
accounted for by the inter-sector part of the involutions (the family
identity in Sec. 4.1). Whether that is a structural principle or a feature of
this ansatz is **OPEN**.

What remains unknown is which additional hypotheses restore matching: `s=2`
minimality with or without P17 Eq. (2), irreducibility of the internal
symmetry representation, a whole-symbol common cone, or something else.
Whether `c_strict^iso` saturates `r_in(C_micro)` for every admissible symbol
(saturation, charter Sec. 0(ii)) is a separate question and also remains
open.

At finite mass the two natural extraction procedures differ exactly. A common
relativistic coefficient is recovered in the specified continuum limit.
Additional equivalent representatives cannot resolve the open generality issue;
any successor gate must examine structural freedom under fixed causal geometry
and discrete isotropy.

**Update (2026-09-17, branch-local, frozen class of Sec. 8 only).**
`B_infty^*` matching in Sec. 4 is unchanged. What is now closed is the
**operational IR question** on the preregistered CJWW (5.15) protocol of
Secs. 8.16–8.20, not the matching hypothesis. In that class there is an
IR-controlled operational response outside the emergent cone, and it is
not a mere UV-propagator artefact:

`c_IR < v_micro` (already geometric for (5.15)) and
`IR probe → δ_B(N) ≠ 0` for large `N`, with
`δ_{M,M_B}(N) ∼ |C_{M,M_B}(θ_N)| N^{-13/2} e^{-K_* N}`
on the twelve Pauli pairs (Sec. 8.20). The signal is
`IR_SIGNALING_NONPERTURBATIVELY_SUPPRESSED`. This is theoretical step 3
of the physical line, closed inside the preregistered class. It is not
`D_B > 0` for every QCA, not a claim about nature, and not a further
signalling calculation. Sec. 8.21 has now been executed with terminal state `NO_ABSOLUTE_SCALE_DERIVABLE` (preliminary; partial external review + Claude review 2026-09-26, see Sec. 8.21).

## 7. GATE STATUS — only point (3) authorized by the user

**MASSLESS INRADIUS RIGIDITY GATE — COUNTEREXAMPLE_VERIFIED IN DECLARED s=4
CLASS (branch-local); s=2 and irreducible-R classes OPEN; point (3) ceiling
investigation separately chartered by direct user instruction.**
(Charter name kept for continuity; its comparison target is corrected, see
[`MASSLESS_INRADIUS_RIGIDITY_GATE.md`](../theory/MASSLESS_INRADIUS_RIGIDITY_GATE.md)
Sec. 0.) Where the charter or
[`B_STAR_HYPOTHESIS.md`](../theory/B_STAR_HYPOTHESIS.md) still describe the
gate as having no counterexample, this section overrides them
(`PROJECT_INSTRUCTIONS.md` Sec. 2).

### 7.1 Superseded operative plan

The 2026-09-14 deliberation
([`debates/2026-09-14--1711--siguiente-paso-b-infinito-rigidez-vs-saturacion.md`](../debates/2026-09-14--1711--siguiente-paso-b-infinito-rigidez-vs-saturacion.md))
predates the s=4 result. It recommended freezing an `s=2` contract on `N_3`,
filtering candidates by non-nilpotent vertices, and escalating to `s>2` only
after exhausting that class. That order was not followed, and its
"rigidity vs saturation" framing cannot continue as written. It is kept as
historical decision material, not as a current plan. Its open point about
whether P17 Eq. (2) is derivable from the charter's identities still matters
for the `s=2` question.

### 7.2 Point (3) — direct user authorization, not a ratification

**Authorization (2026-09-16):** after the incomplete ratification, the user
explicitly instructed: "pues adelante, punto (3)". Accordingly,
`STRICT_CONE_CEILING_N3 = AUTHORIZED_BY_DIRECT_USER_INSTRUCTION` under the
[frozen point-(3) contract](../theory/STRICT_CONE_CEILING_N3_GATE.md).
Its sole target is `c_0 <= c_strict^iso` in all directions, including
degenerate Floquet nodes and eigenvalue collisions in U^n. The contract
was frozen at `4135625` with initial scientific status **OPEN**. No L1,
defect-metric or other C step is authorized by this instruction.

**Point-(3) result (2026-09-16):**
`PROOF_COMPLETE_ONE_INDEPENDENT_ADVERSARIAL_REVIEW_PASS`;
`THEOREM_STATUS = PROVED_UNDER_FROZEN_CONTRACT`. The
[analytic report](../reports/2026-09-16--point-3-strict-cone-ceiling.md)
supplies a matrix-polynomial boundary bound, compression to the original
eigenspace, a direct directional-slope argument, and the exact support
limit. The author's assessment is `PASS_ANALYTIC` under the frozen
contract. The [independent adversarial review](../informe_adversarial_punto_3.md)
at `bd44122`, reviewing `db083af` against `4135625`, records
`ACCEPT_AS_WRITTEN`, with no mandatory repairs. One independent review is
complete; it is not a five-member ratification. The follow-up incorporates
its recommended sign control and expository clarifications without changing
the frozen quantifiers. The bound is proved for the admitted cones and the
exact support of the full symbol on N3, including degenerate Floquet nodes
and collisions of eigenvalues after taking powers. It does not establish a
sector-intrinsic or ballistic bound, or an extension to incommensurable
displacement sets. No numerical search or scientific script was run.
The full C gate is neither ratified nor closed;
L1 remains a manual candidate and the defect identity remains family-only.
The s=4 example refutes equality and is consistent with this ceiling.
**NOVELTY = OPEN.**

The 2026-09-16 ratification attempt is `ABORTED_OR_INCOMPLETE`: Gemini was
absent at launch; the process was interrupted without a final verdict. Three
first-round turns completed — ASTRA `PREFER_A`, CLAUDE OPUS `RATIFY_C`
conditioned on its own amendment (i), CIRO `RATIFY_C` — and ABNER's turn was
sent but never returned. That is neither a closed round nor five-member
ratification, so the status above is unchanged. The partial acta is archived
at [`2026-09-16--ratificacion-gate-completitud-axial-n3.md`](../debates/2026-09-16--ratificacion-gate-completitud-axial-n3.md);
the raw session log stays local and unversioned.

**Candidate from a degraded debate (2026-09-15):**
`GATE_COMPLETITUD_AXIAL_N3 = CANDIDATE_FROM_DEGRADED_DEBATE`, **not
authorized.** In the
[deliberation](../debates/2026-09-15--1100--siguiente-gate-b-infinito-post-s4.md),
four members proposed `AUTHORIZE_C`. The tool classified the run as
`DEGRADED_NO_CONSENSUS`: ASTRA failed two turns (Codex usage limit) and was
excluded. ASTRA's recorded preference was A, and its objection that C reaches
`c_strict^iso` only through the still unproven bound `c_0 <= c_strict^iso`
was left unanswered. The earlier requirement of five-member ratification
has not been met. The later direct user instruction above authorizes only
point (3) under a separate contract; it does not authorize the full C gate
or convert either incomplete debate into consensus.

Research directions (only the point-(3) ceiling is now frozen):

1. **Surviving bounds.** Which inequalities between `c_0`, `c_strict^iso`
   and `r_in(C_micro)` hold for every admissible symbol? Currently
   `c_strict^iso <= r_in(C_micro)` is established. `c_IR <= r_in(C_micro)`
   is established only under the isotropic-containment premise of Sec. 3.3.
   `c_0 <= c_strict^iso` is proved under the frozen point-(3) assumptions,
   with one independent adversarial review PASS. Thus every admitted cone
   satisfies `0 < c_0 <= c_strict^iso <= 1/sqrt(3)`. Equality and microscopic
   saturation are not consequences of this ceiling.
2. **Restoring hypotheses.** Which explicitly stated extra assumptions (for
   example `s=2` minimality with or without Eq. (2), or an irreducible `R`)
   give `c_0 = c_strict^iso` for a whole declared class?
3. **Intra/inter rule.** Does the s=4 family identity reflect a general
   structure that accounts for the missing speed, or is it specific to this
   ansatz?

Every class must keep the quantifiers of charter Sec. 2 and be declared
**before** solving.

### 7.3 Original gate question (answered for the declared s=4 class)

The original question was whether another admissible massless symbol can have
`0 < c_0 < c_strict^iso` for its own strict asymptotic body, while preserving
the same `N`, `C_micro`, embedding, unitarity, homogeneity and discrete
isotropy as its selected standard baseline. A candidate whose `c_0 < r_in(C_micro)`
only because its own strict body already falls short of `r_in(C_micro)` is not
this counterexample; see the charter's Sec. 0 for the (i)/(ii) split.

**Erratum (2026-09-15).** Earlier wording here attributed such a shortfall to
a nilpotent one-step coefficient. What is established is only this: a
saturation failure `c_strict^iso < r_in(C_micro)` requires at least one
nilpotent vertex coefficient (contrapositive of the vertex lemma). The
converse is not established. A nilpotent vertex removes the exact ray `n.h`
from `S_n`, but it does not by itself determine `c_strict^iso`, which must be
computed. See the charter's erratum.

The [gate charter](../theory/MASSLESS_INRADIUS_RIGIDITY_GATE.md) requires the
internal dimension, isotropy group/action and representation, node/sector,
and any irreducibility assumptions to be explicit before solving. Do not
silently introduce minimality or weaken the symmetry when interpreting a result.

- One exact admissible counterexample refutes B_infty^* for a class containing
  it (realized for the declared s=4 class, Sec. 4.1).
- A rigidity claim requires an exhaustive analytic argument for an explicitly
  quantified class; failure to find a deformation is not such an argument.
- The absence of a continuous deformation alone does not exclude disconnected
  admissible symbols. A restricted proof leaves wider generality open.
- Prior-art classification assumptions must be checked before any novelty claim.

### Stop rule

Until a successor gate is chartered and closed:

- **NO causal sets**;
- **NO new substrate class**;
- **NO broad model search**;
- **NO anisotropic-QCA detour**;
- **NO change of support, embedding, time normalization or discrete isotropy
  within a declared rigidity comparison**;
- **NO novelty claim for B*, B_infty^* or the s=4 family (NOVELTY = OPEN)**;
- **NO use of a scalar `v_max` without definition**;
- **NO promotion of the s=4 family identity to a general QCA law**;
- **NO reading of `c_strict^iso`, `r_in(C_micro)` or `S_min` as "the microscopic
  speed of the substrate"** (Sec. 8.6);
- **NO new novelty audit, Bernstein-rigidity, paraunitary-classification or
  d=3-theorem line** under the Sec. 8.7 scope decision;
- **NO directional/anisotropic `I(v)` computation** (Sec. 8.8, NOT_AUTHORIZED);
- **NO operational-invisibility or no-signalling claim** from a rate function
  (Sec. 8.8); that question requires its own charter.

A certified falsification within the frozen admissible class is a successful
gate outcome. The s=4 counterexample is such an outcome for its declared
class only. This branch-local reconciliation does not promote anything to
`main`. The only later successor authorization is the point-(3) contract
in Sec. 7.2, by direct user instruction.

## 8. Directional causal saturation — canonical physical interpretation (2026-09-16)

**Evidence commit:** `2494192`.
[Report](../reports/2026-09-16--directional-causal-saturation.md),
[verifier](../scripts/verify_directional_saturation.py) (15/15, fail-closed,
fourteen exact).

The active physical question is: **does `c_IR` coincide with the microscopic
causal boundary of the discrete substrate?** The canonical answer is
**direction-dependent; in general, no.**

### 8.1 Three objects, never identified

For the two 3D finite-range walks of CJWW `sources/2408.02108v1.pdf`,
Eqs. (5.12) and (5.15):

`B(c_IR) ⊆ Γ ⊆ C_micro`,

- `B(c_IR)`: the emergent isotropic IR light cone;
- `Γ`: the ballistic / group-velocity propagation body;
- `C_micro = conv F`: the strict microscopic causal body of the finite step set `F`.

`Γ ⊆ C_micro` is general (CJWW Lemma 4.1: the rate function is `+∞` outside
`conv F`). `B(c_IR) ⊆ Γ` is **not** general and is asserted here only for these
two walks; CJWW Sec. 5.3 exhibits a non-convex `Γ`, so no convexity of `Γ` may
be assumed.

### 8.2 The canonical saturation function

For both walks `C_micro = [-1,1]^3`, hence for `||n̂||_2 = 1`

`v_sub(n̂) := h_{C_micro}(n̂) = ||n̂||_1`,

and, in the normalization `c_IR = 1`, the canonical directional saturation
function is the **support-function ratio**

`S(n̂) := h_{B(c_IR)}(n̂) / h_{C_micro}(n̂) = 1/||n̂||_1`.

`S(n̂) = 1` only for the six axial directions `n̂ = ±e_i`; `S(n̂) < 1` for every
non-axial direction, with `S_min = S((1,1,1)/sqrt(3)) = 1/sqrt(3)`.

`S_min` is a **descriptive scalar summary only**. The full directional function
`S(·)` is the canonical object. No scalar separates the two walks: `c_IR/r_in`
is `1` and `S_min` is `1/sqrt(3)` for both; their difference lives in `Γ`.

### 8.3 Walk (5.12)

`B(1) ⊊ Γ_1 ⊊ [-1,1]^3`, with `sup|∇ω| = sqrt(3/2) > c_IR`, attained exactly at
`p = (-π/4,-π/4,-π/4)`. This walk contains finite-momentum ballistic modes
faster than the emergent IR light speed while remaining inside `C_micro`.
`Γ_1 ⊆` tricylinder is exact (SOS identity); the reverse inclusion is numerical.

### 8.4 Walk (5.15) — the clean counterexample

`Γ_2 = B(1) ⊊ [-1,1]^3`, with `sup|∇ω| = c_IR = 1`.

This refutes the identification

`sup|v_g| = c_IR  ⟹  IR light cone = microscopic causal boundary`.

Even when **all ballistic propagation respects `c_IR`**, the substrate permits
causal propagation outside the relativistic ball in non-axial directions.

**Evidence tags, not to be merged.** `sup|∇ω| = c_IR = 1` and
`Γ_2 ⊆ B(1)` are **ESTABLISHED (exact SOS certificate**
`(1-f²) - |∇f|² = s₂²s₃² + s₁²s₂²c₃² + s₁²c₂²s₃²`**)**, and `∂B(1) ⊆ Γ_2` is
exact from the conical point. That `Γ_2` also fills the open ball is
**SUPPORTED (numerical)** only. The counterexample does **not** depend on that
last half: it needs only `sup|v_g| = c_IR`, which is exact.

### 8.5 The gap is not a one-step artefact

At the eight vertex rays a single lattice path contributes, so
`(W^n)_{nσ} = (W_σ)^n`. Each `W_σ` has rank 1 with nonzero trace, hence
`(W_σ)^n = tr(W_σ)^{n-1} W_σ ≠ 0` **for every `n ≥ 1`** (exact). Therefore
`h_infty = h_{C_micro} = ||·||_1` exactly, and the distinction between `Γ` and
`C_micro` is not an artefact of a one-step support bound.

Between `Γ` and `C_micro`, propagation is non-ballistic and may be exponentially
suppressed; it is **not generically causally forbidden**. **No claim is made
that every point of this intermediate region has nonzero amplitude** — what is
proved is the statement about the vertex rays.

### 8.6 Scope correction to earlier scalar summaries

`c_strict^iso` and `r_in(C_micro)` remain mathematically valid summaries where
previously proved (Secs. 4, 6, 7), but **must not be interpreted as "the
microscopic speed of the substrate."** The microscopic causal boundary is
anisotropic and is represented by `C_micro`, equivalently by `h_{C_micro}(n̂)`.

Under (i) finite `F`, (ii) `d ≥ 2` and (iii) an isotropic IR cone, exact
equality `B(c_IR) = C_micro` is impossible, because `C_micro` is a finite
polytope and the IR body a Euclidean ball. This restates `B_full` (Sec. 3.3)
with its hypotheses made explicit; relaxing (i), (ii) or (iii) leaves it open.

### 8.7 Scope decision

The physical relation **emergent relativistic cone vs microscopic causal
body** remains the line. As of 2026-09-17, inside the frozen IR class of
Secs. 8.16–8.20, theoretical step 3 of that line is **closed**: the gap
is not only geometric (`c_IR < v_micro`) but operational
(`IR probe → δ_B(N) ≠ 0` for large `N`, nonperturbatively suppressed;
Sec. 8.20). No further signalling gate is authorized.

The live front is whether that structure can correspond to something in
nature (Sec. 8.21, `NOT_EXECUTED`), not another calculation of `C` and
not yet a laboratory implementation of the walk (fork 4A, identified,
not chartered).

**Not authorized by this result:** further search for mathematical novelty,
Bernstein rigidity, paraunitary classification, or a new dimension-3 theorem.

The previous novelty / Gate-C material is retained as historical project state
and is **not an active prerequisite** for the physical line. Sec. 7 is unchanged
and still governs anything done under the point-(3) contract.

### 8.8 LDP_RADIAL_INTERPRETATION — PASSED, subline CLOSED (2026-09-16)

**Status: `DOCUMENT_EXISTING_RESULT` — PASSED. This subline is CLOSED.**
Contract: [`OPERATIONAL_INVISIBILITY_GATE.md`](../theory/OPERATIONAL_INVISIBILITY_GATE.md).
A first freeze at `a9e611a` chartered the *directional* variant; it was narrowed
by user instruction before any solving and is **SUPERSEDED, UNSOLVED** — nothing
may be cited from it.

For walk (5.15), CJWW's own radial rate function Eq. (5.21),
`R̃(ℓ) = 2 arccosh(cosh(ℓ/2√3)³)`, has exactly the two slopes

`R̃'(0) = 1 = c_IR`   and   `R̃'(∞) = √3 = max_n̂ v_sub(n̂) = v_sub(body diagonal)`,

so by Legendre duality `Ĩ(r) = 0` for `r ≤ 1`, `0 < Ĩ(r) < ∞` for `1 < r < √3`,
and `Ĩ(r) = ∞` for `r > √3`, reproducing CJWW's control value `Ĩ(1.1) ≈ 0.104`.
Three regimes, with boundaries at precisely the two numbers Sec. 8 canonizes:

**ballistic/emergent | causal but exponentially suppressed | causally forbidden**

**ESTABLISHED (exact).** The *value* of (5.21) at CJWW's stated maximizer is
exact; the *location* of that maximizer is their numerical finding, not ours.

**Declared limitations, not to be dropped.**
- `Ĩ` is radial and demonstrably coarse. Since `v_sub(ê_i) = c_IR`, a velocity
  `r ê_i` with `r > 1` is already outside `C_micro`, where the amplitude is
  **exactly zero**, not suppressed. The finite rate `Ĩ` reports for `1 < r < √3`
  is therefore carried by non-axial directions only. The angular structure of
  `I(x)` is **not resolved**.
- Upper bound only; CJWW prove no lower bound.
- It bounds the position distribution of one particle, nothing else.

**Non-implication, explicit.** This does **not** yield an operational-invisibility
or no-signalling theorem. At QCA level an exponentially small tail still lies
inside the exact causal support, so "operationally invisible" may not be
asserted. That question needs resources, distinguishability or channel capacity
defined first, changes problem class, and merits an independent charter.

**NOT_AUTHORIZED:** anisotropic/directional `I(v)`; probability vs signalling.

(For the canonical conclusion of Sec. 8 as a whole, see Sec. 8.9.)

### 8.9 Canonical conclusion — stated at the right logical level

Earlier wording here read "`c_IR` **can** be the boundary of typical macroscopic
propagation without coinciding with the microscopic causal boundary". That is
modal, and too weak: this is not a possibility claim but an **explicit
counterexample**. Corrected, and canonical:

**(i) Existence — PROVED (exact).**

> There exists at least one local, unitary, finite-range model in 3D — the
> one-particle translation-invariant walk of CJWW Eq. (5.15) on `Z^3`, internal
> space `C^2`, jump length 1 — in which **all** ballistic propagation satisfies
> `|v_g| ≤ c_IR`, while the microscopic causal region is **strictly larger**
> than the emergent relativistic cone:
>
> `sup|v_g| = c_IR`  **and**  `B(c_IR) ⊊ C_micro`.

Both halves are exact: `sup|v_g| = c_IR = 1` by the SOS certificate of Sec. 8.4,
and `B(c_IR) ⊊ C_micro = [-1,1]^3` with `v_sub(n̂) = ||n̂||_1` reaching `√3 c_IR`
on the body diagonals, certified at every vertex ray for every `n` (Sec. 8.5),
hence not a one-step artefact. This statement does **not** rest on the
numerically supported half of `Γ_2 = B(1)`.

**(ii) Logical consequence — PROVED in the class studied.**

> `c_IR = sup|v_g|  ⇏  B(c_IR) = C_micro`.
>
> Equivalently: the equality "`c_IR` = microscopic causal limit" is **not a
> necessary consequence of relativistic emergence**.

**(iii) Explicitly NOT established — UNKNOWN.**

> `c_universe < ` the fundamental causal limit of our universe.

No evidence is offered here in either direction. This project makes **no claim
about our universe**; asserting (iii) from (i)-(ii) would be a category error,
since (i) is an existence result inside a declared model class.

### 8.10 SUBSTRATE_CONE_OBSERVABILITY — PASSED, gate CLOSED (2026-09-16)

Contract [`SUBSTRATE_CONE_OBSERVABILITY_GATE.md`](../theory/SUBSTRATE_CONE_OBSERVABILITY_GATE.md)
frozen at `d86b018` before solving;
[outcome](../reports/2026-09-16--substrate-cone-observability.md). This lifts
the Sec. 8.8 `NOT_AUTHORIZED` for the signalling question only.

The question was operational: for `ct < L < v_sub(n̂)t`, is `D = 0` or `D > 0`?
It is **undefined** for the one-particle walk, so the gate declared a
free-fermion (CAR) lift. On the one-particle sector `α_t(n_x) = W^t P_x W^{t†}`,
so `[α_t(n_x), n_y]` has `(y,y')` block `(W^t)_{y,x}((W^t)_{y',x})†` and is
nonzero exactly when the single-particle kernel is. **The operational causal
structure of the lift is the strict support of `W^t`** — the object already
certified in Sec. 8.5.

**Answer: `D > 0`, exponentially small, strictly off-axis.** Exactly zero for
`L > v_sub(n̂)t` (H4); nonzero `∝ 4^{-t}` at the vertex rays for
`ct < L < v_sub(n̂)t` (H2); **exactly zero in the six axial directions** for
every `L > ct`, since `v_sub(ê_i) = c` (H3). At `t = 3`, 108 of the 148
populated sites lie strictly outside `B(c)t`, all inside `C_micro t`, none
axial. **ESTABLISHED (exact, Gaussian-integer kernels).**

This is the signature sought: fundamental causality outside the light cone with
no superluminal ballistic propagation, carrying the angular fingerprint
`v_sub(n̂) = ‖n̂‖₁ c`.

**Limits.** Statements are about the lift, not the one-particle walk. A nonzero
commutator means *there exists* an intervention and a state with `D > 0`; no
specific protocol's `D` and no channel capacity were computed. How the
suppression varies across `C_micro \ B(c)` is the anisotropic `I(v)` question,
still `NOT_AUTHORIZED`. No claim about our universe: Sec. 8.9(iii) stands at
UNKNOWN, and a wider cone fully decoupled from accessible observables would be
invisible to any experiment, so no null result can establish exact coincidence.
No experimental or LIV constraint survey is authorized.

### 8.11 EMPIRICAL_SUBSTRATE_CONE_SURVEY — COMPLETE (2026-09-16)

Contract [`EMPIRICAL_SUBSTRATE_CONE_SURVEY_GATE.md`](../theory/EMPIRICAL_SUBSTRATE_CONE_SURVEY_GATE.md)
frozen at `416dde1`;
[outcome](../reports/2026-09-16--empirical-substrate-cone-survey.md).

**Declared premise (computed before surveying).** With `t` in lattice steps, a
Planck-scale substrate puts this model's own effect at `10^(-8.4e41)` over one
second, against finest-ever bounds of `10^-20` to `10^-30`. The model's effect is
**unobservable in principle**. The survey is therefore model-independent. The
geometric window is by contrast not small: it reaches `√3 ct`, 73% beyond the
light cone.

**Verdict, in three levels.**

| | |
| --- | --- |
| Scalar no-signalling | experimentally tested, to finite precision |
| Directional causal tail of Sec. 8.10 | no specific localized operational test |
| Exact equality `C_fundamental = B(c)` | **not established** by null results |

In contract categories: `DIRECT_CONSTRAINTS_FOUND` for the scalar variable,
`NO_CURRENT_OPERATIONAL_TEST` for the directional structure.

**Missing coupling map — the real obstacle.** `[A(t),B] ≠ 0` gives `∃` a state
and intervention with `D > 0`; it does **not** give that a standard Bell-test
protocol is that intervention. Converting a bound on Bell marginals into a
quantitative bound on the tail needs a coupling/protocol map — which observable
realizes `A`, which realizes `B`, which preparation exploits the commutator.
None exists. The scalar bound therefore constrains the right *kind* of variable
without being convertible into a number about our `D`.

**Withdrawn.** An earlier phrasing used Adenier–Khrennikov to fix the empirical
level at "percent-to-permille". That was an overreach: it is a contested
reanalysis of one dataset, not a universal bound nor a calibrated interval for
`D`. No numerical empirical level is claimed. Likewise "essentially untested" is
replaced by the exact-equality statement above.

**Category error recorded, the survey's main result.** Salart 2008 (`v > 10⁴ c`)
and Bancal 2012 (finite-speed influence ⟹ superluminal signalling) constrain
models where the superluminal influence *explains* the quantum correlations. The
tail of Sec. 8.10 is non-explanatory, so those bounds do **not** apply to it;
using them to "exclude" it would be a category error. LIV/dispersion/threshold
limits are `INDIRECT_ONLY` by contract Sec. 2.1, since Sec. 8 proves
`sup|v_g| = c` is compatible with influence outside `B(c)`. Lieb–Robinson
experiments (Cheneau 2012 and successors) **observe** this structure in
engineered lattices: realizability, not a constraint on nature.

**Consequence, and the firm epistemological point.** No finite sequence of null
results can prove `D = 0` exactly; it can only yield ever smaller upper bounds.
A reproducible positive result outside `B(c)` could falsify the identification
of `c` with the fundamental causal boundary. Sec. 8.9(iii) stands at UNKNOWN.

**Next step if the line continues (not opened).** Not a further theoretical
front, and not a generic FTL search: design the experiment that **maximizes `D`**
for a Sec. 8.10-type tail — which two local operations, which spacelike
separation, which remote observable optimally exploit an exponentially small,
anisotropic causal tail. Only afterwards does it make sense to ask whether an
existing experiment already did this accidentally, and by how much it falls
short. This is the coupling map above, and it is **not chartered**.

### 8.12 COUPLING_MAP_OPTIMAL_D — PARTIAL; exact signalling witness CLOSED (2026-09-16)

Contract [`COUPLING_MAP_GATE.md`](../theory/COUPLING_MAP_GATE.md) frozen at
`0f7628d`: frozen Sections 0–6 unchanged, outcome corrected;
[report](../reports/2026-09-16--coupling-map.md).

**Correction authorized by the user, 2026-09-16.** The former conditional H1
confirmation, universal linear/quadratic scaling and claimed restricted
optimal-D upper bound are withdrawn. The code computed an occupation
witness, not full trace-distance optimization. Four finite times cannot
establish asymptotic scaling; moreover `t = 5` exceeded the frozen `{2,3,4}`.
The historical ratios remain descriptive only. H1 is **OPEN**; H2 establishes
preparation dependence for the specified protocol, not necessity of coherence
for all admissible interventions. **H3 and H4 remain NOT REACHED**.

**Finite existence task: EXISTENCE_WITNESS_PROVED / INDEPENDENTLY_REVIEWED.** The user's
subsequent instruction chartered closure as a theorem/witness, not further
optimization or an experimental study. See
[`COUPLING_MAP_SIGNALING_WITNESS.md`](../theory/COUPLING_MAP_SIGNALING_WITNESS.md).
At `t = 2`, Alice at `0`, Bob at `y = (2,2,2)`, prepare
`(|0,down> + |y,down>)/sqrt(2)` before Alice chooses between `I` and
`exp(i pi n_0)`. Bob measures the even non-vacuum projection at his site.
The exact probabilities are

`p_0 = 121/512`, `p_1 = 169/512`, `Delta p_B = 3/32 > 0`, hence **`D >= 3/32`**.

The theorem fixes the existing CAR/Heisenberg convention, the state,
intervention, measurement and spacetime point. The exact kernel is nonzero
there: Bob is outside the emergent ball and **on the microscopic boundary**.
This proves membership in the exact causal support, not strict interior
membership. Each local site has two modes; the original `N = M = 1`
optimization is not closed. The
[verifier](../scripts/verify_signaling_witness.py) passes **17/17 exact checks**.
The [independent review](../reports/2026-09-16--signaling-witness-independent-review.md)
returns **PASS on the four requested points, no mandatory repairs**: analytic
probabilities, code correspondence, causal location, and the convention
`D = (1/2)||rho_1-rho_0||_1`. It records hashes of the unchanged reviewed
theorem and both scripts. This is one separate agent's independent review,
not external human review, consensus, or a full PASS of the optimal-D gate.

**Claim ceiling, branch-local:**

> In this free-fermion lift, given a state prepared with coherence between
> Alice and Bob's own site before Alice's choice, that local choice changes
> a measurement probability accessible
> to Bob outside the emergent relativistic cone and within the exact
> microscopic causal support. The choices are distinguishable in principle.
> Preparation of this operational channel from resources initially localized
> around Alice, Bob's optimal measurement, a globally optimal protocol and
> experimental feasibility are not established.

**Superseded clause, 2026-09-16.** The requirement of a resource already
distributed before Alice acts is no longer open: Sec. 8.13 exhibits a
*different* channel, in the same model, driven from a particle initially at
Alice alone. That successor does **not** supply a preparation protocol for
*this* channel, whose theorem, review and ceiling above are unchanged.

**Controls and limits.** For an Alice-localized particle the phase gate gives
only a global phase, hence exactly zero signal. Removing spatial coherence
also removes this protocol's signal. At the axial control the exact zero
kernel excludes Alice from the evolved Bob algebra, hence forbids signalling
for any initial state under even local Alice unitaries. By contrast, a zero
occupation witness alone never certifies `D = 0`.

The second coherent arm in this construction is **at Bob's initial site**;
the earlier hint excluding Bob from the resource is withdrawn. No Bell
protocol has been modelled. The finite interference term involves both
`K_0y` and `K_yy` with their internal alignment, not a universal asymptotic
law in one kernel. The empirical transfer of Sec. 8.11 remains unresolved;
the experimental problem is not opened. No claim about our universe follows.

**The original question, split.**

| Question | Answer |
| --- | --- |
| Theoretical: must `c` coincide with the substrate's causal limit? | **No** — (ii), proved |
| Physical: does it coincide in our universe? | **Unknown** — (iii) |

### 8.13 ALICE_LOCAL_PREPARATION_SIGNALING_WITNESS_PROVED / INDEPENDENTLY_REVIEWED (2026-09-16)

Successor to Sec. 8.12, chartered by direct user instruction as an
**existence question only**: does the signalling channel require a resource
that is already spatially distributed before Alice acts? **It does not.**
See [`ALICE_LOCAL_PREPARATION_WITNESS.md`](../theory/ALICE_LOCAL_PREPARATION_WITNESS.md)
and the [construction report](../reports/2026-09-16--alice-local-preparation.md).

Same unchanged CAR lift of CJWW (5.15), same conventions. At `T = 0` the
resource is exactly one particle, `|0,down>`, with every other mode vacant.
Between `T = 0` and `T = 2` **only the declared free dynamics acts**, equally
for both messages: the prepared state is `chi = S^2|0,down>`, given in closed
form by Cayley-Hamilton (`S^2 = 2fS - I`, `f = cos p1 cos p2 cos p3`), with
38 populated sites, `||chi|| = 1`, `chi(0) = -3 down/4` and
`||P chi||^2 = 9/16`, `||Q chi||^2 = 7/16`. Alice encodes at `A = (2,0)`
with `I` or `exp(i pi n_0)`; Bob measures the even non-vacuum projection at
`B = (3,(1,1,1))`. The exact probabilities are

`p_0 = 49/1024`, `p_1 = 25/1024`, `Delta p_B = 3/128 > 0`, hence **`D >= 3/128`**.

**Causal origin — the load-bearing step.** The bit is exogenous at `T = 2`.
Both conditional histories are *identical operators on the whole Fock space*
for `T = 0, 1, 2^-`, so the mutual information between the bit and any
pre-choice observable is exactly zero and no earlier encoding exists. Bob's
own site is **exactly vacant** at the encoding event (`chi(1,1,1) = 0`).
Comparing cones from `T = 2` is therefore the appropriate operational
reference for communication. From the encoding event,
`|y_B| = sqrt(3) > c_IR Delta T = 1` while `||y_B||_inf = 1` and
`K_1(0,y_B) = diag(0,1/4) != 0`: Bob is outside the emergent cone and on the
**boundary of the exact microscopic causal support**. **No microscopic
causality bound of the model is violated.** It is explicitly *not* claimed
that Bob is outside the emergent cone of the initial event: from `T = 0`,
`sqrt(3) < 3`.

**Claim ceiling, branch-local:**

> A particle initially localized at Alice alone suffices. The ordinary
> microscopic dynamics generates the required spatial coherence before the
> message is chosen. A later local choice by Alice then changes a Bob
> statistic one step afterwards, with Bob outside the emergent causal cone
> of **that encoding event** and within the microscopic causal support.
> This is not a violation of the model's microcausality. Optimality,
> minimal preparation time, experimental feasibility, asymptotics, capacity
> and any claim about our universe are **not** established.

**Evidence.** `verify_directional_saturation.py --local-preparation-only`
passes **21/21 exact checks**; the frozen witness verifier still passes
17/17 and the default suite 27/27, unchanged. The
[independent review](../reports/2026-09-16--alice-local-preparation-independent-review.md)
returns **PASS, no mandatory repairs**, and explicitly covers the item most
exposed to adversarial attack: the closed-form derivation of `S^2|0,down>`
and the identity of the two pre-choice histories. It reconstructs the
prepared state from a separately transcribed symbol, records SHA256 hashes of
every reviewed input, and confirms the script change is one added function
plus a CLI dispatch, with the frozen witness path untouched. This is one
separate agent's independent review — **not** external human review,
multi-member consensus, or ratification.

**Relation to Sec. 8.12.** The hypothesis is strictly weaker (no pre-existing
Alice-Bob coherence) and the geometry differs (one readout step to
`(1,1,1)`, not two to `(2,2,2)`); the signal is smaller, `3/128` against
`3/32`. This does **not** retroactively supply a preparation protocol for the
Sec. 8.12 channel, whose frozen theorem and review keep their exact bytes and
scope. The optimal-D gate stays **PARTIAL**; H1 stays **OPEN**; H3 and H4 stay
**NOT REACHED**. The experimental problem remains unopened, by instruction.

### 8.14 NONCORNER_SIGNALING_CONSTRUCTED / INDEPENDENTLY_REVIEWED (2026-09-17)

Successor to Sec. 8.13, executed under the frozen
[`NONCORNER_SIGNALING_GATE.md`](../theory/NONCORNER_SIGNALING_GATE.md): the
Alice-local preparation channel is **not** confined to the vertex
`(1,1,1)`. The [corrected execution report](../reports/2026-09-16--noncorner-signaling-gate.md)
and its [independent review](../reports/2026-09-16--noncorner-signaling-gate-independent-review.md)
are frozen together here. The review verdict is **PASS with three mandatory
textual repairs (`MR1`--`MR3`)**, all applied to the report; none changes a
computed quantity or the scientific verdict.

The exact one-step kernel support gives precisely four admissible non-vertex
sites, `y = (+/-1,+/-1,0)`, and the preregistered construction succeeds at
all four. At each site,

`M(y) = diag(-3/256,0) != 0`,
`p_0 = 25/1024`, `p_1 = 49/1024`, and `Delta p_B = 3/128`.

The reduced-state trace distance is exactly `D = 3/128`, so the exhibited
projection saturates the distinguishability bound for each computed pair of
states. This is pairwise measurement optimality only; it is not protocol,
preparation, site or intervention optimality. The result refutes
vertex-exclusivity for this protocol at `Delta T = 1`; it says nothing about
`Delta T = 2`, other vertices, asymptotic scaling, capacity, experimental
feasibility or our universe. No violation of the model's microscopic causal
bound is claimed.

**Frozen status, keeping evidence levels separate:**

- **Scientific result: CLOSED.** `NONCORNER_SIGNALING_CONSTRUCTED /
  INDEPENDENTLY_REVIEWED` in the exact scope above.
- **Software certificate: PASS with six externally verified properties not
  yet encoded as checks.** The run
  `verify_directional_saturation.py --noncorner-gate-only` passes **20/20
  exact checks**, but that count **is not by itself an exhaustive certificate**
  of the six properties listed in the execution report Sec. 8. They were
  independently checked by the reviewer. They remain recorded certification
  debt, not gaps in the scientific result.

The reviewed script is deliberately unchanged after review. Encoding those
six additional checks would alter the reviewed artefact and therefore require
a new review of that file. The earlier frozen contracts and witnesses retain
their bytes and scope; the optimal-D gate remains **PARTIAL** and no
experimental-design gate is opened here.

### 8.15 PHYSICAL_DIMENSIONAL_TRANSLATION — CLOSED / CONDITIONAL (2026-09-17)

Contract
[`PHYSICAL_DIMENSIONAL_TRANSLATION_GATE.md`](../theory/PHYSICAL_DIMENSIONAL_TRANSLATION_GATE.md)
frozen at `fca5881` before solving; see the
[dimensional audit](../reports/2026-09-17--physical-dimensional-translation-audit.md).

**Verdict: `DIMENSIONAL_MAP_CONDITIONAL`.** The source conventions support the
symbolic restoration

`x = a n`, `t = N tau`, `k = p/a`,
`E = hbar omega/tau (mod 2 pi hbar/tau)`, and
`v_phys = (a/tau) grad_p omega`.

Hence `c_IR^phys = a/tau`. Identifying it with an observed `c_phys` imposes
`a = c_phys tau`; it does not determine either absolute scale. The model and
checked sources specify no numerical `a` or `tau`, and the earlier Planck-scale
calculation was explicitly conditional, not a scale derivation.

For the frozen non-corner witness, conditionally on `(a,tau)`, the
encoding-to-readout interval is `tau` and Bob is at Euclidean distance
`sqrt(2)a`. If `a/tau = c_phys`, then the scale-free ratio is
`L/(c_phys tau) = sqrt(2)`: outside the emergent cone and inside the exact
one-step microscopic support, exactly as in lattice units.

The value `3/128` acquires **no units**. It remains the exact probability
difference and trace distance for the two idealized local states. It is not an
energy, rate or dimensional coupling. The exactly localized preparation is
broad over the full Brillouin zone, not a low-energy narrow-band state, so no
unique physical energy or momentum can be assigned from the IR dispersion.

**Claim ceiling.** A consistent conditional dictionary is established; a
parameter-free prediction in SI units is not. Absolute cutoff scale, physical
realization/coupling, efficiencies, noise, feasibility and any identification
with nature remain unspecified. No experiment was designed and `Delta T = 2`
was not opened.

### 8.16 NO_IR_CONTROLLED_SIGNALING_WITHIN_FROZEN_CLASS / INDEPENDENTLY_REVIEWED (2026-09-17)

Contract
[`NARROW_BAND_SIGNALING_GATE.md`](../theory/NARROW_BAND_SIGNALING_GATE.md)
preregistered at `817050d` before any computation. Three artefacts are frozen
together at `778a44a`, through the provenance chain `5f6d350` -> `f00f64e` ->
`778a44a`:

- the [execution report](../reports/2026-09-17--narrow-band-signaling-gate.md);
- its exact certificate
  [`verify_narrow_band_gate.py`](../scripts/verify_narrow_band_gate.py);
- the [independent review](../reports/2026-09-17--narrow-band-signaling-gate-independent-review.md).

The question was whether the Alice-local signalling mechanism admits an
IR-controlled version with a preestablished narrow-band resource. The frozen
class is:

- node `p = 0`, both Weyl branches;
- `g(q) = (1-|q|^2)^2_+` supported on `|p| <= Lambda`, with
  `0 < Lambda < pi/4`;
- spin `down` and two common steps;
- the point gate `U_1 = exp(i pi n_0)` at the origin;
- Bob at `(1,1,0)`, with `Delta T = 1`.

**Verdict.** The Sec. 7 stop rule fires at the first control, before any signal
in Bob is computed: the point encoder is incompatible with the preregistered
relative IR criterion. Let `kappa = Lambda^3/(6 pi^2)`, the in-band share of
any one-site vector, and `s = ||P_0 psi_Lambda||^2`, with `0 < s <= kappa`. Then

`||Delta_Lambda||_1 = 4 sqrt(s(1-s)) -> 0`,
`eta_enc = ||Delta - Pi Delta Pi||_1/||Delta||_1 = sqrt((1-kappa)(1-3s(1-kappa))/(1-s))`.

So `eta_enc > 2 sqrt(6)/5` on the whole chart and `eta_enc -> 1`, while the
absolute leakage `epsilon_UV = 4s(1-kappa)` also tends to zero. The residual
outside the IR-IR block is dominated by the IR-UV and UV-IR coherences; the
UV-UV block is relatively `O(sqrt s)`. This is **not** a statement that the
encoding, the information or any signal is UV.

**Frozen status, keeping evidence levels separate:**

- **Scientific result: CLOSED.** `NO_IR_CONTROLLED_SIGNALING_WITHIN_FROZEN_CLASS /
  INDEPENDENTLY_REVIEWED`, in the exact scope below.
- **Review metadata.**
  - Cold independent agent review: PASS, after the mandatory repairs R1-R4 and
    MR1, all textual and all applied.
  - Human review: PASS.
  - No external peer review / no external replication yet.
  - Two earlier same-session adversarial reviews are archived as secondary,
    non-independent records. The self-review contains errors that the
    independent review corrected.
- **Software certificate: PASS, 34/34 exact checks.** The count covers only
  the identities and limits marked [V] in the report. The analytic steps listed
  in report Sec. 12 are not encoded as checks; the independent reviewer
  verified them by hand. They are recorded certification debt, not gaps in the
  result. The certificate imports `verify_directional_saturation.py`, which
  requires numpy, pinned in `scripts/requirements.txt`.

**Claim ceiling.** The result holds only for the frozen class and the Sec. 7
criterion.

- `D_B` was not computed, and `D_B = 0` is not asserted.
- It does not refute `3/128`, either at the vertex or at the non-corner sites.
  The non-corner witness uses the same `y_B = (1,1,0)`, but with an exactly
  localized resource and no IR criterion.
- It is no impossibility result for other encoders (extended, smoothed or
  `Lambda`-dependent gates), for resources without exact spectral support, for
  other notions of IR control, for other QCA, or for the physical continuum.
- `Lambda -> 0` is not `a, tau -> 0`, and no physical scale is set
  (Sec. 8.15).

**Erratum, charter header.** Lines 3-7 of the charter are pre-publication
text. They cite drafting base `HEAD=11efe1f` and scientific remote `780ecb0`,
state `NOT_EXECUTED / OUTCOME_OPEN`, and say that publication and execution
are pending. All of that is superseded: the charter was published at
`817050d`, executed, and frozen at `778a44a` with the status recorded in this
section. The charter deliberately keeps its bytes, for two reasons:

- its sha256 `3d559ced...` is pinned by the frozen certificate (check 1)
  and recorded in the report, the independent review and the freeze
  commits;
- contracts in this repository keep their pre-execution text, as
  `NONCORNER_SIGNALING_GATE.md` does.

The header was never part of the scientific contract (Secs. 1-15), which
is unchanged. `Delta T = 2` and the experimental problem remain unopened.

### 8.17 OPEN_AFTER_SCALED_IR_ANALYSIS / INDEPENDENTLY_REVIEWED (2026-09-17)

Contract
[`SCALED_IR_SIGNALING_GATE.md`](../theory/SCALED_IR_SIGNALING_GATE.md)
preregistered at `31b5797` before any computation. Successor of Sec. 8.16,
without reopening it. Three artefacts are recorded together here:

- the [execution report](../reports/2026-09-17--scaled-ir-signaling-gate.md);
- its exact certificate
  [`verify_scaled_ir_gate.py`](../scripts/verify_scaled_ir_gate.py);
- the [independent review](../reports/2026-09-17--scaled-ir-signaling-gate-independent-review.md).

The question is the disappearance law of Bob's distinguishability when
regions of size `O(1/Lambda)`, a margin `O(1/Lambda)` outside the emergent
cone of Alice's whole region, and time `O(1/Lambda)` are scaled together
(`N = Delta T = 1/Lambda`, Euclidean balls of radius `N/4`, frozen internal
families). A signal at fixed `Delta T`, or with an `O(1)`-site margin, does
not answer it.

**Verdict.** `OPEN_AFTER_SCALED_IR_ANALYSIS / INDEPENDENTLY_REVIEWED`.
The eight frozen operations are IR-admissible. There is a directional
exponential upper bound, independently re-derived, for every one-particle
state and every unitary supported on `A_N`:

`δ_{M,M_B}(N) ≤ D_B(N) ≤ 36 N^4 exp[-(1 - √3/2)(log 2) N]`, `N ≥ 2`,

with `J = (1 - √3/2) log 2 > 0`. This **excludes**
`IR_RESOLVABLE_SIGNALING_POLYNOMIAL` in the frozen class and **does not
authorize** `IR_SIGNALING_NONPERTURBATIVELY_SUPPRESSED`. All sixteen pairs
remain `OPEN_PAIR`: no positive lower bound, no proven vanishing, no
non-vanishing amplitude. `D_B = 0` is not asserted. The independent review
attacks specifically the three load-bearing steps named before promotion
(the geometry-to-kernel derivation of `J`, uniformity of `36 N^4`, and
polynomial exclusion without an existence claim) and returns **PASS**, with
no mandatory repairs.

**Frozen status, keeping evidence levels separate:**

- **Scientific result: OPEN, with a one-sided quantitative bound.**
  `OPEN_AFTER_SCALED_IR_ANALYSIS / INDEPENDENTLY_REVIEWED`, in the exact
  scope below.
- **Review metadata.**
  - Cold independent agent review: PASS. No mandatory repairs. The three
    recommended drafting clarifications (`D_B = (1/2)||ρ1-ρ0||_1`;
    off-diagonal of the ellipse matrix; Schur diagonal operator-norm) were
    applied to the execution report at freeze. They change no quantity and
    no classification. Execution-report sha256 before/after those phrases:
    `4876ecab…` / `86a086dc…`. The CAR bound (DF) is not part of the frozen
    claim for the sixteen pairs.
  - Human freeze authorization: the 2026-09-17 instruction to freeze this
    status if the cold review passed, then to publish with those
    clarifications and without additional science.
  - No external peer review / no external replication yet.
- **Software certificate: PASS, 53/53 exact checks.** The count covers only
  the identities and limits marked [V] in the execution report. The
  analytic steps for `J`, `T_N`, `(D1)` and the classification were
  re-derived by the independent reviewer; they are not encoded as checks.

**Claim ceiling.** The result holds only for the frozen scaled class
(Euclidean balls, `α = 1/2`, `θ = π/2`, the declared internal families,
CJWW (5.15) in the one-particle sector).

- Any allowed effect in this class is at most `O(N^4 e^{-JN})`. That is a
  one-sided, model-falsifiable bound. It is not a two-sided prediction and
  not an existence result.
- Polynomial IR-resolvable signalling is discarded **in this
  geometry/class**. If a positive signal exists, it is at most
  nonperturbatively small. Existence is not claimed.
- The bound does not refute `3/128`, the vertex or non-corner witnesses, or
  the narrow-band negative (Sec. 8.16).
- `N → ∞` is not `a, τ → 0`. No physical scale is set (Sec. 8.15). An
  `e^{-JN}` law would translate only conditionally to a form
  `e^{-J' λ/a}`, with no numerical prediction.
- The internal families are not exhaustive. `M = a I + b·σ` in general is
  not covered. `I` is `REFERENCE_CONTROL` only.
- No new encoder is authorized. The cancellation analysis of the sixteen
  pairs is Sec. 8.18. The regional exponential rate is Sec. 8.19. The
  remaining bottleneck is the integrated Laplace coefficient
  (Hessian, profiles, spin, interference with the free tail `r`), not
  yet chartered.

`Delta T = 2` and the experimental problem remain unopened.

### 8.18 OPEN_AFTER_CANCELLATION_ANALYSIS / INDEPENDENTLY_REVIEWED (2026-09-17)

Contract
[`LOWER_BOUND_NO_CANCELLATION_GATE.md`](../theory/LOWER_BOUND_NO_CANCELLATION_GATE.md)
preregistered at `1717d5e` before any computation. Successor of Sec. 8.17,
without reopening it. Three artefacts are recorded together here:

- the [execution report](../reports/2026-09-17--lower-bound-no-cancellation-gate.md);
- its exact certificate
  [`verify_lower_bound_no_cancellation_gate.py`](../scripts/verify_lower_bound_no_cancellation_gate.py);
- the [independent review](../reports/2026-09-17--lower-bound-no-cancellation-independent-review.md).

**Verdict.** `OPEN_AFTER_CANCELLATION_ANALYSIS / INDEPENDENTLY_REVIEWED`.
The unique-path vertex

`(S^N)_{(N,N,N),0} = 4^{-N} |↓⟩⟨↓|`

exists and cannot be promoted to a regional leader (`K = log 4`, kills
`↑`, coherent regional sum). The Euclidean minimum of `|y-x|_2` on the
two balls is unique and lies on both spheres, where the profiles vanish.
That implies neither `A = 0` nor `A ≠ 0`. All sixteen pairs remain
`OPEN_PAIR`. `D_B = 0` is not asserted. The independent review attacks
those three load-bearing claims and returns **PASS**, with one recommended
drafting clarification applied at freeze (execution-report sha256 before /
after: `33691df6…` / `2da09280…`).

**Frozen status, keeping evidence levels separate:**

- **Scientific result: OPEN.** The obstacle is now localized: the
  competition between the propagation exponent and the profile zero at
  the boundary, not a missing trajectory and not a new encoder.
- **Review metadata.** Cold independent agent review: PASS. No mandatory
  repairs. Human freeze authorization: the 2026-09-17 instruction to
  freeze this status if the cold review passed.
- **Software certificate: PASS, 24/24 exact checks.** Identities only;
  leader, `A` and remainder are analytic and open.

**Claim ceiling.** Same frozen class as Sec. 8.17. No existence, no
vanishing, no `IR_SIGNALING_NONPERTURBATIVELY_SUPPRESSED`. The regional
rate is Sec. 8.19.

### 8.19 OPEN_AFTER_REGIONAL_SADDLE_ANALYSIS / INDEPENDENTLY_REVIEWED (2026-09-17)

Contract
[`REGIONAL_DIRECTIONAL_ASYMPTOTICS_GATE.md`](../theory/REGIONAL_DIRECTIONAL_ASYMPTOTICS_GATE.md)
preregistered at `08613d0` before any computation. Successor of Sec. 8.18,
without reopening it. Three artefacts are recorded together here:

- the [execution report](../reports/2026-09-17--regional-directional-asymptotics-gate.md);
- its exact certificate
  [`verify_regional_directional_asymptotics_gate.py`](../scripts/verify_regional_directional_asymptotics_gate.py);
- the [independent review](../reports/2026-09-17--regional-directional-asymptotics-independent-review.md).

**Verdict.** `OPEN_AFTER_REGIONAL_SADDLE_ANALYSIS / INDEPENDENTLY_REVIEWED`.
The regional exponential rate is

`K_* = I(v_*)`, `v_* = (1 - 1/(2√3))(1,1,1)`,

with `I(v) = sup_ξ [ξ·v - arcosh(∏_j cosh ξ_j)]`. This is strictly
between `J` and `log 4`. It is the unique minimizer of `I` on the
regional velocity set (supporting tilt `ξ_* ∥ û`). The profile logarithms
are `O(log N)` and shift the saddle by `O(1)` lattice sites; they do
**not** change `K_*`. The coefficient `C` and the power `β` remain
unclassified. All sixteen pairs remain `OPEN_PAIR`. The independent
review attacks the three load-bearing claims (`I(v)` and the dual saddle;
uniqueness of `v_*`; `O(log N)` profiles) and returns **PASS**, with no
mandatory repairs.

**Frozen status, keeping evidence levels separate:**

- **Scientific result: OPEN, with the exponential rate identified.**
  `K_* = I(v_*)` is the Legendre envelope of the regional kernel. It is
  the exponential rate of `L` only if some `C` (or `C^{(j)}`) is
  non-vanishing and controlled, which is not claimed.
- **Review metadata.** Cold independent agent review: PASS. No mandatory
  repairs. Human freeze authorization: the 2026-09-17 instruction to
  freeze this status if the cold review passed, and not to open a
  coefficient gate before that review.
- **Software certificate: PASS, 18/18 exact checks.** Identities only;
  `C`, `β` and remainder are analytic and open.

**Claim ceiling.** Same frozen class. This section does not claim
existence, vanishing, or `IR_SIGNALING_NONPERTURBATIVELY_SUPPRESSED`.
No new encoder. The complete Laplace coefficient at this unique saddle
is Sec. 8.20.

### 8.20 PAULI_LEADING_COEFFICIENT_NONVANISHING / INDEPENDENTLY_REVIEWED (2026-09-17)

Contract
[`REGIONAL_LAPLACE_COEFFICIENT_GATE.md`](../theory/REGIONAL_LAPLACE_COEFFICIENT_GATE.md)
preregistered at `6f520ad` before any computation (blob `18d1f65`).
Successor of Sec. 8.19, without reopening it. Three artefacts are
recorded together here:

- the [execution report](../reports/2026-09-17--regional-laplace-coefficient-gate.md);
- its exact certificate
  [`verify_regional_laplace_coefficient_gate.py`](../scripts/verify_regional_laplace_coefficient_gate.py);
- the [independent review](../reports/2026-09-17--regional-laplace-coefficient-gate-independent-review.md).

**Verdict.** `PAULI_LEADING_COEFFICIENT_NONVANISHING / INDEPENDENTLY_REVIEWED`.
For all sixteen frozen pairs,

`L_{M,M_B}(N) = e^{-K_* N} N^{-13/2} (C_{M,M_B}(θ_N) + O(N^{-1/2}))`,

with `θ_N = {√3 N/4}` and `β = 13/2`. The complete coefficient is a sum
of the free-tail interference against the encoder layer, over the two
torus saddles `η ∈ {0, π(1,1,1)}` (distinct projectors `P` and `P̄`,
weights `Γ_±`). `C(θ)` is sign-definite and uniformly non-vanishing; the
relative oscillation is bounded by `1.47×10^{-3}`. Quadratic terms are
only bounded, at rate `e^{-2 K_* N}`. The independent review attacks the
seven load-bearing claims (`β`; complete `C` as a sum; uniform
non-vanishing; remainder vs charter `o(1)`; `C(θ)` vs constant `C`;
eight torus points vs frozen `K_*`; terminal state) and returns **PASS**,
with no mandatory repairs.

**Frozen status, keeping evidence levels separate:**

- **Scientific result: PAULI_LEADING_COEFFICIENT_NONVANISHING.** `β = 13/2`
  is identified. All twelve Pauli pairs have `C(θ) ≠ 0` uniformly in `θ`,
  controlled against an `O(N^{-1/2})` remainder. With Secs. 8.17 and 8.19
  this authorizes, for those twelve pairs,
  `δ_{M,M_B}(N) = |C_{M,M_B}(θ_N)| N^{-13/2} e^{-K_* N} (1 + O(N^{-1/2}))`
  and `IR_SIGNALING_NONPERTURBATIVELY_SUPPRESSED` for those pairs. The
  four `M = I` pairs are also non-vanishing (`REFERENCE_CONTROL`).
- **Review metadata.** Cold independent agent review: PASS. No mandatory
  repairs. Human freeze authorization: the 2026-09-17 instruction to
  freeze, commit and promote as separate steps if the cold review passed.
- **Software certificate: PASS, 58/58 exact checks.** Identities and
  interval enclosures of closed forms, including uniform sign of
  `C_{M,M_B}(θ)` for all sixteen pairs. Analytic remainder lemmas (`N_*`,
  `C'`) are report `[A]`, not encoded. Finite-`N` diagnostics are
  `SUPPORTED` only.

**Claim ceiling.** Same frozen class. `C = C(θ_N)`, not an `N`-independent
constant. The remainder is asymptotic: `N_*` and `C'` are not explicit;
the leading formula is not quantitatively reliable for `N ≲ 10^3`, and
for `M ∈ {I, σ_3}` the `N^{-17/2}` piece dominates at diagnostic `N`.
No `D_B = 0`, no `δ ≡ 0`. Does not reopen `K_*`, `v_*`, geometry,
encoders, detectors, profiles, node or walk. Does not reopen
Secs. 8.16–8.19, `3/128`, no-corner, or `Delta T = 2`. `N → ∞` is not
`a, τ → 0`. No physical units. No claim of a microcausality violation.
The general family `M = a I + b · σ` is not covered.

The Sec. 8.19 sentence that the spectral-radius maximum is unique at
`η = 0` is false (equality on `{0,π}³`); `K_*` is unchanged and the extra
contributing point `π(1,1,1)` is included in `C`. The Sec. 8.19 files
are not edited.

This is a branch-local promotion only; `main` is unchanged.

**Project-level consequence (direct user instruction, 2026-09-17).**
In this frozen class, theoretical step 3 of the physical line is closed.
There is an operational IR response outside the emergent cone, and it is
not a mere consequence of the UV propagator. For the twelve Pauli pairs
the response is asymptotically non-vanishing and
`IR_SIGNALING_NONPERTURBATIVELY_SUPPRESSED`. The precise claim, not to
be exaggerated, is:

> In the 3D Weyl QCA under study, the difference between the emergent
> relativistic cone and the microscopic causal support is not only a
> geometric possibility: under the preregistered IR-controlled protocol
> it produces an asymptotically non-vanishing operational response,
> albeit nonperturbatively suppressed.

That is a property of the model, with standing outside the repository as
such. It is not a statement about nature, not `D_B > 0` for every QCA,
and not an experimental prediction. No further signalling gate is
authorized. Fork 4A (a physical implementation of the walk that could
test the derived law) is identified and **not chartered**. The authorized
next front is Sec. 8.21.

### 8.21 PHYSICAL_REALIZATION_ABSOLUTE_SCALE_GATE — AUTHORIZED (2026-09-17); EXECUTED (2026-09-25)

`EXECUTION_AUTHORIZED_BY_DIRECT_USER_INSTRUCTION — 2026-09-25` («Pues vamos con el 8.21», 14:54 UTC). The status `NOT_EXECUTED` and the clause “Not authorized: execution of this gate” were correct as of 2026-09-17 and are superseded by that instruction.

Contract
[`PHYSICAL_REALIZATION_ABSOLUTE_SCALE_GATE.md`](../theory/PHYSICAL_REALIZATION_ABSOLUTE_SCALE_GATE.md)
frozen before any calculation, by direct user instruction (2026-09-17),
with the four closure criteria and first-class negative outcomes
incorporated before execution (this commit; first preregistration
`e9353ad`). Successor of Sec. 8.20, without reopening it. Inherits
Sec. 8.15 (`DIMENSIONAL_MAP_CONDITIONAL`) without reopening the `3/128`
audit. **Not a signalling gate, not a rate gate, not a Laplace-coefficient
gate, not a laboratory-implementation gate (4A).**

**Execution 2026-09-25:** `NO_ABSOLUTE_SCALE_DERIVABLE`.
Evidence: `EXECUTED / PRELIMINARY / PARTIAL_EXTERNAL_REVIEW`.
[Execution report](../reports/2026-09-25--physical-realization-absolute-scale-gate.md).
The frozen model fixes only `a/tau=c`; the targeted literature recheck supplies
engineered simulators and external bounds on lattice spacing, but no absolute
scale or natural physical dictionary for the complete Sec. 8.20 CJWW protocol.
A conditional SI restoration is possible, with centre separation
`L_c=sqrt(3) a N` and
`delta(L_c;a) ~ |C({L_c/(4a)})|(L_c/(sqrt(3)a))^-13/2 exp[-(K_*/sqrt(3))L_c/a]`,
but `a` remains undetermined. The terminal state is not
`PHYSICAL_MAP_EXISTS_BUT_UNOBSERVABLE`: no defensible physical map exists first.
The Planck substitution is retained only as a diagnostic ASSUMPTION. 4A was
not chartered at execution time (see addendum below: now authorized, still
without contract) and Sec. 8.20 is unchanged.
**Review 2026-09-26 (Claude):** dimensional restoration, criterion scoring,
terminal state and Planck diagnostic arithmetic verified; terminal state
correct (report Sec. 11). Not an exhaustive literature audit.

**4A authorization addendum — 2026-09-25.**
`4A = AUTHORIZED_BY_DIRECT_USER_INSTRUCTION` by the user's later message
«Pues lo autorizo» (2026-09-25, 15:35:40 UTC). This supersedes the
`not chartered` status prospectively from that instruction only; the
2026-09-17 statements remain historically correct. Authorization does not
constitute a 4A design, execution, physical realization, or claim about
nature. A separate 4A contract is still required before scientific work.

Step 3 is **input**, not an object to re-optimize. The gate does **not**
ask whether `δ_{M,M_B}(N) ≠ 0`. It asks whether a physically defensible
identification

`(a, τ, Λ, internal modes, A, B) ↔ (physical magnitudes and operations)`

converts `δ(N) ∼ |C(θ_N)| N^{-13/2} e^{-K_* N}` into a dimensional,
falsifiable prediction.

**Four hard closure criteria, all scored separately:**

1. **Absolute scale.** `a/τ = c` is not enough. External information must
   fix `a` or `τ`, or an additional physically motivated relation must
   appear. `a = ℓ_P` is `ASSUMPTION`, never `DERIVED`.
2. **Physical dictionary.** What the two internal components are, which
   physical operation implements `M = σ_j`, what `M_B` is, and what a
   narrow-band preparation is in the candidate system. A formal relabelling
   is not a dictionary.
3. **Dimensional observable.** From a dimensionless distance/probability
   to something an apparatus records (counts, phase, frequency, energy,
   occupation, correlation, or other), with an explicit SI law.
4. **Detectability.** If substituting physical scales yields
   `δ ∼ e^{-K_* λ/a}` with `λ/a` astronomical, the effect may be real
   and experimentally inaccessible. That is a legitimate closure.

A viable experiment is **not** the success criterion. First-class
negative outcomes: `NO_ABSOLUTE_SCALE_DERIVABLE`,
`PHYSICAL_MAP_CONDITIONAL_ONLY`,
`PHYSICAL_MAP_EXISTS_BUT_UNOBSERVABLE`. None of these weakens Sec. 8.20.

Binding separation: model closed ≠ nature established ≠ experiment designed.

**Premises, not reopened:** `K_*`, `β`, `C(θ_N)`, the sixteen pairs, the
conditional dictionary of Sec. 8.15. **Not authorized (as of 2026-09-17):** execution of
this gate (superseded 2026-09-25, see above); fork 4A; a new signalling encoder, detector or geometry;
re-optimizing `K_*` or `C`; treating `N → ∞` as `a, τ → 0`; using a
Planck fiat as `DERIVED`.

**Theory paper (draft, not a gate).** The closed model result is written
as
[`papers/ir-corona-operational-response-draft.md`](../papers/ir-corona-operational-response-draft.md).
It does not wait on 4B. It separates ultraviolet propagator, infrared
operational response, and nature.

**Literature input to 4B, not execution.**
[`2026-09-17--physical-realization-literature-scan.md`](../reports/2026-09-17--physical-realization-literature-scan.md).
Adversarial bibliographic scan only. Three bins:
`ENGINEERED_EMULATOR`, `NATURAL_EFFECTIVE_ANALOG`,
`FUNDAMENTAL_CANDIDATE`. Hard question (natural system, `a` and `τ`
physically fixed, infrared cone strictly narrower than microscopic
support, known observable of that gap): **no** on this pass. Ion-trap
and photonic Dirac automata are 4A antecedents. Pavia/Mlodinow–Brun
are incomplete fundamental candidates (Planck `ASSUMPTION`, different
observables). This scan did **not** assign a 4B terminal state.

**Terminal closure (2026-09-28; direct user decision).**
The later reviewed diagnosis in
[`2026-09-28--physical-realization-absolute-scale-gate.md`](../reports/2026-09-28--physical-realization-absolute-scale-gate.md)
(`16c4f0f`) confirms the 2026-09-25 execution outcome and is accepted for the
frozen flat CJWW (5.15) class: 4B is **CLOSED: `NO_ABSOLUTE_SCALE_DERIVABLE`**.
The model and protocol do not determine an absolute scale or supply the
physical dictionary needed for a prediction about nature. This closure does
not assert that no future theory could provide those ingredients. Reopening 4B
requires a new, physically justified ingredient and a separate explicit
decision. Chrono-Grid remains a candidate reference without an established
identification with CJWW; it does not open a new workstream. The mathematical
corona result in Sec. 8.20 is unchanged. This decision does not close or
promote the distinct H1 physical realization question in Sec. 9.
**Chronology:** the execution and authorization record above (2026-09-25
instruction, 2026-09-25 report, 2026-09-26 review) is kept as canonical. The
2026-09-28 report was prepared on `claude/endpoint-transfer-partial` without
that record and describes the authorization differently (as analysis not
authorized under the 2026-09-17 act); its conclusions are adopted, its account
of authorization is superseded by the record above.


## 9. H1-only inhomogeneous reopening — branch-local update (2026-09-20)

**Line abandoned 2026-11-02 by user decision** (entry at the top of this
file). H1 stays scientifically OPEN; the records below are kept as they
were, and their "paused" wording is historical.

**Status (2026-10-31): H1 OPEN and paused; the Schur / physical-endpoint bridge
has completed review and is promoted within its frozen B/F, fixed-W scope
in Sec. 9.7. The operational contract is fixed
in Sec. 9.6. The full H1c localization claim is not closed.**

This update supersedes the older statement that physical-realization / absolute-scale
Sec. 8.21 is the active line. The flat CJWW (5.15) operational IR-corona result
remains closed in its frozen class. The later inhomogeneous/AdS extension is not
reactivated as a whole: only H1 has been reopened.

Full research record:
- [H1 chat research log](../reports/2026-09-20--h1-chat-research-log.md)
- [H1 localization reconstruction and gate ledger](../reports/2026-09-20--h1-inhomogeneous-localization-reconstruction.md)
- primary endpoint/layer source: [regional Laplace-coefficient gate](../reports/2026-09-17--regional-laplace-coefficient-gate.md)

### 9.1 Frozen local structure

For
\[
D(z)=S(z)\oplus S(z)^{-1},\qquad
C_N(X)=e^{-i\vartheta(X)\beta/N},
\]
under the working frozen beta contract
\[
\beta^2=I,\qquad \beta D\beta=D^{-1},
\]
the dominant rank-two Riesz bundle satisfies
\[
\mathcal P\beta\mathcal P=0.
\]

Current statuses:
- \`H1-SR = PROVED_UNDER_FROZEN_BETA_CONTRACT\`;
- \`H1a = PROOF_WRITTEN / UNREVIEWED\`;
- \`H1b = PROOF_WRITTEN / UNREVIEWED\`;
- \`DERIVATIVE_SELECTION_RULE = PASS\`.

No global torus spectral gap is claimed.

### 9.2 Endpoint absolute-mass gate

The 2026-09-17 primary regional report was rechecked. It uses the complete
endpoint spinors, before spectral projection,
\[
f=s_Nb_N\chi,\qquad w=h_BM_Br,
\]
with
\[
b_N=O(N^{-3/2}),\quad
r(y)=N^{-3/2}R_0(y/N)+O(N^{-5/2}),
\]
\[
s_N=\frac{32\pi}{N^2}\varepsilon_\perp^2+O(N^{-6}),\quad
h_B=\frac{64}{N^2}{\varepsilon'_\perp}^{\,2}.
\]

Accounting for tangential area \(O(N(1+j))\) at normal depth \(j\) and the
exponentially summable tilted normal weight gives
\[
\sum_x e^{\xi_*\cdot(x-x_*)}\|f(x)\|=O(N^{-5/2}),
\]
\[
\sum_y e^{-\xi_*\cdot(y-y_*)}\|w(y)\|=O(N^{-5/2}).
\]

Therefore:
\[
\boxed{\texttt{LAYER_ABSOLUTE_MASS_BOUND = PASS}}.
\]

This is a full-spinor absolute bound, not a cancellation or dominant-projection
bound.

**Scope at the 2026-09-24 freeze:** these are the inherited flat endpoint
estimates. Their transfer to the two-channel response and its reference
`U_N^N Phi_N` is not certified here; that trace belongs to T1–T2 in Sec. 9.6.

**Addendum 2026-09-25 — tilted ℓ² norms of the flat endpoints.**
[`flat-endpoint-l2-n3`](../reports/2026-09-25--flat-endpoint-l2-n3.md)
derives, directly from the exact TeX profiles and without the ℓ¹ masses above,
\(\|f\|_{\ell^2_{\rm tilt}},\|w\|_{\ell^2_{\rm tilt}}=O(N^{-3})\), with explicit
constants, in the P-component of the norm used by Schur (8). Status:
`FLAT_ENDPOINT_L2_N3_PASS — PRELIMINARY`. It was reviewed in one sanedrín
round, `PASS_WITH_REPAIRS`, with the repairs applied; DeepSeek is the only
reviewer outside the author's family. Scope: inherited flat endpoints only.
Nothing is transferred to the two-channel contract or to `r_c`. The count
`N^-3 · N^-1 · N^-3` is not installed in any signed piece, and its margin
against the known `e^{-K_*N}N^{-7}` remainder of the flat leader is `N^0`.
**This is not `N^-7 PROVED`.**

### 9.3 Local-window insertion and leakage gates

Using the derivative selection rule and the endpoint bounds:
\[
\boxed{\texttt{G_INSERTION_POWER_STABILITY = PASS_IN_LOCAL_WINDOW}}.
\]

The final complementary-bundle leakage is controlled by the full Bob norm.
The safe dominant correction is the zeroth-order \(Q\beta\mathcal P/N\) term,
giving
\[
|\Delta T_Q|=O(N^{-15/2}),
\]
not the earlier exploratory \(O(N^{-8})\) count. Hence:
\[
\boxed{\texttt{FINAL_Q_LEAKAGE_MATRIX_ELEMENT = PASS_IN_LOCAL_WINDOW}}.
\]

These are local-window statements only.

### 9.4 Remaining H1c gate

Literal pathwise H1b is not valid because a spatial path carries individual
hopping matrices \(D_h\), not the full symbol \(D(z)\). Thus:
\[
\texttt{H1c_GLOBAL = UNNECESSARY},
\qquad
\texttt{H1c_LOCALIZED = OPEN}.
\]

The unresolved localization statement recorded before the model freeze is:
\[
\boxed{\texttt{H1c_LOCALIZATION (L') = OPEN}}.
\]

Work on that asymptotic statement is **PAUSED** by the 2026-09-24 decision.
Sec. 9.6 supersedes the immediate route below with an exact observable gate.

A candidate momentum-space Dyson route has been formulated. Its key local
selection factor is
\[
\mathcal P(\eta+q)\beta\mathcal P(\eta)=O(|q|),
\]
and, for \(K_N(q)=N^3\widehat\vartheta(Nq)\),
\[
\int |q||K_N(q)|\,dq
=\frac1N\int |p||\widehat\vartheta(p)|\,dp.
\]
The working regularity assumption for this route is the Fourier-moment
condition
\[
\int_{\mathbb R^3}(1+|p|)|\widehat\vartheta(p)|\,dp<\infty.
\]

The historical candidate \(n\)-insertion estimate was
\[
e^{-N\varphi_*}|T_n|
\le C N^{-13/2}\frac{(C'/N)^n}{n!}.
\]

**This estimate is not proved.** The missing step is uniform control of
non-normal variable-momentum products, including complementary-bundle visits,
transitions among the eight saddle neighborhoods, and regions where the local
Riesz splitting is unavailable. No momentum-conservation assumption may be
smuggled into that proof.

The [2026-09-24 Dyson precheck](../reports/2026-09-24--h1c-dyson-target-check.md)
also challenges this target when `n` counts raw insertions and the fixed
flat embedded endpoints are admitted. That precheck remains preliminary,
without independent review; this freeze does not promote it or transfer
its fixed-endpoint conclusion to the new physical response.

### 9.5 Locks

The H1 reopening does not change:
- \`E0 = OPEN_AT_STOP\`;
- \`POWER_13/2_STABILITY = OPEN_AT_STOP\`;
- \`E / AdS = STOPPED_UNPROVEN\`.

No localization or H1 promotion is authorized without proof and review.
The explicit operational model choice in Sec. 9.6 closes a contract only.

### 9.6 H1c-0 close / two-channel operational model — 2026-09-24

Direct user instruction freezes **TWO_DISTINGUISHABLE_CHANNELS** for this
candidate extension. The complete contract, prior diagnostic stages and
seven-report provenance are in the
[Schur audit and operational close, §§6–8](../reports/2026-09-24--h1c-return-kernel-schur-audit.md).

The one-particle space is `ell^2(Z^3) tensor C^2_channel tensor C^2_spin`.
The blocks of `D=S direct-sum S^-1` are assumed to be distinguishable
internal channels; `beta=sigma_x_channel tensor I_spin` exchanges them.
Bob's ability to resolve the channel is part of the new assumption. The
earlier repository did not derive this physical interpretation.

Prepare `Phi_N=(phi_N,0)` and evolve
`Psi_b=U_N^N mathcal U_M^(b) Phi_N=(psi_b^+,psi_b^-)`.
At encoding, `U_M direct-sum U_M` and `U_M direct-sum I` agree on this
preparation; they are not identified as physical operations on other states.
Bob uses `F_+=E direct-sum 0`, `F_-=0 direct-sum E` and
`F_empty=I_H-(E direct-sum E)`. The primary response is `(L_+,L_-)`,
where `L_±=<psi_1^±,E psi_1^±>-<psi_0^±,E psi_0^±>` and
`L_empty=-L_+-L_-`. `L_block=L_+` and `L_incl=L_++L_-` are only
coarse-grainings; signed responses are summed before absolute values.

For `vartheta=0`, `C_N=I` and `U_N^N(x,0)=(S^N x,0)`, so
`(L_+,L_-)=(L_flat,0)` and `L_incl=L_flat` exactly. This flat control
motivates the candidate; favorable asymptotics do not select its detector.
Channels may retain quantum coherence; the three-outcome POVM does not
reconstruct every coherence. Identification with a concrete physical
system remains OPEN. All future extension claims are conditional on this
contract, not universal claims about the original flat protocol. Neither
coarse-graining may later replace the primary observable for better powers.

```text
H1c-0a mathematical doubled-walk contract: CLOSED
H1c-0b operational model choice: FIXED_BY_EXPLICIT_ASSUMPTION
physical realization/justification: OPEN
Volterra/asymptotic localization: PAUSED
primary observable: (L_+, L_-)
```

**Exploratory sequence executed by direct user instruction, 2026-09-24:**

1. **T1 — exact signed P/Q lift:** derivation and frozen five-piece
   vocabulary in
   [`two-channel T1 report`](../reports/2026-09-24--two-channel-t1-exact-signed-pq.md).
   Status: `PASS`, reviewed by Claude Opus and DeepSeek V4-Pro in the
   deliberative session
   [`T1 re-review`](../debates/2026-09-24--two-channel-t1-rereview.md).
   This is independent agent review across two model families, not human
   review. The pass is conditional on the explicit two-channel contract and
   a fixed admissible W. It does not certify estimates.
2. **T2 — trace of `O(N^-6)`:**
   [`T2 trace`](../reports/2026-09-24--two-channel-t2-trace.md) locates
   the old bound in the normalized auxiliary bilinear return correction.
   Status: `TRACE_COMPLETE / BOUND_NOT_TRANSFERRED`. It is a potential sub-contribution in the terminal-P linear slot
   `A_cP` for the earlier functional, conditional on matching its endpoint.
   No transfer to any of the ten current pieces is proved. The old
   `O(N^-6)` remains a coarse ceiling, not a signed term or coefficient.
3. **T3 — cancellation:** status `STOPPED_NO_SIGNED_TERM`. The frozen stop applies because T2 isolated no
   signed term or coefficient. No cancellation or symmetry search was
   performed; see [`T3 stop`](../reports/2026-09-24--two-channel-t3-stop.md).

These records do not prove H1c or H1, promote preliminary localization
prechecks, or alter C2/C3, E0, POWER_13/2_STABILITY, E/AdS, or the flat
manuscript. Physical realization of the two channels remains OPEN.
The next candidate question is whether bounds for all ten signed pieces
can be derived from the physical endpoints \((r_c,d_{c,P},d_{c,Q})\).
It was not executed or opened at that freeze. The later direct user
instruction and its narrowly scoped continuation are recorded in Sec. 9.7.

### Historical Schur / endpoint proposal — 2026-09-24 (superseded in part)

The following proposal is retained for provenance. Its claimed physical Bob
endpoint and resulting N^-7 estimates are not current accepted results: use
the subsequent Section 9.7 repairs and L2 stop addendum. The later Schur PASS
covers the stated stability norm only.

Direct user instruction: repair the bottleneck and continue, with an explicit
follow-up requiring a line-by-line check that both endpoints belong to the
current two-channel protocol. This authorizes the estimate audit and the
linear-piece reduction below; it does not assert a nonzero leading coefficient.

Status (promoted 2026-10-31): **SCHUR_PHYSICAL_BRIDGE_PASS_UNDER_B_F_FIXED_W**. The
[candidate proof and endpoint trace](../reports/2026-09-24--schur-stability-physical-transfer.md)
retains the exact T1 definitions and fixed W. It distinguishes bounded real
profiles (B) from the additional Fourier-moment hypothesis of Sec. 9.4 (F).
The latter is not implied by boundedness or merely C1 regularity.
The [execution record](../reports/2026-09-25--schur-physical-bridge-review-status.md)
retains the failed historical attempts. The completed Google-family review
and bounded re-review of the clarified OpenAI-authored candidate are recorded
in the [closure report](../reports/2026-10-31--schur-physical-bridge-review-closure.md).
Reviewed candidate SHA256:
`caee6fa254fd83d64ac16ce6de2f04b359087e9a8f1668b0d4f93a089589bf65`.
No mandatory repairs remain. This is one cross-family reviewer sequence,
not two independent reviewers, human review or multi-member consensus.

The candidate establishes under B the full double Schur sum O_W(N^-1),
uniform stability of the normalized product, and the reconstruction norm
Theta(N^-1). Under F the reviewed bridge establishes the full propagator estimate
||T^N - R^N|| = O_W(N^-1), where R = D_xi/Lambda. The complete physical
Alice source s = Fourier H_xi J(U_M-I)phi_N and the actual Bob dual endpoint
v_c = V_c^* E B pi_c U_N^N J phi_N both have L2 norm O(N^-3).
The Bob estimate is derived from the real, inhomogeneous doubled evolution
in Fourier L1, not inherited from the flat reference.

Their product yields an absolute O_W(N^-7 exp(-K_*N)) linear error.
The signed continuation keeps the current reference r_+:

- A_+P = 2 Re <r_+, E S^N(U_M-I)phi_N> + O_W(N^-7 exp(-K_*N)).
- A_+Q, A_-P, A_-Q = O_W(N^-7 exp(-K_*N)).
- The sum of quadratic pieces in either channel is nonnegative and
  O_W(N^-8 exp(-2K_*N)); there are three such pieces per channel.

These are reviewed estimates under the stated hypotheses. N^-7 is smaller than the
flat benchmark N^-13/2, but no lower bound for the current signed functional
is supplied. Its sign, coefficient and nonvanishing remain OPEN. This is
a reviewed repair of the missing bridge, not a novelty claim, not transfer
of the flat Bob spinor, and not closure of H1/H1c, E0,
POWER_13/2_STABILITY or E/AdS. T3's earlier cancellation stop is not converted
into a cancellation result.

The older physical-transfer and L2-stop entries below remain historical
records of their narrower norm-based methods. In particular, their claims
that Bob has no N^-3 bound do not override the reviewed Fourier-L1 argument
under F. The bridge does not by itself control the change of its retained
reference functional from the flat one, so it supplies no signal-survival
claim or resolution of the full paused H1 problem.

### 9.8 Small fixed Gaussian profile — authorized 2026-10-31

Direct user instruction «1 y despues 3» authorizes the limited perturbative
step after bridge consolidation at `2e6af3a`. Contract:
[`H1_SMALL_GAUSSIAN_PROFILE_GATE`](../theory/H1_SMALL_GAUSSIAN_PROFILE_GATE.md).
Preregistration: `6ef57da`, corrected before execution at `067f8fa` to retain
all fourteen jumps of the defining symbol. Fix `vartheta(X)=epsilon exp(-|X|^2)`,
encoder sigma_2, detector I, and the current two-channel functional.
Only this subproblem is reopened; the broad H1/H1c localization program
remains paused.

Execution: [`small Gaussian profile report`](../reports/2026-10-31--h1-small-gaussian-profile.md).
Status (promoted 2026-11-01, user instruction «promocionada 9.8»):
**SMALL_GAUSSIAN_PROFILE_SURVIVAL_PROVED_UNDER_FROZEN_CONTRACT**, in the
frozen one-profile/one-pair scope above, conditional on the promoted bridge
and the flat sigma_2/I theorem. Previous status:
SMALL_PROFILE_SURVIVAL_PROOF_WRITTEN / INDEPENDENT_REVIEW_PASS_TWO_HOUSES /
PROMOTION_PENDING. The execution was initially PRELIMINARY. The later
[independent Claude review](../reports/2026-10-31--h1-small-gaussian-claude-review.md)
returns PASS on all six blocks, no mandatory repairs, for candidate SHA256
`98e96a47fdb584e921210e71c07559b773a2bd85258ab8fc1606ac6bc5972611`.
One cross-family agent review, conditional on the frozen flat theorem and
promoted bridge; not human review or automatic canonical promotion.
A second, blind [Grok review](../reports/2026-11-01--h1-small-gaussian-grok-review.md)
(user instruction «a ciro») on byte-identical input (SHA256 `60df1c1e…`)
also returns PASS on all six blocks, no mandatory repairs. Two agent
reviews from different houses; still not human review. The 21- and
58-check counts were reproduced outside the author's run on 2026-11-01.
Exact channel parity gives zero first epsilon
derivative of the retained signed functional. The report gives its first
potentially nonzero quadratic coefficient (including same-coin terms),
but does not prove that coefficient nonzero. The candidate proof bounds
the functional difference by `C epsilon^2 N^-13/2 exp(-K_*N)` uniformly
for `|epsilon|<=1`, using weighted layer l1 masses and an integrated
tilted-free-kernel norm `O(N^-3/2)` over all eight saddles. It proposes a
positive N-independent epsilon_0 for uniform negative full L_+ and
`|L_+|=Theta(N^-13/2 exp(-K_*N))`, with L_- bounded at the smaller
`N^-7 exp(-K_*N)` scale. The transfer explicitly checks bridge constants
uniformly on the fixed epsilon interval. No numerical epsilon_0, finite-N
threshold or new full asymptotic coefficient is supplied.

The new permanent algebra verifier passes 21 exact checks; the unchanged
flat Laplace verifier passes 58/58. Neither count certifies the new analytic
estimates. The survival conclusion is promoted only in the frozen scope stated above;
it is not promoted to H1, general profile/pair stability, H1c, E0,
POWER_13/2_STABILITY or E/AdS.
The user explicitly authorized this Claude review with «que lo revise claude»;
it is complete. This supersedes the earlier no-external-submission clause
for that request only. No further external submission, broader research,
publication or automatic promotion is authorized by this state update.

### 9.7 Physical reconstruction operator norms — 2026-09-24

The initial endpoint-transfer audit is recorded in
[`physical bound-transfer audit`](../reports/2026-09-24--two-channel-physical-bound-transfer-audit.md)
and its first STOP was superseded by the explicit Bob reconstruction norm
estimate in
[`reconstruction operator norms`](../reports/2026-09-24--two-channel-reconstruction-operator-norms.md).
The vector/piece bounds are PRELIMINARY (not expressly reviewed); they use
the L^2 stability `||t_N||_2` of the Schur block lemma, now repaired and
reviewed (below). The operator norm bound in (1)–(2)
of the report is direct from the defined Bob geometry and does not use
that lemma. For W fixed and `||vartheta||_inf <= Theta`,
`||E^{1/2} V_c P t_N||` and
`||E^{1/2} V_c Q t_N||` are `O_{W,Theta}(N^-1)` in both channels. Consequently
the ten physical pieces have the upper bounds in the linked report:
linear `O_{W,Theta}(N^-1 e^{-K_*N})`, quadratic `O_{W,Theta}(N^-2 e^{-2K_*N})`.
These are upper bounds only; no signed leading term, matching lower
bound, or dominance result is identified. The old `O(N^-6)` remains
untransferred.

Review: `debates/2026-09-24--two-channel-stability-review.md` (Opus +
DeepSeek, one round) gave `REPAIR_REQUIRED`. Critical premise:
`||A_j|| <= 1 + C/N` as a **norm** bound (not spectral radius) of the P
block, not yet repaired. Statements 1-3 PASS; 4 conditional on (a)-(d); 5
correct given 4. Bounds remain PRELIMINARY.

**Addendum 2026-09-25 — Schur block stability repaired.**
[`schur block stability repaired`](../reports/2026-09-25--schur-block-stability-repaired.md)
replaces the defective premise by identities on `ran P` (`A_j x = m x +
P(C^_N - I) m x`, `m = lambda/Lambda` scalar, `|m| <= 1`), mixed norms
`||.||_2` on P and `||.||_*` on Q, and an explicit E5 (uniform spectral
separation in `W` and `T^3 \ W`, resolvent by adjugate/determinant without
diagonalizability, Cauchy bound `||M^h|| <= C_0 rho_1^h`). Result: for each
fixed admissible W and `Theta < inf`, `sup_{0<=j<=N} ||t_j||_2 <=
(C_P + C_0 C_Q) e^{Theta (C_P + C_0 C_Q)} ||s||_2`, i.e.
`O_{W,Theta}(1)`, not `O_W(1)`; no uniformity in W. Status:
`SCHUR_STABILITY_PASS`, scope `||t_j||_2` only. Reviews (all sealed sanedrin
records in `debates/`): `2026-09-25--schur-repair-deepseek-review.md` (ABNER
`PASS_WITH_REPAIRS`, E5 then unwritten), `2026-09-25--schur-repair-astra-review.md`
(Astra GPT, Ciro Grok, `PASS_WITH_REPAIRS`, E5 executed),
`2026-09-25--schur-e5-abner-check.md` (ABNER DeepSeek `PASS`; its E5 objection
closed; the repairs it listed applied in the note). Opus takes part in two
records but does not count as independent. Not covered: Schur (7)-(8),
`||M_N|| = O_W(N^-1)`, the ten physical pieces, H1/H1c, W-uniformity,
interfaces with `W^c` in physical pieces. The Dyson route proposed by Opus
is unused and unreproduced. Not a numerical check beyond one fibre (T1 (18)).

**Addendum 2026-09-25 — physical transfer of the flat endpoints to `A_{cP}`, `A_{cQ}`.**
[`physical linear endpoint transfer gate`](../reports/2026-09-25--physical-linear-endpoint-transfer-gate.md).
Status: `ENDPOINT_TRANSFER_PARTIAL — PRELIMINARY`.
`INDEPENDENT_REVIEW: PASS_WITH_REPAIRS; repaired version not re-reviewed.`
Stable conclusions, with dependence on `(W, Theta)` in every power:
- **Alice transfers `O(N^-3)`:** exact `f^{T1} = J[c_N b_N down + eps_M s_N b_N chi_M]`
  (`|eps_M| = 1`), `||s||_2 = ||f^{T1}||_{l2_tilt}` by Parseval, remainder
  `O(N^-5)`; with the linearity of the Schur PASS, `||t_j||_2 = O_{W,Theta}(N^-3)`.
  The `N^-3` power inherits the `PRELIMINARY` status of the flat-endpoint note.
- **Bob: no `O(N^-3)` is proved for `vartheta != 0`.** Exact representation
  `<r_c, E V_c z> = <F w~_c, pi_c z>` with `w_c^fis = E r_c` and `w~_c` its tilted
  version; for `vartheta = 0`, `w_+^fis = w_N`, `w_-^fis = 0`. Available bound
  `||E V_c|| <= C_B N^-2`, `C_B = 256/(3 e^2 t_*^2)`; `||E delta r|| <= C_B Theta N^-2`.
  The inverse-Duhamel route gives only `N^-3/2` on that term, worse than
  `C_B Theta N^-2`; improving it needs uniform band conservation of `U_N^k J phi_N`
  (`H1c_LOCALIZATION`, OPEN).
- **`A_{+P}` at `vartheta = 0` contains the flat leader**, so the literal target
  "each linear term subdominant to `N^-13/2 e^{-K_* N}`" is unattainable for it;
  `A_{+Q} = O(rho_1^N e^{-K_* N})` and `A_{-P} = A_{-Q} = 0` there.
- Upper bounds only: `A_{cP} = O_{W,Theta}(N^-5 e^{-K_* N})`,
  `A_{cQ} = O_{W,Theta}(N^-6 e^{-K_* N})` (`N^-5` with the Schur PASS alone; the
  extra `N^-1` uses sums of the class L3). They do not prove subdominance.
- **Remaining gaps:** L1 (layer control of `r_c` for a non-translation-invariant coin,
  constants `C(W,Theta)`), L2 (the `vartheta`-dependent remainder of the terminal-P
  `stay` term, `o(N^-13/2 e^{-K_* N})`, both endpoints varying), L3 (independent review
  of the Schur (7)-(8)-type sums, including `sum_k G_Q(N,k+1) C_k x_k`).
Reviews (sealed sanedrin records in `debates/`): `2026-09-25--physical-transfer-astra-review.md`
(Astra GPT `REPAIR_REQUIRED`, Ciro Grok `PASS_WITH_REPAIRS`; Astra's residue and
verdict turns failed by `QUOTA`, so Astra did not confirm the repaired version);
`2026-09-25--physical-transfer-abner-review.md` (ABNER DeepSeek and Opus,
`PASS_WITH_REPAIRS` on the repaired version; the repairs were applied afterwards and
not re-reviewed; Opus does not count as independent). No substantive step of the
derivation was refuted. **No conclusion on signal survival, dominance or a signed
leading term; `N^-3 . N^-1 . N^-3 = N^-7` is not a theorem.** Which of L1/L2/L3
to attack first is not decided here. H1/H1c, the manuscript and the observable are
unchanged.


**Addendum 2026-09-25 — L2 A/B/C stop gate.**
[`H1/L2 A-B-C stop gate`](../reports/2026-09-25--h1-l2-abc-stop-gate.md).
Status: `L2_GATE = B / OPEN_BLOCKED_METHOD`;
`EVIDENCE = PRELIMINARY_DECISION_AUDIT / PARTIAL_EXTERNAL_REVIEW + SOURCE_BOUNDS_REPRODUCED`.
The object is the `vartheta`-dependent physical `stay` sub-remainder inside
the terminal-P contribution, not the full terminal-P output and not full
`A_{+P}`. T1 (14) gives `x_N=x^stay+f_{Q,N}+(M_Nx)_N`; the latter two
terminal-P pieces are separate L3 material. The exact `stay` subtraction
varies both endpoints. Available
bounds leave the two displayed pieces at
`O_{W,Theta}(N^-5 e^{-K_*N})` and
`O_{W,Theta}(N^-6 e^{-K_*N})`, above the flat leader scale
`N^-13/2 e^{-K_*N}`. The existing local-window and fixed-endpoint
homogeneous Dyson estimates do not transfer that control to the physical
inhomogeneous remainder. Under the precommitted stop rule this is outcome B. The report does not
claim that `H1c_LOCALIZATION`-class Gaussian-localization/phase transport is
the only route to A.
**Structural character of B.** B is structural for the present norm-based
method: the same norm estimates already bound the flat leading `stay`
contribution only at `O(N^-6 e^{-K_*N})`, missing the `N^-13/2` scale. Thus B
diagnoses a limitation of the method, not evidence against H1.
**Review 2026-09-26 (Claude, external to the author's family):** both bounds
reproduced from their sources, B validated; H1 not reviewed or closed (report
§8). By user decision H1 stays OPEN and work on it is paused; neither
`H1c_LOCALIZATION` nor any other route is opened. B is a method
obstruction, **not** a refutation: H1 remains OPEN; no admissible
counterexample/lower bound (C), signal-survival or dominance claim is made.
No `PP[vartheta]/PP[0]` sweep was run. L1 and L3 are not opened as rescue
routes. The closed flat result is unchanged.

## 10. IR spectral-attribution audit — 2026-09-22

User-authorized exploratory audit and commit/push, documented in the
[full report](../reports/2026-09-22--ir-spectral-attribution-audit.md).
Status: **SUPPORTED / FINITE_N_NUMERICAL_DIAGNOSTIC**.
For the fixed sigma2/I pair, N=24 and N=40 pass the stated empirical precision
criterion. Lpp and R=L-Lpp nearly cancel. At N=40, direct nonperiodic
position evolution agrees with the tilted FFT: field discrepancy normalized
by maximum amplitude 1.62e-15; signal relative discrepancy 5.07e-16.
No asymptotic trend, exclusively UV origin, or rigorous numerical enclosure
is claimed. IR admissibility of operations does not by itself prove
predominance of the PP contribution at the exponentially small signal scale.
The stronger spectral attribution remains OPEN. The Sec. 8.20 flat theorem
retains its scope and status; its full proof is not re-certified here.
H1c, E0, POWER_13/2_STABILITY and E/AdS statuses of Sec. 9 are unchanged.
This records completed authorized diagnostics, not authorization for larger scans.

### 10.1 IR spectral-attribution front C1/C2/C3 — gate ledger (2026-09-22)

Explicit user decision on 2026-09-22 to record the certified C1 and C2a
verdicts here. Branch-local, like the rest of this file; `main` is unchanged.
Subsequent user acceptance on the same date promotes C2b after its independent
review and unblocks C2c as a structural-scope gate, without promoting C2c.
Contracts: [C1/C2/C3](../theory/IR_ATTRIBUTION_C1_C2_C3_GATE.md),
[C2a](../theory/IR_C2A_OSCILLATORY_TRANSFER_GATE.md),
[C2b](../theory/IR_C2B_BLOCK_DECOMPOSITION_GATE.md),
[C2c structural scope](../theory/IR_C2C_STRUCTURAL_SCOPE_GATE.md).
The front is fixed to P=Pi'=1_{|p|<=N^-1/2} (hard cutoff), Q=I-P, and the
signed block observable
Lpp=tr(E S^N P Delta P S^-N). This observable is not the conditioned Lcond
of C3.

| Subgate | Status | Evidence |
| --- | --- | --- |
| C1 leakage | **PASS** | [derivation](../reports/2026-09-22--ir-projection-leakage-and-conditioning.md), [independent review](../reports/2026-09-22--c1-leakage-independent-review.md) |
| C2a transfer, sigma2/I | **PASS** | [derivation](../reports/2026-09-22--c2a-oscillatory-transfer.md), [independent review](../reports/2026-09-22--c2a-independent-review.md) |
| C2b block decomposition, sigma2/I | **PASS** | [candidate](../reports/2026-09-22--c2b-block-decomposition-candidate.md), [independent review](../reports/2026-09-22--c2b-independent-review.md); B4_PRIME_PASS separately |
| C2c structural scope | **PASS — C2C_PASS, scope frozen** | [repaired execution](../reports/2026-09-22--c2c-structural-scope.md), [repaired review criteria](../theory/IR_C2C_REPAIRED_REVIEW_CRITERIA.md), [independent review](../reports/2026-09-23--c2c-independent-review.md); 16 original pairs only |
| C3 conditioning | **PASS — C3_PROOF_WRITTEN_REVIEW_ACCEPTED, scope frozen** | [execution](../reports/2026-09-23--c3-conditioning-execution.md), [DeepSeek/Gemini independent review](../reports/2026-09-23--c3-deepseek-gemini-review.md), commit `191ca20`; four original encoders, `M_B=I` only |
| E/AdS | **FROZEN** (STOPPED_UNPROVEN, Sec. 9.5) | unchanged |

- **C1 result:** q_N = ||Q(U_M-I)phi_N||^2 = D N^-5/2 (1+O(N^-1/2)) with
  D = 1024 pi^2 Phi_0(1/4)^2/5 > 0, for all four encoders. It follows that
  ||Delta - P Delta P||_1 = 2 sqrt(D) N^-5/4 (1+O(N^-1/2)).
- **C2a result (sigma2/I):**
  Lpp = N^-3 [C0 + C1 cos(sqrt(N)/2)] + O(N^-13/4), with C0 > C1 > 0 proved
  analytically (no numerical input). Hence Lpp = Theta(N^-3) and Lpp > 0 for
  all sufficiently large N.
- **Earlier consequence of C2a (arithmetic only):** R = L - Lpp = -Lpp + L
  exactly, and Thm 4.1 gives |L| <= 36 N^4 e^{-JN}. The complement of the PP
  block therefore cancels an algebraic Theta(N^-3) response. This establishes
  the cancellation's existence; it is not the proof of C2b below.
- **C2b result (sigma2/I):** direct block decomposition gives
  Lpp = +N^-3 A_N + O(N^-13/4), Lqq = +N^-3 A_N + O(N^-13/4), and
  Lpq + Lqp = -2 N^-3 A_N + O(N^-13/4), with the same
  A_N = C0 + C1 cos(sqrt(N)/2) >= C0-C1 > 0 as C2a.
  Thus the diagonal leaders are positive and the opposite leader lies in
  the coherences. Lqq >= 0 exactly; positivity of Lpp is asymptotic.
  B4_PRIME_PASS additionally gives Lpq = -N^-3 A_N + O(N^-13/4) and
  Lqp = -N^-3 A_N + O(N^-13/4); exactly, Lqp is the complex conjugate
  of Lpq, not necessarily equal to it at finite N.
- **Autonomous mechanism and bounds:** d_Q = d - d_P follows from Q=I-P
  and linearity. Thm 4.1 applies to the local source a, giving
  ||E^(1/2)(d_Q+d_P)|| <= 2 T_N. For every N>=2,
  |Lqq-Q_N| <= 8 T_N + 4 T_N^2 and
  |Lpq+Lqp+Lin_N+2 Q_N| <= 12 T_N, with T_N <= 9 N^4 exp(-JN).
  Here Q_N denotes the quadratic form <d_P,E d_P>, not the projector Q.
  C2a controls this quadratic form and Lin_N separately. No L-Lpp,
  Thm 4.4, total-signal asymptotics or N=24/40 data establish these blocks.

Caveats that must be retained with the C2a PASS:

1. The error term gains only N^-1/4 over the leading term.
2. The asymptotic regime is reached slowly: the oscillatory gains are powers
   of 1/(gamma sqrt(N)), where gamma = sqrt(3) - 3/2, which is about 1.1 at
   N=24 and 1.5 at N=40. The retained N=24/40 values do not validate or
   refute the sign.
3. The PASS is one independent **agent** review (Claude Opus 5). It is not
   an external human verification or a multi-member ratification.

C2b remains a `POST-DISCOVERY VERIFICATION GATE`: its discovery preceded
its contract. The independent review covers exactly snapshot
`19eb7a383cbb09464e91b64e89f724204e58cccb` and returns C2B_PASS and
B4_PRIME_PASS without required repairs. Review artifact SHA256:
`65bab830c6960f2c661ae47d739d90c1ecf8ae06b5f9923383919f76c2b234d5`.
The reviewer is recorded as **Codex, agent `/root`**, distinct from the
candidate's author, Claude Opus 5. This is one independent agent review,
not external human review, multi-member consensus or documented model
diversity. No additional Astra review has been recorded; such a review
remains an optional additional audit before publication, not a condition
retroactively imposed on this internal PASS.

C2c addressed **structural scope**, starting from the mechanism already
proved for sigma2/I: distinguish algebra and localized compensation from
pair-dependent leading coefficients, classify the sixteen original pairs,
and state the hypotheses and limits of any general hard-cutoff result.
The repaired execution makes the detector/espinor transfer explicit, retains
all band crossings, changes the grouping claim to **at most eight families**,
and restricts §9.2 to scalar indicator cuts with the stated open-set and
finite-support hypotheses. An independent review records
`C2C_PASS` for all five S3 levels on all sixteen original pairs, C1, and
§9.2 within that scope. The exponent `N^-3` remains a property of the frozen
`K=sqrt(N)` protocol, not a general QCA law; `N_0` and remainder constants
remain non-effective, and `NOVELTY=OPEN`.

C3 conditioning is now **C3_PROOF_WRITTEN_REVIEW_ACCEPTED** for the four
original encoders with `M_B=I`, the frozen hard cutoff and the same CJWW
protocol. The accepted result is
`Lcond-LPP = D p_infty N^-5/2 (1+o(1))`, with `D>0` and `p_infty>0`.
The result concerns the postselection increment. The leader and absolute
magnitude of `Lcond`, and comparison with the total signal `L`, remain outside
the C3 contract; no broader detector or QCA claim follows.

The C2c promotion is branch-local and does not alter the C3 result, E/AdS or FR1–FR3.
The repaired report and review retain their own commits and hashes; no
finite-N claim or broader detector/QCA class is added.

C3 is PASS in its frozen scope; E/AdS remains FROZEN. H1c, E0,
POWER_13/2_STABILITY and the Sec. 8.20 flat theorem are unchanged. No new
numerical calculation, scan, manuscript publication, commit or push follows
from this update.

## 11. c across QCA lattices and neighbourhoods — chartered 2026-11-01

Contract: [`C_ACROSS_LATTICES_GATE.md`](../theory/C_ACROSS_LATTICES_GATE.md),
frozen before solving. Authorization: direct user instruction, 2026-11-01,
redirecting the project to comparing `c` across substrates within the QCA
scope (PROJECT_INSTRUCTIONS §1); no new substrate class is opened.

Execution (2026-11-01): [report](../reports/2026-11-01--c-across-lattices.md),
verifier `scripts/verify_c_across_lattices_gate.py` (reviewed at
`cae6e30`, 103/103; repaired, 135/135 with every table value asserted).
[Reviews](../reports/2026-11-01--c-across-lattices-review.md): Grok
REPAIR_REQUIRED (three repairs, applied), Gemini PASS. Status:
**TABLE_PARTIAL_L6B_UNENCODED_ADMP_MASS_VGRP_OPEN — PROMOTED IN THE
DECLARED ROWS (2026-11-01, user instruction «1»).** Repaired; bounded
re-review Gemini PASS (R1–R5); Grok, ausente on 2026-11-01 (402), reviewed
the repaired snapshot on 2026-11-02: PASS on R1–R5, no mandatory repairs.
Grok's acceptance of its own three repairs is now on record. Previous
status: PRELIMINARY, PROMOTION_PENDING. In the declared rows: square,
BCC/cubic and line substrates have `c_0 = r_in`; the hexagonal substrate
has `c_0 / r_in = 1/sqrt3` (ADMP) or `sqrt3/2` (JDW), with ADMP and JDW
L6d on the identical substrate; `C_infty^strict = C_micro` in every
computed row. Ha `REFUTED_BY_ROW_L6a`. **Row L6b decided and promoted 2026-11-02**
([`L6B_TRIANGULAR_ROW`](../theory/L6B_TRIANGULAR_ROW_GATE.md),
[report](../reports/2026-11-02--l6b-triangular-row.md),
[reviews](../reports/2026-11-02--l6b-triangular-row-review.md)): `s = 6`,
`r_in = sqrt3/2`, `c_0 = 1/3`, `c_strict^iso = 1/sqrt3`, so Hb
`REFUTED_BY_ROW_L6b` and Hc `CONFIRMED_IN_DECLARED_ROWS`. The table
status name `..._L6B_UNENCODED_...` above is historical: L6b is now
encoded in its own gate, the parent verifier unchanged.
At finite mass, `c_H = c_0 theta/sin theta` where isotropic and no
computed new row has an isotropic `c_omega2` (anisotropy `O(sin theta)`).
Two ADMP sign issues are recorded. Not promoted; no general law.

Charter summary: thirteen declared rows: six
already established (L1–L3, L3s4, L4 in part) are re-tabulated with their
existing tags; seven new rows from primary sources read on 2026-11-01
(L5a Farrelly–Short, L5b Mlodinow–Brun on BCC; L6a–L6b ADMP, L6c–L6f JDW
on two-dimensional lattices). Arrighi–Facchini is excluded with its
recorded reason. Substrates are declared by the translation group and
composite step set of each equation, not by the papers' lattice labels.
Hypotheses Ha (`c_0 = r_in` in declared s=2 rows), Hb (`c_strict^iso =
r_in`) and Hc (no row with `c_0 > c_strict^iso`) are OPEN. Execution:
report plus `scripts/verify_c_across_lattices_gate.py`, then independent
cross-family review, then a separate promotion. No rigidity or general
QCA law may be drawn from the table.

## 12. Hexagonal ceiling — chartered 2026-11-01

Contract: [`HEX_CEILING_GATE.md`](../theory/HEX_CEILING_GATE.md), frozen
before solving. Authorization: direct user instruction, 2026-11-01, after
the promoted Sec. 11 table showed no declared hexagonal walk reaching
`c_0 = r_in`.

Execution (2026-11-01, partial): [report](../reports/2026-11-01--hex-ceiling.md),
verifier `scripts/verify_hex_ceiling_gate.py` (18/18). L0
`PROVED_IN_REPO` (with classical Bernstein, prior art): `c_0 <= r_in` on
`W_hex`. T1 `GAP_PROVED_IN_CLASS`: in the `n = 3` antipodal subclass,
`c_0/r_in = sqrt(1-g)/sqrt2 <= sqrt3/2`, attained iff the coin axes are
coplanar at 120° (ADMP `g = 1/3`, JDW L6d `g = -1/2`). T2
`PROVED_FOR_MINIMAL_SUPPORT` (2026-11-02): no s=2 walk with
`F within {0} U vert(H)` reaches the ceiling (saturation forces exact
two-layer restrictions on the facet-normal lines; the resulting
polynomial system has no real solution; square-substrate positive
control passes); verifier 24/24. T2 in general
`OPEN_AFTER_MINIMAL_SUPPORT_ANALYSIS` (19-point ball: Groebner over C did
not finish in 900 s; inconclusive, recorded as exploratory). **Promoted
2026-11-02 (user instruction «si, promuévelo») in the frozen scope stated
at the top of this file.** Execution
stopped. [Reviews](../reports/2026-11-02--hex-ceiling-review.md): Gemini
PASS on all five blocks; Grok REPAIR_REQUIRED (R1: Bernstein used without
in-repo proof; R2: weak rank predicate), both repaired 2026-11-02 (Lemma B
in the report; exact minor in the verifier, 24/24). Bounded re-review
of the repairs: Grok PASS and Gemini PASS on R1–R4, identical input.
Previous status: PRELIMINARY, PROMOTION_PENDING.

Charter: class `W_hex`: translation-
invariant `s = 2` walks on the triangular lattice, one update a product
of `n` coin–partial-shift factors, regular hexagonal `C_micro` from the
exact composite support, massless node at `k = 0` with isotropic untilted
cone. Targets: L0 (`c_0 <= r_in`, to be proved or cited, not assumed),
T1 (`n = 3` antipodal subclass: exact supremum), T2 (whole class: gap
proof or explicit witness). Hypotheses HX0–HX2 OPEN. No verdict from
numerics or failed search; restricted results stay restricted.

## 13. Dispersion corrections across lattices — chartered and promoted 2026-11-02

Contract: [`DISPERSION_CORRECTIONS_ACROSS_LATTICES_GATE.md`](../theory/DISPERSION_CORRECTIONS_ACROSS_LATTICES_GATE.md),
frozen before solving. Authorization: user instruction, 2026-11-02
(«haz lo que consideres, estás autorizado»), given on a draft that was
then revised before freezing in three points and one removal, all
recorded here so the revision is traceable: (i) the expansion now
allows an odd term `beta(n̂)|k|` and records the order of the lowest
nonvanishing correction, because a `C_3`-symmetric node admits
`cos 3 theta` at relative order `|k|`; (ii) the harmonics are those of
the walk's own symmetry group `G_walk`, found exactly per row, and the
charter records that under `C_6` the degree-4 term is isotropic, so
`cos 6 theta` cannot appear before relative order `|k|^4`; (iii) He
excludes `d = 1` and names the ceiling rows; the source script of every
symbol is named. Removed: the draft's Phase 2 conditional dictionary to
observational bounds (second question; needs the photon identification
the claim ceiling forbids; deferred to its own charter if ever wanted).

Single question: the exact lowest-order correction to the massless
dispersion per declared row, its order, sign and angular pattern. Rows:
the thirteen massless rows of Sec. 11 plus L6b, every symbol imported
read-only from a versioned script. Hypotheses Hd (`alpha_0 < 0` in every
row), He (ceiling rows with `d >= 2` have a nonzero anisotropic
coefficient), Hf (rows on one substrate do not share the correction) are
OPEN. Verdicts: `CORRECTIONS_TABLE_COMPLETE` / `_PARTIAL_<reason>`; per
hypothesis `CONFIRMED_IN_DECLARED_ROWS` / `REFUTED_BY_ROW_<Id>` /
`DECIDED_BY_SYMMETRY`. Execution: report plus
`scripts/verify_dispersion_corrections_gate.py`, then independent
cross-family review, then a separate promotion. No claim about our
universe, no general QCA law, no novelty claim.

Execution (2026-11-02): [report](../reports/2026-11-02--dispersion-corrections-across-lattices.md),
verifier `scripts/verify_dispersion_corrections_gate.py` (SHA256
`b7c451e213b60a0ae22e5c2ad15630abe5f5f4ee1c7c3d11dc660f43ffdb9a7e`,
81/81 after the review repairs; 79/79 at the reviewed `791f0d80d279`).
Status `CORRECTIONS_TABLE_PARTIAL_VALIDITY_SCALE_AND_VGRP_OPEN`,
PRELIMINARY until promotion; reviews Gemini PASS, Grok REPAIR_REQUIRED, repairs applied;
bounded re-review Gemini PASS, Grok PASS. **Promoted 2026-11-02** by
direct user instruction («si, promuévelo») in the frozen scope below.
Findings: the lowest correction
is a relative-order-`|k|` term `beta` exactly in the six rows whose walk
group lacks inversion (L5a, L5b, L4 with `T_d`; L6a, L6b with `D_3`;
L3s4), and `alpha` elsewhere; the harmonic content matches the walk's
group in every row (the `D_6` rows L6c, L6d, L6f are isotropic through
relative order `|k|^2`, first `cos 6 theta` at `|k|^4`). Hd
`REFUTED_BY_ROW_L1` (`alpha_0 = 0`, exactly linear) and by L3s4 for
`0 < a < a* = sqrt3 sqrt(17 - sqrt154)/9`; every other row has
`alpha_0 < 0`. He `CONFIRMED_IN_DECLARED_ROWS` (L2, L6e `cos 4 theta`; L3
`K4`; L5a, L5b, L4 `n1 n2 n3`). Hf `REFUTED_BY_ROW_L6e` (L2 and L6e
identical; also L5a = the `+i` Weyl block of L5b, and L6d = L6f through
`|k|^2`). Scale of
validity OPEN in `d >= 2`; `V_grp^max` OPEN. No physical interpretation.

**Erratum approved and L3 promoted (2026-11-05, user «adelante»).**
[`Erratum 1`](../theory/DISPERSION_CORRECTIONS_ACROSS_LATTICES_ERRATUM_1.md)
documents a contract-table mismatch with the parent: the dispersion row
printed L3 is CJWW (5.15), on `Z^3`; the row printed L4 is CJWW (5.12),
on BCC. Both belong to parent row L4; the standard-battery L3 was missing.
Per-symbol coefficients stand, but the parent-row coverage, He listing
and Hf substrate grouping above must be read with this correction.
DeepSeek sealed review PASS, no mandatory repairs (`83c5644`);
two citation clarifications applied afterwards, not re-reviewed.
Erratum 1 is **APPROVED BY USER**, with those two unreviewed citation
clarifications disclosed.
The frozen contract, original report and original verifier are unchanged.

The missing standard-battery row has a separate frozen contract
[`DISPERSION_L3_ROW_GATE.md`](../theory/DISPERSION_L3_ROW_GATE.md)
(`d3868fa`) and [execution report](../reports/2026-11-04--dispersion-L3-row.md).
Recorded author run: 35/35 checks, verifier SHA256
`89b33e700aedb7ae19bb80e00f45d8452f6a550ba7c836c5d3c246f070adae10`,
outcome `L3_DISPERSION_COMPLETE`, HL3a–e `CONFIRMED` in the four declared
cases. After three repairs, sealed gpt-6.1-sol re-review
([report](../debates/2026-11-04--dispersion-L3-row-rereview-astra/informe_astra.md),
`f3b9b10`): PASS, no mandatory repairs; static review, no code execution.
One reviewing house (OpenAI), cross-family to the author (Anthropic).
**PROMOTED: `L3_DISPERSION_COMPLETE`, HL3a–e `CONFIRMED` in the four
declared cases; one cross-family reviewing house, not two.** This fills
the L3 coverage/He gap and adds the stated BCC coefficient coincidences.
Standard L3 has `T_d`, lowest correction
`beta = -chi*n1*n2*n3/sqrt3`, and `alpha_0 = -4/315`;
the row printed L3 in the original table remains CJWW (5.15), with `K4`.
He is now covered for standard L3 as well; Hd and Hf verdicts are unchanged.
Maximum group speed, validity scale, physical reading and symbol
equivalence remain undecided. Previous status: PRELIMINARY, promotion
pending. No new computation or verifier change in this promotion.

## 14. Hexagonal supremum (M1) — chartered 2026-11-03

Contract: [`HEX_SUPREMUM_GATE.md`](../theory/HEX_SUPREMUM_GATE.md),
frozen before solving, preregistration commit `86573ca`. Authorization:
user approval of the draft, 2026-11-03 («APROBACIÓN CON ENMIENDAS»), with
three amendments incorporated before freezing (cumulative solver budget of
3600 s per support; explicit form of the real infeasibility certificate,
`-1 = sum q_j^2 + sum h_i f_i` with exact rational coefficients, or an
ideal element with certified absence of real zeros; a witness answers the
saturation question only). Continues T2 of Sec. 12 only; L0, T1 and the
minimal-support T2 are not reopened.

Question: does any `s = 2` walk in `W_hex` reach `c_0 = r_in`? Method,
named before computation: Stage A structural reduction (facet-line
rigidity plus extreme-face unitarity identities), then exact decision on
the 13-point support `S13` (`v = g_1 + g_2`), then `S19` only after `S13`
has a verdict. Gap proofs from unitarity, support, node and isotropy are
stated for `W_hex^sym`; a witness must be given in product form to lie in
`W_hex`. Exploratory numerics only to guide, never in a verdict; no
confirmatory numerics. Budget: one session. Ends the line: a factorized
witness (M1 closes, limited reading), or budget exhausted
(`OPEN_AFTER_<analysis>`, not a repo closure, plan Sec. 4); a gap proof
for `W_hex^sym` keeps the line. Status before execution: OPEN; authorized.

Execution (2026-11-03, partial): [report](../reports/2026-11-03--hex-supremum.md),
verifier `scripts/verify_hex_supremum_gate.py` (12/12), 0 s solver.
Lemma A1 (singleton intermediate layer along a facet normal forces its
coefficient to 0) and A2 (`A_v A_{-v}^dag = 0` at opposite vertices).
M1-A `OPEN_AFTER_SINGLETON_LAYER_ANALYSIS`. M1-B13 `PROVED_FOR_S13`: in
S13 the singleton layers are the inner ring, which vanishes, leaving the
minimal support excluded by T2 (Sec. 12), in `W_hex^sym`. HX2
`CONFIRMED_FOR_S13`. S19 (layers 3,4,5,4,3) not reduced by A1; M1-B19 not
started. [Reviews](../debates/2026-11-03--hex-supremum-stageA-review-grok/verificacion_autor.md):
Grok PASS, Gemini PASS, no repairs. **Promoted 2026-11-03 (user
instruction «PROMOCIÓN AUTORIZADA»):** M1-B13 `PROVED_FOR_S13`, HX2
`CONFIRMED_FOR_S13`, M1-A `OPEN_AFTER_SINGLETON_LAYER_ANALYSIS`. Scope: S13
only, in `W_hex^sym` (hence `W_hex`); qualitative gap, no uniform
separation from `r_in`, whole class OPEN. The 12/12 verifier run is the
author's session, not the reviewers'. Previous status: PRELIMINARY,
INDEPENDENT_REVIEW_PASS_TWO_HOUSES, PROMOTION_PENDING. M1-B19 authorized
the same day, structural reduction first, solver budget 3600 s
cumulative.

M1-B19 execution (2026-11-03): [report](../reports/2026-11-03--hex-supremum-b19.md),
verifier `scripts/verify_hex_supremum_b19.py` (17/17), certificate data
`scripts/data/hex_s19_certificate.json`. Two further linear consequences
of saturation, A3 (first moments along the edge, per layer) and A4
(off-diagonal first-order unitarity on the facet line), reduce S19 from 56
to 18 free real parameters; controls on the square substrate keep the
known saturating walk. The 730 remaining unitarity quadratics admit a
rational combination with positive-definite Gram matrix (exact, over
`QQ(sqrt3)`): no real solution. M1-B19 `PROVED_FOR_S19` (in `W_hex^sym`;
includes the support of JDW L6c), HX2 `CONFIRMED_FOR_S19`. No nonlinear
solver run (0 s of 3600 s); exploratory numerics only guided the
certificate. Whole class OPEN; larger hexagons not in the contract's
stages. Status: **PRELIMINARY, not independently reviewed.**

M1-B19 review and amendment (2026-11-03): `6302328` pushed by user
authorization (push and Grok + Gemini review; S25 not authorized). Grok
(`grok-4.7`): REPAIR_REQUIRED, points on A3, A4, solution preservation,
the 18-parameter reduction and the certificate's implication PASS; one
mandatory repair: the report claimed contract form Sec. 4 (ii), which the
certificate does not meet literally (record `f80c075`). Gemini: no report,
`402` prepayment credits depleted (four attempts, account-level).
[Amendment 1](../theory/HEX_SUPREMUM_GATE_AMENDMENT_1.md) (`208e1b1`,
approved by the user, post-execution, frozen file untouched): the
certificate is assessed under Sec. 4 (i); field `QQ(sqrt3)`, ~11 min check
time, exploratory numerics (1294 s) and separate report/verifier declared.
Report repaired accordingly (verifier bytes unchanged). Second review: the
user personally, OK, on the version at `88d28dd`
([record](../debates/2026-11-03--hex-supremum-b19-review-usuario/registro.md),
`59f2ea2`; no written list of points checked). **Promoted 2026-11-03 (user
instruction «sí, promociona S19 y haz push»):** M1-B19 `PROVED_FOR_S19`,
HX2 `CONFIRMED_FOR_S19`, M1-A stays `OPEN_AFTER_SINGLETON_LAYER_ANALYSIS`.
Scope: S19 only, in `W_hex^sym` (hence `W_hex`); qualitative gap, no
uniform separation from `r_in`; certificate under contract Sec. 4 (i) per
Amendment 1. The 17/17 verifier runs are the author's, not the reviewers'
(Grok could not execute). M1 status: both bounded stages (S13, S19) end
with a gap, no witness; result (a) of Sec. 0 not met, no gap proof for the
class; whole class OPEN. No further stage is in the contract; S25 or any
other extension needs a new charter (not authorized). Previous status:
PRELIMINARY; one of two requested reviews; promotion not authorized.

**S13 uniform gap — promoted 2026-11-14:** M1-B13 strengthened from
non-attainment to a uniform qualitative gap on `X_13`
(`GAP_PROVED_IN_CLASS`, `0 < eps_13 <= 1 - sqrt3/2`); addendum Sec. 8 of
the S13 report, one Grok review PASS. Scope S13 only; M1 class OPEN.

## 15. Substrate saturation, phase 0 — chartered 2026-11-03

Contract: [`SUBSTRATE_SATURATION_PHASE0_GATE.md`](../theory/SUBSTRATE_SATURATION_PHASE0_GATE.md),
frozen before execution, preregistration commit `9bf3019`, by user
instruction («congela la revisión 3»). Drafting authorized 2026-11-03
(«Autorizo redactar la carta de la fase 0, pero no congelarla ni ejecutar
todavía ninguna comprobación»), with the user's four precisions
(existential quantifier, domain `s = 2`, `d <= 3`, single normalization,
one exact counterexample refutes). Two Grok rounds:
[round 1](../debates/2026-11-03--substrate-saturation-phase0-draft-review-grok/informe_grok.md)
REPAIR_REQUIRED (six repairs, all accepted by the user, who chose the
predicate "hypercube up to scale and isometry" and turned phase 0 into a
definitional audit);
[round 2](../debates/2026-11-03--substrate-saturation-phase0-rev2-review-grok/informe_grok.md)
REPAIR_REQUIRED (one repair, L6b traceability, plus five clarifications,
all applied). Domain, logic and independence PASS in round 2: the
isotropic-untilted-node condition is defined on the linear term, not on
the shape of `C_micro`; the hexagonal rows are inside the domain, so a
saturating admissible `s = 2` hexagonal walk would refute (PH⇒).

Statement under audit: **(PH) [UNVERIFIED]**, for `s = 2`, `d <= 3`,
admissible models only: the ceiling `c_0 = r_in(C_micro)` is attained by
some admissible walk on a substrate iff `C_micro` is a hypercube up to
scale and isometry. A geometric classification suggested by the promoted
rows, not a physical explanation. The zonotope reading (PS′) is kept
`[UNVERIFIED]` and is not equivalent to (PH). Method: documentary only, no
computation. Outcomes: `DEFINITIONS_CLOSED` (the statement is defined well
enough to be tested for refutation, nothing more) or
`OPEN_AFTER_ROW_SURVEY`; per direction `REFUTED_BY_ROW_<row>` or
`NO_COUNTEREXAMPLE_IN_SOURCE_TABLE`, the latter never evidence for (PH)
and never `CONFIRMED`. No outcome authorizes a later phase; a test that
can fail (the hexagon, user's first choice) needs its own contract.
Status at the charter (2026-11-03): OPEN; frozen; execution not
authorized; nothing done. **Superseded by the record below.**

**Execution (2026-11-03).** Authorized by the user («EJECUTAMOS FASE 0»).
Report: [`2026-11-03--substrate-saturation-phase0.md`](../reports/2026-11-03--substrate-saturation-phase0.md),
committed `2f6160e`; documentary only. Grok execution reviews:
[round 1](../debates/2026-11-03--substrate-saturation-phase0-exec-review-grok/)
REPAIR_REQUIRED, five repairs, applied (the definitional outcome went from
`DEFINITIONS_CLOSED` to `OPEN_AFTER_ROW_SURVEY`, gap L4);
[round 2](../debates/2026-11-03--substrate-saturation-phase0-exec-review2-grok/)
REPAIR_REQUIRED, two repairs (L3 node trace clause by clause; L4 not
counted in the domain), applied, not re-reviewed. Finding F2: (PS′)
presupposes that every sign pattern of the partial shifts appears in `F`.
(Corrected 2026-11-04, see below: that condition is sufficient, not
necessary; the exact condition for `conv F` to be the zonotope is that
every zonotope vertex is in `F`.)

**L4 addendum (2026-11-03).**
[`2026-11-03--substrate-saturation-phase0-addendum-L4.md`](../reports/2026-11-03--substrate-saturation-phase0-addendum-L4.md)
(`3e20c70`, page fix `738b62c`): node clauses (i)–(v) of CJWW (5.12),
(5.15) derived from the primary source. DeepSeek PASS on the derivation
and PASS on the literal check of p. 16 (`801c3f2`).

**L3 node trace review (2026-11-04).** DeepSeek PASS, no repairs
(`97dfe44`). By user decision, L3 counts as a witness in the audit, in that
role only; two clarifications added to the trace (`6aa42f9`).

**Amendment 1 (2026-11-04).**
[`SUBSTRATE_SATURATION_PHASE0_GATE_AMENDMENT_1.md`](../theory/SUBSTRATE_SATURATION_PHASE0_GATE_AMENDMENT_1.md),
drafted at the user's instruction (`cecf75a`), reviewed by gpt-6.1-sol
(OpenAI): PASS, no mandatory repairs, four clarifications (`1d17a2d`),
applied; **approved by the user** (`5213d94`). Written after the result and
declared so. Rule: a declared row whose node no promoted certificate covers
may be classified as admissible only with a cited frozen class clause and
admission rule, a primary-source derivation of the node clauses with
literal transcription check, a cross-family review PASS, the substrate
stated under frozen Sec. 2.3, and the pair from its single source;
appearing in a table does not suffice. Applied to L4: class
C_ACROSS_LATTICES_GATE l. 78 (CJWW (5.12), (5.15)). Author finding,
re-derived by the reviewer: (5.12) generates the BCC group, (5.15)
generates `Z^3`; both have `C_micro` a cube. Recorded, not repaired:
DISPERSION_CORRECTIONS_ACROSS_LATTICES_GATE l. 63, 67 assigns (5.15) to L3
and (5.12) to L4, unlike C_ACROSS_LATTICES_GATE l. 76, 78; whether its
executed results are affected is open for the user.

**Re-assessment under Amendment 1 (2026-11-04,** user instruction; report
Sec. 7, `862b405`). Each frozen closing condition checked and traced. L4 is
admissible under Amendment 1 (not «certified»); `OUTSIDE_DEFINITIONS = ∅`,
stated explicitly. **Gap G1**, present on 2026-11-03 and not counted then:
frozen Sec. 3.2 requires the reduced generators of product-class rows; the
audit recorded `C_micro` edge directions instead, whose identity with the
factor shifts F2 leaves unestablished, and did not list the product-class
rows. F3: six substrates by group and support (line; square with diagonal
steps; BCC; simple cubic `Z^3`, new; hexagon on the triangular lattice;
hexagon over the finer group), same four shapes; F1 unchanged.

Status: **PRELIMINARY. Definitional outcome `OPEN_AFTER_ROW_SURVEY`
(remaining gap G1; L4 resolved). Counterexample check: (PH⇐) and (PH⇒)
`NO_COUNTEREXAMPLE_IN_SOURCE_TABLE`, not independent evidence for (PH),
because (PH) was read off this table (three hypercube shapes, one regular
hexagon, no parallelepiped that is not a hypercube); never `CONFIRMED`.**
The audit has no confirmatory value; any closure would be definitional
only. Not promoted; no outcome authorizes a later phase. Closing G1 needs a
documentary trace of product-class membership and factor shifts per row
from the reviewed constructors, with review, by user decision.

**G1 trace (2026-11-04,** user instruction;
[report](../reports/2026-11-04--substrate-saturation-phase0-G1-trace.md),
`cb814b5`). Documentary, from the reviewed constructors and sources; no
verifier run or edited; no factor inferred from the edges of `C_micro`.
gpt-6.1-sol review: REPAIR_REQUIRED, two repairs (L6e count; F2 stated as
necessary), applied with three clarifications by user decision
(`8d70e58`, `d60eaba`), not re-reviewed. Resolved: L1, L2, L3, L5a,
L4-(5.12), L6a, L6d. Open: **G1-a** L6c, L6f (asymmetric partial shifts;
product-class membership is a definitional decision); **G1-b** L4-(5.15)
(no factorization in the record); **G1-c** L6e (reduced generators depend
on the presentation; in the printed one four sign patterns vanish, two at
missing zonotope vertices). Finding, no verdict: L6e saturates, is
literally a product walk and has three reduced generators in its printed
presentation; it bears on (PS′) only. F2 corrected in the audit
(`a5b7ab4`). Status unchanged: **PRELIMINARY,
`OPEN_AFTER_ROW_SURVEY` (gap G1: G1-a, G1-b, G1-c), no confirmatory
value, not promoted.**

**G1 trace re-review (2026-11-04, recorded 2026-11-05).**
Sealed gpt-6.1-sol [second round](../debates/2026-11-04--substrate-saturation-phase0-G1-trace-rereview-astra/informe_astra.md)
(`d727e09`): **INSUFFICIENT_EVIDENCE** globally. Both repairs and all
three clarifications PASS; no mandatory text repair identified.
Ratification of L1–L3 lacks the cited primary constructor file
`scripts/verify_weyl_dirac_gate.py`, omitted from the attachment set.
A repeat with that file could resolve this review limitation; it would
not by itself close G1-a/b/c or promote the audit. User «adelante»
(2026-11-05) authorizes one bounded completion round on L1–L3, with the
missing constructor, via `revision-ciega` (tools `ce09890`); record in
`debates/2026-11-05--G1-L1-L3-completion-astra/`. Initial client-start
failure archived in the sibling `-attempt1-sandbox/` folder, no report;
retry outside the sandbox authorized and completed. Completion review:
**PASS for L1–L3**, no mandatory repairs; identities, literal product-class
membership, nonzero pattern amplitudes and reduced generators derived
statically from the constructor. No code executed; no ratification of
historical execution claims. Together with the preceding re-review this
resolves the missing-attachment limitation, not the substantive G1 gaps.
Audit status
remains **PRELIMINARY, `OPEN_AFTER_ROW_SURVEY`, not promoted**.

**PS′ presentation decision (2026-11-04,** user decision «si a las 3»;
[proposal](../reports/2026-11-04--ps-prime-intrinsic-definition-proposal.md),
Codex, `757d13f`, clarifications A1–A2 `0d85366`). Adopted as a project
decision: the presentation-based count of reduced generators in (PS′) is
not used as an intrinsic saturation criterion of the complete walk without
an explicit presentation rule; counts stay attached to their stated
presentation. Ground: L6e has two presentations of the same operator (JDW
Eq. (6), identity step-2 coin) with 3 and 2 reduced directions. The
stopping rationale is retrospective, not preregistered; it does not show
that no rule can exist. Reviews: Claude (not blind, PASS, `bddd1c5`);
DeepSeek deepseek-v4-pro sealed (PASS, no repairs, `8ddce30`). Unchanged:
contract, (PH), G1-a/b/c, and the status **PRELIMINARY,
`OPEN_AFTER_ROW_SURVEY`, no confirmatory value, not promoted**. No verdict
on (PS′); no amendment.

**G1-a / G1-b decisions (2026-11-04,** user decision; audit Sec. 7.6).
G1-a: the `±a_i` clause is kept literal; L6c and L6f, whose printed
presentations do not meet it, are recorded as *product-class membership
not established*, without widening the class by affine centring. G1-b:
L4-(5.15) recorded as *product-class membership not established*; no new
factorization sought. G1 is bounded, not closed; no amendment. Status
unchanged: **PRELIMINARY, `OPEN_AFTER_ROW_SURVEY` (G1-a, G1-b, G1-c), no
confirmatory value, not promoted.**

## 16. Hexagonal trace/scalar line — 2026-11-05

Contracts: [`HEX_TRACE_SCALAR_GATE.md`](../theory/HEX_TRACE_SCALAR_GATE.md)
(user «autorizado, adelante») and its child
[`HEX_TRACE_M3_GATE.md`](../theory/HEX_TRACE_M3_GATE.md) (user option «2»;
m=3, two scalar parameters, no continuation to other radii). Both are new
contracts, not edits of the frozen HEX_SUPREMUM gate (Sec. 14). Author of
both contracts and reports: Codex (OpenAI). **No preregistration commit:**
each contract was written before its calculation but entered Git in the
same commit as the result (`HEX_TRACE_M3_GATE.md` and the m=3 report both
in `ad84207`); the m=3 report records the pre-calculation charter SHA256
`e436cdb8…de04b68`, which the committed file still matches. This is a
departure from the gate cycle and limits the preregistration claim to that
hash.

Not promoted, unchanged status (one reviewing house each):
- S19 alternative scalar trace proof
  ([report](../reports/2026-11-05--hex-trace-s19.md)): DeepSeek
  `deepseek-v4-pro` PASS; PRELIMINARY. The promoted S19 result (Sec. 14,
  matrix certificate) is unchanged.
- Scalar method beyond S19
  ([report](../reports/2026-11-05--hex-trace-scalar-method.md)):
  `OPEN_AFTER_SCALAR_ANALYSIS`; its Sec. 3 general aligned-m residual form
  `f = f_m^0 + Delta*h` reviewed by Claude Opus 5.5 only (PASS);
  PRELIMINARY for general m.

m=3 execution: [report](../reports/2026-11-05--hex-trace-m3.md), verifier
`scripts/verify_hex_trace_m3.py` (5/5, exit 0, SHA256 `88a20b3d…6669998f`;
rerun 2026-11-05 at `6aefa91`, 5/5), stdout
`reports/2026-11-05--hex-trace-m3-verifier.txt`. On the aligned radius-three
lattice ball (37 points of `Lambda/3`, exact hull the radius-one regular
hexagon), D6 averaging plus double divisibility on the three mirrors and
Newton support reduce every real scalar candidate to
`f_3^0 + Delta*(alpha + beta*S1)`; four exact point restrictions on the
slice `p = 2q` with positive rational weights give `0 <= -7362262528/3381753375`.
Outcome `SCALAR_INFEASIBLE_M3`. Trace bridge (report Sec. 4, R1 repair):
`Re Tr U~/2` of a saturating walk would be such a candidate, using the
facet-normal rigidity of HEX_CEILING Sec. 3 Step 1.

Reviews: Claude Opus 5.5
([round 1](../debates/2026-11-05--hex-trace-m3-review-opus/),
PASS blocks 1–5, REPAIR_REQUIRED block 6 (R1, documentary);
[re-review](../debates/2026-11-05--hex-trace-m3-review-opus-r1/), R1
RESOLVED, PASS); Grok `grok-4.7`
([sealed](../debates/2026-11-05--hex-trace-m3-review-grok/), without earlier
verdicts, PASS on all six blocks, no repairs; re-derives the reduction at
m=3 in its block 2). Neither reviewer executed code; the verifier runs are
the author's and this session's.

**Promoted 2026-11-05 (user instruction «sí, haz el paso 1 y enséñamelo
antes del push»):** `SCALAR_INFEASIBLE_M3`, including the two-parameter
reduction at m=3 on which it depends. Walk-level consequence, same scope:
no walk with s=2, scalar node, traceless isotropic linear term, support in
the aligned 37-point hexagon and exact radius-one hull reaches
`c_0 = r_in`; with the ceiling `c_0 <= r_in` this gives `c_0 < r_in` in that
class. Pointwise non-attainment, no uniform separation from `r_in`. Not
covered: the general aligned-m reduction (one house), the universal scalar
obstruction, any m >= 4, non-aligned hexagons (including S25, separate
report and gate), M1 class (stays OPEN, Sec. 14), novelty. Any m >= 4 or
all-m question needs a new charter (not authorized). Previous status:
PRELIMINARY; INDEPENDENT_REVIEW_PASS_TWO_HOUSES; PROMOTION_PENDING.

**All-m charter (2026-11-05):**
[`HEX_TRACE_ALIGNED_ALL_M_GATE.md`](../theory/HEX_TRACE_ALIGNED_ALL_M_GATE.md),
preregistration commit `689fd30` (SHA256 `ca2e1788…c6906`). Draft by Codex
(OpenAI); amended by Claude Opus 5.5 (m=1,2,3 results named with their
class intersection; Markov/Bernstein prior art, `NOVELTY = OPEN`; slice
`p = 2q` as first route, with the caveat that the free-polynomial
relaxation is weaker than the actual problem). Frozen by user approval
(«haz los tres el texto está bien»). Question: are the aligned scalar
conditions incompatible for every m >= 4? Outcomes
`SCALAR_INFEASIBLE_ALL_ALIGNED_M_GE4` / `SCALAR_COMPATIBLE_ALIGNED_M_<m>` /
`OPEN_AFTER_ALIGNED_ALL_M_ANALYSIS`. One analytic session, at most 90
minutes; no radius-by-radius sweep, no floating-point search, no nonlinear
solver; finite checks of selected m are not a certificate. Status: OPEN;
**execution authorized** (user instruction «AÑADELO», 2026-11-05); nothing
computed. Review needs separate authorization to send; promotion is a
separate user decision.

All-m execution (2026-11-05, `1154fad`): [report](../reports/2026-11-05--hex-trace-aligned-all-m.md),
author Claude Code (Claude Opus 5.5); verifier
`scripts/verify_hex_trace_aligned_all_m.py` (20/20 at `1154fad`; 21/21 after
review repair, SHA256 `1c31653c…`).
The slice image of invariant residuals on `p = 2q` is exactly
`{g : deg g <= 2m-4, g'(-1/2) = 0}`; for every m >= 629 an explicit product
of bounded cosine polynomials gives `|f| <= 1` on the whole slice, so no
certificate supported on the vertex-direction lines (the m=3 type) can
prove the all-m statement. Not a compatible candidate (bound off the slice
not examined); 4 <= m <= 628 not decided. Outcome
`OPEN_AFTER_ALIGNED_ALL_M_ANALYSIS`; unresolved step: a two-dimensional
certificate or a globally bounded candidate; no automatic continuation.
Sealed review (2026-11-05): OpenAI `gpt-6-astra`
([report](../debates/2026-11-05--hex-trace-aligned-all-m-review-astra/informe_astra.md)):
mathematics PASS (blocks 1–3), REPAIR_REQUIRED on documentation (verifier
label C2b, D3a partly by construction, timing compliance, general-m
walk-to-scalar bridge, two phrasings); repairs applied, outcome unchanged.
Bounded re-review (2026-11-05): Grok `grok-4.7` (DeepSeek unavailable,
insufficient balance; user chose Grok)
([report](../debates/2026-11-05--hex-trace-aligned-all-m-rereview-grok/informe_grok.md)):
**PASS**, R1–R6 resolved, no new error, no remaining mandatory repair.

**Promoted 2026-11-05 (user instruction «promueve el resultado de todo
m»):** outcome `OPEN_AFTER_ALIGNED_ALL_M_ANALYSIS` with the route closure
it rests on: (i) on `p = 2q` the slice image of D6-invariant residuals
supported in `H_{m-2}` is exactly `{g : deg g <= 2m-4, g'(-1/2) = 0}`;
(ii) for every m >= 629 the explicit product construction (verifier D1–D3)
gives `|f| <= 1` on the whole slice, so no certificate supported on the
vertex-direction lines proves `SCALAR_INFEASIBLE_ALL_ALIGNED_M_GE4`; (iii)
the general-m walk-to-scalar bridge of report Sec. 2 (not used in
Secs. 3–4). Not covered: a compatible candidate (bound off the slice not
examined), any m in 4..628, the all-m incompatibility question (stays
OPEN), non-aligned hexagons, M1 class (OPEN, Sec. 14), novelty
(Markov/Bernstein prior art, `NOVELTY = OPEN`). Budget compliance stays
[UNVERIFIED] (report timing note). Neither reviewer executed code; the
verifier runs (21/21) are the author's. Continuing the all-m question (a
two-dimensional certificate or a globally bounded candidate) needs a new
charter; not authorized. Previous status: PRELIMINARY;
INDEPENDENT_REVIEW_PASS_TWO_HOUSES (OpenAI maths PASS plus repairs, Grok
re-review PASS); PROMOTION_PENDING.

**S25 Astra review attempt:** recorded without verdict (`5512a96`,
`SIN_DICTAMEN_CONSERVADO`; empty `run.out`, no report). Not a completed
review. S25 itself is recorded in Sec. 17.

## 17. PH refutation test on hexagon H25 — chartered 2026-11-04

Recorded late (2026-11-05): this gate was chartered and executed on
2026-11-04 without a CURRENT_STATE entry. It supersedes, for S25 only, the
Sec. 14 sentence «S25 or any other extension needs a new charter (not
authorized)»: that new charter is
[`PH_REFUTATION_HEX_S25_GATE.md`](../theory/PH_REFUTATION_HEX_S25_GATE.md),
preregistration commit `6eb50c1` (user approval «SI»).

Execution (2026-11-04, `7e7bf7d`): [report](../reports/2026-11-04--ph-refutation-hex-s25.md),
author Claude Code (Claude Opus 5.5); verifier
`scripts/verify_ph_refutation_hex_s25_gate.py` (14/14, SHA256
`ddf85386…`), importing the reviewed M1 and hex-ceiling verifiers read-only.
Stage A lemma A1 removes the 18 non-vertex, non-origin points of H25 (and
of its mirror H25′); the surviving support rotates onto the T2 minimal
configuration (Sec. 12). Author verdicts: H25 `PROVED_FOR_S25`; (PH⇒)
`NOT_REFUTED_ON_H25` (never `CONFIRMED`); HX2 `CONFIRMED_FOR_S25`. Scope:
s=2, scalar node, traceless isotropic linear term, exact hull H25 or H25′,
in `W_hex^sym` (hence `W_hex`); pointwise, no uniform gap, no proof of
(PH), hexagonal class OPEN.

Reviews: sealed Astra attempt without verdict (`5512a96`). Local review by
Codex (OpenAI), cross-family, **not blind**, with repo access and prior
context ([record](../debates/2026-11-05--ph-refutation-hex-s25-review-codex-local/revision_local_codex.md)):
PASS, no mathematical repairs; it found that the original verifier does not
check the contract Sec. 2 list of smaller contained hexagons and covered it
with `scripts/verify_hex_s25_review.py` (13/13, SHA256 `010fa7fb…`; not
needed for the exclusion with exact hull H25). Both verifiers rerun in this
session at `5512a96`: 14/14 and 13/13. Status: **PRELIMINARY; one local
non-blind cross-family review; promotion pending (user decision).**

Sealed review (2026-11-05): Grok `grok-4.7` via `revision-ciega`
(`~/herramientas` `ce09890`), base `da49c00`, no earlier verdicts attached
([report](../debates/2026-11-05--ph-refutation-hex-s25-review-grok/informe_grok.md),
`5a87790`): **PASS** on all five blocks, no mandatory repairs; two
clarifications outside the gap chain (the S7/S13/S19 classification is
checked by `verify_hex_s25_review.py`, not by the contract verifier, found
independently of the Codex review; the extreme-layer label checks only
cardinalities, vertex identity covered by `check_T2_minimal`). No code
executed by the reviewer.

**Promoted 2026-11-05 (user instruction «SI» to the proposal to promote
S25):** H25 `PROVED_FOR_S25`, (PH⇒) `NOT_REFUTED_ON_H25` (never
`CONFIRMED`), HX2 `CONFIRMED_FOR_S25`. Scope: s=2, scalar node, traceless
isotropic linear term, `conv F = H25` or H25′, in `W_hex^sym` (hence
`W_hex`); qualitative gap, no uniform separation from `r_in`; no evidence
for (PH) beyond H25; hexagonal class and M1 class OPEN. The verifier runs
are the author's and Codex's, not Grok's. Previous status: PRELIMINARY; one
local non-blind cross-family review; promotion pending.

## Isolated spectator authorization — 2026-11-17

Branch `research/thirring-isolated-spectator`: user «adelante con el siguiente
trabajo» authorizes the bounded analytic gate
`theory/THIRRING_ISOLATED_SPECTATOR_GATE.md`. OPEN at preregistration;
no execution yet. Review, promotion and publication are separate.

**Isolated spectator author execution — 2026-11-17:** preregistration
`a9d5ae1`; report `reports/2026-11-17--thirring-isolated-spectator.md`.
Author verdict REDUCES_TO_EXISTING_RESULTS: support separation, exact
occupation-basis decoupling, initial-tail transfer and the promoted pair
bridge give vanishing operator-norm error and leakage in the fixed geometry.
PRELIMINARY, no independent review, no promotion; no verifier or simulation.
F, coexistence and novelty remain OPEN. Bounded attempt closed.

**Isolated spectator review blocked — 2026-11-17:** candidate committed at
`8d02630`; user authorized one sealed Opus round. Attempt in
`reports/reviews/2026-11-17-thirring-isolated-spectator-opus/`, herramientas
`7d111a158edda04a469b59f0d380cd69d35bbdea`, requested claude-opus-5-5,
FAILED: authentication_failed, expired login cannot renew; provider reports
zero input/output tokens. No review report or scientific verdict. Reauthenticate
with `claude auth login` before retrying. Author result remains PRELIMINARY;
no promotion. Preserve this attempt unchanged.

**Isolated spectator sealed review — 2026-11-17:** after renewed login,
Opus claude-opus-5-5 completed one round on `8d02630` (candidate SHA256
`519acf05033347626c8ca4f7b138b890f323421cf0714123dcf6fd18e7051934`).
Archive `reports/reviews/2026-11-17-thirring-isolated-spectator-opus-retry/`.
REPAIR_REQUIRED, M1 provenance only; all new mathematical claims accepted,
pair bridge explicitly inherited and not reassessed. Author added the
canonical promotion entry at `953d200` and explicit H_pair in report Sec. 5.
M1 addressed by author, no re-review or reviewer PASS claimed. PRELIMINARY,
no promotion; F, coexistence, novelty OPEN. One authorized round completed.

**Isolated spectator corollary promoted — 2026-11-17:** explicit user
«si autorizo» to promotion of this corollary, with the review history retained.
Branch-local on `research/thirring-isolated-spectator`; preregistration
`a9d5ae1`, proof `8d02630`, provenance repair and review archive `ac72922`.
Verdict `REDUCES_TO_EXISTING_RESULTS`, ESTABLISHED in the frozen geometry
and conditional on the already promoted two-packet estimate H_pair.
For chi=pi/2, K=(3,1,-2), centres (L,-L,-50L), delta=mu^(3/2),
L=ceil(mu^(-2)), T=20L, the three-fermion code has
||U_3^T B-C(V(r_co) tensor I)|| <= sqrt(8)(6 epsilon+eta) -> 0,
with epsilon=O(mu^(3/4)) and eta the inherited pair error.
Thus logical compression tends to V(r_co) tensor I and leakage vanishes
uniformly over all logical inputs. In the declared decreasing-position
mode frame the limit is (-P V(r_co)) tensor I.
Evidence: written analytic proof, one sealed cross-family Opus review
(claude-opus-5-5), REPAIR_REQUIRED solely for M1 provenance; author supplied
the permitted documentary repair. No subsequent reviewer PASS or re-review;
no verifier, numerical experiment or new assessment of H_pair.
Not promoted: general factorization F, successive collisions, simultaneous
three-body scattering, universality, interacting QFT or novelty.
F=OPEN; COEXISTENCE=OPEN; NOVELTY=OPEN. Gate closed; no successor execution,
external transmission, push or merge to main authorized by this promotion.
This entry supersedes the earlier PRELIMINARY/no-promotion status only for
this corollary in its frozen scope.

**Two successive collisions draft — 2026-11-17:** user «adelante con el
borrador» authorizes `theory/THIRRING_TWO_SUCCESSIVE_COLLISIONS_DRAFT.md`.
DRAFT / NOT FROZEN / NOT EXECUTED. No complete geometry selected or certified;
first proposed task is bounded design and compatibility with existing pair
bridges, including dispersed input modes in the second window. Drafting only;
no design execution, new calculation, external review or promotion authorized.

**Successive-collision geometry selected — 2026-11-17:** user authorizes
selection only. Draft selected design keeps the isolated-spectator input,
windows [0,20L], [2 floor(27L/2),28L], intervening proposed free gap.
Limiting free-centre sequence: (3,1), then (3,-2); (1,-2) crosses later.
Design status OPEN_MISSING_BOUND: new second-pair bridge, free-gap estimate
and finite-mu second-window admission needed. DRAFT, not frozen or executed.

**Second-window bridge authorized — 2026-11-17:** user «commit, push y
 demostracion del puente con lean». Contract
`theory/THIRRING_3_MINUS2_WINDOW_BRIDGE_GATE.md`, OPEN before execution;
fixed geometry from 215adec. Analytic/formal attempt authorized, with
explicit distinction between conditional Lean helpers and physical bridge.
No review or promotion authorized.

**Delayed bridge Lean attempt — 2026-11-17:** preregistration 92e5fc8;
report `reports/2026-11-17--thirring-delayed-bridge-lean-attempt.md`.
OPEN_MISSING_BOUND: a conditional transfer lemma compiles in Lean, but the
physical (3,-2) scattering comparison and delayed-window tail estimates
remain unproved. No bridge PASS, no two-collision composition, no promotion.
Permanent Lean source, successful axioms output and failed build retained
in `formal/ThirringWindow/`; not the unrelated `formal/alice-layers/`.

**Composition line closed (option B) — 2026-11-17:** documentary balance
`reports/2026-11-17--thirring-composition-balance.md` (Claude, drafting
only, no calculation). User «acepto el criterio, commit y registra B».
Accepted abandonment criterion: a coexistence line is abandoned if, in its
declared architecture, its best possible outcome is already known
conditionally. Met here: under F, A5 makes crossings at chi=pi/2 in this
code and resources matchgates, so completing F can only remove the
condition from a negative. Two-successive-collision draft and delayed
(3,-2) bridge closed at OPEN_MISSING_BOUND (obligations open: bridge,
free gap, finite-mu second-window admission); not abandoned on any frozen
technical criterion. A5 (conditional on F) and the isolated spectator
corollary keep their promoted scope. No Thirring no-go. F=OPEN;
COEXISTENCE=OPEN; NOVELTY=OPEN. Pending user choice: option C (chi not
congruent to pi/2 mod pi, F as premise) or stopping the Thirring
coexistence line. No contract open; nothing further authorized.

**Thirring coexistence line stopped — 2026-11-17:** user «si» to stopping
the line after the option-B closure. Status OPEN; no Thirring no-go;
promoted results keep their frozen scope (A5 conditional on F, flavour,
co-moving, isolated spectator). Correction recorded in Sec. 8 of
`reports/2026-11-17--thirring-composition-balance.md`: any reopening via
option C (chi not congruent to pi/2 mod pi) must first ask whether a
physically well-defined gate exists at one fixed chi (pair bridge
admitted, leakage -> 0) before any universality question; non-matchgate
does not imply universal; abandon on nonvanishing asymptotic leakage or
no admissible pair bridge at that chi. Requires a new contract.
F=OPEN; COEXISTENCE=OPEN; NOVELTY=OPEN. No contract open; nothing
further authorized.

**S4 isotropy (DEP Definition 1) gate frozen — 2026-11-17:** after the
prior-art search in `investigaciones/2026-11-17-c0-causal-body-prior-art/`
(open and targeted Grok runs; originals 1906.04483, 1306.1934, 2601.15885,
1708.00826, 1701.06309 checked in `comprobacion.md`), user «si a ambas
preguntas» (drafting) and «autorizao congelar» (freezing). Contract
`theory/S4_DEP_ISOTROPY_GATE.md`, OPEN / NOT EXECUTED: does the s=4
counterexample family at theta=pi/4 satisfy Definition 1 of 1708.00826,
including homogeneity condition (2), with S_+ the parity +1 BCC
generators, L the Klein group of coordinate half-turns and
U_l = sigma_l ⊗ I, and for which a in (0,1)? Execution, review and
promotion each need separate authorization. NOVELTY = OPEN. Not part of
the Thirring coexistence line (stopped).

**S4 isotropy gate executed — 2026-11-17:** user «autorizo ejecutar».
Preregistration `9188755`; verifier `fdae12c` (run 1: solver
NotImplementedError after C1-C3 PASS, retained), method fix `36fb8fd`,
run 2 exact. [Report](../reports/2026-11-17--s4-dep-isotropy.md). Author
verdict **`DEP_ISOTROPIC_IN_DECLARED_L`** (PRELIMINARY, no independent
review): at theta=pi/4 and every 0<a<1 the s=4 family on the eight BCC
displacements, no on-site term, satisfies Definition 1 of 1708.00826 with
the Klein group of coordinate half-turns, U_l = sigma_l ⊗ I, and
homogeneity condition (2); with c_0 = a/sqrt3 this means the s=2 rigidity
does not persist at s=4 within that isotropy notion. Not claimed: other
theta/L/U, other assumptions of 1306.1934, full cubic isotropy, novelty
(prior-art search incomplete). Review and promotion need separate
authorization. NOVELTY = OPEN.

**S4 isotropy gate reviewed — 2026-11-17:** sealed Astra review
(gpt-6-astra, on `251c163`, archived `ed63258`): REPAIR_REQUIRED limited to
documentation, mathematical verdict PASS for all 0<a<1 (blocks 1-4 PASS,
5 OPEN pending the verifier diff, 6 documentary repair). Repairs R1-R3
(user «si, aplica 1-3»): `929f7f7`, `0ec49f3`, `6331fa5`; verifier bytes
unchanged, erratum recorded. Astra re-review failed on an account usage
limit (attempt archived `f14ea7c`); user «prueba con Grok»: bounded sealed
Grok re-review (grok-4.7) of blocks 5-6 and repairs: PASS on all items, no
new errors. Two reviewing families (OpenAI, xAI), each partial in scope.
Author verdict `DEP_ISOTROPIC_IN_DECLARED_L` unchanged; still PRELIMINARY
until an explicit promotion decision. Note: Sec. 4.1 records «NOVELTY: not
pursued as a candidate (user decision 2026-11-02)»; any promotion or
write-up as a candidate requires revisiting that decision explicitly.
NOVELTY = OPEN.

**S4 isotropy result promoted — 2026-11-17:** user «promociona el
resultado». `DEP_ISOTROPIC_IN_DECLARED_L` (contract `9188755`, report
`reports/2026-11-17--s4-dep-isotropy.md` with repairs `929f7f7`, `0ec49f3`,
`6331fa5`), promoted in its frozen scope only and labelled ESTABLISHED in
that scope: at theta=pi/4 and every 0<a<1 the s=4 family of Sec. 4.1
(eight BCC displacements, no on-site coefficient) satisfies Definition 1
of arXiv:1708.00826v2 with S_+ the parity +1 generators, L the Klein group
of coordinate half-turns, U_l = sigma_l ⊗ I, and homogeneity condition
(2). Reviews: Astra (OpenAI) full sealed review, mathematical verdict PASS,
documentary REPAIR_REQUIRED (`ed63258`); Grok (xAI) bounded sealed
re-review of block 5 and repairs, PASS (`3b5f749`). Not promoted: other
theta, groups, representations or generating sets; other homogeneity
formulations (e.g. 1708.00826 Ref. [23]); other assumptions of 1306.1934;
full cubic isotropy; Lorentz covariance; novelty. Combined with the
already verified slope c_0 = a/sqrt3 and c_strict^iso = 1/sqrt3 (Sec. 4.1),
within this isotropy notion the s=2 rigidity of 1708.00826 does not
extend to s=4 for this family. NOVELTY = OPEN; candidacy status is a
separate user decision (Sec. 4 table, 2026-11-02 entry).

**Novelty candidacy of the s=4 family revised — 2026-11-17:** user
«cambiala», after the reassessment of the 2026-11-02 decision. The family
is now a **candidate with restricted claim, NOVELTY OPEN** (Sec. 4 table):
s=4, isotropic in the sense of 1708.00826, exactly the BCC displacements,
no on-site term, irreducible, continuous c_0 — the s=2 isotropic rigidity
does not extend to s=4. Of the 2026-11-02 reasons, the Arrighi-Facchini
structural antecedent stands and must be cited; the ADMP/JDW objection
does not bear on the restricted claim (those walks lie outside the
isotropic s=2 class, 1708.00826 Fig. 1). Before any write-up: forward-
citation search of 1708.00826, 1306.1934 and AF, the AF regrouping check,
and a human expert. No write-up, external transmission or publication is
authorized by this entry. The 2026-11-02 entry is kept as history.

**S4 vs Arrighi-Facchini regrouping gate frozen — 2026-11-17:** user
«push y redacta el contrato de la reagrupación» (drafting) and «autorizo
que congeles» (freezing). Contract `theory/S4_AF_REGROUPING_GATE.md`, OPEN
/ NOT EXECUTED: is a homogeneous fixed-eps specialization of AF's (3+1)
construction (arXiv:1609.00305) equivalent to the s=4 family at
theta=pi/4 under the declared equivalences (constant unitary conjugation,
global phase, orthogonal relabeling, cell regrouping, time-step
regrouping, constant isometric encoding)? Equivalence would drop the
restricted novelty candidacy. Execution, review and promotion need
separate authorization. NOVELTY = OPEN.

**S4 vs Arrighi-Facchini regrouping gate executed — 2026-11-17:** user
«push y autorizo ejecucion». Preregistration `098cb33`.
[Report](../reports/2026-11-17--s4-af-regrouping.md). Author verdict
**`OPEN_AFTER_REGROUPING_ATTEMPT`** (PRELIMINARY, unreviewed; reading and
short algebra only, no verifier). Step 0: the homogeneous AF class is a
usual QW on the grouped lattice with C^{4s} and ±2 shifts per axis,
composed by operator splitting with re-encoding; three readings left open
by the paper. Step 1: strict-body shape (cube), band count (32 per cell
for s=2) and node structure modulo global phase and time regrouping
(W^4 = -I) do not separate the two; commutant not computed. Neither an
equivalence nor a separating invariant obtained within budget. Candidacy
status unchanged: AF structural antecedent, specialization question OPEN.
A successor needs a new contract. NOVELTY = OPEN.

**S4 as AF walk: explicit-map gate frozen — 2026-11-17:** user «si, push y
redacción» (drafting) and «autorizo que lo congeles» (freezing). Contract
`theory/S4_AF_EXPLICIT_MAP_GATE.md`, OPEN / NOT EXECUTED, successor of the
regrouping gate: fixed reading R1-R3 of AF (shift convention, one parity
sublattice kept, Eq. (16) not imposed at fixed eps), equivalences E1-E8,
ansatz A1-A3 (each family factor F_i as one AF paired step with s=2, coin
W absorbed, A(k)^2 if the time unit differs). Verdicts
AF_EQUIVALENT_VIA_ANSATZ (drops the candidacy) / ANSATZ_OBSTRUCTED (does
not establish non-equivalence) / OPEN_AFTER_EXPLICIT_MAP_ATTEMPT.
Execution needs separate authorization. NOVELTY = OPEN.

**S4 as AF walk: explicit-map gate executed — 2026-11-17:** user «push y
autorizo ejecucion». Preregistration `fcb6f50`; verifier `db25f3d`; four
runs retained (timeout; simplify false negative; timeout; final run
33/33 at `ec7de10`). [Report](../reports/2026-11-17--s4-af-explicit-map.md).
Author verdict **`AF_EQUIVALENT_VIA_ANSATZ`** (PRELIMINARY, unreviewed):
under reading R1-R3 (Eq. (16) not imposed) the s=4 family is exactly a
homogeneous AF (3+1) walk with s=2, trivial coins on two axes and the
family coin W on the third (encodings chosen so each paired step is the
coinless shift F_i). Remark check: with Eq. (16) imposed, the coin
carrying W fails it, so the family lies in AF's architecture, not in AF's
continuum-limit class. The frozen abandonment criterion is met as written;
the candidacy status in Sec. 4 is left unchanged pending an explicit user
decision. NOVELTY = OPEN pending that decision.

**s=4 novelty candidacy closed — 2026-11-17:** user «cierra la candidatura
s=4 y haz push», after the explicit-map execution
(`AF_EQUIVALENT_VIA_ANSATZ`, unreviewed) and the assessment that the
remaining restricted claim has little value as a novelty. The candidacy
is closed (Sec. 4 table); no review of the explicit map, no write-up.
Results kept with their recorded status: S4 counterexample
(COUNTEREXAMPLE_VERIFIED), DEP isotropy (promoted in frozen scope),
regrouping gate (OPEN_AFTER_REGROUPING_ATTEMPT), explicit map
(AF_EQUIVALENT_VIA_ANSATZ, PRELIMINARY). The prior-art search record stays
in `investigaciones/2026-11-17-c0-causal-body-prior-art/`. No contract
open; nothing further authorized. Remaining standing novelty candidate in
the repo: the IR-corona theorem (2026-11-02 entry), untouched here.

**Repository paused — 2026-11-17:** user «deja el repositorio en pausa».
No active line, no open contract, nothing authorized. Status at pause:
Thirring coexistence line stopped (OPEN, no no-go); s=4 novelty candidacy
closed; hexagonal M1 parked (2026-11-14); H1 paused under the L2 stop
record; the IR-corona paper is closed as math-phys with its novelty
candidacy standing (2026-11-02 entry, NOVELTY = OPEN, targeted search
unreviewed). Reopening any line requires, before any computation, what is
already known (with source), the concrete question and the result that
would force abandoning the line, written into a new contract authorized
by the user. Branch-local on `research/thirring-isolated-spectator`;
promotion to `main` is a separate user decision.

**Scalar on-site flat-band contract — 2026-11-19:** user «1», choosing the
option "contrato mínimo, un verificador exacto … y una revisión de otra
familia". `theory/ONSITE_SCALAR_FLAT_BAND_GATE.md`, OPEN / NOT EXECUTED,
frozen by this commit. Question: on `N_3 ∪ {0}` with scalar on-site term
`T_0 = λ I` (forced by Schur for any irreducible `R` of a group fixing the
origin, including T3/O3/O4), does any unitary symbol disperse? Hand
derivation (PRELIMINARY) predicts flat bands, hence no cone with `c_0 > 0`.
Authorized: the contract's Sec. 3 execution (one exact verifier and a
report). The sealed external review needs a separate confirmation of the
reviewer before sending. The repository pause is lifted for this contract
only; everything else stays paused.

**Scalar on-site flat-band gate promoted as counterexample — 2026-12-03:**
user «1» (option "promocionar el resultado en `CURRENT_STATE.md`").
Contract `b2ffcdc`; execution `5a20249`; sealed review GPT-6 Astra
(OpenAI, `revision-ciega astra`, `~/herramientas` `4a4fcca`) recorded at
`700763d`, verdict "refuted as stated"; report
`reports/2026-12-03--onsite-flat-band-review-and-lambda0-counterexample.md`
and certificate `scripts/verify_onsite_flat_band_lambda0_counterexample.py`
(9/9, SHA-256 `fd76dafb…`) at `8d1db48`. Promoted outcome:
**`COUNTEREXAMPLE_VERIFIED` in the declared class, ESTABLISHED**. The s=2
symbol `U(k) = exp(-ik_xσ_x/sqrt3) exp(-ik_yσ_y/sqrt3) exp(-ik_zσ_z/sqrt3)`
has support exactly `N_3`, `T_0 = 0` (λ = 0, admitted by contract Sec. 1),
eight nonzero `T_h`, is unitary and has non-constant spectrum (`U(0) = I`,
outside the predicted `{±i}`). The 2026-11-19 author verdict
`PROVED_UNDER_FROZEN_CONTRACT` is withdrawn; by the contract's abandonment
clause no partial version is kept. The counterexample was proposed by the
reviewer and checked by hand and by the certificate; the certificate itself
is not independently reviewed. Not promoted: the reviewer's repaired scope
(`T_0 = αI`, `α ≠ 0` ⇒ flat bands), which needs a new user-authorized
contract; any T3/O3/O4 statement with an on-site term (the λ = 0 part is
the predecessor's `EMPTY_CLASS`, `5424771`; the λ ≠ 0 part was not frozen
on its own), which stays OPEN; `c_0 = 1/sqrt3` for the counterexample
beyond the certified first-order term. `NOVELTY = OPEN`. The repository
pause lifted for this contract ends with this entry; everything else stays
paused. Branch-local on `research/thirring-isolated-spectator`.

**Nonzero scalar on-site flat-band contract — 2026-12-03:** user «1»
(option "congelarlo con un commit de prerregistro"), after «redacta el
contrato nuevo con α ≠ 0». `theory/ONSITE_NONZERO_SCALAR_FLAT_BAND_GATE.md`,
OPEN / NOT EXECUTED, frozen by this commit. New gate, not an amendment of
`b2ffcdc` (promoted `COUNTEREXAMPLE_VERIFIED` at λ = 0, `a80a4f5`).
Question: on a support in `N_3 ∪ {0}` with `T_0 = αI`, `α ≠ 0`, and some
`T_h ≠ 0`, any finite `s`, does every unitary symbol have flat bands
(hence no cone with `c_0 > 0`)? Hand derivation PRELIMINARY; corollary for
T3/O3/O4 with on-site term and all eight displacements active, conditional
on the predecessor's `EMPTY_CLASS` (`5424771`). Not authorized: execution
of Sec. 3, the external review and the choice of reviewer. The repository
pause stays in force otherwise. Branch-local on
`research/thirring-isolated-spectator`.

**Nonzero scalar on-site flat-band gate promoted — 2026-12-03:** user
«promocionar». Contract `3944083`; execution `5996966`
(`reports/2026-12-03--onsite-nonzero-scalar-flat-band.md`, certificate
`scripts/verify_onsite_nonzero_scalar_flat_band.py`, 14/14, SHA-256
`da78c9c0…`); sealed review Grok (xAI, grok-4.7, `revision-ciega grok`,
`~/herramientas` `4a4fcca`) recorded at `561a5dd`, verdict "se sostiene",
no repair. Promoted outcome: **`PROVED_UNDER_FROZEN_CONTRACT`,
ESTABLISHED in the declared class**: in d=3, for a support contained in
`N_3 ∪ {0}`, any finite `s`, every unitary symbol with `T_0 = αI`,
`α = ρe^{iφ} ≠ 0`, and some `T_h ≠ 0` has `0 < ρ < 1` and
`spec U(k) ⊂ e^{iφ}{ρ ± i sqrt(1-ρ^2)}` for every `k`: flat bands, zero
group velocity, no isotropic cone with `c_0 > 0`. **Corollary, ESTABLISHED
conditionally** on Schur for a unitary irreducible `R` and on the
predecessor's `EMPTY_CLASS` (`5424771`, cited, not recertified): T3/O3/O4
with an on-site term and all eight displacements active have no symbol
with a cone of `c_0 > 0`. Reviewer independence: the scope was proposed by
GPT-6 Astra (`700763d`), reviewed by Grok; one reviewing family for the
execution. Not promoted: existence of any symbol in the class (the
Sec. 2(e) witness was checked by hand by author and reviewer, not
certified); the reviewer's added remark that the Fourier support of `U^n`
does not grow with `n`; `α = 0` outside T3/O3/O4 with full activity
(refuted in general, `a80a4f5`); with some `T_h = 0` the `α = 0` branch of
T3/O3/O4, which stays OPEN; non-scalar `T_0`, other supports, d ≠ 3,
interactions. `NOVELTY = OPEN`. The repository pause stays in force
otherwise. Branch-local on `research/thirring-isolated-spectator`.

**Thirring flavour collision at fixed non-matchgate candidate coupling —
2026-12-09:** user «autorizado» to the final adjustments and freezing one
instance. `theory/THIRRING_GENERIC_CHI_FLAVOUR_GATE.md`, OPEN /
NOT EXECUTED, frozen by this commit. At z = (3−4i)/5, G1 asks whether the
declared two-packet evolution realizes the candidate flavour operation in
the fixed comparison frames with uniform vanishing leakage. G2 is a
corollary of G1 and the position-register identification. A proved
obstruction can close the declared candidate. Missing bounds leave it OPEN.
Execution, verifier implementation, external transmission, review and
promotion require separate authorization. Proposed reviewer: Grok, one
sealed round. F, COEXISTENCE and NOVELTY remain OPEN. The repository pause
remains in force otherwise. Branch-local on
`research/thirring-isolated-spectator`.

**Fixed-coupling Thirring flavour collision executed — 2026-12-09:** user
«autorizo T2». Preregistration `632301f`; analytic transfer and verifier
recorded before the first run at `d3ed146`. Run 1, 35/37, retained. Two
nonzero checks corrected to use exact witnesses at `9c1d602`, without
changing the gate criteria. Run 2, 37/37 PASS. [Report and run
records](../reports/2026-12-09--thirring-generic-chi-flavour-t1.md).
Author verdicts PRELIMINARY: `FLAVOUR_GATE_AT_CHI_ESTABLISHED`,
`NON_MATCHGATE_CROSSING`, `A5_OBSTRUCTION_LIFTED_AT_CHI` at z = (3−4i)/5
in the declared geometry. The operator-norm packet comparison is analytic.
Independent review and promotion remain pending separate authorization.
F, COEXISTENCE and NOVELTY remain OPEN. Execution closed. Branch-local
on `research/thirring-isolated-spectator`.

**Fixed-coupling Thirring flavour collision reviewed — 2026-12-10:** user
«pues pasaloo a Astra». Sealed GPT-6 Astra review, one round, recorded at
`35237b5` (the contract proposed Grok; the user chose Astra). Reviewer
verdicts: G1 repair needed in the written proof, conclusion kept; G2
holds. Repairs R1–R3 applied by the author, each checked first: R1
mixed-sector spectral phase (sum, not difference, of the two omegas;
margin (sqrt(2)+sqrt(5)−1)mu); R2 erratum to the contract's transcription
of the source formula, contract bytes unchanged; R3 run-1 to run-2 diff
confined to two nonzero witnesses. [Report, Sec. 6](../reports/2026-12-09--thirring-generic-chi-flavour-t1.md).
Accepted scope: this single collision, O(mu^(1/2)) in operator norm, not
an allowable matchgate; `A5_OBSTRUCTION_LIFTED_AT_CHI` means only that
A5's matchgate identification fails here. Repairs not re-reviewed.
Status: PRELIMINARY; INDEPENDENT_REVIEW_REPAIR_APPLIED; PROMOTION_PENDING
(user decision). F, COEXISTENCE and NOVELTY remain OPEN. Branch-local on
`research/thirring-isolated-spectator`.

**Fixed-coupling Thirring flavour gate promoted — 2026-12-10:** user «1»,
choosing promotion among the two pending decisions. Contract `632301f`;
execution `d3ed146`/`9c1d602`/`5bde9a8` (report
`reports/2026-12-09--thirring-generic-chi-flavour-t1.md`, verifier
`scripts/verify_thirring_generic_chi_flavour.py`, 37/37, SHA-256
`80c776c0…`); sealed review GPT-6 Astra (`gpt-6-astra`, `revision-ciega
astra`, `~/herramientas` `4a4fcca`) at `35237b5`; repairs R1–R3 at
`33d2c36`. Promoted outcomes, **ESTABLISHED for the declared instance
only** (z = (3−4i)/5, the flavour-packet contract's two packets, code,
times and frames, μ → 0):
G1 `FLAVOUR_GATE_AT_CHI_ESTABLISHED`, ‖K_μ − V‖, ‖E_μ‖ = O(μ^(1/2)) in
operator norm, uniform over the code, with no residual global phase;
G2 `NON_MATCHGATE_CROSSING`, det A(−PV) = 1 ≠ det B(−PV); line
`A5_OBSTRUCTION_LIFTED_AT_CHI`, meaning only that A5's identification of
each crossing with an allowable matchgate fails at this instance.
Caveats: the bridge, tail, spectral-margin, phase-fixing and T3 steps are
written arguments, checked by one reviewing family; repairs R1–R2 were
checked by the author and not re-reviewed. Not promoted: hardness of
classical simulation, composition, universality, other χ, codes or
packets, finite-μ corrections. F, COEXISTENCE and NOVELTY remain OPEN.
No push or merge to main authorized by this entry. The repository pause
remains in force otherwise. Branch-local on
`research/thirring-isolated-spectator`.

**Thirring bound-state speed gate frozen — 2026-12-10:** user «b» (draft)
and «autorizo congelacion». `theory/THIRRING_BOUND_STATE_SPEED_GATE.md`,
OPEN / NOT EXECUTED, frozen by this commit. Motivation: the naturalness
problem of `astro-ph/0505267v2` (p. 11, Sec. 3.4), recorded in
`investigaciones/2026-12-10-jacobson-liv-observational/comprobacion.md`
(`eee364a`). The one-particle dispersion is interaction-independent
(1711.03920 Eq. (2)), so the only candidate second species is the bound
band. S1 asks for the uniform scaling limit
ω_b(μQ)/μ → sqrt(2 + Q²) at χ = π/2, beyond the PRELIMINARY P²
coefficient c_b² − c_f² = −μ²/3 + O(μ⁴) of the 2026-11-09 two-particle IR
report. S2 asks for the low-energy composite, the limit of c_b² and the
O(μ²) split at z = (3−4i)/5. A proved O(1) split or non-relativistic limit
is `COUNTEREXAMPLE_VERIFIED`. Execution, verifier, external transmission,
review and promotion require separate authorization. F, COEXISTENCE and
NOVELTY remain OPEN. The repository pause remains in force otherwise.
Branch-local on `research/thirring-isolated-spectator`.
