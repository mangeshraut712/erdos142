import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/-! Scalar inequalities in the entropy-balanced compatible change of law. -/
namespace BalanceMixtureAudit

theorem product_gain (x y a : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) (ha : 1-y ≤ a) :
    8100 + 1800*x + 71*x^2 + 1620*(y-1) - 3240*a^2 ≤
       (9+x)^2 * (9+y)^2 := by
  have eq : (9+x)^2 * (9+y)^2 -
       (8100 + 1800*x + 71*x^2 + 1620*(y-1) - 3240*a^2) =
       x^2*y*(18+y) + (81+18*x)*(y-1)^2 + 10*(x-18*a)^2 +
       360*x*(a-(1-y)) := by ring
  have h₁ : 0 ≤ x^2*y*(18+y) := mul_nonneg (mul_nonneg (sq_nonneg _) hy) (by linarith)
  have h₂ : 0 ≤ (81+18*x)*(y-1)^2 := mul_nonneg (by linarith) (sq_nonneg _)
  have h₃ : 0 ≤ 360*x*(a-(1-y)) := mul_nonneg (by linarith) (sub_nonneg.mpr ha)
  linarith only [eq, h₁, h₂, h₃, sq_nonneg (x-18*a)]

theorem finite_gain {ι : Type*} (S : Finset ι) (p x y a : ι → ℝ)
    (hp : ∀ i ∈ S, 0 ≤ p i) (h₀ : ∑ i ∈ S, p i = 1)
    (hx : ∀ i ∈ S, 0 ≤ x i) (hy : ∀ i ∈ S, 0 ≤ y i)
    (ha : ∀ i ∈ S, 1-y i ≤ a i)
    (h₁ : ∑ i ∈ S, p i * x i = 1)
    (h₂ : ∑ i ∈ S, p i * y i = 1)
    (h₃ : 5/3 ≤ ∑ i ∈ S, p i * (x i)^2)
    (h₄ : ∑ i ∈ S, p i * (a i)^2 ≤ 1/500) :
    10011 ≤ ∑ i ∈ S, p i * ((9 + x i)^2 * (9 + y i)^2) := by
  have h (i : ι) (hi : i ∈ S) :
      6480 * p i + 1800 * (p i * x i) + 71 * (p i * (x i)^2) +
        1620 * (p i * y i) - 3240 * (p i * (a i)^2) ≤
      p i * ((9 + x i)^2 * (9 + y i)^2) := by
    calc
      _ = p i * (8100 + 1800*x i + 71*(x i)^2 + 1620*(y i-1) - 3240*(a i)^2) := by ring
      _ ≤ _ := mul_le_mul_of_nonneg_left
        (product_gain _ _ _ (hx i hi) (hy i hi) (ha i hi)) (hp i hi)
  have H := Finset.sum_le_sum h
  simp only [Finset.sum_sub_distrib, Finset.sum_add_distrib, ← Finset.mul_sum] at H
  linarith only [H, h₀, h₁, h₂, h₃, h₄]

theorem first_tilt (u v : ℝ) (hu : -1 ≤ u) (hu' : u ≤ 1) (hv : -1 ≤ v) (hv' : v ≤ 1) :
    1+2*(1/4000:ℝ)*(u+v) - 2*(1/4000:ℝ)^2 - 4*(1/4000:ℝ)^3 ≤
    (1+u/4000)^2 * (1+v/4000)^2 := by
  have a : -1 ≤ u*v := by
    have h₀ := mul_nonneg (show 0 ≤ 1+u by linarith) (show 0 ≤ 1+v by linarith)
    have h₁ := mul_nonneg (show 0 ≤ 1-u by linarith) (show 0 ≤ 1-v by linarith)
    linarith only [h₀, h₁]
  have b : u^2*v ≥ -1 := by
    have h₀ := mul_nonneg (sq_nonneg u) (show 0 ≤ 1+v by linarith)
    have h₁ := mul_nonneg (show 0 ≤ 1+u by linarith) (show 0 ≤ 1-u by linarith)
    linarith only [h₀, h₁]
  have c : u*v^2 ≥ -1 := by
    have h₀ := mul_nonneg (sq_nonneg v) (show 0 ≤ 1+u by linarith)
    have h₁ := mul_nonneg (show 0 ≤ 1+v by linarith) (show 0 ≤ 1-v by linarith)
    linarith only [h₀, h₁]
  linarith only [a, b, c, sq_nonneg (u+v), sq_nonneg (u*v)]

theorem numerical_tilt (h : ℝ) (hh : 1/1000 ≤ h) :
    1 + 3/10000000 ≤ 1+2*(1/4000:ℝ)*h - 2*(1/4000:ℝ)^2 - 4*(1/4000:ℝ)^3 := by
  linarith

#print axioms product_gain
#print axioms finite_gain
#print axioms first_tilt
#print axioms numerical_tilt

end BalanceMixtureAudit
