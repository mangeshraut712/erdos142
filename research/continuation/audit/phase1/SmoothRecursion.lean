import Mathlib.Basic.Real.Basic
import Mathlib.RingTheory.Coprime.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Algebra.BigOperators.Ring.Finset

/-!
Arithmetic of the recursive restricted-grid test in SMOOTH_RECURSION.tex.
All logarithmic estimates and both source inputs remain written arguments.
-/
namespace SmoothRecursion

theorem dilation (p b u v : ℤ) (hbp : IsCoprime p b)
    (h : p ∣ (b*u - b*v)) : p ∣ (u-v) := by
  rw [← mul_sub] at h
  exact hbp.dvd_of_dvd_mul_left h

theorem recurrence (L R Y M c G f s d : ℝ)
    (hL : 0 < L) (hR : 0 < R) (hc : 0 < c) 
    (hs : 0 < s)
    (hY : 0 ≤ Y) (hd : 0 ≤ d)
    (h1 : Y ≤ 1002*c*G)
    (h2 : G^4 * R ≤ L * f * d)
    (h3 : c*f ≤ 2*M*s) :
    Y^4 * R / s ≤ 2*1002^4*c^3*M*L*d := by
  apply (div_le_iff₀ hs).2
  have a := mul_le_mul_of_nonneg_right (pow_le_pow_left₀ hY h1 4) hR.le
  have b := mul_le_mul_of_nonneg_left h2 (show 0 ≤ 1002^4*c^4 by positivity)
  have e := mul_le_mul_of_nonneg_left h3 (show 0 ≤ 1002^4*c^3*L*d by positivity)
  linarith only [a,b,e]

theorem cascade (n : ℕ) :
    (4:ℚ)⁻¹ ^ (n+1) - (4:ℚ)⁻¹ ^ n = -3*(4:ℚ)⁻¹ ^ (n+1) := by
  rw [pow_succ]
  ring

theorem geometric_tail (n : ℕ) :
    (∑ j ∈ Finset.range n, 3*(4:ℚ)⁻¹ ^ (j+1)) = 1-(4:ℚ)⁻¹ ^ n := by
  induction n with
  | zero => simp
  | succ n ih =>
      rw [Finset.sum_range_succ, ih, pow_succ]
      ring

theorem inner_count (b f e : ℝ) (ha : 0 < b)
    (h : f ≤ b*(1+e)) :
    f/b ≤ 1+e := by
  rw [div_le_iff₀ ha, mul_comm]
  exact h

end SmoothRecursion

#print axioms SmoothRecursion.dilation
#print axioms SmoothRecursion.recurrence
#print axioms SmoothRecursion.cascade
#print axioms SmoothRecursion.geometric_tail
#print axioms SmoothRecursion.inner_count
