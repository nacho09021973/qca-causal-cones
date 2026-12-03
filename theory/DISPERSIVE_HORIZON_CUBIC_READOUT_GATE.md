# Cubic dispersion and the exact intermediate readout

**Frozen contract.** Status OPEN. NOVELTY = OPEN.
Branch research/dispersive-horizon-channels.
Base 2c6a16845713613e6acc7f0205df27de7673b971.
The user authorized freezing (2026-12-03, «congélalo y haz commit del
contrato»). Execution, including Step 0, requires separate
authorization.

## Basis and question

The [intermediate-readout result](../reports/2026-12-01--localized-emission-intermediate-readout.md)
(`6da6f0a`, promoted in `587ad51`) gives positive limiting readout at
width \(L^{1/3}\) and vanishing readout at width \(L^{1/2}\) for the original
walk under the [frozen protocol](DISPERSIVE_HORIZON_INTERMEDIATE_READOUT_GATE.md).
The [state record](../state/CURRENT_STATE.md) documents one reviewing
house (Google Gemini) in two rounds. The second prompt pointed to the
formulas behind the sign objection. Parts of obligations 3–5 and 7 rest
on round one. The finite-size diagnostic gives \(\Delta P<0\) at all nine
tested sizes. The promoted result concerns the asymptotic comparison.

The original A already establishes a positive readout where the
first-order scalar equation gives zero. Ask whether a modified exact
walk with zero horizon cubic coefficient realizes that zero readout
at the original scale. Separately, ask whether two walks with different
positive horizon cubic coefficients have the same limiting readout
after cubic rescaling.

## Candidate rules and preparation

Write \(U_L=L_-W^2\) for the inherited walk with
\(t_L(x)=3/8+\tanh(x/L)/16\). Use its symbol convention
\(e^{+i\Omega_+}\) and its polarization \(u_\pm(x)\). Set
\(Q_h=(u_+(0),u_-(0))\) in the phase convention of the inherited coin
frame. Use a constant frame for every added shift. With the inherited
sign of \(k\), define the Laurent symbols
\[
 S_X=e^{ikX},\qquad S_B=e^{ik(\cos\phi\,X+\sin\phi\,Z)},\qquad
 G_\phi=[[S_X,S_B],S_X^{-1}],\qquad [A,B]=ABA^{-1}B^{-1},
\]
where \(X,Y,Z\) are the standard Pauli matrices. Each exponential is
implemented by the two unit translations with the corresponding
spectral projectors in this symbol convention. Define
\(V_{\rho,L}=U_L Q_h G_{\phi_\rho}Q_h^\dagger\), with the rightmost
operator acting first, \(\phi_\rho=\arcsin((1-\rho)35/128)\) on the
principal branch, and \(\rho\in\{0,1,2\}\). For \(\rho=1\) use \(U_L\)
directly. The proposed horizon coefficients are
\(\gamma_\rho=\rho(35/32)\), subject to Step 0.

**Ordering of \(G_\phi\).** The candidate discussed before this draft
used \(G_\phi=[S_X,[S_X,S_B]]\) in the horizon frame. Both orderings
give \(I-4i\sin\phi\,Zk^3+O(k^4)\) (hand expansion, not yet a
certificate) and differ from order \(k^4\) on. This draft fixes the
ordering above. No argument made for the earlier ordering is
inherited; every obligation below concerns the ordering fixed here.

**Quantifiers.** One spatial dimension, internal dimension 2, no
symmetry group imposed. Each factor \(e^{ikA}\) is a conditional
translation of range 1 and \(G_\phi\) has ten factors, so the range of
\(V_{\rho,L}\) is at most the range of \(U_L\) plus 10. The rule is
translation-variant only through \(t_L\) in \(U_L\); the added factor
is translation-invariant.

**Horizon-only cancellation.** \(G_\phi\) is uniform, whereas the
cubic coefficient of \(U_L\) varies with \(t_L(x)\) (inherited sheet
check: \(715/256\), \(35/32\), \(105/256\) at \(t=5/16,3/8,7/16\)).
Hence for \(\rho=0\) the cubic coefficient is
\(\gamma_{\rm orig}(x)-35/32\): zero at the horizon, \(O(|x|/L)\) near it,
\(435/256\) at \(t=5/16\) and \(-175/256\) at \(t=7/16\), changing sign
across the horizon. The \(\rho=0\) arm is not a walk without cubic
dispersion; it only has zero cubic coefficient at the horizon.

Use the inherited vacuum and normalized lattice sample of
\(f(x/\ell)u_+(x)\), including its Fourier-tail condition. For the
primary comparisons take exactly the fixed witness \(f_*\) of the
inherited contract. Use the same profile and sitewise polarization
in all arms. The observable is the squared norm after restriction to
both spin components at the integer sites of \(I_L=[\sqrt L,2\sqrt L]\).

- **Cancellation.** Compare \(\rho=0,1\) with \(\ell=L^{1/3}\) and
  \(m_L=\lfloor (L/3)\log L\rfloor\) for both.
- **Positive cubic comparison.** Compare \(\rho=1,2\) with
  \(\ell_{\rho,L}=\rho^{1/3}L^{1/3}\) and
  \(m_{\rho,L}=\lfloor(L/\kappa)\log(\sqrt L/\ell_{\rho,L})\rfloor\),
  \(\kappa=1/2\), for sufficiently large integer \(L\). This choice
  holds the final dilated width at \(\sqrt L\) up to time rounding.
  The proposed scalar comparison uses the common cubic ratio
  \(\gamma_\rho L/\ell_{\rho,L}^3\). Derive the scalar limits and
  account for rounding and finite rescaled time before comparing
  exact readouts.

## Ordered obligations

0. **Exact sign and band check.** After authorization, add a permanent
   fail-closed verifier under `scripts/`, with its documented scope
   and exact allowlist entries. At constant \(t=3/8\), construct the
   inherited walk and the added shifts from their exact matrices.
   Derive the analytic sheet from the first-order eigenproblem of
   the symbol at (k=0) and transport its eigenvector to (Q_h).
   Check the phase convention directly against the inherited
   symbol. Extract the phase through degree three from the exact
   characteristic equation with the branch fixed by its derivative.
   Cross-check the cubic change by projecting the cubic matrix
   perturbation onto the first-order eigenspace. Require unchanged
   coefficients through degree two and exact cubic coefficients
   (0,35/32,35/16) in the three arms. Stop if either derivation
   fails to give those values.
1. **Control the rest of the spectrum.** Bound the contribution
   to the two-component detector from outside the shrinking
   momentum region used in the scalar approximation. If using a
   cutoff \(K/\ell\), quantify the error in the ordered limits
   \(L\to\infty\), then \(K\to\infty\). Account for the complementary
   polarization, interband conversion and possible additional
   propagating channels of the modified symbol. A full-lattice
   norm approximation by a trajectory with controlled tails also
   discharges this obligation. Initial Fourier tails alone give
   no bound on dynamically generated tails.
2. **Transfer.** Derive the modified scalar trajectory and its
   correction in the full spatial profile. In particular bound
   \(U_L(Q_hG_{\phi_\rho}Q_h^\dagger-I)(u_- H_j)\), where \(H_j\)
   is the primitive in the inherited corrected-trajectory proof.
   Include the action on the other correction and on the main
   polarized envelope, the variation of the local basis away
   from the horizon, and the changed shift sites. The two sheets
   are degenerate at \(k=0\) (\(\lambda_+(0)=U_{--}(0)\) in the inherited
   proof), with \(O(k)\) splitting. The cubic sheet shift is a valid
   first-order perturbation at the horizon only because
   \(Q_hZQ_h^\dagger\) is diagonal in \((u_+(0),u_-(0))\). Away from the
   horizon its off-diagonal part in \((u_+(x),u_-(x))\) is \(O(|x|/L)\);
   bound the resulting interband term explicitly, both in the defect
   and in the channel obligation. Establish
   \(o(1)\) initial and final lifting errors and a summable global
   defect, or bound the accumulated defect after propagation to
   the detector. Any global bound used for the channel obligation
   must control the full exact walk up to the stated readout.
3. **Review.** Before requesting promotion, obtain an authorized
   independent review from a family other than Google. Give it
   the exact verifier, the branch and phase conventions, the
   modified transfer proof and the dependence on inherited A/B.
   Record the reviewed hashes and the actual scope of review.

## Proposed verdicts and stopping rule

The two predictions under test are:

- **P0 (zero arm).** For \(\rho=0\), \(\ell=L^{1/3}\), \(m_L\) and \(f_*\),
  the scalar equation with zero horizon cubic coefficient (pure
  dilation, support left of \(x=0\)) predicts \(p_{\rm ex}\to0\).
- **P2 (positive comparison).** For \(\rho=1,2\) with
  \(\ell_{\rho,L},m_{\rho,L}\) and \(f_*\), the cubic scalar equation
  predicts the same strictly positive limit in both arms.

Record a separate verdict for each. P0 is **PASS** if
\(p_{\rm ex}(V_{0,L})\to0\) is proved; together with the inherited A
this gives two finite-range rules with the same first-order profile
and different limiting readouts under one protocol. P2 is **PASS** if
both exact probabilities are proved to converge to the same strictly
positive limit. A proved \(\limsup p_{\rm ex}(V_{0,L})>0\) gives
**COUNTEREXAMPLE_VERIFIED** for P0. A proved difference of limiting
readouts for \(\rho=1,2\) gives **COUNTEREXAMPLE_VERIFIED** for P2.
A common zero limit for \(\rho=1,2\) also fails P2 and must be
recorded explicitly if proved.

**Scope of a P2 PASS.** By construction the cubic scalar equation
gives identical predictions in the two arms (same \(\gamma_\rho
L/\ell_{\rho,L}^3\), same final width, same window in units of that
width). A P2 PASS therefore shows only that the cubic scalar
reduction transfers to a second rule. It does not test a universal
law against higher-order changes. That test needs rules the cubic
theory does not decide in advance, for example the same \(\gamma_h\)
with a different \(k^4\) term or a different profile \(\gamma(x)\),
and a new charter.

**Abandoning the line.** Separately from the per-prediction verdicts:
abandon this pair of candidate rules if Step 0 fails. If P0
receives **COUNTEREXAMPLE_VERIFIED**, abandon the added-commutator
construction as a route to the question "does the first-order profile
fail to determine the readout between finite-range rules" in this
protocol; other constructions would need a new charter, and this
outcome says nothing about them. Abandon the
proposed scalar transfer for an arm if an order-one discrepancy with
its scalar detector prediction is proved. If estimates leave a required
comparison undecided, close the first analytic attempt as
**OPEN_AFTER_CUBIC_READOUT_ANALYSIS**, giving the surviving term,
its scale and the missing inequality. A size sweep cannot settle
these limiting verdicts.

The zero-cubic case concerns only the declared width and time.
The first surviving higher-order dispersion and its possible
preparation scale remain open. The positive comparison is restricted
to this pair of rules and the fixed witness.
