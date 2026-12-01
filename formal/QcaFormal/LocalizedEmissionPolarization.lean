import Mathlib.Analysis.CStarAlgebra.Matrix
import Mathlib.Analysis.Calculus.Deriv.Prod
import Mathlib.Analysis.Calculus.Taylor
import Mathlib.Analysis.SpecialFunctions.Integrals.Basic
import Mathlib.Algebra.Polynomial.Coeff
import Mathlib.Tactic.LinearCombination
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Inverse
import Mathlib.Analysis.Calculus.IteratedDeriv.Lemmas
import Mathlib.Analysis.SpecialFunctions.ExpDeriv
import Mathlib.Analysis.Complex.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.LinearAlgebra.UnitaryGroup
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Push

namespace QcaFormal.LocalizedEmission

open scoped Matrix

/-- Coin C(θ) from §§2 and 4 of the three-step transfer report.
Index 0 is spin up and index 1 is spin down. -/
noncomputable def dispersiveCoin (θ : ℝ) : Matrix (Fin 2) (Fin 2) ℂ :=
  !![(Real.cos θ : ℂ), -(Real.sin θ : ℂ);
      (Real.sin θ : ℂ), (Real.cos θ : ℂ)]

/-- Bloch phase in the convention of waves e^(-ikx). -/
noncomputable def blochPhase (k : ℝ) : ℂ :=
  Complex.exp (Complex.I * (k : ℂ))

/-- The up component shifts right and the down component shifts left. -/
noncomputable def dispersiveShift (k : ℝ) : Matrix (Fin 2) (Fin 2) ℂ :=
  Matrix.diagonal ![blochPhase k, blochPhase (-k)]

/-- Three-step block W. The rightmost coin acts first. -/
noncomputable def dispersiveBlock (k θ : ℝ) : Matrix (Fin 2) (Fin 2) ℂ :=
  dispersiveShift k * dispersiveCoin θ *
    dispersiveShift k * dispersiveCoin θ *
    dispersiveShift k * dispersiveCoin (-2 * θ)

/-- Exact homogeneous symbol of L₋W² in the transfer report. -/
noncomputable def dispersiveSymbol (k θ : ℝ) : Matrix (Fin 2) (Fin 2) ℂ :=
  blochPhase (-k) • (dispersiveBlock k θ) ^ 2

/-- The symbol acts by the six coin-shift stages with angles
−2θ, θ, θ, −2θ, θ, θ, followed by the global left-shift phase. -/
theorem dispersiveSymbol_ordered (k θ : ℝ) :
    let stage (β : ℝ) := dispersiveShift k * dispersiveCoin β
    dispersiveSymbol k θ = blochPhase (-k) •
      (stage θ * (stage θ * (stage (-2 * θ) *
        (stage θ * (stage θ * stage (-2 * θ)))))) := by
  simp only [dispersiveSymbol, dispersiveBlock, pow_two, mul_assoc]

private theorem star_blochPhase (k : ℝ) : star (blochPhase k) = blochPhase (-k) := by
  rw [blochPhase, Complex.star_def, ← Complex.exp_conj, blochPhase]
  simp [mul_neg, neg_mul]

private theorem blochPhase_mul_neg (k : ℝ) : blochPhase k * blochPhase (-k) = 1 := by
  rw [blochPhase, blochPhase, ← Complex.exp_add, ← mul_add]
  simp

/-- The coin is unitary for every real angle. -/
theorem dispersiveCoin_unitary (θ : ℝ) :
    dispersiveCoin θ ∈ Matrix.unitaryGroup (Fin 2) ℂ := by
  have hreal (x : ℝ) : starRingEnd ℂ (x : ℂ) = (x : ℂ) := Complex.conj_ofReal x
  have hcircle : (Real.cos θ : ℂ) * (Real.cos θ : ℂ) +
      (Real.sin θ : ℂ) * (Real.sin θ : ℂ) = 1 := by
    exact_mod_cast (show Real.cos θ * Real.cos θ + Real.sin θ * Real.sin θ = 1 by
      simpa only [pow_two, add_comm] using Real.sin_sq_add_cos_sq θ)
  rw [Matrix.mem_unitaryGroup_iff]
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [-Complex.ofReal_cos, -Complex.ofReal_sin, dispersiveCoin,
      Matrix.star_eq_conjTranspose, Matrix.mul_apply,
      Fin.sum_univ_two, hreal, hcircle, add_comm] <;> ring

/-- The conditional shift is unitary for real quasi-momentum. -/
theorem dispersiveShift_unitary (k : ℝ) :
    dispersiveShift k ∈ Matrix.unitaryGroup (Fin 2) ℂ := by
  rw [Matrix.mem_unitaryGroup_iff, Matrix.star_eq_conjTranspose, dispersiveShift,
    Matrix.diagonal_conjTranspose, Matrix.diagonal_mul_diagonal']
  rw [← Matrix.diagonal_one]
  congr 1
  funext i
  fin_cases i <;> simp [star_blochPhase, blochPhase_mul_neg, neg_neg, mul_comm]

/-- The exact frozen symbol is unitary, including the global left shift. -/
theorem dispersiveSymbol_unitary (k θ : ℝ) :
    dispersiveSymbol k θ ∈ Matrix.unitaryGroup (Fin 2) ℂ := by
  let G := Matrix.unitaryGroup (Fin 2) ℂ
  have hS := dispersiveShift_unitary k
  have hC := dispersiveCoin_unitary θ
  have hCneg := dispersiveCoin_unitary (-2 * θ)
  have hW : dispersiveBlock k θ ∈ G :=
    G.mul_mem (G.mul_mem (G.mul_mem (G.mul_mem (G.mul_mem hS hC) hS) hC) hS) hCneg
  have hL : Matrix.diagonal (fun _ : Fin 2 => blochPhase (-k)) ∈ G := by
    change _ ∈ Matrix.unitaryGroup (Fin 2) ℂ
    rw [Matrix.mem_unitaryGroup_iff, Matrix.star_eq_conjTranspose,
      Matrix.diagonal_conjTranspose, Matrix.diagonal_mul_diagonal']
    rw [← Matrix.diagonal_one]
    congr 1
    funext i
    simpa [star_blochPhase] using blochPhase_mul_neg (-k)
  rw [dispersiveSymbol, Matrix.smul_eq_diagonal_mul]
  exact G.mul_mem hL (G.pow_mem hW 2)

/-- The coin angles add in the basis fixed by the exact walk. -/
theorem dispersiveCoin_mul (a b : ℝ) :
    dispersiveCoin a * dispersiveCoin b = dispersiveCoin (a + b) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [dispersiveCoin, Matrix.mul_apply, Fin.sum_univ_two, Complex.sin_add,
      Complex.cos_add] <;> ring

/-- The exact frozen symbol at the crossing. -/
theorem dispersiveSymbol_zero (θ : ℝ) : dispersiveSymbol 0 θ = 1 := by
  have hS : dispersiveShift 0 = 1 := by
    rw [dispersiveShift, ← Matrix.diagonal_one]
    congr 1
    funext i
    fin_cases i <;> simp [blochPhase]
  have hC : dispersiveCoin 0 = 1 := by
    ext i j
    fin_cases i <;> fin_cases j <;> simp [dispersiveCoin]
  have hθ : θ + θ + (-2 * θ) = 0 := by ring
  simp only [dispersiveSymbol, dispersiveBlock, hS, one_mul, mul_one,
    dispersiveCoin_mul, hθ, hC, one_pow, neg_zero, blochPhase,
    Complex.ofReal_zero, mul_zero, Complex.exp_zero, one_smul]

/-- A route records the five intermediate spins in left-to-right
matrix-product order. The first and last spins are the matrix indices. -/
abbrev DispersiveRoute := Fin 2 × Fin 2 × Fin 2 × Fin 2 × Fin 2

def shiftDirection (i : Fin 2) : ℝ := if i = 0 then 1 else -1

/-- Signed Bloch frequency, including the final global displacement. -/
def routeFrequency (i : Fin 2) (r : DispersiveRoute) : ℝ :=
  shiftDirection i + shiftDirection r.1 + shiftDirection r.2.1 +
    shiftDirection r.2.2.1 + shiftDirection r.2.2.2.1 +
    shiftDirection r.2.2.2.2 - 1

/-- Product of the six coin entries along a route, an explicit
trigonometric weight in the original spin basis. -/
noncomputable def routeCoinWeight (θ : ℝ) (i j : Fin 2) (r : DispersiveRoute) : ℂ :=
  dispersiveCoin θ i r.1 *
  dispersiveCoin θ r.1 r.2.1 *
  dispersiveCoin (-2 * θ) r.2.1 r.2.2.1 *
  dispersiveCoin θ r.2.2.1 r.2.2.2.1 *
  dispersiveCoin θ r.2.2.2.1 r.2.2.2.2 *
  dispersiveCoin (-2 * θ) r.2.2.2.2 j

private theorem dispersiveStage_apply (k β : ℝ) (i j : Fin 2) :
    (dispersiveShift k * dispersiveCoin β) i j =
      blochPhase (shiftDirection i * k) * dispersiveCoin β i j := by
  rw [dispersiveShift, Matrix.diagonal_mul]
  fin_cases i <;> simp [shiftDirection]

private theorem dispersiveStage_entries (k β : ℝ) :
    dispersiveShift k * dispersiveCoin β =
      fun i j => blochPhase (shiftDirection i * k) * dispersiveCoin β i j := by
  ext i j
  exact dispersiveStage_apply k β i j

private theorem blochPhase_add (x y : ℝ) :
    blochPhase (x + y) = blochPhase x * blochPhase y := by
  simp only [blochPhase, Complex.ofReal_add, mul_add, Complex.exp_add]

/-- Exact finite-frequency representation of each symbol entry. -/
theorem dispersiveSymbol_routes (k θ : ℝ) (i j : Fin 2) :
    dispersiveSymbol k θ i j =
      ∑ r : DispersiveRoute, routeCoinWeight θ i j r *
        blochPhase (routeFrequency i r * k) := by
  rw [dispersiveSymbol_ordered]
  dsimp only
  conv_rhs => simp only [Fintype.sum_prod_type]
  simp only [Matrix.smul_apply, smul_eq_mul]
  simp only [dispersiveStage_entries, Matrix.mul_apply, Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro a ha
  apply Finset.sum_congr rfl
  intro b hb
  apply Finset.sum_congr rfl
  intro c hc
  apply Finset.sum_congr rfl
  intro d hd
  apply Finset.sum_congr rfl
  intro e he
  simp only [routeCoinWeight, routeFrequency, add_mul, sub_eq_add_neg, blochPhase_add]
  ring_nf

private theorem blochPhase_slope (c k : ℝ) :
    HasDerivAt (fun x : ℝ => blochPhase (c * x))
      ((Complex.I * (c : ℂ)) * blochPhase (c * k)) k := by
  have h : HasDerivAt (fun x : ℝ => (Complex.I * (c : ℂ)) * (x : ℂ))
      (Complex.I * (c : ℂ)) k := by
    simpa using ((hasDerivAt_id (x := (k : ℂ))).const_mul (Complex.I * (c : ℂ))).comp_ofReal
  convert h.cexp using 1 <;> simp [blochPhase, mul_assoc, mul_comm, mul_left_comm]

/-- Matrix of exact derivatives, expressed as moments of the original
coin weights. No spectral-branch differentiability is used. -/
noncomputable def dispersiveJet (n : ℕ) (k θ : ℝ) : Matrix (Fin 2) (Fin 2) ℂ :=
  fun i j => ∑ r : DispersiveRoute, routeCoinWeight θ i j r *
    (Complex.I * (routeFrequency i r : ℂ)) ^ n * blochPhase (routeFrequency i r * k)

private theorem dispersiveJet_slope_entry (n : ℕ) (k θ : ℝ) (i j : Fin 2) :
    HasDerivAt (fun x => dispersiveJet n x θ i j) (dispersiveJet (n + 1) k θ i j) k := by
  unfold dispersiveJet
  apply HasDerivAt.fun_sum
  intro r _
  simpa only [pow_succ, mul_assoc] using
    (blochPhase_slope (routeFrequency i r) k).const_mul
      (routeCoinWeight θ i j r * (Complex.I * (routeFrequency i r : ℂ)) ^ n)

/-- Exact derivatives of the certified coin product, entry by entry. -/
theorem dispersiveSymbol_iteratedDeriv (n : ℕ) (k θ : ℝ) (i j : Fin 2) :
    iteratedDeriv n (fun x => dispersiveSymbol x θ i j) k = dispersiveJet n k θ i j := by
  induction n generalizing k with
  | zero =>
    simp [dispersiveJet, dispersiveSymbol_routes]
  | succ n ih =>
    rw [iteratedDeriv_succ, show iteratedDeriv n (fun x => dispersiveSymbol x θ i j) =
      fun x => dispersiveJet n x θ i j from funext ih]
    exact (dispersiveJet_slope_entry n k θ i j).deriv

/-- Explicit derivative entries at zero, including the Bloch sign and
the global shift through the signed route frequency. -/
theorem dispersiveSymbol_iteratedDeriv_zero (n : ℕ) (θ : ℝ) (i j : Fin 2) :
    iteratedDeriv n (fun x => dispersiveSymbol x θ i j) 0 =
      ∑ r : DispersiveRoute, routeCoinWeight θ i j r *
        (Complex.I * (routeFrequency i r : ℂ)) ^ n := by
  simp [dispersiveSymbol_iteratedDeriv, dispersiveJet, blochPhase]

/-- The order-n moment of the trigonometric coin weights. The source
offset x_source - x_target in the spatial route formula is the
negative of routeFrequency. -/
noncomputable def dispersiveRouteMoment (n : ℕ) (θ : ℝ) (i j : Fin 2) : ℂ :=
  ∑ r : DispersiveRoute, routeCoinWeight θ i j r * (routeFrequency i r : ℂ) ^ n

theorem dispersiveSymbol_derivative_moment (n : ℕ) (θ : ℝ) (i j : Fin 2) :
    iteratedDeriv n (fun x => dispersiveSymbol x θ i j) 0 =
      Complex.I ^ n * dispersiveRouteMoment n θ i j := by
  rw [dispersiveSymbol_iteratedDeriv_zero, dispersiveRouteMoment, Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro r _
  rw [mul_pow]
  ring

/-- The first three Taylor coefficients, with the factorials divided
out once. These statements concern the symbol entries and assert no
bound on the Taylor remainder. -/
theorem dispersiveSymbol_cubic_jet (θ : ℝ) (i j : Fin 2) :
    let entry := fun k => dispersiveSymbol k θ i j
    iteratedDeriv 1 entry 0 = Complex.I * dispersiveRouteMoment 1 θ i j ∧
    iteratedDeriv 2 entry 0 / 2 = -dispersiveRouteMoment 2 θ i j / 2 ∧
    iteratedDeriv 3 entry 0 / 6 = -Complex.I * dispersiveRouteMoment 3 θ i j / 6 := by
  dsimp only
  simp only [dispersiveSymbol_derivative_moment, pow_one, Complex.I_sq, pow_succ _ 2]
  simp

/-- The polarizing frame of the dynamic-defect report. Its columns
are C(θ)e₊ and C(θ)e₋, with the common phase fixed to one. -/
noncomputable def dispersiveFrame (θ : ℝ) : Matrix (Fin 2) (Fin 2) ℂ :=
  dispersiveCoin θ

/-- Both normalized spinors and their relative sign, in the original basis. -/
theorem dispersiveFrame_columns (θ : ℝ) :
    (fun i => dispersiveFrame θ i 0) = ![(Real.cos θ : ℂ), (Real.sin θ : ℂ)] ∧
    (fun i => dispersiveFrame θ i 1) = ![-(Real.sin θ : ℂ), (Real.cos θ : ℂ)] := by
  constructor <;> funext i <;> fin_cases i <;> rfl

theorem dispersiveFrame_orthonormal (θ : ℝ) :
    (dispersiveFrame θ)ᴴ * dispersiveFrame θ = 1 := by
  rw [← Matrix.star_eq_conjTranspose]
  exact Matrix.mem_unitaryGroup_iff'.mp (dispersiveCoin_unitary θ)

private theorem dispersiveCoin_zero : dispersiveCoin 0 = 1 := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [dispersiveCoin]

/-- The inverse is the opposite physical rotation, for every real angle. -/
theorem dispersiveFrame_inverse (θ : ℝ) :
    dispersiveFrame (-θ) * dispersiveFrame θ = 1 ∧
    dispersiveFrame θ * dispersiveFrame (-θ) = 1 := by
  simp [dispersiveFrame, dispersiveCoin_mul, dispersiveCoin_zero]

/-- Symbol expressed in the exact frame, with the inverse on the left. -/
noncomputable def polarizedDispersiveSymbol (k θ : ℝ) : Matrix (Fin 2) (Fin 2) ℂ :=
  dispersiveFrame (-θ) * dispersiveSymbol k θ * dispersiveFrame θ

noncomputable def dispersiveGap (θ : ℝ) : ℝ := 2 * (1 + 2 * Real.cos (2 * θ))

theorem dispersiveGap_cos_sq (θ : ℝ) :
    dispersiveGap θ = 8 * Real.cos θ ^ 2 - 2 := by
  unfold dispersiveGap
  rw [Real.cos_two_mul]
  ring

/-- The profile interval [5/16,7/16] gives a strict separation even
though the exact symbol is the identity at k=0. -/
theorem dispersiveGap_physical (t : ℝ) (hl : 5 / 16 ≤ t) (hu : t ≤ 7 / 16) :
    dispersiveGap (Real.arccos (Real.sqrt t)) = 8 * t - 2 ∧
      1 / 2 ≤ dispersiveGap (Real.arccos (Real.sqrt t)) := by
  have ht : 0 ≤ t := by linarith
  have hs : Real.sqrt t ≤ 1 := by
    have hsq := Real.sq_sqrt ht
    nlinarith [Real.sqrt_nonneg t]
  rw [dispersiveGap_cos_sq, Real.cos_arccos (by linarith [Real.sqrt_nonneg t]) hs,
    Real.sq_sqrt ht]
  exact ⟨rfl, by linarith⟩

private abbrev SpinMatrix := Matrix (Fin 2) (Fin 2) ℂ

private def EntrySlope (f : ℝ → SpinMatrix) (A : SpinMatrix) : Prop :=
  ∀ i j, HasDerivAt (fun k => f k i j) (A i j) 0

private theorem entrySlope_const (A : SpinMatrix) : EntrySlope (fun _ => A) 0 :=
  fun i j => hasDerivAt_const 0 (A i j)

private theorem entrySlope_mul {f g : ℝ → SpinMatrix} {A B : SpinMatrix}
    (hf : EntrySlope f A) (hg : EntrySlope g B) :
    EntrySlope (fun k => f k * g k) (A * g 0 + f 0 * B) := by
  intro i j
  simp only [Matrix.mul_apply, Matrix.add_apply, ← Finset.sum_add_distrib]
  apply HasDerivAt.fun_sum
  intro a _
  exact (hf i a).mul (hg a j)

private theorem entrySlope_smul {f : ℝ → SpinMatrix} {A : SpinMatrix}
    {p : ℝ → ℂ} {a : ℂ} (hp : HasDerivAt p a 0) (hf : EntrySlope f A) :
    EntrySlope (fun k => p k • f k) (a • f 0 + p 0 • A) := by
  intro i j
  simp only [Matrix.smul_apply, Matrix.add_apply, smul_eq_mul]
  exact hp.mul (hf i j)

private noncomputable def spinZ : SpinMatrix :=
  Matrix.diagonal ![1, -1]

private theorem dispersiveShift_zero : dispersiveShift 0 = 1 := by
  rw [dispersiveShift, ← Matrix.diagonal_one]
  congr 1
  funext i
  fin_cases i <;> simp [blochPhase]

private theorem dispersiveShift_slope : EntrySlope dispersiveShift (Complex.I • spinZ) := by
  intro i j
  fin_cases i <;> fin_cases j
  · simpa [dispersiveShift, spinZ, blochPhase] using blochPhase_slope 1 0
  · simpa [dispersiveShift, spinZ] using (hasDerivAt_const (0 : ℝ) (0 : ℂ))
  · simpa [dispersiveShift, spinZ] using (hasDerivAt_const (0 : ℝ) (0 : ℂ))
  · simpa [dispersiveShift, spinZ, blochPhase] using blochPhase_slope (-1) 0

private noncomputable def framedBlock (k θ : ℝ) : SpinMatrix :=
  dispersiveFrame (-θ) * dispersiveBlock k θ * dispersiveFrame θ

private theorem framedBlock_word (k θ : ℝ) :
    framedBlock k θ =
      (dispersiveCoin (-θ) * dispersiveShift k * dispersiveCoin θ) *
      dispersiveShift k *
      (dispersiveCoin θ * dispersiveShift k * dispersiveCoin (-θ)) := by
  have h : -2 * θ + θ = -θ := by ring
  simp only [framedBlock, dispersiveFrame, dispersiveBlock, Matrix.mul_assoc,
    dispersiveCoin_mul, h]

private theorem framedBlock_zero (θ : ℝ) : framedBlock 0 θ = 1 := by
  rw [framedBlock_word]
  simp [dispersiveShift_zero, dispersiveCoin_mul, dispersiveCoin_zero]

private theorem framedAxes_sum (θ : ℝ) :
    dispersiveCoin (-θ) * spinZ * dispersiveCoin θ + spinZ +
      dispersiveCoin θ * spinZ * dispersiveCoin (-θ) =
    ((1 + 2 * Real.cos (2 * θ) : ℝ) : ℂ) • spinZ := by
  ext i j
  simp only [dispersiveCoin, spinZ, Matrix.add_apply, Matrix.smul_apply,
    Matrix.mul_apply, Fin.sum_univ_two]
  fin_cases i <;> fin_cases j <;>
    simp [-Complex.ofReal_cos, -Complex.ofReal_sin, Real.cos_two_mul', smul_eq_mul] <;>
    push_cast <;> ring

private theorem framedBlock_slope (θ : ℝ) :
    EntrySlope (fun k => framedBlock k θ)
      ((Complex.I * ((1 + 2 * Real.cos (2 * θ) : ℝ) : ℂ)) • spinZ) := by
  let C₁ := dispersiveCoin (-θ)
  let C₂ := dispersiveCoin θ
  have h₁ : C₁ * C₂ = 1 := (dispersiveFrame_inverse θ).1
  have h₂ : C₂ * C₁ = 1 := (dispersiveFrame_inverse θ).2
  have hleft := entrySlope_mul
    (entrySlope_mul (entrySlope_const C₁) dispersiveShift_slope) (entrySlope_const C₂)
  have hright := entrySlope_mul
    (entrySlope_mul (entrySlope_const C₂) dispersiveShift_slope) (entrySlope_const C₁)
  have hs := entrySlope_mul (entrySlope_mul hleft dispersiveShift_slope) hright
  simp only [dispersiveShift_zero, mul_zero, zero_add, add_zero, one_mul,
    mul_one, h₁, h₂] at hs
  have h := framedAxes_sum θ
  change C₁ * spinZ * C₂ + spinZ + C₂ * spinZ * C₁ =
    ((1 + 2 * Real.cos (2 * θ) : ℝ) : ℂ) • spinZ at h
  simp only [Matrix.mul_smul, Matrix.smul_mul, ← smul_add, h, smul_smul] at hs
  rw [show (fun k => framedBlock k θ) = _ from funext (fun k => framedBlock_word k θ)]
  exact hs

private theorem polarizedDispersiveSymbol_word (k θ : ℝ) :
    polarizedDispersiveSymbol k θ = blochPhase (-k) • (framedBlock k θ * framedBlock k θ) := by
  have h : dispersiveFrame θ * dispersiveFrame (-θ) = 1 :=
    (dispersiveFrame_inverse θ).2
  simp only [polarizedDispersiveSymbol, dispersiveSymbol, pow_two, Matrix.mul_smul,
    Matrix.smul_mul, framedBlock]
  congr 1
  calc
    _ = dispersiveFrame (-θ) * dispersiveBlock k θ *
        (dispersiveFrame θ * dispersiveFrame (-θ)) *
        dispersiveBlock k θ * dispersiveFrame θ := by rw [h, mul_one]; simp only [Matrix.mul_assoc]
    _ = _ := by simp only [Matrix.mul_assoc]

/-- The physical outgoing column is first: its linear velocity is D−1.
The complementary column has velocity −D−1. -/
noncomputable def dispersiveVelocityDiagonal (θ : ℝ) : SpinMatrix :=
  Matrix.diagonal ![((dispersiveGap θ - 1 : ℝ) : ℂ),
    ((-dispersiveGap θ - 1 : ℝ) : ℂ)]

/-- Physical velocities in the order of the certified columns.
Their separation is 2D and is at least one on the profile range. -/
theorem dispersiveVelocityDiagonal_physical (t : ℝ)
    (hl : 5 / 16 ≤ t) (hu : t ≤ 7 / 16) :
    dispersiveVelocityDiagonal (Real.arccos (Real.sqrt t)) =
      Matrix.diagonal ![((8 * t - 3 : ℝ) : ℂ), ((1 - 8 * t : ℝ) : ℂ)] ∧
    1 ≤ (8 * t - 3) - (1 - 8 * t) := by
  obtain ⟨hD, hsep⟩ := dispersiveGap_physical t hl hu
  constructor
  · have hplus : (8 * t - 2) - 1 = 8 * t - 3 := by ring
    have hminus : -(8 * t - 2) - 1 = 1 - 8 * t := by ring
    simp only [dispersiveVelocityDiagonal, hD, hplus, hminus]
  · linarith

theorem polarizedDispersiveSymbol_deriv (θ : ℝ) (i j : Fin 2) :
    HasDerivAt (fun k => polarizedDispersiveSymbol k θ i j)
      ((Complex.I • dispersiveVelocityDiagonal θ) i j) 0 := by
  have hp : HasDerivAt (fun k : ℝ => blochPhase (-k)) (-Complex.I) 0 := by
    simpa [blochPhase] using blochPhase_slope (-1) 0
  have hs := entrySlope_smul hp (entrySlope_mul (framedBlock_slope θ) (framedBlock_slope θ))
  simp only [framedBlock_zero, one_mul, mul_one, neg_zero, blochPhase,
    Complex.ofReal_zero, mul_zero, Complex.exp_zero, one_smul] at hs
  have hmat :
      (-Complex.I) • (1 : SpinMatrix) +
        ((Complex.I * ((1 + 2 * Real.cos (2 * θ) : ℝ) : ℂ)) • spinZ +
         (Complex.I * ((1 + 2 * Real.cos (2 * θ) : ℝ) : ℂ)) • spinZ) =
      Complex.I • dispersiveVelocityDiagonal θ := by
    ext a b
    fin_cases a <;> fin_cases b <;>
      simp [dispersiveVelocityDiagonal, dispersiveGap, spinZ, sub_eq_add_neg] <;> ring
  rw [hmat] at hs
  simpa only [polarizedDispersiveSymbol_word, blochPhase] using hs i j

/-- The coefficient of i k in the original spin basis. -/
noncomputable def dispersiveVelocity (θ : ℝ) : SpinMatrix :=
  fun i j => dispersiveRouteMoment 1 θ i j

/-- The diagonalization is of the previously certified first route
moment, so it selects columns of the velocity matrix at the crossing. -/
theorem dispersiveFrame_diagonalizes_moment (θ : ℝ) :
    dispersiveFrame (-θ) * (dispersiveVelocity θ) *
      dispersiveFrame θ = dispersiveVelocityDiagonal θ := by
  have hU : EntrySlope (fun k => dispersiveSymbol k θ)
      (Complex.I • (dispersiveVelocity θ)) := by
    intro i j
    have hexact : (fun k => dispersiveJet 0 k θ i j) = fun k => dispersiveSymbol k θ i j := by
      funext k
      simp [dispersiveJet, dispersiveSymbol_routes]
    have h := dispersiveJet_slope_entry 0 0 θ i j
    rw [hexact, ← dispersiveSymbol_iteratedDeriv 1 0 θ i j,
      dispersiveSymbol_derivative_moment] at h
    simpa [dispersiveVelocity, Matrix.smul_apply, smul_eq_mul] using h
  have h := entrySlope_mul (entrySlope_mul (entrySlope_const (dispersiveFrame (-θ))) hU)
    (entrySlope_const (dispersiveFrame θ))
  simp only [zero_mul, mul_zero, zero_add, add_zero, Matrix.mul_smul, Matrix.smul_mul] at h
  ext i j
  apply mul_left_cancel₀ Complex.I_ne_zero
  have h₁ := (h i j).deriv
  have h₂ := (polarizedDispersiveSymbol_deriv θ i j).deriv
  change deriv (fun k => polarizedDispersiveSymbol k θ i j) 0 = _ at h₁
  rw [h₂] at h₁
  simpa only [Matrix.smul_apply, smul_eq_mul] using h₁.symm

/-- Each column is an eigenvector of the linear velocity, with the
outgoing eigenvalue at index zero and complementary at index one. -/
theorem dispersiveFrame_velocity_eigenvectors (θ : ℝ) :
    (dispersiveVelocity θ) * dispersiveFrame θ =
      dispersiveFrame θ * dispersiveVelocityDiagonal θ := by
  rw [← dispersiveFrame_diagonalizes_moment]
  simp only [← Matrix.mul_assoc, (dispersiveFrame_inverse θ).2, one_mul]

/-- The angular derivative of the positive column is the orthogonal
negative column. This is the parallel-transport gauge on the physical
profile after reparametrization by the angle. -/
theorem dispersiveFrame_positive_column_deriv (θ : ℝ) (i : Fin 2) :
    HasDerivAt (fun a : ℝ => dispersiveFrame a i 0) (dispersiveFrame θ i 1) θ := by
  fin_cases i
  · simpa [dispersiveFrame, dispersiveCoin] using
      (Complex.hasDerivAt_cos (θ : ℂ)).comp_ofReal
  · simpa [dispersiveFrame, dispersiveCoin] using
      (Complex.hasDerivAt_sin (θ : ℂ)).comp_ofReal

/-- Physical mixing coefficient 8 cos²(θ) sin(2θ). -/
noncomputable def dispersiveMixing (θ : ℝ) : ℝ :=
  8 * Real.cos θ ^ 2 * Real.sin (2 * θ)

theorem dispersiveMixing_double_angle (θ : ℝ) :
    (dispersiveMixing θ : ℂ) =
      2 * (2 * (Real.sin (2 * θ) : ℂ) + (Real.sin (4 * θ) : ℂ)) := by
  have h : 4 * θ = 2 * (2 * θ) := by ring
  exact_mod_cast (show dispersiveMixing θ = 2 * (2 * Real.sin (2 * θ) +
    Real.sin (4 * θ)) from by
      unfold dispersiveMixing
      rw [h, Real.sin_two_mul (2 * θ), Real.cos_two_mul]
      ring)

theorem dispersiveMixing_physical (t : ℝ) (hl : 5 / 16 ≤ t) (hu : t ≤ 7 / 16) :
    let θ := Real.arccos (Real.sqrt t)
    dispersiveMixing θ = 8 * t * Real.sin (2 * θ) := by
  dsimp only
  have hgap := (dispersiveGap_physical t hl hu).1
  rw [dispersiveGap_cos_sq] at hgap
  have hcos : Real.cos (Real.arccos (Real.sqrt t)) ^ 2 = t := by linarith
  rw [dispersiveMixing, hcos]

private noncomputable def evenPhase (k : ℝ) : ℂ :=
  (blochPhase k + blochPhase (-k)) / 2

private noncomputable def oddPhase (k : ℝ) : ℂ :=
  (blochPhase k - blochPhase (-k)) / 2

private theorem dispersiveShift_split (k : ℝ) :
    dispersiveShift k = evenPhase k • (1 : SpinMatrix) + oddPhase k • spinZ := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [dispersiveShift, evenPhase, oddPhase, spinZ] <;> ring

private theorem axis_entries (θ : ℝ) :
    dispersiveCoin (-θ) * spinZ * dispersiveCoin θ =
      !![(Real.cos (2 * θ) : ℂ), -(Real.sin (2 * θ) : ℂ);
         -(Real.sin (2 * θ) : ℂ), -(Real.cos (2 * θ) : ℂ)] := by
  ext i j
  simp only [dispersiveCoin, spinZ, Matrix.mul_apply, Fin.sum_univ_two]
  fin_cases i <;> fin_cases j <;>
    simp [-Complex.ofReal_cos, -Complex.ofReal_sin, Real.cos_two_mul', Real.sin_two_mul] <;>
    push_cast <;> ring

private theorem opposite_axis_entries (θ : ℝ) :
    dispersiveCoin θ * spinZ * dispersiveCoin (-θ) =
      !![(Real.cos (2 * θ) : ℂ), (Real.sin (2 * θ) : ℂ);
         (Real.sin (2 * θ) : ℂ), -(Real.cos (2 * θ) : ℂ)] := by
  simpa only [neg_neg, mul_neg, Real.cos_neg, Real.sin_neg, Complex.ofReal_neg] using
    axis_entries (-θ)

private noncomputable def framedA (k θ : ℝ) : ℂ :=
  let p := evenPhase k
  let q := oddPhase k
  let a := (Real.cos (2 * θ) : ℂ)
  let b := (Real.sin (2 * θ) : ℂ)
  p ^ 3 + p * q ^ 2 * (2 * a + a ^ 2 - b ^ 2)

private noncomputable def framedH (k θ : ℝ) : ℂ :=
  let p := evenPhase k
  let q := oddPhase k
  p ^ 2 * q * (1 + 2 * (Real.cos (2 * θ) : ℂ)) + q ^ 3

private noncomputable def framedJ (k θ : ℝ) : ℂ :=
  -(dispersiveMixing θ : ℂ) / 2 * evenPhase k * oddPhase k ^ 2

/-- Exact, untruncated form of the three-factor block in the certified frame. -/
private theorem framedBlock_entries (k θ : ℝ) :
    framedBlock k θ =
      !![framedA k θ + framedH k θ, -framedJ k θ;
         framedJ k θ, framedA k θ - framedH k θ] := by
  have h₁ : dispersiveCoin (-θ) * dispersiveCoin θ = 1 :=
    (dispersiveFrame_inverse θ).1
  have h₂ : dispersiveCoin θ * dispersiveCoin (-θ) = 1 :=
    (dispersiveFrame_inverse θ).2
  have hmix : (dispersiveMixing θ : ℂ) =
      4 * (1 + (Real.cos (2 * θ) : ℂ)) * (Real.sin (2 * θ) : ℂ) := by
    exact_mod_cast (show dispersiveMixing θ =
      4 * (1 + Real.cos (2 * θ)) * Real.sin (2 * θ) from by
        unfold dispersiveMixing
        rw [Real.cos_two_mul]
        ring)
  have hc : (Complex.cos (2 * (θ : ℂ))) ^ 2 +
      (Complex.sin (2 * (θ : ℂ))) ^ 2 = 1 := by
    rw [add_comm]
    exact Complex.sin_sq_add_cos_sq _
  rw [framedBlock_word, dispersiveShift_split]
  simp only [mul_add, add_mul, Matrix.mul_smul, Matrix.smul_mul, mul_one, one_mul,
    h₁, h₂, axis_entries, opposite_axis_entries]
  ext i j
  simp only [Matrix.mul_apply, Matrix.smul_apply, Matrix.add_apply, Fin.sum_univ_two,
    spinZ, framedA, framedH, framedJ, hmix, smul_eq_mul]
  fin_cases i <;> fin_cases j <;> simp
  · linear_combination oddPhase k ^ 3 * hc
  · ring
  · ring
  · linear_combination -oddPhase k ^ 3 * hc

private theorem polarized_entries_needed (k θ : ℝ) :
    polarizedDispersiveSymbol k θ 1 0 =
      blochPhase (-k) * (2 * framedA k θ * framedJ k θ) ∧
    polarizedDispersiveSymbol k θ 0 1 =
      -(polarizedDispersiveSymbol k θ 1 0) ∧
    polarizedDispersiveSymbol k θ 1 1 =
      blochPhase (-k) * ((framedA k θ - framedH k θ) ^ 2 - framedJ k θ ^ 2) ∧
    polarizedDispersiveSymbol k θ 0 0 =
      blochPhase (-k) * ((framedA k θ + framedH k θ) ^ 2 - framedJ k θ ^ 2) := by
  simp only [polarizedDispersiveSymbol_word, framedBlock_entries, Matrix.smul_apply,
    Matrix.mul_apply, Fin.sum_univ_two, smul_eq_mul]
  simp
  refine ⟨?_, ?_, ?_, ?_⟩ <;> ring_nf <;> simp

/-- Unnormalized derivatives of a scalar entry at k=0. The product
rules below are finite Leibniz identities, without a remainder claim. -/
private structure CubicEntry (f : ℝ → ℂ) (a b c d : ℂ) : Prop where
  smooth : ContDiff ℝ ⊤ f
  value : f 0 = a
  first : iteratedDeriv 1 f 0 = b
  second : iteratedDeriv 2 f 0 = c
  third : iteratedDeriv 3 f 0 = d

private theorem CubicEntry.add {f g : ℝ → ℂ} {a b c d A B C D : ℂ}
    (hf : CubicEntry f a b c d) (hg : CubicEntry g A B C D) :
    CubicEntry (fun k => f k + g k) (a+A) (b+B) (c+C) (d+D) := by
  refine ⟨hf.smooth.add hg.smooth, by rw [hf.value, hg.value], ?_, ?_, ?_⟩
  all_goals
    rw [iteratedDeriv_fun_add (hf.smooth.of_le le_top).contDiffAt (hg.smooth.of_le le_top).contDiffAt]
    first | rw [hf.first, hg.first] | rw [hf.second, hg.second] | rw [hf.third, hg.third]

private theorem CubicEntry.mul {f g : ℝ → ℂ} {a b c d A B C D : ℂ}
    (hf : CubicEntry f a b c d) (hg : CubicEntry g A B C D) :
    CubicEntry (fun k => f k * g k) (a*A) (b*A+a*B)
      (c*A+2*b*B+a*C) (d*A+3*c*B+3*b*C+a*D) := by
  refine ⟨hf.smooth.mul hg.smooth, by rw [hf.value, hg.value], ?_, ?_, ?_⟩
  all_goals
    rw [iteratedDeriv_fun_mul (hf.smooth.of_le le_top).contDiffAt (hg.smooth.of_le le_top).contDiffAt]
    norm_num [Finset.sum_range_succ, hf.value, hg.value, hf.first, hg.first,
      hf.second, hg.second, hf.third, hg.third]
    try ring

private theorem CubicEntry.scale {f : ℝ → ℂ} {a b c d : ℂ}
    (hf : CubicEntry f a b c d) (z : ℂ) :
    CubicEntry (fun k => z * f k) (z*a) (z*b) (z*c) (z*d) := by
  refine ⟨contDiff_const.mul hf.smooth, by rw [hf.value], ?_, ?_, ?_⟩
  all_goals
    rw [iteratedDeriv_const_mul_field]
    first | rw [hf.first] | rw [hf.second] | rw [hf.third]

private theorem phase_deriv_all (n : ℕ) (c k : ℝ) :
    iteratedDeriv n (fun x => blochPhase (c*x)) k =
      (Complex.I * (c : ℂ)) ^ n * blochPhase (c*k) := by
  induction n generalizing k with
  | zero => simp
  | succ n ih =>
    rw [iteratedDeriv_succ, funext ih]
    simpa only [pow_succ, mul_assoc] using
      ((blochPhase_slope c k).const_mul ((Complex.I * (c : ℂ)) ^ n)).deriv

private theorem phase_cubic (c : ℝ) :
    CubicEntry (fun k => blochPhase (c*k)) 1
      (Complex.I * (c : ℂ)) ((Complex.I * (c : ℂ)) ^ 2)
      ((Complex.I * (c : ℂ)) ^ 3) := by
  have hc : ContDiff ℝ ⊤ (fun k : ℝ => (k : ℂ)) := Complex.ofRealCLM.contDiff
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · simpa only [blochPhase, Complex.ofReal_mul] using
      (contDiff_const.mul (contDiff_const.mul hc)).cexp
  · simp [blochPhase]
  all_goals rw [phase_deriv_all]; simp [blochPhase]

private theorem evenPhase_cubic : CubicEntry evenPhase 1 0 (-1) 0 := by
  have h := ((phase_cubic 1).add (phase_cubic (-1))).scale (1 / 2)
  convert h using 1 <;> first | (funext k; simp [evenPhase]; ring) | (simp [pow_succ] <;> ring)

private theorem oddPhase_cubic : CubicEntry oddPhase 0 Complex.I 0 (-Complex.I) := by
  have h := ((phase_cubic 1).add ((phase_cubic (-1)).scale (-1))).scale (1 / 2)
  convert h using 1 <;> first | (funext k; simp [oddPhase]; ring) | (simp [pow_succ] <;> ring)

private noncomputable def axisSum (θ : ℝ) : ℂ :=
  1 + 2 * (Real.cos (2 * θ) : ℂ)

private theorem axisSum_gap (θ : ℝ) :
    2 * axisSum θ = (dispersiveGap θ : ℂ) := by
  simp [axisSum, dispersiveGap]

private theorem framedA_cubic (θ : ℝ) :
    CubicEntry (fun k => framedA k θ) 1 0 (-(axisSum θ)^2) 0 := by
  let p := evenPhase_cubic
  let q := oddPhase_cubic
  let a := (Real.cos (2 * θ) : ℂ)
  let b := (Real.sin (2 * θ) : ℂ)
  have hc : a ^ 2 + b ^ 2 = 1 := by
    dsimp [a, b]
    exact_mod_cast (show Real.cos (2 * θ) ^ 2 + Real.sin (2 * θ) ^ 2 = 1 by
      rw [add_comm]; exact Real.sin_sq_add_cos_sq _)
  have h := ((p.mul p).mul p).add
    (((p.mul (q.mul q)).scale (2*a+a^2-b^2)))
  convert h using 1
  · funext k
    unfold framedA
    dsimp [a, b]
    ring
  all_goals simp [pow_succ]
  have hi : 2 * Complex.I * Complex.I = -2 := by
    rw [mul_assoc, ← pow_two, Complex.I_sq]
    norm_num
  rw [hi]
  unfold axisSum
  linear_combination -2 * hc

private theorem framedH_cubic (θ : ℝ) :
    CubicEntry (fun k => framedH k θ) 0 (Complex.I * axisSum θ) 0
      (-Complex.I * (7 * axisSum θ + 6)) := by
  let p := evenPhase_cubic
  let q := oddPhase_cubic
  have h := (((p.mul p).mul q).scale (axisSum θ)).add ((q.mul q).mul q)
  convert h using 1
  · funext k
    unfold framedH axisSum
    ring
  all_goals simp <;> ring_nf <;> simp <;> ring_nf

private theorem framedJ_cubic (θ : ℝ) :
    CubicEntry (fun k => framedJ k θ) 0 0 (dispersiveMixing θ : ℂ) 0 := by
  let q := oddPhase_cubic
  have h := (evenPhase_cubic.mul (q.mul q)).scale (-(dispersiveMixing θ : ℂ) / 2)
  convert h using 1
  · funext k
    unfold framedJ
    ring
  all_goals simp <;> ring_nf <;> simp [Complex.I_sq]

private theorem negPhase_cubic : CubicEntry (fun k => blochPhase (-k))
    1 (-Complex.I) (-1) Complex.I := by
  convert phase_cubic (-1) using 1 <;> simp [pow_succ _ 2, Complex.I_sq]

private theorem polarized_lower_mixing_jet (θ : ℝ) :
    CubicEntry (fun k => polarizedDispersiveSymbol k θ 1 0)
      0 0 (2 * (dispersiveMixing θ : ℂ)) (-6 * Complex.I * (dispersiveMixing θ : ℂ)) := by
  have h := negPhase_cubic.mul (((framedA_cubic θ).mul (framedJ_cubic θ)).scale 2)
  convert h using 1
  · funext k
    rw [(polarized_entries_needed k θ).1]
    ring
  all_goals simp <;> ring

private theorem polarized_upper_mixing_jet (θ : ℝ) :
    CubicEntry (fun k => polarizedDispersiveSymbol k θ 0 1)
      0 0 (-2 * (dispersiveMixing θ : ℂ)) (6 * Complex.I * (dispersiveMixing θ : ℂ)) := by
  have h := (polarized_lower_mixing_jet θ).scale (-1)
  convert h using 1
  · funext k
    rw [(polarized_entries_needed k θ).2.1]
    ring
  all_goals ring

private theorem polarized_diag_jets (θ : ℝ) :
    let g := axisSum θ
    CubicEntry (fun k => polarizedDispersiveSymbol k θ 0 0)
      1 (Complex.I * (2*g-1)) (-(2*g-1)^2)
      (Complex.I * (1+12*g^2-(20*g+12+6*g^3))) ∧
    CubicEntry (fun k => polarizedDispersiveSymbol k θ 1 1)
      1 (Complex.I * (-2*g-1)) (-(-2*g-1)^2)
      (Complex.I * (1+12*g^2+(20*g+12+6*g^3))) := by
  dsimp only
  let A := framedA_cubic θ
  let H := framedH_cubic θ
  let J := framedJ_cubic θ
  have hPlus := A.add H
  have hMinus := A.add (H.scale (-1))
  have hsPlus := negPhase_cubic.mul ((hPlus.mul hPlus).add ((J.mul J).scale (-1)))
  have hsMinus := negPhase_cubic.mul ((hMinus.mul hMinus).add ((J.mul J).scale (-1)))
  constructor
  · convert hsPlus using 1
    · funext k
      rw [(polarized_entries_needed k θ).2.2.2]
      ring
    all_goals simp <;> ring_nf <;> simp [Complex.I_sq] <;> ring
  · convert hsMinus using 1
    · funext k
      rw [(polarized_entries_needed k θ).2.2.1]
      ring
    all_goals simp <;> ring_nf <;> simp [Complex.I_sq] <;> ring

/-- The frame is independent of k, so the polarized derivatives are
exactly the conjugates of the previously certified route derivatives. -/
theorem polarizedSymbol_iteratedDeriv_from_routes (n : ℕ) (k θ : ℝ) (i j : Fin 2) :
    iteratedDeriv n (fun x => polarizedDispersiveSymbol x θ i j) k =
      (dispersiveFrame (-θ) * dispersiveJet n k θ * dispersiveFrame θ) i j := by
  have smoothEntry (a b : Fin 2) :
      ContDiff ℝ (n : WithTop ℕ∞) (fun x => dispersiveSymbol x θ a b) := by
    simp only [dispersiveSymbol_routes]
    exact ContDiff.sum fun r _ =>
      contDiff_const.mul ((phase_cubic (routeFrequency a r)).smooth.of_le le_top)
  simp only [polarizedDispersiveSymbol, Matrix.mul_apply]
  rw [iteratedDeriv_fun_sum (fun a _ =>
    ((ContDiff.sum fun b (_ : b ∈ Finset.univ) =>
      contDiff_const.mul (smoothEntry b a)).mul contDiff_const).contDiffAt)]
  apply Finset.sum_congr rfl
  intro a _
  rw [iteratedDeriv_mul_const_field,
    iteratedDeriv_fun_sum (fun b _ => (contDiff_const.mul (smoothEntry b a)).contDiffAt)]
  congr 1
  apply Finset.sum_congr rfl
  intro b _
  rw [iteratedDeriv_const_mul_field, dispersiveSymbol_iteratedDeriv]

/-- The order-two and order-three coefficients used by the lower
spectral equation, obtained from the exact rotated word. -/
theorem polarized_mixing_coefficients (θ : ℝ) :
    iteratedDeriv 2 (fun k => polarizedDispersiveSymbol k θ 1 0) 0 / 2 =
      (dispersiveMixing θ : ℂ) ∧
    iteratedDeriv 3 (fun k => polarizedDispersiveSymbol k θ 1 0) 0 / 6 =
      -Complex.I * (dispersiveMixing θ : ℂ) ∧
    iteratedDeriv 2 (fun k => polarizedDispersiveSymbol k θ 1 1) 0 / 2 =
      (-((- (dispersiveGap θ : ℂ) - 1) ^ 2)) / 2 := by
  rw [(polarized_lower_mixing_jet θ).second, (polarized_lower_mixing_jet θ).third,
    (polarized_diag_jets θ).2.second, ← axisSum_gap]
  constructor
  · ring
  constructor <;> ring

/-- Polynomial formed from the actual entry derivatives of the exact
symbol. The remainder is not part of this finite-order construction. -/
noncomputable def polarizedSymbolJetPolynomial (θ : ℝ) (i j : Fin 2) : Polynomial ℂ :=
  let f := fun k => polarizedDispersiveSymbol k θ i j
  Polynomial.C (f 0) + Polynomial.C (iteratedDeriv 1 f 0) * Polynomial.X +
    Polynomial.C (iteratedDeriv 2 f 0 / 2) * Polynomial.X ^ 2 +
    Polynomial.C (iteratedDeriv 3 f 0 / 6) * Polynomial.X ^ 3

private noncomputable def outgoingFormalPhase (θ : ℝ) (l₂ l₃ : ℂ) : Polynomial ℂ :=
  1 + Polynomial.C (Complex.I * ((dispersiveGap θ : ℂ) - 1)) * Polynomial.X +
    Polynomial.C l₂ * Polynomial.X ^ 2 + Polynomial.C l₃ * Polynomial.X ^ 3

private noncomputable def outgoingFormalLower (c₁ c₂ : ℂ) : Polynomial ℂ :=
  Polynomial.C c₁ * Polynomial.X + Polynomial.C c₂ * Polynomial.X ^ 2

/-- The residual of U·(1,c₁X+c₂X²)ᵀ − λ·(1,c₁X+c₂X²)ᵀ. A possible
order-three spinor coefficient cancels at order three since U(0)=I
and λ(0)=1, so it is unnecessary in this finite comparison. -/
noncomputable def outgoingFormalResidual (θ : ℝ) (l₂ l₃ c₁ c₂ : ℂ)
    (i : Fin 2) : Polynomial ℂ :=
  let lower := outgoingFormalLower c₁ c₂
  let phase := outgoingFormalPhase θ l₂ l₃
  polarizedSymbolJetPolynomial θ i 0 + polarizedSymbolJetPolynomial θ i 1 * lower -
    phase * (if i = 0 then 1 else lower)

private theorem outgoing_lower_residual_coeffs (θ : ℝ) (l₂ l₃ c₁ c₂ : ℂ) :
    let r := outgoingFormalResidual θ l₂ l₃ c₁ c₂ 1
    let d := (dispersiveGap θ : ℂ)
    let b := (dispersiveMixing θ : ℂ)
    r.coeff 0 = 0 ∧ r.coeff 1 = 0 ∧
    r.coeff 2 = b - (2 * Complex.I * d) * c₁ ∧
    r.coeff 3 = -Complex.I * b - (2 * Complex.I * d) * c₂ +
      ((-(-d-1)^2) / 2 - l₂) * c₁ := by
  have hd := (polarized_diag_jets θ).2
  have hm := polarized_lower_mixing_jet θ
  dsimp only
  simp only [outgoingFormalResidual, outgoingFormalLower, outgoingFormalPhase,
    polarizedSymbolJetPolynomial, Fin.isValue, show (1 : Fin 2) ≠ 0 by decide,
    if_false, hm.value, hm.first, hm.second, hm.third, hd.value, hd.first, hd.second,
    ← axisSum_gap]
  refine ⟨?_, ?_, ?_, ?_⟩ <;>
    norm_num [Polynomial.coeff_mul, Finset.Nat.sum_antidiagonal_succ,
      Polynomial.coeff_C_mul_X_pow, Polynomial.coeff_C_mul_X, Polynomial.coeff_X]
  all_goals ring

private theorem outgoing_upper_residual_coeffs (θ : ℝ) (l₂ l₃ c₁ c₂ : ℂ) :
    let r := outgoingFormalResidual θ l₂ l₃ c₁ c₂ 0
    let d := (dispersiveGap θ : ℂ)
    r.coeff 0 = 0 ∧ r.coeff 1 = 0 ∧
    r.coeff 2 = (-(d-1)^2) / 2 - l₂ ∧
    r.coeff 3 = iteratedDeriv 3 (fun k => polarizedDispersiveSymbol k θ 0 0) 0 / 6 -
      (dispersiveMixing θ : ℂ) * c₁ - l₃ := by
  have hd := (polarized_diag_jets θ).1
  have hm := polarized_upper_mixing_jet θ
  dsimp only
  simp only [outgoingFormalResidual, outgoingFormalLower, outgoingFormalPhase,
    polarizedSymbolJetPolynomial, Fin.isValue,
    hm.value, hm.first, hm.second, hm.third, hd.value, hd.first, hd.second,
    ← axisSum_gap]
  refine ⟨?_, ?_, ?_, ?_⟩ <;>
    norm_num [Polynomial.coeff_mul, Finset.Nat.sum_antidiagonal_succ,
      Polynomial.coeff_C_mul_X_pow, Polynomial.coeff_C_mul_X, Polynomial.coeff_X]
  all_goals ring

/-- The formal spectral condition demands vanishing residual coefficients
in both spin components through cubic order. No coefficient equations are
assumed in its definition. -/
def OutgoingFormalEigenpair (θ : ℝ) (l₂ l₃ c₁ c₂ : ℂ) : Prop :=
  ∀ (i : Fin 2) (n : Fin 4), (outgoingFormalResidual θ l₂ l₃ c₁ c₂ i).coeff n.val = 0

/-- Equivalence between the spectral coefficient comparison and the
equations for the outgoing correction and its formal eigenvalue. -/
theorem outgoingFormalEigenpair_iff (θ : ℝ) (l₂ l₃ c₁ c₂ : ℂ) :
    OutgoingFormalEigenpair θ l₂ l₃ c₁ c₂ ↔
    let d := (dispersiveGap θ : ℂ)
    let b := (dispersiveMixing θ : ℂ)
    l₂ = (-(d-1)^2) / 2 ∧
    l₃ = iteratedDeriv 3 (fun k => polarizedDispersiveSymbol k θ 0 0) 0 / 6 - b*c₁ ∧
    (2*Complex.I*d)*c₁ = b ∧
    (2*Complex.I*d)*c₂ + 2*d*c₁ = -Complex.I*b := by
  dsimp only
  obtain ⟨hu₀, hu₁, hu₂, hu₃⟩ := outgoing_upper_residual_coeffs θ l₂ l₃ c₁ c₂
  obtain ⟨hl₀, hl₁, hl₂, hl₃⟩ := outgoing_lower_residual_coeffs θ l₂ l₃ c₁ c₂
  constructor
  · intro h
    have hu2 := h 0 2
    have hu3 := h 0 3
    have hl2 := h 1 2
    have hl3 := h 1 3
    change (outgoingFormalResidual θ l₂ l₃ c₁ c₂ 0).coeff 2 = 0 at hu2
    change (outgoingFormalResidual θ l₂ l₃ c₁ c₂ 0).coeff 3 = 0 at hu3
    change (outgoingFormalResidual θ l₂ l₃ c₁ c₂ 1).coeff 2 = 0 at hl2
    change (outgoingFormalResidual θ l₂ l₃ c₁ c₂ 1).coeff 3 = 0 at hl3
    rw [hu₂, sub_eq_zero] at hu2
    rw [hu₃, sub_eq_zero] at hu3
    rw [hl₂, sub_eq_zero] at hl2
    rw [hl₃, ← hu2] at hl3
    exact ⟨hu2.symm, hu3.symm, hl2.symm, by linear_combination -hl3⟩
  · rintro ⟨h₂, h₃, hlin, hquad⟩ i n
    fin_cases i <;> fin_cases n
    · exact hu₀
    · exact hu₁
    · change (outgoingFormalResidual θ l₂ l₃ c₁ c₂ 0).coeff 2 = 0
      rw [hu₂, h₂, sub_self]
    · change (outgoingFormalResidual θ l₂ l₃ c₁ c₂ 0).coeff 3 = 0
      rw [hu₃, h₃, sub_self]
    · exact hl₀
    · exact hl₁
    · change (outgoingFormalResidual θ l₂ l₃ c₁ c₂ 1).coeff 2 = 0
      rw [hl₂, hlin, sub_self]
    · change (outgoingFormalResidual θ l₂ l₃ c₁ c₂ 1).coeff 3 = 0
      rw [hl₃, h₂]
      linear_combination -hquad

/-- Coefficients of the derivative correction obtained from the two
velocities d - 1 and -d - 1 in the local polarization frame. -/
theorem frozen_polarization_coefficients (d b : ℝ) (hd : d ≠ 0) :
    let a := b / (2 * d)
    b * a = b ^ 2 / (2 * d) ∧
    ((-d - 1) - (d - 1)) * a = -b ∧
    (((d - 1) ^ 2 - (-d - 1) ^ 2) / 2) * a = -b := by
  dsimp only
  constructor
  · ring
  constructor <;> field_simp [hd] <;> ring

/-- Matching the quadratic and cubic coefficients in the lower row of
the frozen eigenvector equation determines its first coefficient and
forces its second coefficient to vanish. The two premises are the
coefficient equations obtained from the symbol expansion in the
analytic report. -/
theorem frozen_eigenvector_coefficients (d b : ℝ) (hd : d ≠ 0) (c₁ c₂ : ℂ)
    (h₂ : (2 * Complex.I * (d : ℂ)) * c₁ = (b : ℂ))
    (h₃ : (2 * Complex.I * (d : ℂ)) * c₂ + 2 * (d : ℂ) * c₁ =
      -Complex.I * (b : ℂ)) :
    c₁ = -Complex.I * ((b / (2 * d) : ℝ) : ℂ) ∧ c₂ = 0 := by
  have hdC : (d : ℂ) ≠ 0 := by exact_mod_cast hd
  have hgap : 2 * Complex.I * (d : ℂ) ≠ 0 := by
    exact mul_ne_zero (mul_ne_zero (by norm_num) Complex.I_ne_zero) hdC
  have halpha : (2 * (d : ℂ)) * ((b / (2 * d) : ℝ) : ℂ) = (b : ℂ) := by
    push_cast
    field_simp [hdC]
  have hc : c₁ = -Complex.I * ((b / (2 * d) : ℝ) : ℂ) := by
    apply mul_left_cancel₀ hgap
    rw [h₂]
    calc
      (b : ℂ) = -(Complex.I ^ 2) * (b : ℂ) := by simp [Complex.I_sq]
      _ = -(Complex.I ^ 2) * (2 * (d : ℂ) * ((b / (2 * d) : ℝ) : ℂ)) := by rw [halpha]
      _ = _ := by ring
  refine ⟨hc, ?_⟩
  have hlinear : 2 * (d : ℂ) * c₁ = -Complex.I * (b : ℂ) := by
    calc
      _ = -Complex.I * ((2 * (d : ℂ)) * ((b / (2 * d) : ℝ) : ℂ)) := by rw [hc]; ring
      _ = _ := by rw [halpha]
  rw [hlinear, add_eq_right] at h₃
  exact (mul_eq_zero.mp h₃).resolve_left hgap

/-- The non-summable frozen part of the one-step defect cancels
pointwise after the first derivative correction. The inputs f₂ and f₃
stand for the sampled envelope derivatives, which may be complex. -/
theorem frozen_polarization_defect_cancels (d b : ℝ) (hd : d ≠ 0)
    (f₂ f₃ : ℂ) :
    let a := b / (2 * d)
    let v := d - 1
    let vm := -d - 1
    ((b ^ 2 / (2 * d) : ℝ) : ℂ) * f₃ - (↑(b * a) : ℂ) * f₃ = 0 ∧
    (b : ℂ) * f₂ + (b : ℂ) * f₃ +
      (↑((vm - v) * a) : ℂ) * f₂ +
      (((v ^ 2 - vm ^ 2) / 2 * a : ℝ) : ℂ) * f₃ = 0 := by
  dsimp only
  obtain ⟨hplus, hquad, hcubic⟩ := frozen_polarization_coefficients d b hd
  rw [hplus, hquad, hcubic]
  push_cast
  constructor <;> ring

/-- The prior algebraic theorem now receives its two equations from
the exact-symbol spectral comparison. -/
theorem firstCorrection_of_formalEigenpair (θ : ℝ) (hd : dispersiveGap θ ≠ 0)
    (l₂ l₃ c₁ c₂ : ℂ) (h : OutgoingFormalEigenpair θ l₂ l₃ c₁ c₂) :
    c₁ = -Complex.I * ((dispersiveMixing θ / (2 * dispersiveGap θ) : ℝ) : ℂ) ∧ c₂ = 0 := by
  obtain ⟨_, _, h₂, h₃⟩ := (outgoingFormalEigenpair_iff θ l₂ l₃ c₁ c₂).mp h
  exact frozen_eigenvector_coefficients _ _ hd c₁ c₂ h₂ h₃

/-- Existence of the normalized outgoing polynomial eigenpair through
cubic order. The exact-symbol comparison determines both eigenvalue
coefficients as well as the correction. -/
theorem firstCorrection_from_exact_symbol (θ : ℝ) (hd : dispersiveGap θ ≠ 0) :
    ∃ l₂ l₃ : ℂ, OutgoingFormalEigenpair θ l₂ l₃
      (-Complex.I * ((dispersiveMixing θ / (2 * dispersiveGap θ) : ℝ) : ℂ)) 0 := by
  let d := (dispersiveGap θ : ℂ)
  let b := (dispersiveMixing θ : ℂ)
  let a := ((dispersiveMixing θ / (2 * dispersiveGap θ) : ℝ) : ℂ)
  have hdC : d ≠ 0 := by dsimp [d]; exact_mod_cast hd
  have ha : 2*d*a = b := by
    dsimp [a, b, d] at *
    push_cast
    field_simp [hdC]
  refine ⟨-(d-1)^2/2,
    iteratedDeriv 3 (fun k => polarizedDispersiveSymbol k θ 0 0) 0 / 6 - b*(-Complex.I*a),
    (outgoingFormalEigenpair_iff θ _ _ _ _).mpr ?_⟩
  refine ⟨rfl, rfl, ?_, ?_⟩
  · change (2*Complex.I*d)*(-Complex.I*a) = b
    calc
      _ = -(Complex.I ^ 2) * (2*d*a) := by ring
      _ = b := by rw [ha, Complex.I_sq]; simp
  · change (2*Complex.I*d)*0 + 2*d*(-Complex.I*a) = -Complex.I*b
    calc
      _ = -Complex.I * (2*d*a) := by ring
      _ = _ := by rw [ha]

/-- The cubic eigenvalue correction relative to the upper diagonal
entry is the same B²/(2D) term used in the frozen defect cancellation. -/
theorem formalEigenpair_cubic_shift (θ : ℝ) (hd : dispersiveGap θ ≠ 0)
    (l₂ l₃ c₁ c₂ : ℂ) (h : OutgoingFormalEigenpair θ l₂ l₃ c₁ c₂) :
    l₃ - iteratedDeriv 3 (fun k => polarizedDispersiveSymbol k θ 0 0) 0 / 6 =
      Complex.I * ((dispersiveMixing θ ^ 2 / (2 * dispersiveGap θ) : ℝ) : ℂ) := by
  obtain ⟨_, hl₃, _, _⟩ := (outgoingFormalEigenpair_iff θ l₂ l₃ c₁ c₂).mp h
  rw [hl₃, (firstCorrection_of_formalEigenpair θ hd l₂ l₃ c₁ c₂ h).1]
  push_cast
  ring

/-- At every physical t, the gap bound discharges the only algebraic
nondegeneracy requirement. -/
theorem firstCorrection_on_physical_range (t : ℝ) (hl : 5 / 16 ≤ t) (hu : t ≤ 7 / 16) :
    let θ := Real.arccos (Real.sqrt t)
    ∃ l₂ l₃ : ℂ, OutgoingFormalEigenpair θ l₂ l₃
      (-Complex.I * ((dispersiveMixing θ / (2 * dispersiveGap θ) : ℝ) : ℂ)) 0 := by
  have hd := (dispersiveGap_physical t hl hu).2
  exact firstCorrection_from_exact_symbol _ (by linarith)

section SymbolRemainder

open scoped Matrix.Norms.L2Operator Interval
open MeasureTheory

noncomputable local instance : NormedAlgebra ℝ SpinMatrix :=
  NormedAlgebra.restrictScalars ℝ ℂ SpinMatrix

/-- All operator norms in this section are induced by the Euclidean
norm on the two-component spinor. -/
private def DerivativeBound (f : ℝ → SpinMatrix) (a : ℝ) : Prop :=
  ContDiff ℝ ⊤ f ∧ ∀ (n : ℕ) (k : ℝ), ‖iteratedDeriv n f k‖ ≤ a ^ n

private theorem derivativeBound_mul {f g : ℝ → SpinMatrix} {a b : ℝ}
    (hf : DerivativeBound f a) (hg : DerivativeBound g b) :
    DerivativeBound (fun k => f k * g k) (a + b) := by
  refine ⟨hf.1.mul hg.1, fun n k => ?_⟩
  rw [iteratedDeriv_fun_mul (hf.1.of_le le_top).contDiffAt (hg.1.of_le le_top).contDiffAt,
    add_pow]
  refine (norm_sum_le _ _).trans (Finset.sum_le_sum fun j _ => ?_)
  rw [show (n.choose j : SpinMatrix) * iteratedDeriv j f k =
      (n.choose j : ℝ) • iteratedDeriv j f k by
        rw [Nat.cast_smul_eq_nsmul, nsmul_eq_mul] ]
  calc
    ‖((n.choose j : ℝ) • iteratedDeriv j f k) * iteratedDeriv (n-j) g k‖ ≤
        ‖(n.choose j : ℝ) • iteratedDeriv j f k‖ * ‖iteratedDeriv (n-j) g k‖ :=
      norm_mul_le _ _
    _ ≤ (n.choose j : ℝ) * (a^j * b^(n-j)) := by
      rw [norm_smul, Real.norm_eq_abs, abs_of_nonneg (by positivity), mul_assoc]
      exact mul_le_mul_of_nonneg_left
        (mul_le_mul (hf.2 j k) (hg.2 (n-j) k) (norm_nonneg _)
          ((norm_nonneg _).trans (hf.2 j k)))
        (by positivity)
    _ = _ := by ring

private theorem derivativeBound_coin (θ : ℝ) :
    DerivativeBound (fun _ => dispersiveCoin θ) 0 := by
  refine ⟨contDiff_const, fun n k => ?_⟩
  cases n with
  | zero =>
    simpa using (CStarRing.norm_of_mem_unitary (dispersiveCoin_unitary θ)).le
  | succ n => simp [iteratedDeriv_const]

private theorem norm_blochPhase (k : ℝ) : ‖blochPhase k‖ = 1 := by
  simp [blochPhase, Complex.norm_exp, Complex.mul_re]

private noncomputable def phaseDiagonal (c : Fin 2 → ℝ) (k : ℝ) : SpinMatrix :=
  Matrix.diagonal (fun i => blochPhase (c i * k))

private noncomputable def diagonalCLM : (Fin 2 → ℂ) →L[ℝ] SpinMatrix :=
  (Matrix.diagonalLinearMap (n := Fin 2) ℝ ℂ).toContinuousLinearMap

private theorem phaseDiagonal_iteratedDeriv (c : Fin 2 → ℝ) (n : ℕ) (k : ℝ) :
    iteratedDeriv n (phaseDiagonal c) k =
      Matrix.diagonal (fun i => (Complex.I * (c i : ℂ)) ^ n * blochPhase (c i * k)) := by
  induction n generalizing k with
  | zero => simp [phaseDiagonal]
  | succ n ih =>
    rw [iteratedDeriv_succ, funext ih]
    have h : HasDerivAt
        (fun x => fun i => (Complex.I * (c i : ℂ)) ^ n * blochPhase (c i * x))
        (fun i => (Complex.I * (c i : ℂ)) ^ (n + 1) * blochPhase (c i * k)) k := by
      apply hasDerivAt_pi.mpr
      intro i
      simpa only [pow_succ, mul_assoc] using
        (blochPhase_slope (c i) k).const_mul ((Complex.I * (c i : ℂ)) ^ n)
    exact (diagonalCLM.hasFDerivAt.comp_hasDerivAt k h).deriv

private theorem derivativeBound_phaseDiagonal (c : Fin 2 → ℝ) (hc : ∀ i, |c i| = 1) :
    DerivativeBound (phaseDiagonal c) 1 := by
  constructor
  · change ContDiff ℝ ⊤ (fun k => diagonalCLM (fun i => blochPhase (c i * k)))
    exact diagonalCLM.contDiff.comp (contDiff_pi.mpr fun i => (phase_cubic (c i)).smooth)
  · intro n k
    rw [phaseDiagonal_iteratedDeriv, Matrix.l2_opNorm_diagonal, one_pow]
    apply (pi_norm_le_iff_of_nonneg zero_le_one).2
    intro i
    simp [norm_pow, Complex.norm_real, Real.norm_eq_abs, hc i, norm_blochPhase]

private theorem derivativeBound_shift : DerivativeBound dispersiveShift 1 := by
  have h : dispersiveShift = phaseDiagonal shiftDirection := by
    funext k
    unfold phaseDiagonal dispersiveShift
    congr 1
    funext i
    fin_cases i <;> simp [shiftDirection]
  rw [h]
  exact derivativeBound_phaseDiagonal _ (by intro i; fin_cases i <;> simp [shiftDirection])

private theorem derivativeBound_symbol (θ : ℝ) :
    DerivativeBound (fun k => dispersiveSymbol k θ) 7 := by
  have hstage (β : ℝ) : DerivativeBound (fun k => dispersiveShift k * dispersiveCoin β) 1 := by
    simpa using derivativeBound_mul derivativeBound_shift
      (derivativeBound_coin β)
  have hpair := derivativeBound_mul (hstage θ) (hstage (-2 * θ))
  have htriple := derivativeBound_mul (hstage θ) hpair
  have hW : DerivativeBound (fun k => dispersiveBlock k θ) 3 := by
    have hw : (fun k => dispersiveBlock k θ) =
        (fun k => (dispersiveShift k * dispersiveCoin θ) *
          ((dispersiveShift k * dispersiveCoin θ) *
            (dispersiveShift k * dispersiveCoin (-2 * θ)))) := by
      funext k
      simp only [dispersiveBlock, Matrix.mul_assoc]
    rw [hw, ← show (1 : ℝ) + (1 + 1) = 3 by norm_num]
    exact htriple
  have hW2 := derivativeBound_mul hW hW
  have hL : DerivativeBound (phaseDiagonal (fun _ => -1)) 1 :=
    derivativeBound_phaseDiagonal _ (by intro i; norm_num)
  have h := derivativeBound_mul hL hW2
  have hw : (fun k => dispersiveSymbol k θ) =
      (fun k => phaseDiagonal (fun _ => -1) k * (dispersiveBlock k θ * dispersiveBlock k θ)) := by
    funext k
    simp only [phaseDiagonal, neg_one_mul, ← Matrix.smul_eq_diagonal_mul,
      dispersiveSymbol, pow_two]
  rw [hw, ← show (1 : ℝ) + (3 + 3) = 7 by norm_num]
  exact h

/-- The factor 7 counts the six conditional shifts and the final
left-shift phase. Coins are constant in k and have Euclidean operator norm 1. -/
theorem dispersiveSymbol_fourth_norm_le (k θ : ℝ) :
    ‖iteratedDeriv 4 (fun x => dispersiveSymbol x θ) k‖ ≤ (2401 : ℝ) := by
  simpa only [show (7 : ℝ) ^ 4 = 2401 by norm_num] using (derivativeBound_symbol θ).2 4 k

/-- The matrix derivatives really are the already certified entrywise
route derivatives, now assembled in the Euclidean operator norm. -/
theorem dispersiveSymbol_matrixJet (n : ℕ) (k θ : ℝ) :
    iteratedDeriv n (fun x => dispersiveSymbol x θ) k = dispersiveJet n k θ := by
  ext i j
  let E : SpinMatrix →L[ℝ] ℂ :=
    (Matrix.entryLinearMap ℝ ℂ i j).toContinuousLinearMap
  have h := E.iteratedFDeriv_comp_left
    ((derivativeBound_symbol θ).1.contDiffAt (x := k)) (i := n) (by exact le_top)
  have he := congrArg (fun A => A (fun _ => (1 : ℝ))) h
  change iteratedDeriv n (fun x => dispersiveSymbol x θ i j) k =
    (iteratedDeriv n (fun x => dispersiveSymbol x θ) k) i j at he
  rw [← he, dispersiveSymbol_iteratedDeriv]

/-- Taylor through degree three on the fixed unit interval, obtained
by applying the integral remainder to the path t ↦ U(t k, θ).
The parameter k can have either sign. -/
theorem dispersiveSymbol_uniform_remainder (k θ : ℝ) :
    ‖dispersiveSymbol k θ -
      ∑ j ∈ Finset.range 4, (k ^ j / (j.factorial : ℝ)) • dispersiveJet j 0 θ‖ ≤
      (2401 / 24 : ℝ) * |k| ^ 4 := by
  let f := fun t : ℝ => dispersiveSymbol (k * t) θ
  have hs : ContDiff ℝ ⊤ (fun x => dispersiveSymbol x θ) :=
    (derivativeBound_symbol θ).1
  have hf : ContDiff ℝ ⊤ f := hs.comp (contDiff_const.mul contDiff_id)
  have hI : Set.uIcc (0 : ℝ) 1 = Set.Icc 0 1 := Set.uIcc_of_le zero_le_one
  have hdiff : UniqueDiffOn ℝ (Set.uIcc (0 : ℝ) 1) := by
    rw [hI]
    exact uniqueDiffOn_Icc zero_lt_one
  have within_eq (n : ℕ) (t : ℝ) (ht : t ∈ Set.uIcc (0 : ℝ) 1) :
      iteratedDerivWithin n f (Set.uIcc 0 1) t = iteratedDeriv n f t :=
    iteratedDerivWithin_eq_iteratedDeriv hdiff (hf.of_le le_top).contDiffAt ht
  have scaled (n : ℕ) (t : ℝ) :
      iteratedDeriv n f t = k ^ n • iteratedDeriv n (fun x => dispersiveSymbol x θ) (k*t) := by
    exact congrFun (iteratedDeriv_comp_const_smul (hs.of_le le_top) k) t
  have hpoly :
      taylorWithinEval f 3 (Set.uIcc 0 1) 0 1 =
        ∑ j ∈ Finset.range 4, (k ^ j / (j.factorial : ℝ)) • dispersiveJet j 0 θ := by
    rw [taylor_within_apply]
    apply Finset.sum_congr rfl
    intro j _
    rw [within_eq j 0 (by rw [hI]; exact Set.left_mem_Icc.mpr zero_le_one), scaled,
      mul_zero, dispersiveSymbol_matrixJet, sub_zero, one_pow, mul_one, smul_smul]
    congr 1
    ring
  have hrem := taylor_integral_remainder (f := f) (n := 3)
    (x₀ := 0) (x := 1) (hf.of_le le_top).contDiffOn
  have hf1 : f 1 = dispersiveSymbol k θ := by simp [f]
  rw [hpoly, hf1] at hrem
  rw [hrem]
  let g := fun t : ℝ => (2401 * |k| ^ 4 / 6) * (1-t)^3
  have hg : IntervalIntegrable g volume 0 1 := by
    apply Continuous.intervalIntegrable
    exact continuous_const.mul ((continuous_const.sub continuous_id).pow 3)
  have hbound :
      ‖∫ t in (0 : ℝ)..1,
        ((1 - t)^3 / (Nat.factorial 3 : ℝ)) •
          iteratedDerivWithin 4 f (Set.uIcc 0 1) t‖ ≤ ∫ t in (0 : ℝ)..1, g t := by
    apply intervalIntegral.norm_integral_le_of_norm_le zero_le_one _ hg
    filter_upwards [] with t
    intro ht
    have htI : t ∈ Set.uIcc (0 : ℝ) 1 := by rw [hI]; exact ⟨ht.1.le, ht.2⟩
    have hpos : 0 ≤ (1-t)^3 / (Nat.factorial 3 : ℝ) :=
      div_nonneg (pow_nonneg (sub_nonneg.mpr ht.2) _) (by positivity)
    rw [within_eq 4 t htI, scaled, norm_smul, norm_smul, Real.norm_eq_abs,
      Real.norm_eq_abs, abs_pow, abs_of_nonneg hpos]
    dsimp [g]
    norm_num [Nat.factorial]
    calc
      _ ≤ ((1-t)^3 / 6) * (|k|^4 * 2401) :=
        mul_le_mul_of_nonneg_left
          (mul_le_mul_of_nonneg_left (dispersiveSymbol_fourth_norm_le (k*t) θ) (by positivity))
          (by positivity)
      _ = _ := by ring
  have hgval : (∫ t in (0 : ℝ)..1, g t) = (2401 / 24 : ℝ) * |k| ^ 4 := by
    dsimp [g]
    rw [intervalIntegral.integral_const_mul,
      intervalIntegral.integral_comp_sub_left (fun x : ℝ => x^3) 1,
      sub_self, sub_zero, integral_pow]
    norm_num
    ring
  exact hbound.trans_eq hgval

/-- Coefficients selected by the previously proved formal eigenpair. -/
noncomputable def outgoingFirstCoefficient (θ : ℝ) : ℂ :=
  -Complex.I * ((dispersiveMixing θ / (2 * dispersiveGap θ) : ℝ) : ℂ)

private noncomputable def outgoingSecondPhaseCoefficient (θ : ℝ) : ℂ :=
  -((dispersiveGap θ : ℂ) - 1)^2 / 2

private noncomputable def outgoingThirdPhaseCoefficient (θ : ℝ) : ℂ :=
  iteratedDeriv 3 (fun k => polarizedDispersiveSymbol k θ 0 0) 0 / 6 -
    (dispersiveMixing θ : ℂ) * outgoingFirstCoefficient θ

/-- Normalization is the upper component equal to one, as in the
formal spectral comparison. -/
noncomputable def outgoingApproxSpinor (k θ : ℝ) : EuclideanSpace ℂ (Fin 2) :=
  WithLp.toLp 2 ![1, outgoingFirstCoefficient θ * (k : ℂ)]

noncomputable def outgoingApproxEigenvalue (k θ : ℝ) : ℂ :=
  (outgoingFormalPhase θ (outgoingSecondPhaseCoefficient θ)
    (outgoingThirdPhaseCoefficient θ)).eval (k : ℂ)

private theorem chosen_formal_eigenpair (θ : ℝ) (hd : dispersiveGap θ ≠ 0) :
    OutgoingFormalEigenpair θ (outgoingSecondPhaseCoefficient θ)
      (outgoingThirdPhaseCoefficient θ) (outgoingFirstCoefficient θ) 0 := by
  obtain ⟨l₂, l₃, h⟩ := firstCorrection_from_exact_symbol θ hd
  obtain ⟨h₂, h₃, _, _⟩ := (outgoingFormalEigenpair_iff θ l₂ l₃ _ _).mp h
  change l₂ = outgoingSecondPhaseCoefficient θ at h₂
  change l₃ = outgoingThirdPhaseCoefficient θ at h₃
  rwa [← h₂, ← h₃]

private noncomputable def polarizedDerivative (n : ℕ) (θ : ℝ) : SpinMatrix :=
  dispersiveFrame (-θ) * dispersiveJet n 0 θ * dispersiveFrame θ

private theorem polarizedDerivative_entry (n : ℕ) (θ : ℝ) (i j : Fin 2) :
    polarizedDerivative n θ i j =
      iteratedDeriv n (fun k => polarizedDispersiveSymbol k θ i j) 0 :=
  (polarizedSymbol_iteratedDeriv_from_routes n 0 θ i j).symm

private noncomputable def polarizedTaylor (k θ : ℝ) : SpinMatrix :=
  ∑ j ∈ Finset.range 4, (k^j / (j.factorial : ℝ)) • polarizedDerivative j θ

private theorem polarizedTaylor_entry_eval (k θ : ℝ) (i j : Fin 2) :
    polarizedTaylor k θ i j = (polarizedSymbolJetPolynomial θ i j).eval (k : ℂ) := by
  simp [polarizedTaylor, polarizedSymbolJetPolynomial, Matrix.sum_apply,
    Finset.sum_range_succ, Matrix.smul_apply, Complex.real_smul,
    polarizedDerivative_entry, Nat.factorial]
  ring

private theorem polarizedTaylor_remainder (k θ : ℝ) :
    ‖polarizedDispersiveSymbol k θ - polarizedTaylor k θ‖ ≤ (2401 / 24 : ℝ) * |k|^4 := by
  have h :
      polarizedDispersiveSymbol k θ - polarizedTaylor k θ =
        dispersiveFrame (-θ) *
          (dispersiveSymbol k θ -
            ∑ j ∈ Finset.range 4, (k^j / (j.factorial : ℝ)) • dispersiveJet j 0 θ) *
          dispersiveFrame θ := by
    simp [polarizedDispersiveSymbol, polarizedTaylor, polarizedDerivative,
      mul_sub, sub_mul, Finset.mul_sum, Finset.sum_mul]
  rw [h, dispersiveFrame, dispersiveFrame, CStarRing.norm_mul_mem_unitary _ (dispersiveCoin_unitary θ),
    CStarRing.norm_mem_unitary_mul _ (dispersiveCoin_unitary (-θ))]
  exact dispersiveSymbol_uniform_remainder k θ

private noncomputable def polarizedCubicCoefficient (θ : ℝ) : SpinMatrix :=
  (1 / 6 : ℝ) • polarizedDerivative 3 θ

private theorem polarizedCubicCoefficient_norm_le (θ : ℝ) :
    ‖polarizedCubicCoefficient θ‖ ≤ (58 : ℝ) := by
  have h := (derivativeBound_symbol θ).2 3 0
  rw [dispersiveSymbol_matrixJet] at h
  unfold polarizedCubicCoefficient polarizedDerivative dispersiveFrame
  rw [norm_smul, CStarRing.norm_mul_mem_unitary _ (dispersiveCoin_unitary θ),
    CStarRing.norm_mem_unitary_mul _ (dispersiveCoin_unitary (-θ))]
  norm_num at h ⊢
  linarith

private theorem polarizedCubicCoefficient_entry (θ : ℝ) (i j : Fin 2) :
    polarizedCubicCoefficient θ i j =
      iteratedDeriv 3 (fun k => polarizedDispersiveSymbol k θ i j) 0 / 6 := by
  simp [polarizedCubicCoefficient, Matrix.smul_apply, Complex.real_smul, polarizedDerivative_entry,
    div_eq_mul_inv, mul_comm]


private theorem polarizedJet_coeff_high (θ : ℝ) (i j : Fin 2) (n : ℕ) (hn : 3 ≤ n) :
    (polarizedSymbolJetPolynomial θ i j).coeff n =
      if n = 3 then polarizedCubicCoefficient θ i j else 0 := by
  have hn0 : n ≠ 0 := by omega
  have hn1 : n ≠ 1 := by omega
  have hn2 : n ≠ 2 := by omega
  simp only [polarizedSymbolJetPolynomial, Polynomial.coeff_add, Polynomial.coeff_C,
    Polynomial.coeff_C_mul_X, Polynomial.coeff_C_mul_X_pow, hn0, hn1, hn2,
    polarizedCubicCoefficient_entry, if_false, add_zero, zero_add]

private theorem outgoingPhase_coeff_high (θ : ℝ) (n : ℕ) (hn : 3 ≤ n) :
    (outgoingFormalPhase θ (outgoingSecondPhaseCoefficient θ)
      (outgoingThirdPhaseCoefficient θ)).coeff n =
      if n = 3 then outgoingThirdPhaseCoefficient θ else 0 := by
  have hn0 : n ≠ 0 := by omega
  have hn1 : n ≠ 1 := by omega
  have hn2 : n ≠ 2 := by omega
  simp only [outgoingFormalPhase, Polynomial.coeff_add, Polynomial.coeff_one, Polynomial.coeff_C_mul_X,
    Polynomial.coeff_C_mul_X_pow, hn0, hn1, hn2, if_false, add_zero, zero_add]

private theorem coeff_mul_linear (p : Polynomial ℂ) (z : ℂ) (n : ℕ) :
    (p * (Polynomial.C z * Polynomial.X)).coeff (n+1) = p.coeff n * z := by
  rw [← mul_assoc, Polynomial.coeff_mul_X, Polynomial.coeff_mul_C]

private noncomputable def quarticTail (θ : ℝ) (i : Fin 2) : ℂ :=
  (polarizedCubicCoefficient θ i 1 -
    if i = 0 then 0 else outgoingThirdPhaseCoefficient θ) * outgoingFirstCoefficient θ

/-- All higher powers are accounted for: the product of the cubic
symbol/phase with the linear spinor leaves exactly one degree-four term. -/
private theorem formalResidual_quartic (θ : ℝ) (hd : dispersiveGap θ ≠ 0) (i : Fin 2) :
    outgoingFormalResidual θ (outgoingSecondPhaseCoefficient θ)
      (outgoingThirdPhaseCoefficient θ) (outgoingFirstCoefficient θ) 0 i =
    Polynomial.C (quarticTail θ i) * Polynomial.X^4 := by
  ext n
  by_cases hn : n < 4
  · have h := chosen_formal_eigenpair θ hd i ⟨n, hn⟩
    rw [h, Polynomial.coeff_C_mul_X_pow, if_neg (by omega : n ≠ 4)]
  · obtain ⟨m, rfl⟩ : ∃ m : ℕ, n = (m+3)+1 := ⟨n-4, by omega⟩
    have h₃ : 3 ≤ m+3 := by omega
    have h₄ : 3 ≤ (m+3)+1 := by omega
    unfold outgoingFormalResidual outgoingFormalLower quarticTail
    simp only [map_zero, zero_mul, add_zero, Polynomial.coeff_add, Polynomial.coeff_sub,
      coeff_mul_linear, polarizedJet_coeff_high _ _ _ _ h₃,
      polarizedJet_coeff_high _ _ _ _ h₄, outgoingPhase_coeff_high _ _ h₄,
      outgoingPhase_coeff_high _ _ h₃, Polynomial.coeff_C_mul_X_pow]
    by_cases hi : i = 0
    · simp [hi, outgoingPhase_coeff_high _ _ h₄,
        show (m+3)+1 ≠ 3 by omega,
        show m+3 = 3 ↔ m = 0 by omega, show (m+3)+1 = 4 ↔ m = 0 by omega]
    · simp [hi, coeff_mul_linear, outgoingPhase_coeff_high _ _ h₃,
        show (m+3)+1 ≠ 3 by omega,
        show m+3 = 3 ↔ m = 0 by omega, show (m+3)+1 = 4 ↔ m = 0 by omega]
      split <;> simp_all <;> ring

private noncomputable def lowerCorrection (θ : ℝ) : EuclideanSpace ℂ (Fin 2) :=
  WithLp.toLp 2 ![0, outgoingFirstCoefficient θ]

private noncomputable def euclideanAction (A : SpinMatrix) (v : EuclideanSpace ℂ (Fin 2)) :
    EuclideanSpace ℂ (Fin 2) :=
  WithLp.toLp 2 (A *ᵥ WithLp.ofLp v)

private theorem formalResidual_eval (k θ : ℝ) (hd : dispersiveGap θ ≠ 0) :
    euclideanAction (polarizedTaylor k θ) (outgoingApproxSpinor k θ) -
        outgoingApproxEigenvalue k θ • outgoingApproxSpinor k θ =
      (k : ℂ)^4 •
        (euclideanAction (polarizedCubicCoefficient θ) (lowerCorrection θ) -
          outgoingThirdPhaseCoefficient θ • lowerCorrection θ) := by
  ext i
  have h := congrArg (Polynomial.eval (k : ℂ)) (formalResidual_quartic θ hd i)
  simp only [outgoingFormalResidual, outgoingFormalLower, map_zero, zero_mul, add_zero,
    Polynomial.eval_add, Polynomial.eval_sub, Polynomial.eval_mul, Polynomial.eval_pow,
    Polynomial.eval_one, Polynomial.eval_C, Polynomial.eval_X] at h
  simp only [euclideanAction, outgoingApproxSpinor, lowerCorrection, WithLp.ofLp_toLp,
    PiLp.sub_apply, PiLp.smul_apply, PiLp.toLp_apply, Matrix.mulVec, dotProduct,
    Fin.sum_univ_two, polarizedTaylor_entry_eval, smul_eq_mul]
  fin_cases i <;>
    simp [quarticTail, outgoingApproxEigenvalue] at h ⊢ <;>
    linear_combination h

private theorem euclideanAction_le (A : SpinMatrix) (v : EuclideanSpace ℂ (Fin 2)) :
    ‖euclideanAction A v‖ ≤ ‖A‖ * ‖v‖ :=
  Matrix.l2_opNorm_mulVec A v

private theorem spinEntry_norm_le (A : SpinMatrix) (i j : Fin 2) : ‖A i j‖ ≤ ‖A‖ := by
  let v : EuclideanSpace ℂ (Fin 2) := PiLp.single 2 j 1
  have he : euclideanAction A v i = A i j := by
    simp [euclideanAction, v, PiLp.ofLp_single, Matrix.mulVec_single_one]
  calc
    ‖A i j‖ = ‖euclideanAction A v i‖ := by rw [he]
    _ ≤ ‖euclideanAction A v‖ := PiLp.norm_apply_le _ _
    _ ≤ ‖A‖ * ‖v‖ := euclideanAction_le _ _
    _ = ‖A‖ := by simp [v, PiLp.norm_single]

/-- Uniform spectral residual in the physical interval, in Euclidean norm. -/
theorem outgoingApprox_uniform_residual (k t : ℝ) (hl : 5 / 16 ≤ t) (hu : t ≤ 7 / 16)
    (hk : |k| ≤ 1) :
    let θ := Real.arccos (Real.sqrt t)
    ‖(WithLp.toLp 2 (polarizedDispersiveSymbol k θ *ᵥ
      WithLp.ofLp (outgoingApproxSpinor k θ)) : EuclideanSpace ℂ (Fin 2)) -
        outgoingApproxEigenvalue k θ • outgoingApproxSpinor k θ‖ ≤ 2400 * |k|^4 := by
  let θ := Real.arccos (Real.sqrt t)
  change ‖euclideanAction (polarizedDispersiveSymbol k θ) (outgoingApproxSpinor k θ) -
    outgoingApproxEigenvalue k θ • outgoingApproxSpinor k θ‖ ≤ 2400 * |k|^4
  have hD : 1 / 2 ≤ dispersiveGap θ := (dispersiveGap_physical t hl hu).2
  have hd : 0 < 2 * dispersiveGap θ := by linarith
  have hB : ‖(dispersiveMixing θ : ℂ)‖ ≤ 8 := by
    rw [Complex.norm_real, Real.norm_eq_abs, show dispersiveMixing θ =
      8 * t * Real.sin (2 * θ) from dispersiveMixing_physical t hl hu,
      abs_mul, abs_of_nonneg (by linarith : 0 ≤ 8*t)]
    calc
      _ ≤ 8 * t * 1 := mul_le_mul_of_nonneg_left (Real.abs_sin_le_one _) (by linarith)
      _ ≤ 8 := by linarith
  have hc : ‖outgoingFirstCoefficient θ‖ ≤ 8 := by
    rw [outgoingFirstCoefficient, norm_mul, norm_neg, Complex.norm_I, one_mul,
      Complex.norm_real, Real.norm_eq_abs, abs_div, abs_of_pos hd, div_le_iff₀ hd]
    rw [Complex.norm_real, Real.norm_eq_abs] at hB
    linarith
  have hv : ‖outgoingApproxSpinor k θ‖ ≤ 9 := by
    have hh : ‖outgoingFirstCoefficient θ * (k : ℂ)‖ ≤ 8 := by
      rw [norm_mul, Complex.norm_real, Real.norm_eq_abs]
      calc
        _ ≤ ‖outgoingFirstCoefficient θ‖ * 1 :=
          mul_le_mul_of_nonneg_left hk (norm_nonneg _)
        _ ≤ 8 := by simpa using hc
    have hs := PiLp.norm_sq_eq_of_L2 (fun _ : Fin 2 => ℂ) (outgoingApproxSpinor k θ)
    rw [Fin.sum_univ_two] at hs
    change ‖outgoingApproxSpinor k θ‖ ^ 2 =
      ‖(1 : ℂ)‖ ^ 2 + ‖outgoingFirstCoefficient θ * (k : ℂ)‖ ^ 2 at hs
    rw [norm_one, one_pow] at hs
    have hsBound := pow_le_pow_left₀ (norm_nonneg _) hh 2
    exact (sq_le_sq₀ (norm_nonneg _) (by norm_num)).mp (by linarith)
  have hw : ‖lowerCorrection θ‖ ≤ 8 := by
    have he : lowerCorrection θ = PiLp.single 2 (1 : Fin 2) (outgoingFirstCoefficient θ) := by
      ext i
      fin_cases i <;> simp [lowerCorrection, PiLp.single_apply]
    rw [he, PiLp.norm_single]
    exact hc
  have hA := polarizedCubicCoefficient_norm_le θ
  have hPhaseBound : ‖outgoingThirdPhaseCoefficient θ‖ ≤ 122 := by
    rw [outgoingThirdPhaseCoefficient, ← polarizedCubicCoefficient_entry]
    calc
      _ ≤ ‖polarizedCubicCoefficient θ 0 0‖ +
          ‖(dispersiveMixing θ : ℂ) * outgoingFirstCoefficient θ‖ := norm_sub_le _ _
      _ ≤ 58 + 8 * 8 := by
        rw [norm_mul]
        exact add_le_add ((spinEntry_norm_le _ _ _).trans hA)
          (mul_le_mul hB hc (norm_nonneg _) (by norm_num))
      _ = 122 := by norm_num
  have htail : ‖euclideanAction (polarizedCubicCoefficient θ) (lowerCorrection θ) -
      outgoingThirdPhaseCoefficient θ • lowerCorrection θ‖ ≤ 1440 := by
    calc
      _ ≤ ‖euclideanAction (polarizedCubicCoefficient θ) (lowerCorrection θ)‖ +
          ‖outgoingThirdPhaseCoefficient θ • lowerCorrection θ‖ := norm_sub_le _ _
      _ ≤ 58 * 8 + 122 * 8 := by
        rw [norm_smul]
        exact add_le_add ((euclideanAction_le _ _).trans
          (mul_le_mul hA hw (norm_nonneg _) (by norm_num)))
          (mul_le_mul hPhaseBound hw (norm_nonneg _) (by norm_num))
      _ = 1440 := by norm_num
  have hsplit : ∀ A B : SpinMatrix, ∀ v : EuclideanSpace ℂ (Fin 2),
      euclideanAction A v = euclideanAction (A-B) v + euclideanAction B v := by
    intro A B v
    ext i
    simp [euclideanAction, Matrix.sub_mulVec, PiLp.add_apply]
  rw [hsplit (polarizedDispersiveSymbol k θ) (polarizedTaylor k θ),
    add_sub_assoc, formalResidual_eval k θ (by linarith)]
  refine (norm_add_le _ _).trans ?_
  rw [norm_smul, norm_pow, Complex.norm_real, Real.norm_eq_abs]
  calc
    _ ≤ ((2401 / 24 : ℝ) * |k|^4) * 9 + |k|^4 * 1440 :=
      add_le_add ((euclideanAction_le _ _).trans
        (mul_le_mul (polarizedTaylor_remainder k θ) hv (norm_nonneg _) (by positivity)))
        (mul_le_mul_of_nonneg_left htail (by positivity))
    _ ≤ _ := by nlinarith [abs_nonneg k, pow_nonneg (abs_nonneg k) 4]

end SymbolRemainder

end QcaFormal.LocalizedEmission

#print axioms QcaFormal.LocalizedEmission.frozen_eigenvector_coefficients
#print axioms QcaFormal.LocalizedEmission.frozen_polarization_defect_cancels

#print axioms QcaFormal.LocalizedEmission.dispersiveSymbol_ordered
#print axioms QcaFormal.LocalizedEmission.dispersiveSymbol_unitary
#print axioms QcaFormal.LocalizedEmission.dispersiveCoin_unitary
#print axioms QcaFormal.LocalizedEmission.dispersiveShift_unitary

#print axioms QcaFormal.LocalizedEmission.dispersiveSymbol_zero
#print axioms QcaFormal.LocalizedEmission.dispersiveSymbol_iteratedDeriv_zero
#print axioms QcaFormal.LocalizedEmission.dispersiveSymbol_cubic_jet

#print axioms QcaFormal.LocalizedEmission.dispersiveFrame_orthonormal
#print axioms QcaFormal.LocalizedEmission.dispersiveFrame_inverse
#print axioms QcaFormal.LocalizedEmission.dispersiveGap_physical
#print axioms QcaFormal.LocalizedEmission.polarizedDispersiveSymbol_deriv

#print axioms QcaFormal.LocalizedEmission.dispersiveFrame_velocity_eigenvectors
#print axioms QcaFormal.LocalizedEmission.dispersiveFrame_positive_column_deriv
#print axioms QcaFormal.LocalizedEmission.dispersiveVelocityDiagonal_physical

#print axioms QcaFormal.LocalizedEmission.dispersiveMixing_double_angle
#print axioms QcaFormal.LocalizedEmission.polarized_mixing_coefficients
#print axioms QcaFormal.LocalizedEmission.outgoingFormalEigenpair_iff
#print axioms QcaFormal.LocalizedEmission.firstCorrection_of_formalEigenpair
#print axioms QcaFormal.LocalizedEmission.firstCorrection_on_physical_range

#print axioms QcaFormal.LocalizedEmission.polarizedSymbol_iteratedDeriv_from_routes
#print axioms QcaFormal.LocalizedEmission.formalEigenpair_cubic_shift
#print axioms QcaFormal.LocalizedEmission.dispersiveMixing_physical

#print axioms QcaFormal.LocalizedEmission.dispersiveSymbol_fourth_norm_le
#print axioms QcaFormal.LocalizedEmission.dispersiveSymbol_matrixJet
#print axioms QcaFormal.LocalizedEmission.dispersiveSymbol_uniform_remainder

#print axioms QcaFormal.LocalizedEmission.outgoingApprox_uniform_residual
