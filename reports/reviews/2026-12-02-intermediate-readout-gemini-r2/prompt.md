# Round 2 of the blind Gemini review — sign convention of the cubic coefficient

Round 2 of 2 (closure criteria in ../2026-12-02-intermediate-readout-deepseek/prompt.md).
Objective: settle the single concrete objection of round 1 (verdict A = REPAIR, based on
the sign of γ_h) by asking the reviewer to re-derive it, without stating the expected
answer, and to restate verdicts for A and B. Documents 1–12 are the same bytes as round 1;
Document 13 is the reviewer's own round-1 report (commit 0e1a5f1). This round closes when
the report is delivered; an obligation still open afterwards is recorded as OPEN.
Only the text between the two lines `---` is sent.

---
# Round 2 — independent mathematical review (final round)

Output budget: your whole output, including any internal reasoning, is limited to about
32,000 tokens. Reserve at least 10,000 tokens for the written answer and keep the written
answer under 5,000 words. If you run short, give the verdicts first.

You have no tools. Documents 1–12 are the same documents as in round 1. Document 13 is
your own round-1 report. Use only the attached documents.

## The objection under re-examination
In round 1 you derived, for the outgoing low-k branch of the walk at t = 3/8,
Ω₊(k; 3/8) = v k + β' k³ + O(k⁵) with an explicit value of β', and then stated that
Documents 3 and 5 use the convention Ω₊ = v k − γ k³. On that basis you concluded that the
documents' γ_h has the wrong sign, that a term (35/16) F_j''' remains uncancelled at
ℓ = L^{1/3}, and gave A = REPAIR.

## Tasks
1. Quote verbatim the formulas in Document 3 §3 and in Document 5 (the displayed expansion
   of e^{iΩ₊(k;x)} near the start, and the scalar generator G in the section comparing with
   the scalar step) that fix how γ enters. Do not paraphrase.
2. For Ω = v k + g k³, expand e^{iΩ} to order k³. Compare term by term with the Document 5
   expansion and state which sign convention Document 5 uses. State also the sign with
   which γ enters the scalar evolution e^{inH_loc} of Document 3, given k = i∂_x and the
   Fourier convention stated there.
3. Using your own round-1 value of β', determine whether the walk's cubic coefficient and
   the scalar γ = 35/32 of Documents 3–5 agree or disagree under the conventions found in
   tasks 1–2. Show the comparison explicitly.
4. Conclude whether the term (35/16) F_j''' of your round-1 table exists. If your round-1
   objection was wrong, say so plainly; if it was right, show exactly where Documents 3–5
   contradict your derivation.
5. If the conclusion of task 4 changes anything, restate:
   - your verdict for A and for B (PASS / REPAIR / OPEN / FAIL, defined as in round 1);
   - any other obligation (1–8 of round 1) whose assessment depended on the sign;
   - the finite-size assessment (a)/(b)/(c) of round 1, in particular any argument that
     relied on the sign.
6. Independently of the sign question, name any step of Document 2 that you accepted in
   round 1 without reconstructing it yourself. For each, either reconstruct it now or mark
   it as not independently checked.

## Output
1. Tasks 1–4 with the explicit expansions.
2. Final verdict for A and for B.
3. The list of task 6.
---
