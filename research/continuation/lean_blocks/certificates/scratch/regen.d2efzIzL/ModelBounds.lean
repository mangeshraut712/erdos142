import LowWindow
import Mathlib.MeasureTheory.Function.Floor
namespace Signed.Flow
open MeasureTheory AllLengths RimInput Set Filter Step Major
noncomputable section
set_option maxHeartbeats 2200000

theorem valueBounds {a t : ℝ} (ha : 0 < a ∧ a < 1) (ht : 0 < t ∧ t < 1) :
    0 ≤ value a t ∧ value a t ≤ 2000000000 := by
  let i := ⌊100*(a+1)⌋₊
  let k := ⌊1000*t⌋₊
  have il : (i:ℝ) ≤ 100*(a+1) := Nat.floor_le (by linarith [ha.1])
  have kl : (k:ℝ) ≤ 1000*t := Nat.floor_le (by linarith [ht.1])
  have hi : i < 200 := by exact_mod_cast (by linarith [ha.2] : (i:ℝ) < 200)
  have hk : k < 1000 := by exact_mod_cast (by linarith [ht.2] : (k:ℝ) < 1000)
  have ir : 100*(a+1) < (i:ℝ)+1 := Nat.lt_floor_add_one _
  have kr : 1000*t < (k:ℝ)+1 := Nat.lt_floor_add_one _
  let x := 100*(a+1)-i
  let y := 1000*t-k
  have hx : x ∈ Icc (0:ℝ) 1 := ⟨sub_nonneg.mpr il,by unfold x; linarith⟩
  have hy : y ∈ Icc (0:ℝ) 1 := ⟨sub_nonneg.mpr kl,by unfold y; linarith⟩
  have e (v : ℝ) : Major.blend (fun _ _ => v) i k x y = v := by
    unfold Major.blend Error.line
    ring
  have l : Major.blend (fun _ _ => 0) i k x y ≤ Major.blend tab i k x y :=
    inherit_bound hx hy (by intros; unfold tab; positivity)
  have u : Major.blend tab i k x y ≤ Major.blend (fun _ _ => 2) i k x y :=
    inherit_bound hx hy (by intros; apply tabBound <;> omega)
  rw [e] at l u
  change 0 ≤ 10^9 * Major.blend tab i k x y ∧ 10^9 * Major.blend tab i k x y ≤ 2000000000
  constructor <;> linarith only [l,u]

theorem valueMeas (a : ℝ) : Measurable (value a) := by
  let i := ⌊100*(a+1)⌋₊
  let col (t : ℝ) := ⌊1000*t⌋₊
  have cm : Measurable col := (show Measurable (fun t : ℝ => 1000*t) by fun_prop).nat_floor
  have f (j : ℕ) : Measurable (fun t => tab j (col t)) :=
    (measurable_of_countable (tab j)).comp cm
  have g (j : ℕ) : Measurable (fun t => tab j (col t+1)) :=
    (measurable_of_countable (fun k => tab j (k+1))).comp cm
  have h : Measurable (fun t => 1000*t - (col t:ℝ)) := by fun_prop
  change Measurable (fun t => (10:ℝ)^9 * Major.blend tab i (col t)
    (100*(a+1)-i) (1000*t-col t))
  have row (j : ℕ) : Measurable (fun t =>
      Error.line (tab j (col t)) (tab j (col t+1)) (1000*t-col t)) :=
    ((measurable_const.sub h).mul (f j)).add (h.mul (g j))
  exact measurable_const.mul ((measurable_const.mul (row i)).add
    (measurable_const.mul (row (i+1))))

def negativeValue (a t : ℝ) := 500 * cumulative Scalar.Gval (cut a t) / mu

theorem negContinuous (a : ℝ) : Continuous (negativeValue a) := by
  have c : Continuous (cumulative Scalar.Gval) := (smallContinuous _).add tailContinuous
  unfold negativeValue cut
  fun_prop

theorem modelMeas (a : ℝ) : Measurable (model a) := by
  have c : MeasurableSet {t : ℝ | 0 < t ∧ t < 1} := measurableSet_Ioo
  exact Measurable.ite measurableSet_Iio (negContinuous a).measurable
    (Measurable.ite c (valueMeas a)
      (Measurable.ite measurableSet_Ioi measurable_const measurable_const))

theorem modelInt {a : ℝ} (ha : 0 < a ∧ a < 1) (l u : ℝ) :
    IntervalIntegrable (model a) volume l u := by
  have c : Continuous (fun t => |negativeValue a t| + 2000000000) :=
    (negContinuous a).abs.add continuous_const
  apply (c.intervalIntegrable l u).mono_fun
  · exact (modelMeas a).aestronglyMeasurable
  · refine Eventually.of_forall fun t => ?_
    simp only [Real.norm_eq_abs]
    have nn := abs_nonneg (negativeValue a t)
    rw [abs_of_nonneg (show 0 ≤ |negativeValue a t|+2000000000 by linarith)]
    unfold model
    split
    · change |negativeValue a t| ≤ _
      linarith
    · split
      · next h =>
        obtain ⟨l',u'⟩ := valueBounds ha h
        rw [abs_of_nonneg l']
        linarith
      · split <;> norm_num [Profiles.freeFloor] <;> linarith
#print axioms modelInt
end
end Signed.Flow
