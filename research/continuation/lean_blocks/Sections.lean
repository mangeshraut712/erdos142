import Concrete
import Mathlib.MeasureTheory.Integral.Prod
namespace Signed
open MeasureTheory AllLengths Set
noncomputable section

local instance unitProbability : IsProbabilityMeasure (volume : Measure UnitAddCircle) :=
  ⟨UnitAddCircle.measure_univ⟩

variable {d : ℕ}
def insert (d : ℕ) : UnitAddCircle × Torus d ≃ᵐ Torus (d+1) :=
  (MeasurableEquiv.piFinSuccAbove (fun _ : Fin (d+1) => UnitAddCircle) 0).symm

def fiber (A : Set (Torus (d+1))) (t : UnitAddCircle) : Set (Torus d) :=
  {x | insert d (t,x) ∈ A}

theorem pad_insert (t : ℝ) (x : Torus d) :
    pad (insert d (ang t,x)) = push t (pad x) := by
  funext i
  cases i with
  | zero => simp [pad,insert,push,MeasurableEquiv.piFinSuccAbove_symm_apply]
  | succ i =>
    by_cases h : i < d
    · simp [pad,insert,push,h,MeasurableEquiv.piFinSuccAbove_symm_apply]
      change Fin.cons (α := fun _ : Fin (d+1) => UnitAddCircle) (ang t) x (Fin.succ ⟨i,h⟩) = _
      rw [Fin.cons_succ]
    · simp [pad,push,h]

theorem circle_slice (A : Set (Torus (d+1))) (ha : MeasurableSet A) :
    volume.real A = ∫ t : UnitAddCircle, volume.real (fiber A t) := by
  let E := insert d
  let B := E ⁻¹' A
  have hb : MeasurableSet B := E.measurable ha
  have hp : MeasurePreserving E (volume.prod volume) volume :=
    MeasurePreserving.symm _ (volume_preserving_piFinSuccAbove (fun _ : Fin (d+1) =>
      UnitAddCircle) 0)
  rw [Measure.real_def,← hp.measure_preimage ha.nullMeasurableSet,
    Measure.prod_apply hb]
  exact (integral_toReal (measurable_measure_prodMk_left hb).aemeasurable
    (Filter.Eventually.of_forall fun x => measure_lt_top (volume : Measure (Torus d))
      (Prod.mk x ⁻¹' B))).symm

theorem quarter (f : UnitAddCircle → ℝ) (a : ℝ) :
    (∫ t in a..a+4, f (ang t)) = 4 * ∫ u : UnitAddCircle, f u := by
  have h := intervalIntegral.integral_comp_div (a := a) (b := a+4)
    (fun x : ℝ => f (x : UnitAddCircle)) (by norm_num : (4:ℝ) ≠ 0)
  rw [show (a+4)/4 = a/4+1 by ring,
    intervalIntegral.integral_of_le (by linarith : a/4 ≤ a/4+1),
    UnitAddCircle.integral_preimage,smul_eq_mul] at h
  exact h

theorem real_slice (A : Set (Torus (d+1))) (ha : MeasurableSet A) (a : ℝ) :
    volume.real A = (∫ t in a..a+4, volume.real (fiber A (ang t))) / 4 := by
  rw [circle_slice A ha,quarter (fun t => volume.real (fiber A t)) a]
  ring

theorem two_slice (A : Set (Torus (d+2))) (ha : MeasurableSet A) (a b : ℝ) :
    16 * volume.real A = ∫ u in a..a+4, ∫ v in b..b+4,
      volume.real (fiber (fiber A (ang u)) (ang v)) := by
  have hm (u) : MeasurableSet (fiber A u) :=
    (insert (d+1)).measurable.comp (measurable_const.prodMk measurable_id) ha
  have he (u) : (∫ v in b..b+4, volume.real (fiber (fiber A (ang u)) (ang v))) =
      4 * volume.real (fiber A (ang u)) := by
    linarith only [real_slice _ (hm (ang u)) b]
  simp_rw [he]
  rw [intervalIntegral.integral_const_mul]
  linarith only [real_slice A ha a]

#print axioms pad_insert
#print axioms two_slice
end
end Signed
