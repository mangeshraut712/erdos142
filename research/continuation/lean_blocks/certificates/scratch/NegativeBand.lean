namespace Signed.Flow
open MeasureTheory AllLengths RimInput Set Step
noncomputable section
set_option maxHeartbeats 1600000

theorem zeroArea (b : ℕ → ℕ) {y : ℝ} (hy : y ≤ 0) : area b y = 0 := by
  have h (i : ℕ) : pos (y-edge i) = 0 := by
    unfold pos
    exact max_eq_left (sub_nonpos.mpr (hy.trans (by rw [edgeMicro]; unfold micro; positivity)))
  have g : excess y = 0 := max_eq_left (by linarith)
  simp [area,tailArea,g,squareSum,square,h]

theorem negBand (a : ℝ) {l : ℝ} (hl : l ≤ 0) :
    bandValue a l 0 = 1000/(3*mu) *
      (area Scalar.Gval (cut a 0) - area Scalar.Gval (cut a l)) := by
  have e : bandValue a l 0 =
      ∫ t in l..0, (500/mu) * cumulative Scalar.Gval (cut a t) := by
    apply intervalIntegral.integral_congr_Ioo_of_le hl
    intro t ht
    rw [model,ite_eq_left ht.2]
    ring
  rw [e,intervalIntegral.integral_const_mul,cutIntegral]
  ring

theorem clippedNegative {a : ℝ} (ha : 0 ≤ a) (z s : ℕ) (hz : cut a 0 = micro z) :
    (Scalar.negative z s:ℝ) ≤ bandValue a (max (-41/100) (-micro s)) 0 := by
  have q : 0 ≤ micro s := by unfold micro; positivity
  have e : area Scalar.Gval (cut a (max (-41/100) (-micro s))) =
      area Scalar.Gval (micro z - 3*micro s/2) := by
    rw [← hz,show cut a 0 - 3*micro s/2 = cut a (-micro s) by unfold cut; ring]
    rcases le_total (-41/100:ℝ) (-micro s) with h|h
    · rw [max_eq_right h]
    · rw [max_eq_left h,zeroArea _ (by unfold cut; linarith),
        zeroArea _ (by unfold cut; linarith)]
  rw [negBand a (max_le (by norm_num) (by linarith)),e,hz]
  refine (rounded z s).trans (mul_le_mul_of_nonneg_right (by norm_num [mu]) ?_)
  exact sub_nonneg.mpr (areaMono _ (by linarith))

#print axioms clippedNegative
end
end Signed.Flow
