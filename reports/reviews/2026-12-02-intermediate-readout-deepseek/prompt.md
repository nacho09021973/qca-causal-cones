# Blind external review — transfer of the scalar contrast to the exact walk (intermediate readout)

Objective: independent review, by a model family that took no part in the proof or its
internal audits, of the transfer of scalar results A and B to the exact walk under the
contract frozen at e2d903b. Branch research/dispersive-horizon-channels, reference commit
6da6f0a. Expected output: separate verdicts PASS / REPAIR / OPEN / FAIL for A and for B.
Maximum two rounds; round 1 closes when the report is delivered. Documents 1, 2, 4, 5 and 8
are copies with previous verdicts removed (see REDACCION.md); the rest are sent as committed.
Only the text between the two lines `---` is sent.

---
# Independent mathematical review — transfer of a scalar contrast to an exact unitary walk

You are reviewing a claimed proof. You have no tools. Use only the attached documents.
Do not assume any claim is correct because it is stated; no prior verdict is given to you.

## Question
For the exact unitary walk U_L = L₋W² (Document 8, §§2, 4–5) with coin profile
t_L(x) = 3/8 + tanh(x/L)/16, and the frozen protocol of Document 1, is it proved that
  (A) liminf_{L→∞} p_ex(L, L^{1/3}, f_*) > 0 for the fixed witness f_* of Document 1, and
  (B) p_ex(L, L^{1/2}, f) → 0 for EACH fixed admissible profile f (f independent of L),
both with detector I_L = [√L, 2√L] (closed, integer sites, both spin components) and the
single time m_L = ⌊(L/3) log L⌋?

Document 2 is the proof under review. Documents 3–7 are inputs it relies on. Documents
9–12 are a finite-size numerical experiment.

Document list:
1. Frozen contract of the intermediate readout.
2. Proof under review.
3. Scalar contract.
4. Scalar execution report.
5. One-step defect expansion of the exact walk.
6. Contract of the one-step expansion.
7. Sampling and detector-defect note.
8. Definition of the exact walk (in Spanish).
9. Contract of the finite-size experiment.
10. Finite-size report.
11. Finite-size data (CSV).
12. Finite-size script (Python).

## Obligations (address each, separately for A and B where relevant)
1. Reconstruct the exact microscopic update from Document 8, including the sites at which
   each coin angle is evaluated in the inhomogeneous walk, and check that Documents 2 and 5
   use the same update.
2. Derive from the walk, not from the documents, the infrared velocity v(t) and the cubic
   coefficient γ(t) of the outgoing low-k branch, and hence κ (horizon gradient) and
   γ_h = γ(3/8). The documents claim v(t) = 8t − 3, κ = 1/2 and γ_h = 35/32. Confirm or refute.
3. Verify the first polarization correction u₋ α F'_j of Document 2 §2 (eigenvector ratio,
   cancellation of the F'' and F''' defect terms).
4. Verify the second correction u₋ H_j built from the mean-subtracted primitive with
   M = L^{5/6} (Document 2 §3), including the bounds on a_s, H_s, its derivatives, its time
   increments, and the leftover source −u₋ v₋ a_j ρ_M.
5. Check the control of the initial mismatch between the corrected trajectory and the
   frozen physical preparation.
6. Check that the accumulated defect Σ_{j<m_L} ‖r_j‖ is o(1) at ℓ = L^{1/3} and,
   separately, at ℓ = L^{1/2}. List every term with its one-step and summed bound.
   Identify any term whose sum does not vanish.
7. Check the passage from the norm estimate (discrete Duhamel + unitarity) to the
   detector probability at m_L.
8. Check that the scalar quantities to which p_ex is compared are the ones defined and
   proved in Documents 3–4 (same window, same time, same normalization).

Scope notes:
- For B keep the quantifier "each fixed admissible profile". Do not replace it by a check
  on f_* alone, and do not require uniformity over L-dependent profiles; the contract does
  not claim it. Constants may depend on f.
- An error o(1) suffices. You need not reproduce any rate.
- The scalar results of Documents 3–4 may be used as inputs, but flag any place where the
  transfer uses a scalar property those documents do not state, and any scalar step you
  find incorrect.

## Finite-size evidence
Document 10 reports, for L ∈ {16, 24, 32, 40, 48, 64, 80, 96, 128}, a NEGATIVE contrast
ΔP = P(ℓ = L^{1/3}) − P(ℓ = L^{1/2}) at all nine sizes, never reaching 0.05.
State whether these data
 (a) contradict any explicit inequality of the proof at those sizes,
 (b) are compatible with an asymptotic convergence not yet visible, or
 (c) reveal a mismatch between the implementation (Documents 11–12) and the frozen protocol
     (rule, coin sites, preparation, polarization, window, time).
A quantitative explanation of the transition size is not required to judge the
asymptotic theorem.

## Verdicts — give one for A and one for B
- PASS: the dynamical transfer is proved.
- REPAIR: a localized gap with a concrete repair you can state.
- OPEN: an indispensable step is not proved and no local repair is evident.
- FAIL: an error invalidates the proof as presented.
An error in the proof is not a counterexample to the statement; say which one you found.

## Output
1. Reconstruction of the update and the derivation of v, κ, γ_h.
2. One section per obligation 3–8, with explicit estimates and the location
   (document, section, line or displayed formula) of each objection.
3. Finite-size assessment (a)/(b)/(c).
4. Verdict for A, verdict for B, and the single most important open obligation, if any.
---
