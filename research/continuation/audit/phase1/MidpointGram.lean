import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Nat.Choose.Sum
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Binomial deduction in UNIVERSAL.tex from the moment bounds.
Write γ for the mass in the translated midpoint set, a=1−d.
-/
namespace MidpointGram

theorem mixed_odd (j : ℕ) (hj : Odd j) (a : ℝ) :
    a^j + (-a)^j = 0 := by
  rw [hj.neg_pow]
  ring

theorem moment_minorant (z a g : ℝ) (j : ℕ)
    (hj0 : j = 0 → z = 1)
    (he : 0 < j → Even j → g * a^j ≤ z)
    (ho : Odd j → 0 ≤ z) :
    (1-g)*(0:ℝ)^j + (g/2)*a^j + (g/2)*(-a)^j ≤ z := by
  by_cases h : j = 0
  · rw [hj0 h, h]
    simp only [pow_zero]
    linarith
  rw [zero_pow h]
  rcases Nat.even_or_odd j with h' | h'
  · rw [h'.neg_pow]
    linarith only [he (Nat.pos_of_ne_zero h) h']
  · rw [h'.neg_pow]
    linarith only [ho h']

theorem binomial_bound (q : ℕ) (z : ℕ → ℝ) (a g : ℝ)
    (h0 : z 0 = 1)
    (he : ∀ j ≤ q, 0 < j → Even j → g * a^j ≤ z j)
    (ho : ∀ j ≤ q, Odd j → 0 ≤ z j) :
    1 - g + (g/2)*((1+a)^q + (1-a)^q) ≤
      ∑ j ∈ Finset.range (q+1), z j * (q.choose j : ℝ) := by
  have h (j : ℕ) (hj : j ∈ Finset.range (q+1)) :
      (1-g)*((0:ℝ)^j * (q.choose j : ℝ)) +
       (g/2)*(a^j * (q.choose j : ℝ)) +
       (g/2)*((-a)^j * (q.choose j : ℝ)) ≤ z j * (q.choose j : ℝ) := by
    have hjq := Nat.le_of_lt_succ (Finset.mem_range.mp hj)
    have hm := moment_minorant (z j) a g j (by rintro rfl; exact h0)
      (he j hjq) (ho j hjq)
    linarith only [mul_le_mul_of_nonneg_right hm
      (Nat.cast_nonneg (α := ℝ) (q.choose j))]
  have H := Finset.sum_le_sum h
  have bin (x : ℝ) : ∑ j ∈ Finset.range (q+1), x^j * (q.choose j : ℝ)
      = (x+1)^q := by
    rw [add_pow]
    simp only [one_pow, mul_one]
  simp only [Finset.sum_add_distrib, ← Finset.mul_sum, bin, zero_add, one_pow] at H
  rw [add_comm 1 a, show (1-a) = -a+1 by ring]
  linarith

#print axioms moment_minorant
#print axioms binomial_bound
end MidpointGram

