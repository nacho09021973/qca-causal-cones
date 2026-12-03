# Bounded re-review by Grok of the cubic readout repairs R1–R2

User authorization: «que lo haga Grok» (2026-12-03), after the Codex review
(4477987, REPAIR_REQUIRED on bd9d64f) and the author's repairs (579c4e6).
Objective: an independent family (xAI) checks whether repairs R1 (sign in the
defect decomposition) and R2 (off-horizon cubic coefficient) are correct and
complete, and whether the corrected transfer argument supports P0 and P2.
Expected result: a verdict PASS / REPAIR_REQUIRED / FAIL on the repairs and a
verdict on P0 and P2. Maximum rounds: 1. Closes when the report is delivered;
anything left open is recorded as OPEN. The expected sign is not stated in the
brief: the reviewer derives it.
Only the text between the two lines `---` is sent.

---
# Independent mathematical review — repairs to a transfer proof (single round)

You have no tools. Use only the attached documents. Keep the written answer
under 4,000 words; if you run short, give the verdicts first.

## Documents
1. theory/DISPERSIVE_HORIZON_CUBIC_READOUT_GATE.md — frozen contract.
2. reports/2026-12-03--dispersive-horizon-cubic-readout-transfer.md — the
   candidate proof, already repaired (repairs listed at its top).
3. reports/2026-12-03--dispersive-horizon-cubic-readout-codex-review.md — the
   earlier review that asked for the repairs (another model family).
4. reports/2026-12-03--dispersive-horizon-cubic-readout-step0.md — Step 0 report.
5. scripts/verify_dispersive_horizon_cubic_readout_step0.py and
6. its output reports/2026-12-03--dispersive-horizon-cubic-readout-step0.txt.
7. scripts/verify_dispersive_horizon_cubic_readout_step2.py and
8. its output reports/2026-12-03--dispersive-horizon-cubic-readout-step2.txt.
9. reports/2026-12-01--localized-emission-intermediate-readout.md — the
   inherited A/B proof that Document 2 reuses.
10. reports/2026-12-01--localized-emission-dynamic-defect.md — the inherited
    local defect computation.

Documents 2 and 4 were written with Claude; Document 3 with OpenAI Codex.
Treat neither as authority: derive what you check.

## Tasks
1. **Sign, derived from scratch.** From the definitions in Documents 2 and 7
   (convention z^d ↔ g(x−d), the moment M_3 of the kernel of Ĝ_ρ, the defect
   convention r = Φ_{j+1} − V_ρΦ_j, and the target change from Document 10),
   derive the sign of each of the two leading cubic terms in Document 2 §2:
   the one from the first bracket and the one from −U_L(Ĝ_ρ−I)(u₊F). State
   whether they cancel at the horizon. Then say whether the three displays
   in Document 2 §2 as now printed agree with your derivation.
2. **Off-horizon cubic coefficient.** Derive the cubic coefficient of the
   local + sheet of V_ρ at a point where θ_L(x) ≠ θ_h. Say whether Repair 2
   in Document 2 states it correctly, and whether the residual bound in §2–§3
   of Document 2 uses the right quantity.
3. **Completeness of the repairs.** Do the repairs leave any other sign,
   factor or bound in Document 2 wrong? Check in particular the table in §3
   and the endpoint arguments of §4.
4. **One further check of your choice** among: the claim in Document 2 §0 that
   the A/B proof uses the scalar solution only through the bounds (a)–(c); the
   zeroth-order bound on U_L − I; the q = 4 bound on H. Say which one you
   checked and how far you reconstructed it.
5. List any step you accepted without reconstructing it.

## Verdicts
- Repairs R1 and R2: PASS / REPAIR_REQUIRED / FAIL, with reasons.
- P0 and P2 under the frozen contract: supported / not supported / OPEN, with
  the decisive step for each.
---
