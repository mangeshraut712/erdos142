import ModelBounds
namespace Signed.Flow
open MeasureTheory AllLengths RimInput Set Step Major
noncomputable section
set_option maxHeartbeats 1600000

theorem bandAdd {a : ℝ} (ha : 0 < a ∧ a < 1) (x y z : ℝ) :
    bandValue a x y + bandValue a y z = bandValue a x z :=
  intervalIntegral.integral_add_adjacent_intervals (modelInt ha x y) (modelInt ha y z)

theorem trimLoss {a : ℝ} (ha : 0 < a ∧ a < 1) (l : ℝ) (hl : 0 ≤ l)
    (hu : l+trim ≤ 1) (z : ℝ) : bandValue a l z ≤ 2 + bandValue a (l+trim) z := by
  have p := intervalIntegral.integral_mono_on_of_le_Ioo
    (by unfold trim; linarith : l ≤ l+trim) (modelInt ha _ _)
    (intervalIntegrable_const (c:=(2000000000:ℝ))) (by
      intro t ht
      have h := And.intro (hl.trans_lt ht.1) (ht.2.trans_le hu)
      simp only [model,ite_eq_right h.1.not_gt,ite_eq_left h]
      exact (valueBounds ha h).2)
  rw [intervalIntegral.integral_const,smul_eq_mul] at p
  rw [← bandAdd ha l (l+trim) z]
  apply add_le_add_left
  unfold bandValue trim
  unfold trim at p
  linarith only [p]

def ideal (a w : ℝ) :=
  if w ≤ 1886/1000 then bandValue a (max (-41/100) (w-1)) w / 2
  else (bandValue a (2772/1000-w) (1886/1000) +
        bandValue a (w-1) (1886/1000)) / 4

theorem trimBound {a v : ℝ} (ha : 0 < a ∧ a < 1) (hv : -1 < v ∧ v < 1) :
    ideal a (cut v a) ≤ lowReturn v a + (if cut v a = 1886/1000 then 1 else 1/2) := by
  have e : cut v a < 211/100 := by unfold cut; linarith [ha.2,hv.1]
  unfold ideal lowReturn ordinaryStart
  rcases lt_trichotomy (cut v a) (1886/1000) with lt|eq|gt
  · rw [ite_eq_left lt.le,ite_eq_left lt,ite_eq_right lt.ne]
    linarith
  · rw [ite_eq_left eq.le,ite_eq_right (not_lt.mpr eq.ge),ite_eq_left eq,ite_eq_left eq,
      max_eq_right (by linarith : -41/100 ≤ cut v a - 1)]
    linarith only [trimLoss ha (cut v a-1) (by linarith) (by unfold trim; linarith) (cut v a)]
  · rw [ite_eq_right gt.not_ge,ite_eq_right gt.not_gt,ite_eq_right gt.ne',ite_eq_right gt.ne']
    have r : bottom 0 v a = 2772/1000-cut v a+trim := by simp [bottom]; ring
    have l : bottom 1 v a = cut v a-1 := by simp [bottom]
    rw [r,l]
    linarith only [trimLoss ha (2772/1000-cut v a) (by linarith)
      (by unfold trim; linarith) (1886/1000)]

#print axioms trimBound
end
end Signed.Flow
