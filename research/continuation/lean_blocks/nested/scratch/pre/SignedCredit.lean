import AreaScaling
namespace Signed.Step
open AllLengths RimInput MeasureTheory Scalar
noncomputable section
set_option maxHeartbeats 1800000

structure Earlier (C : Chart) (n : ℕ) : Prop where
  start : 4 ≤ n
  ordinary : LowX C n
  preceding : LowX C (n+3)
  free₀ : scale * mu^n ≤ volume.real (massRegion C n)
  free₁ : scale * mu^(n+1) ≤ volume.real (massRegion C (n+1))

def TableLower : Prop := ∀ i < 886, Gval i ≤ formula i

def PSlice (C : Chart) (n : ℕ) (v : ℝ) := amount (n+4) (tower C (n+4)).P v

variable {C : Chart} {n : ℕ} {v : ℝ}
theorem lowerIntegral (h : Earlier C n) (hv : -1 < v ∧ v < 1)
    {b : ℕ → ℕ} (hb : ∀ i < 886, b i ≤ formula i) {l u : ℝ} (hl : l ≤ u) (hu : u ≤ 0) :
    factor (n+4) / 3 * (area b (cut v u) - area b (cut v l)) ≤
      ∫ w in l..u, PSlice C n v w := by
  have c : Continuous (fun w => factor (n+4) / 2 * cumulative b (cut v w)) := by
    have q : Continuous (cumulative b) := (smallContinuous b).add tailContinuous
    exact continuous_const.mul (q.comp (show Continuous (cut v) by unfold cut; fun_prop))
  have comparison (w : ℝ) (hw : w ∈ Set.Ioo l u) :
      factor (n+4) / 2 * cumulative b (cut v w) ≤ PSlice C n v w := by
    rw [div_mul_eq_mul_div]
    exact negativeSection h.start (fromEarlier h.ordinary h.free₀ h.free₁)
      h.preceding hb hv (hw.2.trans_le hu)
  have bnd := intervalIntegral.integral_mono_on_of_le_Ioo hl (c.intervalIntegrable _ _)
    (amount_int _ _ _ _ _) comparison
  rw [intervalIntegral.integral_const_mul,cutIntegral] at bnd
  exact (le_of_eq (by ring)).trans bnd

theorem directCredit (h : Earlier C n) (hv : -1 < v ∧ v < 1)
    {l u : ℝ} (hl : l ≤ u) (hu : u ≤ 0) :
    factor (n+4) / 3 * (area formula (cut v u) - area formula (cut v l)) ≤
      ∫ w in l..u, PSlice C n v w :=
  lowerIntegral h hv (fun _ _ => le_rfl) hl hu

theorem normalized (d : ℕ) :
    unit (d+1) * (1000/(3*(563/1000))) ≤ factor d / 3 := by
  have e : unit (d+1) = unit d * mu := by unfold unit; rw [pow_succ mu d,mul_assoc]
  rw [e]
  unfold factor mu
  linarith only [unitPos d]

theorem tableCredit (h : Earlier C n) (hb : TableLower)
    (hv : -1 < v ∧ v < 1) (z s : ℕ) (hz : cut v 0 = micro z) :
    unit (n+5) * (negative z s:ℝ) ≤ ∫ w in -micro s..0, PSlice C n v w := by
  have sn : 0 ≤ micro s := by unfold micro; positivity
  have c := lowerIntegral h hv hb (neg_nonpos.mpr sn) le_rfl
  have e : cut v (-micro s) = micro z - 3*micro s/2 := by rw [← hz]; unfold cut; ring
  rw [hz,e] at c
  refine le_trans ?_ c
  refine le_trans (mul_le_mul_of_nonneg_left (rounded z s) (unitPos _).le) ?_
  rw [← mul_assoc]
  exact mul_le_mul_of_nonneg_right (normalized (n+4))
    (sub_nonneg.mpr (areaMono Gval (by linarith)))

#check directCredit
#check tableCredit
#print axioms directCredit
#print axioms tableCredit
end
end Signed.Step
