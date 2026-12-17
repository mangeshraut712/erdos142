import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith

namespace LowerMix

variable {ι : Type*}

theorem point (a b : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    min 1 a + min 1 b - 1 ≤ a*b := by
  have huu := min_le_left (1:ℝ) a
  have hvv := min_le_left (1:ℝ) b
  have e := mul_le_mul (min_le_right (1:ℝ) a) (min_le_right (1:ℝ) b)
    (le_min zero_le_one hb) ha
  linarith only [e,mul_nonneg (sub_nonneg.mpr huu) (sub_nonneg.mpr hvv)]

theorem aggregate (I : Finset ι) (a b w : ι → ℝ) (u v : ℝ)
    (ha : ∀ i ∈ I, 0 ≤ a i) (hb : ∀ i ∈ I, 0 ≤ b i)
    (hw : ∀ i ∈ I, 0 ≤ w i) (h : (∑ i ∈ I, w i) = 1)
    (hu : 1-u ≤ ∑ i ∈ I, w i * min 1 (a i))
    (hv : 1-v ≤ ∑ i ∈ I, w i * min 1 (b i)) :
    1-u-v ≤ ∑ i ∈ I, w i*(a i*b i) := by
  have s : (∑ i ∈ I, w i*min 1 (a i)) +
      (∑ i ∈ I, w i*min 1 (b i)) - (∑ i ∈ I, w i) ≤
      ∑ i ∈ I, w i*(a i*b i) := by
    rw [← Finset.sum_add_distrib,← Finset.sum_sub_distrib]
    refine Finset.sum_le_sum fun i hi => ?_
    linarith only [mul_le_mul_of_nonneg_left (point (a i) (b i) (ha i hi) (hb i hi)) (hw i hi)]
  linarith only [s,h,hu,hv]

end LowerMix

#print axioms LowerMix.point
#print axioms LowerMix.aggregate

