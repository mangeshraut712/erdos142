import JumpBound
namespace Signed.Flow
open MeasureTheory Step Set AllLengths RimInput Error
noncomputable section
set_option maxHeartbeats 1800000

def cum := cumulative Scalar.Gval
def ar := Step.area Scalar.Gval

theorem slopes {x y : ℝ} (h : x ≤ y) (hy : y ≤ 51/100) :
    0 ≤ cum y - cum x ∧ cum y - cum x ≤ 1030000*(y-x) := by
  have a : 0 ≤ excess x := le_max_left _ _
  have b : excess x ≤ excess y := max_le_max le_rfl (sub_le_sub h le_rfl)
  have c : excess y ≤ 67/1000 := by unfold excess; apply max_le <;> linarith
  have de : excess y - excess x ≤ y-x := by
    have t : x-443/1000 ≤ excess x := le_max_right _ _
    rw [sub_le_iff_le_add]
    exact max_le (by linarith) (by linarith)
  have f : 0 ≤ tailMass y-tailMass x := by
    apply sub_nonneg.mpr
    unfold tailMass
    gcongr
  have g : tailMass y-tailMass x ≤ 1026000*(excess y-excess x) := by
    have p := mul_nonneg (sub_nonneg.mpr b) (by linarith : 0 ≤ 134/1000-excess x-excess y)
    unfold tailMass
    linarith only [p, b]
  have l := (smallSlopes h).1
  have z : smallMass Scalar.Gval y - smallMass Scalar.Gval x ≤
      762455*((y-x)-(excess y-excess x)) := by
    have q (t : ℝ) : smallMass Scalar.Gval (min t (443/1000)) = smallMass Scalar.Gval t := by
      unfold smallMass
      refine Finset.sum_congr rfl fun i hi => ?_
      have p := Finset.mem_range.mp hi
      have eq (j : ℕ) (hj : j ≤ 886) : clipped (min t (443/1000)) j = clipped t j := by
        have l' : (j:ℝ) ≤ 886 := by exact_mod_cast hj
        unfold clipped edge
        rw [min_assoc,min_eq_right (by linarith : (j:ℝ)/2000 ≤ 443/1000)]
      rw [eq _ (by omega),eq _ (by omega)]
    have e := (smallSlopes (min_le_min h (le_refl (443/1000:ℝ)))).2
    rw [q,q] at e
    have w (t : ℝ) : min t (443/1000) = t-excess t := by
      unfold excess
      rcases le_total t (443/1000) with u|u
      · rw [min_eq_left u,max_eq_left (sub_nonpos.mpr u),sub_zero]
      · rw [min_eq_right u,max_eq_right (sub_nonneg.mpr u)]
        ring
    rw [w,w] at e
    linarith only [e]
  unfold cum cumulative
  constructor <;> linarith only [l,f,g,z,de,h]

theorem cumIntegral (x y : ℝ) : (∫ t in x..y, cum t) = ar y-ar x := by
  unfold cum cumulative ar Step.area
  rw [intervalIntegral.integral_add ((smallContinuous _).intervalIntegrable _ _)
    (tailContinuous.intervalIntegrable _ _),smallInt,largeInt]
  ring

theorem arBetween {x y : ℝ} (h : x ≤ y) (hy : y ≤ 51/100) :
    (y-x)*cum x ≤ ar y-ar x ∧ ar y-ar x ≤ (y-x)*cum y := by
  have c : Continuous cum := (smallContinuous _).add tailContinuous
  have f := intervalIntegral.integral_mono_on_of_le_Ioo h (intervalIntegrable_const (c:=cum x))
    (c.intervalIntegrable _ _) (fun t p => sub_nonneg.mp (slopes p.1.le (p.2.le.trans hy)).1)
  have g := intervalIntegral.integral_mono_on_of_le_Ioo h (c.intervalIntegrable _ _)
    (intervalIntegrable_const (c:=cum y)) (fun t p => sub_nonneg.mp (slopes p.2.le hy).1)
  rw [intervalIntegral.integral_const,smul_eq_mul,cumIntegral] at f g
  exact ⟨f,g⟩

theorem arTangent {x y : ℝ} (hx : x ≤ 51/100) (hy : y ≤ 51/100) :
    0 ≤ ar y-ar x-(y-x)*cum x ∧
      ar y-ar x-(y-x)*cum x ≤ 1030000*(y-x)^2 := by
  rcases le_total x y with h|h
  · obtain ⟨a,b⟩ := arBetween h hy
    have q := mul_le_mul_of_nonneg_left (slopes h hy).2 (sub_nonneg.mpr h)
    constructor <;> linarith only [a,b,q]
  · obtain ⟨a,b⟩ := arBetween h hx
    have q := mul_le_mul_of_nonneg_left (slopes h hx).2 (sub_nonneg.mpr h)
    constructor <;> linarith only [a,b,q]

#print axioms arTangent
end
end Signed.Flow
