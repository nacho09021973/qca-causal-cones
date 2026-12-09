# Thirring flavour gate at one fixed non-matchgate candidate coupling

Drafted 2026-11-27 by Claude Code (Claude Opus 5.5).
Branch `research/thirring-isolated-spectator`.
Revised 2026-12-09 (user «sí, aplica los cambios al borrador»): bridge
provenance corrected (Sec. 1); option-B criterion and known risk recorded
(Sec. 3); uniform G1 estimate with declared frame family (Sec. 5, T1);
verdict thresholds for G1 sharpened (Sec. 6). This note records the draft revision before freezing.

- **Status:** OPEN / NOT EXECUTED. Frozen 2026-12-09 by the user
  («autorizado») after the recommendation to make the final adjustments and
  freeze one instance. Execution, verifier implementation, external
  transmission, review and promotion require separate authorization.
- **Scope of reopening.** This preregistration is branch-local and applies
  to this contract only. The repository pause remains in force otherwise.
- **Budget:** one contract. A balance is mandatory on closure. No further
  contract follows automatically.

## 1. Known (read this session, with source)

- **Coexistence status.** Coexistence is OPEN. The Thirring line is stopped
  by budget and later stopped by user decision, with no no-go
  (`state/CURRENT_STATE.md`:178–180, 4034–4045).
- **Flavour-packet gate at χ = π/2** (promoted in its frozen scope; report
  `reports/2026-11-14--thirring-flavour-packet.md`, Secs. 1–5).
  - In the flavour code, two packets act as μ → 0 by

    V = 1 ⊕ [[α, β], [β, α]] ⊕ 1,  α = (T₊ + T₋)/2,  β = (T₊ − T₋)/2,

    with leakage → 0.
  - AA and BB are exactly invariant, U^T|AA⟩ = B_out|AA⟩ for every μ and T,
    because U(1 − P) = F(1 − P) (Sec. 2).
  - The general-z formulas are written there, with z = e^{−iχ}:
    - T₊ = (a_r + z a_l)/(a_l + z a_r) (Sec. 4);
    - T₋ = (a_r − z a_l)/(z a_r − a_l) (Sec. 4, item 1);
    - T₊ − T₋ = 2a₁a₂(z² − 1)/((a₂ + z a₁)(z a₁ − a₂)) (Sec. 5).
  - The proof and the verdict are stated for χ = π/2 only (Sec. 7).
- **The packet/scattering bridge** (contract 2,
  `reports/2026-11-09--thirring-low-energy-packet.md`, Sec. 4).
  - The exact eigenfunctions, the contact condition T = (c + zb)/(b + zc)
    and the tail and phase-variation estimates are written for general z.
  - χ = π/2 enters explicitly only in Sec. 4(i), in two claims:
    - |T| = 1;
    - the denominator of T, divided by μ, is bounded below.

    It also enters the flavour report, Sec. 4, item 4.
  - The bridge is written, repaired, and **re-reviewed at χ = π/2**:
    Astra (`gpt-6-astra`), sealed, one round, on the repaired text at
    `918f7f4`, archived in `55f2b43`. PASS on all six blocks, all seven
    repairs resolved, no mandatory repair
    (`reports/2026-11-09--thirring-low-energy-packet.md`:30-39). The flavour
    report, Secs. 1 and 4 (lines 16 and 50), still says "not re-reviewed";
    that wording predates `55f2b43` and is superseded.
  - Scope of that review: χ = π/2 only. Its transfer to any other χ is
    unreviewed. Two of its recorded clarifications bear on this contract:
    the g₊ denominator is bounded away from zero only after division by μ;
    and the result is an operator-norm approximation with μ-dependent
    frames, not convergence of E_μ to a fixed operator.
- **A5** (`reports/2026-11-14--thirring-matchgate-a5.md`, promoted under
  premise F).
  - At χ = π/2, the crossing gate −P V(r) on adjacent slots of the position
    register is an allowable matchgate G(A, B): A = −1 and
    B = −[[β, α], [α, β]] (Secs. 3–4).
  - So the circuit is classically simulable with product input, final
    readout and no ancillas (Sec. 1).
  - Sec. 6 records: «For chi not congruent to pi/2 mod pi and r != 1, P V is
    not a matchgate … and nothing here says whether crossings there are
    universal».
- **Certified determinant identity** (A5 contract,
  `theory/THIRRING_MATCHGATE_A5_GATE.md`:27-31, from the co-moving report).
  - det A(PV) = 1 and det B(PV) = 1 − (z² + 1)(r² − 1)/(z²r² − 1).
  - For r ≠ 1 they are equal iff χ ≡ π/2 mod π.
  - Author consistency check, by hand, this session:
    det B(PV) = −T₊T₋ = (z² − r²)/(z²r² − 1), with r = a₁/a₂, agrees.
- **Matchgate definition** (`sources/0804.4050v2.pdf`, p. 2, eq. (1), read
  this session). G(A, B) acts by A on span{|00⟩, |11⟩} and by B on
  span{|01⟩, |10⟩}, with A and B both in SU(2), or both in U(2) with the
  same determinant. With det A ≠ det B the gate is written G̃(A, B).
- **Invariance (author, written).** Allowable matchgates multiply blockwise,
  G(A, B)G(A′, B′) = G(AA′, BB′). Hence det A/det B is multiplicative, and
  it is unchanged by composition with any allowable matchgate, including
  global phases and single-line diagonal phases. So "not a matchgate" in
  the sense det A/det B ≠ 1 cannot be removed by such factors.
- **Source formula** (`sources/1711.03920v1.pdf`, p. 3, Eq. (12) and
  Lemma 1, read this session):
  T_± = [g_±(p + k) + e^{−iχ} g_±(p − k)] / [g_±(p − k) + e^{−iχ} g_±(p + k)].
  For s = +, g₊(q) = −i(sin ω(q) + ν sin q) (p. 1, Eq. (1)), which is purely
  imaginary for real q.
- **Author observation, PRELIMINARY (to be checked by the contract):**
  - With b, c ∈ iℝ, |c + zb| = |b + zc| for every real χ, so |T₊| = 1
    exactly.
  - |a₂ + z a₁|² = a₁² + a₂² + 2a₁a₂ cos χ vanishes only at χ = π (with
    a₁ = a₂).
  - In the (+,−) sector, |z a_r − a_l|² vanishes only at χ = 0 (with
    a_r = a_l).
  - So for χ ∈ (0, π) the two uses of χ = π/2 in the bridge appear to have
    general analogues.

## 2. Question

At the single coupling declared in Sec. 4, in the flavour code with the same
two packets and resources as the flavour-packet contract, as μ → 0:

- **(G1)** Does the collision act on the flavour code by
  V(r, χ) = 1 ⊕ [[α, β], [β, α]] ⊕ 1, with α = (T₊ + T₋)/2 and
  β = (T₊ − T₋)/2 evaluated at the declared centres, and with leakage → 0?
  That is: is it a physically well-defined logical operation?
- **(G2)** Is the position-ordered crossing gate −P V(r, χ) outside the
  allowable matchgate class, in the invariant sense det A/det B ≠ 1?

**What a positive answer means, and only that.** At that χ, in that code,
the A5 simulability argument (matchgates) does not apply to crossings. It
does **not** mean universality. Three known obstacles remain outside this
contract:
- flavour number N_A is conserved (flavour report, Sec. 7);
- in 1D each pair crosses at most once, and all N(N − 1)/2 gate parameters
  r_pq = a(K_p)/a(K_q) are fixed by N velocities;
- premise F is OPEN.

## 3. Abandonment

- **Abandonment at the declared coupling.** Close the physical candidate
  only if a proved obstruction excludes G1, for example if leakage is
  bounded away from zero or a different limiting map is proved in the
  declared frames. A proved failure of a particular estimate closes that
  proof route. If G1 remains undecided, record OPEN_AFTER_BRIDGE_ANALYSIS.
  The abandonment verdict concerns only the declared instance and code.
- **G2 is a corollary.** Given G1 and the position-register identification,
  the determinant identity decides G2 for the declared unequal velocities.
- **Option B.** At χ = π/2, A5 already gives the conditional simulability
  verdict under F. At the coupling declared in Sec. 4 the determinant test is known for the
  candidate, but whether the physical evolution realizes it with vanishing
  leakage remains open. That is the question that warrants this contract.
- **Known risk.** Composition of only two crossings stayed at
  OPEN_MISSING_BOUND even at χ = π/2, where two-packet bridges were already
  promoted (`state/CURRENT_STATE.md`:3996-4029). An isolated gate at this χ
  may meet the same obstacle at composition. This contract does not
  address composition.

## 4. Instance (declared)

- **Rule.** U = F J, ν = √(1 − μ²), as in the flavour-packet contract.
- **Interaction.** z = e^{−iχ} = (3 − 4i)/5, so cos χ = 3/5, sin χ = 4/5 and
  χ ≈ 0.9273.
  - It is rational and on the unit circle, so all algebra is exact.
  - z² = (−7 − 24i)/25 ≠ ±1.
- **Packets, code, carriers, readout frame, T and widths.** Identical to the
  flavour-packet contract. The momentum centres are +μ for the right packet
  and −2μ for the left one (`theory/THIRRING_FLAVOUR_PACKET_GATE.md`:60-62),
  so a_r = √2 + 1 and a_l = √5 − 2 (flavour report, Sec. 4). Q2-A admission
  under U², B_out frame.

## 5. Tasks

- **T1 (bridge transfer, written).** For each step of contract 2, Sec. 4,
  and of the flavour adaptation, Sec. 4, either state that it is
  χ-independent, or give the replacement at the declared z.
  - Mandatory items:
    - |T₊| = |T₋| = 1 for real q;
    - uniform positive lower bounds for the exact scattering denominators
      divided by μ over the packet supports for sufficiently small μ,
      with the corresponding limiting factors identified;
    - the phase-variation bound O(μ^{1/2});
    - the degeneracy margin of the (+,−) sector.
  - Any step that fails is reported, not repaired silently.
  - **Required form of the G1 estimate.** One bound, uniform over all
    normalized logical inputs of the flavour code (not per basis state):

    ‖ K_μ − V(r, χ) ‖ → 0 and ‖ E_μ ‖ → 0 as μ → 0 (operator norm),

    with K_μ = B_out* U^T B_μ, E_μ = (I − B_out B_out*) U^T B_μ and
    B_out = F^T B_μ as defined in `theory/THIRRING_FLAVOUR_PACKET_GATE.md`:
    70-88. The frame family B_μ, B_out(μ) is that contract's, declared here
    before execution. In this fixed family T1 must justify the phase
    normalization relative to the exact AA and BB columns, which are fixed
    by the free comparison. The earlier contract allowed a μ-dependent
    global phase. G1 here requires convergence to V itself.
  - T1 decides G1. T2's pointwise exact checks support the gate formula
    and the bounds; they do not by themselves establish G1.
- **T2 (exact checks).** A new verifier, committed before its run. It
  imports the flavour-packet verifier read-only (SHA256 recorded) if
  possible, or reuses its exact routines. It certifies:
  - the (+,+) and (+,−) exact eigenfunctions at two algebraic momentum
    pairs at z = (3 − 4i)/5;
  - T₊ and T₋ at the declared centres, as exact algebraic numbers, with
    |T_±| = 1;
  - α, β and the unitarity of V;
  - β ≠ 0 (exchange amplitude);
  - rational lower bounds for the two denominators on the supports;
  - det A(−PV) = 1, det B(−PV) = (z² − r²)/(z²r² − 1), and
    det B(−PV) ≠ 1 at the declared r.
- **T3 (register gate).** Apply the A5 position-register derivation
  (sign s = −1, adjacency) to the declared coupling.
  - The sign argument there does not use χ (A5 report, Sec. 3). The task
    is to confirm this, not to re-derive A5.
  - Verdict on G2.

## 6. Verdicts

- **G1:**
  - `FLAVOUR_GATE_AT_CHI_ESTABLISHED`: T1 complete, T2 all PASS, leakage
    → 0;
  - `BRIDGE_NOT_TRANSFERRED`: a proved obstruction excludes G1 at the
    declared coupling in the declared code and frames. State the obstruction.
  - `OPEN_AFTER_BRIDGE_ANALYSIS`: G1 remains undecided, including when a
    required bound is missing or a particular proof route fails.
- **G2** (only if G1 is established):
  - `NON_MATCHGATE_CROSSING`: det A/det B ≠ 1, certified;
  - `MATCHGATE_CROSSING` (excluded by the identity if r ≠ 1; would indicate
    an error).
- **Line, on closure:**
  - `A5_OBSTRUCTION_LIFTED_AT_CHI`: G1 and G2 positive;
  - `CHI_ROUTE_CLOSED`;
  - `OPEN`.

## 7. Not claimed (in any case)

- Universality, encoded universality, composability, or premise F.
- Anything at other χ, codes, packets or resources.
- Finite-μ corrections.
- Any coexistence verdict. Coexistence stays OPEN.
- Novelty: OPEN. Exchange-type gates and conservation obstructions are
  prior art (flavour report, Sec. 7). The two-particle solution is from
  1711.03920.

## 8. Method and admission

- Exact algebra only (SymPy, algebraic numbers, rational bounds). No
  floating point in a certified quantity.
- The verifier is committed before its single recorded run. Failed runs are
  retained.
- Reviewed verifiers are reused read-only, with SHA256 checks. Their bytes
  are not changed.
- The written steps of T1 are listed in the report as not machine-checked.

## 9. Review planned

- One sealed cross-family review after execution. Proposed reviewer: Grok,
  which reviewed the flavour-packet gate. Verify model availability before
  relying on it. External transmission requires separate user authorization.
