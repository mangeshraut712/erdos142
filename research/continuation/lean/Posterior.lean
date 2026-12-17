import Smoothing
import Mathlib.Tactic.FieldSimp

/-! Finite part of the prediction comparison. The matrices and
likelihoods can be on different spaces. -/
namespace Prediction
open Finset Smoothing
noncomputable section
variable {Y C L : Type*} [Fintype Y] [Fintype C] [Fintype L]

omit [Fintype Y] in
/-- Bias the list of physical observations by the square of its amplitude.
This identity includes the resulting one-label marginal after summation. -/
theorem pair (p : Y → ℝ) (weight amp : C → ℝ) (kernel : C → Y → ℝ)
    (Z : ℝ) (hn : ∀ c, amp c ≠ 0) (hz : Z ≠ 0) (i j : Y) :
    (∑ c, (weight c * (amp c)^2 / Z) *
      (p i * kernel c i / amp c * (p j * kernel c j / amp c))) =
      p i * p j * (∑ c, weight c * kernel c i * kernel c j) / Z := by
  rw [mul_sum]
  conv_rhs => rw [div_eq_mul_inv, sum_mul]
  apply sum_congr rfl
  intro c _
  have ha := hn c
  field_simp

/-- Recover the original one-label law from a scaled pair kernel. -/
theorem marginal (p : Y → ℝ) (A : C → Y → ℝ) (q : C → ℝ)
    (norm : ∀ c, Law (A c)) (balanced : ∀ y,
      ∑ z, ∑ c, q c * (A c y * A c z) = p y) (y : Y) :
    ∑ c, q c * A c y = p y := by
  rw [← balanced y, sum_comm]
  apply sum_congr rfl
  intro c _
  rw [← mul_sum, ← mul_sum, (norm c).2, mul_one]

omit [Fintype Y] [Fintype L] in
/-- Lift through the sum map, preserving its preimage weights on average. -/
theorem lift (τ : L → ℝ) (p : Y → ℝ) (q : C → ℝ) (likelihood : C → L → Y → ℝ)
    (balanced : ∀ t y, ∑ c, q c * likelihood c t y = 1) (t : L) (y : Y) :
    ∑ c, q c * (τ t * p y * likelihood c t y) = τ t * p y := by
  simp_rw [mul_left_comm (q _) (τ t * p y)]
  rw [← mul_sum, balanced, mul_one]

/-- The exact square loss for a mixture that preserves the marginal of
each latent shift. No uniformity in the conditional shift law is required. -/
theorem cost (w : C → L → ℝ) (τ : L → ℝ) (f : C → L → ℝ) (g : L → ℝ)
    (mass : ∀ t, ∑ c, w c t = τ t)
    (mean : ∀ t, ∑ c, w c t * f c t = τ t * g t) :
    (∑ c, ∑ t, w c t * (f c t - g t)^2) =
      (∑ c, ∑ t, w c t * (f c t)^2) - ∑ t, τ t * (g t)^2 := by
  rw [sum_comm, sum_comm (f := fun c t => w c t * (f c t)^2), ← sum_sub_distrib]
  apply sum_congr rfl
  intro t _
  calc
    _ = ∑ c, (w c t * f c t ^ 2 - w c t * f c t * (2 * g t)
           + w c t * (g t)^2) := by
             apply sum_congr rfl
             intro c _
             ring
    _ = _ := by
      rw [sum_add_distrib, sum_sub_distrib, ← sum_mul, ← sum_mul, mass, mean]
      ring

#print axioms pair
#print axioms marginal
#print axioms lift
#print axioms cost
end
end Prediction
