import Mathlib.Analysis.Fourier.LpSpace
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds

namespace QcaFormal.LocalizedEmission

open MeasureTheory
open scoped FourierTransform BigOperators

local notation "Wave" => Lp (α := ℝ) ℂ 2 volume

/-- First-order cubic multiplier estimate in the moving coordinate.
The two a.e. identities specify the evolved wave and the third Fourier moment
in the convention of the scalar execution report. -/
theorem cubic_displacement (f u moment : Wave) (s : ℝ)
    (hphase : ∀ᵐ p : ℝ ∂volume,
      (𝓕 u) p = Complex.exp (Complex.I * (↑(s * p ^ 3) : ℂ)) * (𝓕 f) p)
    (hmoment : ∀ᵐ p : ℝ ∂volume, moment p = (↑(p ^ 3) : ℂ) * (𝓕 f) p) :
    ‖u - f‖ ≤ |s| * ‖moment‖ := by
  have hrhs : ‖(|s| : ℝ) • moment‖ = |s| * ‖moment‖ := by
    rw [norm_smul, Real.norm_eq_abs, abs_abs]
  rw [← Lp.norm_fourier_eq (u - f), show 𝓕 (u - f) = 𝓕 u - 𝓕 f from
    (Lp.fourierTransformₗᵢ ℝ ℂ).map_sub u f, ← hrhs]
  apply Lp.norm_le_norm_of_ae_le
  filter_upwards [hphase, hmoment, Lp.coeFn_sub (𝓕 u) (𝓕 f),
    Lp.coeFn_smul (|s|) moment] with p hp hm hsub hsmul
  simp only [Pi.sub_apply] at hsub
  change ((|s| : ℝ) • moment) p = (|s| : ℝ) • moment p at hsmul
  rw [hsub, hsmul, hp, hm, ← sub_one_mul, norm_mul, norm_smul,
    Real.norm_eq_abs, abs_abs, norm_mul, Complex.norm_real]
  have hpBound : ‖Complex.exp (Complex.I * (↑(s * p ^ 3) : ℂ)) - 1‖
      ≤ |s| * ‖p ^ 3‖ := by
    rw [Real.norm_eq_abs (p ^ 3), ← abs_mul s (p ^ 3), ← Real.norm_eq_abs (s * p ^ 3)]
    exact Real.norm_exp_I_mul_ofReal_sub_one_le
  simpa only [mul_assoc] using
    mul_le_mul_of_nonneg_right hpBound (norm_nonneg ((𝓕 f) p))

/-- Mass on a region where the initial wave vanishes, in the moving
coordinate. The restriction is supplied as a contraction. -/
theorem exterior_mass_bound (P : Wave →L[ℂ] Wave) (hP : ∀ v, ‖P v‖ ≤ ‖v‖)
    (f u moment : Wave) (s a : ℝ) (ha : |s| ≤ a) (hf : P f = 0)
    (hphase : ∀ᵐ p : ℝ ∂volume,
      (𝓕 u) p = Complex.exp (Complex.I * (↑(s * p ^ 3) : ℂ)) * (𝓕 f) p)
    (hmoment : ∀ᵐ p : ℝ ∂volume, moment p = (↑(p ^ 3) : ℂ) * (𝓕 f) p) :
    ‖P u‖ ^ 2 ≤ (a * ‖moment‖) ^ 2 := by
  have h : ‖P u‖ ≤ a * ‖moment‖ := calc
    ‖P u‖ = ‖P (u - f)‖ := by rw [map_sub, hf, sub_zero]
    _ ≤ ‖u - f‖ := hP _
    _ ≤ |s| * ‖moment‖ := cubic_displacement f u moment s hphase hmoment
    _ ≤ a * ‖moment‖ := mul_le_mul_of_nonneg_right ha (norm_nonneg _)
  nlinarith [norm_nonneg (P u)]

/-- The order-one B′ bound once the moving-coordinate cubic time is
bounded by (35/48) / sqrt L and the initial wave vanishes on the detector. -/
theorem exterior_mass_scale_half (P : Wave →L[ℂ] Wave) (hP : ∀ v, ‖P v‖ ≤ ‖v‖)
    (f u moment : Wave) (s L : ℝ) (hL : 0 < L)
    (htime : |s| ≤ (35 / 48) / Real.sqrt L) (hf : P f = 0)
    (hphase : ∀ᵐ p : ℝ ∂volume,
      (𝓕 u) p = Complex.exp (Complex.I * (↑(s * p ^ 3) : ℂ)) * (𝓕 f) p)
    (hmoment : ∀ᵐ p : ℝ ∂volume, moment p = (↑(p ^ 3) : ℂ) * (𝓕 f) p) :
    ‖P u‖ ^ 2 ≤ (35 / 48) ^ 2 * ‖moment‖ ^ 2 / L := by
  calc
    ‖P u‖ ^ 2 ≤ ((35 / 48) / Real.sqrt L * ‖moment‖) ^ 2 :=
      exterior_mass_bound P hP f u moment s _ htime hf hphase hmoment
    _ = _ := by
      rw [mul_pow, div_pow, Real.sq_sqrt hL.le, div_mul_eq_mul_div]

section Discrete

variable {H : Type*} [NormedAddCommGroup H] [NormedSpace ℂ H]

/-- At time n the global error is bounded by the initial mismatch and
the accumulated single-step defects. -/
theorem accumulated_defect (U : H →ₗᵢ[ℂ] H) (exactState approx : ℕ → H)
    (step : ∀ n, exactState (n + 1) = U (exactState n)) (n : ℕ) :
    ‖exactState n - approx n‖ ≤ ‖exactState 0 - approx 0‖ +
      ∑ i ∈ Finset.range n, ‖approx (i + 1) - U (approx i)‖ := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ, ← add_assoc, step n]
    calc
      ‖U (exactState n) - approx (n + 1)‖ ≤
          ‖U (exactState n) - U (approx n)‖ + ‖U (approx n) - approx (n + 1)‖ :=
        norm_sub_le_norm_sub_add_norm_sub _ _ _
      _ ≤ _ := by rw [← map_sub, LinearIsometry.norm_map, norm_sub_rev (U (approx n))]; gcongr

/-- A contractive detector turns a state error into an error in measured
mass for states of norm at most one. -/
theorem detector_mass_error (P : H →L[ℂ] H) (hP : ∀ v, ‖P v‖ ≤ ‖v‖)
    (v w : H) (hv : ‖v‖ ≤ 1) (hw : ‖w‖ ≤ 1) :
    |‖P v‖ ^ 2 - ‖P w‖ ^ 2| ≤ 2 * ‖v - w‖ := by
  rw [show ‖P v‖ ^ 2 - ‖P w‖ ^ 2 = (‖P v‖ - ‖P w‖) * (‖P v‖ + ‖P w‖) by ring,
    abs_mul, abs_of_nonneg (by positivity : 0 ≤ ‖P v‖ + ‖P w‖)]
  have hdiff : |‖P v‖ - ‖P w‖| ≤ ‖v - w‖ := calc
    _ ≤ ‖P v - P w‖ := abs_norm_sub_norm_le _ _
    _ = ‖P (v - w)‖ := by rw [map_sub]
    _ ≤ _ := hP _
  have hsum : ‖P v‖ + ‖P w‖ ≤ 2 := by linarith [hP v, hP w]
  calc
    _ ≤ ‖v - w‖ * 2 := mul_le_mul hdiff hsum (by positivity) (norm_nonneg _)
    _ = _ := mul_comm _ _

/-- Conditional bridge from a consistent approximate trajectory to a
finite-time detector comparison on the same state space. -/
theorem detector_error_of_defect (U : H →ₗᵢ[ℂ] H)
    (P : H →L[ℂ] H) (hP : ∀ v, ‖P v‖ ≤ ‖v‖)
    (exactState approx : ℕ → H)
    (step : ∀ n, exactState (n + 1) = U (exactState n)) (n : ℕ)
    (hv : ‖exactState n‖ ≤ 1) (hw : ‖approx n‖ ≤ 1) :
    |‖P (exactState n)‖ ^ 2 - ‖P (approx n)‖ ^ 2| ≤
      2 * (‖exactState 0 - approx 0‖ +
        ∑ i ∈ Finset.range n, ‖approx (i + 1) - U (approx i)‖) :=
  (detector_mass_error P hP _ _ hv hw).trans
    (mul_le_mul_of_nonneg_left (accumulated_defect U exactState approx step n) (by norm_num))

end Discrete

end QcaFormal.LocalizedEmission

#print axioms QcaFormal.LocalizedEmission.exterior_mass_scale_half
#print axioms QcaFormal.LocalizedEmission.detector_error_of_defect
