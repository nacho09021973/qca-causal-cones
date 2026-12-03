# Redactions for the blind round

Base commit 6da6f0a. Branch research/dispersive-horizon-channels.
Launcher: revision-ciega deepseek, ~/herramientas at 4a4fcca.
Documents 1, 2, 4, 5 and 8 are sent as the copies in documentos/.
Only previous verdicts, review/audit mentions and one numerical check reported by another model were removed.
No mathematical statement, definition or estimate was changed.
Documents 3, 6, 7, 9, 10, 11 and 12 are sent unchanged from their committed paths.
Exact diffs against the committed originals:

```diff
diff --git a/theory/DISPERSIVE_HORIZON_INTERMEDIATE_READOUT_GATE.md b/reports/reviews/2026-12-02-intermediate-readout-deepseek/documentos/DISPERSIVE_HORIZON_INTERMEDIATE_READOUT_GATE.md
index 57efe8c..2289b45 100644
--- a/theory/DISPERSIVE_HORIZON_INTERMEDIATE_READOUT_GATE.md
+++ b/reports/reviews/2026-12-02-intermediate-readout-deepseek/documentos/DISPERSIVE_HORIZON_INTERMEDIATE_READOUT_GATE.md
@@ -11,3 +11,2 @@ The [scalar contract](DISPERSIVE_HORIZON_LOCALIZED_EMISSION_GATE.md) at
-26d0445, its [corrected report](../reports/2026-12-01--dispersive-horizon-localized-emission-scalar-amendment1.md)
-and [sealed Opus review](../reports/reviews/2026-12-01-localized-emission-scalar-opus/informe_opus.md)
-establish the scalar contrast, including positivity for each fixed nonzero
+26d0445 and its [corrected report](../reports/2026-12-01--dispersive-horizon-localized-emission-scalar-amendment1.md)
+state the scalar contrast, including positivity for each fixed nonzero
@@ -15,2 +14 @@ profile and the separate B′ half-line bound. The [local-defect contract](DISPE
-at aba4388 supplies a [one-step expansion](../reports/2026-12-01--localized-emission-dynamic-defect.md)
-with an [independent PASS](../reports/reviews/2026-12-01-dynamic-defect-opus/informe_opus.md).
+at aba4388 supplies a [one-step expansion](../reports/2026-12-01--localized-emission-dynamic-defect.md).
@@ -47 +45 @@ Fix \(f_*(z)\) proportional to \(\exp[-1/(1-16(z+3/2)^2)]\) on
-The reviewed scalar positivity applies to this witness.
+The scalar positivity claim applies to this witness.
@@ -72 +70 @@ may depend on \(f\).
-   evaluation sites, and \(e^{+i\Omega_+}\). The reviewed uncorrected defect is
+   evaluation sites, and \(e^{+i\Omega_+}\). The uncorrected defect is
@@ -104 +102 @@ multiplier and third-moment identities, \(L>0\), and
-in the reviewed report. **detector_error_of_defect** assumes a linear
+in the scalar report. **detector_error_of_defect** assumes a linear
diff --git a/reports/2026-12-01--localized-emission-intermediate-readout.md b/reports/reviews/2026-12-02-intermediate-readout-deepseek/documentos/2026-12-01--localized-emission-intermediate-readout.md
index 71c56f2..25e9c00 100644
--- a/reports/2026-12-01--localized-emission-intermediate-readout.md
+++ b/reports/reviews/2026-12-02-intermediate-readout-deepseek/documentos/2026-12-01--localized-emission-intermediate-readout.md
@@ -4,2 +4 @@ Preregistration: e2d903b87b24d68e8e9ed742b30fc2fad9626682.
-Author verdict: **PASS for A and B**, preliminary pending independent
-review. NOVELTY = OPEN.
+NOVELTY = OPEN.
@@ -50 +49 @@ also \(\sum_{j<m_L}w_j^{q}=O(L W^q)\).
-The [reviewed local defect](2026-12-01--localized-emission-dynamic-defect.md)
+The [local defect](2026-12-01--localized-emission-dynamic-defect.md)
@@ -69 +68 @@ is \(B_c\). This follows from the real antisymmetric \(k^2\) entry of
-the frozen symbol in the reviewed expansion. The minus-to-minus
+the frozen symbol in the one-step expansion. The minus-to-minus
@@ -175 +174 @@ reconversion or passage to \(I_L\) occurs under the exact walk.
-## 4. Endpoints and the verdict
+## 4. Endpoints and the claims
@@ -202 +201 @@ analytic, rather than a Lean instantiation of that theorem.
-- **A — PASS.** At \(\ell_1\) the exact probability for the frozen
+- **Claim A.** At \(\ell_1\) the exact probability for the frozen
@@ -206 +205 @@ analytic, rather than a Lean instantiation of that theorem.
-- **B — PASS.** At \(\ell_2\) the exact probability in the same
+- **Claim B.** At \(\ell_2\) the exact probability in the same
@@ -210 +209 @@ analytic, rather than a Lean instantiation of that theorem.
-This report decides the frozen intermediate readout at author level.
+This report addresses the frozen intermediate readout.
diff --git a/reports/2026-12-01--dispersive-horizon-localized-emission-scalar-amendment1.md b/reports/reviews/2026-12-02-intermediate-readout-deepseek/documentos/2026-12-01--dispersive-horizon-localized-emission-scalar-amendment1.md
index 03a8dc0..765da28 100644
--- a/reports/2026-12-01--dispersive-horizon-localized-emission-scalar-amendment1.md
+++ b/reports/reviews/2026-12-02-intermediate-readout-deepseek/documentos/2026-12-01--dispersive-horizon-localized-emission-scalar-amendment1.md
@@ -5,2 +5 @@ Execution authorized by «AUTORIZO ejecucion».
-Author verdict: **PASS (A and B); B′ proved**. Evidence: independently
-reviewed, one round. NOVELTY = OPEN.
+NOVELTY = OPEN.
@@ -8,4 +7 @@ reviewed, one round. NOVELTY = OPEN.
-Amendment 1 applies the editorial repairs in the
-[sealed Opus review](reviews/2026-12-01-localized-emission-scalar-opus/informe_opus.md).
-The [reviewed candidate](2026-12-01--dispersive-horizon-localized-emission-scalar.md)
-is preserved. The audit treats κ and γ as frozen parameters.
+This document treats κ and γ as frozen parameters.
diff --git a/reports/2026-12-01--localized-emission-dynamic-defect.md b/reports/reviews/2026-12-02-intermediate-readout-deepseek/documentos/2026-12-01--localized-emission-dynamic-defect.md
index 276726f..1742a55 100644
--- a/reports/2026-12-01--localized-emission-dynamic-defect.md
+++ b/reports/reviews/2026-12-02-intermediate-readout-deepseek/documentos/2026-12-01--localized-emission-dynamic-defect.md
@@ -4 +3,0 @@ Preregistration: aba4388c5cf3dfb905f94ef98d720aba379246f8.
-Author verdict: **PASS for the local expansion**, PRELIMINARY.
diff --git a/reports/2026-11-26--dispersive-horizon-three-step-transfer.md b/reports/reviews/2026-12-02-intermediate-readout-deepseek/documentos/2026-11-26--dispersive-horizon-three-step-transfer.md
index 4a19cdb..7f2e082 100644
--- a/reports/2026-11-26--dispersive-horizon-three-step-transfer.md
+++ b/reports/reviews/2026-12-02-intermediate-readout-deepseek/documentos/2026-11-26--dispersive-horizon-three-step-transfer.md
@@ -198 +198 @@ La afirmación más fuerte \(\lim_{L\to\infty}\mathcal T_L(\omega_*)=1\) es solo
-- Comprobación comunicada por otro modelo: las 144 entradas concuerdan con la regla definida, 54 relaciones de etapa con residuo máximo comunicado \(3\cdot10^{-11}\), determinante y autovalores compatibles con el polinomio hasta los residuos comunicados \(10^{-13}\)–\(10^{-9}\). Es una revisión numérica de convenciones deducidas, **no revisión formal ni certificación intervalar**, y no se atribuye independencia no acreditada.
+- [Suprimido para la revisión ciega: comprobación numérica comunicada por otro modelo.]
```

## Reviewer actually used

DeepSeek failed at the account level (HTTP 402, insufficient balance; `intento-deepseek-402/`).
With user authorization the same input (sha256 d2388ef2…, byte-identical) was sent to
Gemini (`gemini-4-argon`). The first Gemini attempt at thinkingLevel=high spent 32765 of
32768 output tokens on reasoning and returned no text (`intento-gemini-high-max-tokens/`).
The round-1 report `informe_gemini.md` comes from thinkingLevel=medium; the API recorded
no reasoning tokens for it. The folder name keeps the originally planned reviewer.
