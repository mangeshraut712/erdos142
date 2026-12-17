import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-! Jensen and recurrence certificates for SHANNON.tex. -/
namespace ShannonGrowth

variable {ι : Type*}
open Real

theorem point_log (a b q s : ℝ) (ha : 0 < a) (hb : 0 < b)
    (hq : 0 < q) (hs : 0 < s) :
    q * (log a + log b - log q - log s) ≤ a*b/s-q := by
  have e := Real.log_le_sub_one_of_pos (show 0 < a*b/q/s by positivity)
  rw [Real.log_div (by positivity) hs.ne', Real.log_div (by positivity) hq.ne',
    Real.log_mul ha.ne' hb.ne'] at e
  have w := mul_le_mul_of_nonneg_left e hq.le
  convert w using 1
  field_simp

theorem log_sum (I : Finset ι) (a b q : ι → ℝ) (s : ℝ)
    (ha : ∀ i ∈ I, 0 < a i) (hb : ∀ i ∈ I, 0 < b i)
    (hq : ∀ i ∈ I, 0 < q i) (hw : (∑ i ∈ I, q i)=1)
    (hs : 0 < s) (ht : (∑ i ∈ I, a i*b i) ≤ s) :
    (∑ i ∈ I, q i * log (a i)) +
    (∑ i ∈ I, q i * log (b i)) -
    (∑ i ∈ I, q i * log (q i)) ≤ log s := by
  have m : (∑ i ∈ I, q i * (log (a i) + log (b i) - log (q i) - log s)) ≤
      ∑ i ∈ I, (a i*b i/s-q i) :=
    Finset.sum_le_sum fun i hi => point_log (a i) (b i) (q i) s (ha i hi)
      (hb i hi) (hq i hi) hs
  simp only [mul_sub, mul_add, Finset.sum_sub_distrib, Finset.sum_add_distrib,
      div_eq_mul_inv, ← Finset.sum_mul, hw, one_mul] at m
  have k := (div_le_one hs).mpr ht
  rw [div_eq_mul_inv] at k
  linarith only [m,k]

theorem symmetrize (x₁ x₂ y₁ y₂ h s : ℝ)
    (a : x₁+y₂+h ≤ s) (b : y₁+x₂+h ≤ s) :
    (x₁+x₂)/2+(y₁+y₂)/2+h ≤ s := by
  linarith only [a,b]

theorem triangle (x y xa ya xb ab C : ℝ)
    (hs : xa+xb ≤ x+C) (ht : ab+ya ≤ xb+y) :
    ab ≤ x-xa+(y-ya)+C := by
  linarith only [hs,ht]

theorem recurrence (x y z C : ℝ) (h : z ≤ 2*(x-y)+C)
    (hxy : y ≤ x) (hyz : z ≤ y) :
    max (z-C) 0 ≤ 2*(max (x-C) 0 - max (y-C) 0) := by
  by_cases hc : C ≤ z
  · rw [max_eq_left (by linarith : 0 ≤ z-C),
      max_eq_left (by linarith : 0 ≤ x-C), max_eq_left (by linarith : 0 ≤ y-C)]
    linarith
  · rw [max_eq_right (by linarith : z-C ≤ 0)]
    exact mul_nonneg (by norm_num) (sub_nonneg.mpr
      (max_le_max (sub_le_sub hxy le_rfl) le_rfl))

theorem telescope (n : ℕ) (f : ℕ → ℝ)
    (hn : ∀ i ≤ n, 0 ≤ f i) (h : ∀ i < n, f (2*i+1) ≤ 2*(f i - f (i+1))) :
    (∑ i ∈ Finset.range n, f (2*i+1)) ≤ 2*f 0 := by
  calc
    _ ≤ ∑ i ∈ Finset.range n, 2*(f i - f (i+1)) :=
        Finset.sum_le_sum fun i hi => h i (Finset.mem_range.mp hi)
    _ ≤ _ := by
      rw [← Finset.mul_sum,Finset.sum_range_sub']
      linarith only [hn n le_rfl]

end ShannonGrowth

#print axioms ShannonGrowth.point_log
#print axioms ShannonGrowth.log_sum
#print axioms ShannonGrowth.symmetrize
#print axioms ShannonGrowth.triangle
#print axioms ShannonGrowth.recurrence
#print axioms ShannonGrowth.telescope

