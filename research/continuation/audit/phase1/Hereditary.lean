import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Scalar implications used in HEREDITARY.tex. -/
namespace Hereditary
variable {ι : Type*}

theorem rank_average (I : Finset ι) (w s r : ι → ℝ)
    (hw : ∀ i ∈ I, 0 ≤ w i) (h : ∀ i ∈ I, r i ≤ s i) :
    (∑ i ∈ I, w i * r i) ≤ ∑ i ∈ I, w i * s i :=
  Finset.sum_le_sum fun i hi => mul_le_mul_of_nonneg_left (h i hi) (hw i hi)

theorem rank_loss (H R D B z E : ℝ) (h : H ≤ R+D)
    (hd : 0 ≤ D) (hz : 0 ≤ z) (hz2 : z ≤ 2)
    (hc : (2-z)*R-E ≤ B) :
    2*H-B ≤ z*H+2*D+E := by
  have p := mul_le_mul_of_nonneg_left h (show 0 ≤ 2-z by linarith only [hz2])
  linarith only [p,hc,mul_nonneg hz hd]

theorem stage_cost (H x y F : ℝ)
    (h : 2*x-y ≤ F) :
    H-y/2 ≤ H-x+F/2 := by
  linarith only [h]

theorem stages (r : ℕ) (H : ℕ → ℝ) (w : ℝ)
    (h : ∀ i < r, H i-H (i+1) ≤ w) :
    H 0-H r ≤ r*w := by
  have g : (∑ i ∈ Finset.range r, (H i-H (i+1))) ≤
      ∑ _ ∈ Finset.range r, w := Finset.sum_le_sum fun i hi => h i (Finset.mem_range.mp hi)
  simpa only [Finset.sum_range_sub', Finset.sum_const, Finset.card_range, nsmul_eq_mul] using g

theorem entropy_cost (H t Q Y C : ℝ) (h : Y ≤ Q) (hq : t*H-C ≤ Y) :
    t*H-Q ≤ C := by
  linarith only [h,hq]

end Hereditary
#print axioms Hereditary.rank_average
#print axioms Hereditary.rank_loss
#print axioms Hereditary.stage_cost
#print axioms Hereditary.stages
#print axioms Hereditary.entropy_cost
