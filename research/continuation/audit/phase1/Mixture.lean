import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/-! A scalar comparison for restoring both marginals of an edge law.
The denominator of the mixed moment on the left is 10000. -/
namespace MixtureAudit

theorem remainder (x y : ℝ) :
    (9 + x)^2 * (9 + y)^2 -
      (8100 + 1800*x + 80*x^2 + 1620*(y-1) - 32400*(y-1)^2) =
      x^2*y*(18+y) + (81+18*x)*(y-1)^2 + (x+180*(y-1))^2 := by
  ring

theorem majorized (x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) :
    -25920 + 1800*x + 80*x^2 + 66420*y - 32400*y^2 ≤
      (9 + x)^2 * (9 + y)^2 := by
  have h1 : 0 ≤ x^2*y*(18+y) :=
    mul_nonneg (mul_nonneg (sq_nonneg x) hy) (by linarith)
  have h2 : 0 ≤ (81+18*x)*(y-1)^2 :=
    mul_nonneg (by linarith) (sq_nonneg _)
  linarith only [remainder x y, h1, h2, sq_nonneg (x+180*(y-1))]

theorem finite_gain {ι : Type*} (S : Finset ι) (p x y : ι → ℝ)
    (hp : ∀ i ∈ S, 0 ≤ p i) (h₀ : ∑ i ∈ S, p i = 1)
    (hx : ∀ i ∈ S, 0 ≤ x i) (hy : ∀ i ∈ S, 0 ≤ y i)
    (h₁ : 99999/100000 ≤ ∑ i ∈ S, p i * x i)
    (h₂ : 99999/100000 ≤ ∑ i ∈ S, p i * y i)
    (h₃ : 5/3 ≤ ∑ i ∈ S, p i * (x i)^2)
    (h₄ : ∑ i ∈ S, p i * (y i)^2 ≤ 40001/40000) :
    10031 ≤ ∑ i ∈ S, p i * ((9 + x i)^2 * (9 + y i)^2) := by
  have h (i : ι) (hi : i ∈ S) :
      -25920 * p i + 1800 * (p i * x i) + 80 * (p i * (x i)^2) +
        66420 * (p i * y i) - 32400 * (p i * (y i)^2) ≤
      p i * ((9 + x i)^2 * (9 + y i)^2) := by
    calc
      _ = p i * (-25920 + 1800*x i + 80*(x i)^2 + 66420*y i - 32400*(y i)^2) := by ring
      _ ≤ _ := mul_le_mul_of_nonneg_left (majorized _ _ (hx i hi) (hy i hi)) (hp i hi)
  have H := Finset.sum_le_sum h
  simp only [Finset.sum_sub_distrib, Finset.sum_add_distrib, ← Finset.mul_sum] at H
  linarith only [H, h₀, h₁, h₂, h₃, h₄]

#print axioms remainder
#print axioms majorized
#print axioms finite_gain

end MixtureAudit
