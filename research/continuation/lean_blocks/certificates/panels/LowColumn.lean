import Vertical
import ZDensity
namespace Signed.Flow
open MeasureTheory Set Filter RimInput AllLengths Error Step
noncomputable section
set_option maxHeartbeats 2000000

def lowCut (b : ℝ) := max 0 (min 1 (U b))
def clipped (b : ℝ) := (Ioc (lowCut b) 1).indicator zDensity

theorem clippedInt (b : ℝ) : IntervalIntegrable (clipped b) volume 0 1 :=
  (intervalIntegrable_iff_integrableOn_Ioc_of_le zero_le_one).mpr
    ((zInt 0 1).1.indicator measurableSet_Ioc)

theorem clippedEq (b : ℝ) :
    (∫ v in (0:ℝ)..1, clipped b v) = ∫ v in lowCut b..1, zDensity v := by
  have l : 0 ≤ lowCut b := le_max_left _ _
  have u : lowCut b ≤ 1 := max_le zero_le_one (min_le_left _ _)
  rw [clipped,intervalIntegral.integral_of_le zero_le_one,setIntegral_indicator measurableSet_Ioc,
    inter_eq_self_of_subset_right (Ioc_subset_Ioc l le_rfl),intervalIntegral.integral_of_le u]

variable {C : Chart} {n : ℕ} {b v : ℝ}
theorem lowColumnPoint (hn : 4 ≤ n)
    (p : ∀ d, 1 ≤ d → d ≤ n+4 → volumeOK C d)
    (hb : -1 < b ∧ b < 1) (ne : b ≠ -1/2)
    (hv : v ∈ Ioo (0:ℝ) 1) (nv : v ≠ U b) :
    unit (n+5)*(mu * clipped b v + bonusFn b v -
      (10^9*(124/100)/2)*gateFn b v) ≤ upperAt C (n+5) b v := by
  rcases lt_or_gt_of_ne nv with h|h
  · have q : v ∉ Ioc (lowCut b) 1 := fun m =>
      (lt_min hv.2 h).not_ge ((le_max_right _ _).trans m.1.le)
    have r : (b,v) ∉ bonusSite := fun m => h.not_gt m.2.2
    rw [clipped,indicator_of_notMem q,bonusFn,indicator_of_notMem r,gateOutside h]
    simp only [mul_zero,add_zero,sub_zero]
    exact measureReal_nonneg
  · let k := ⌊1000*v⌋₊
    have kl : (k:ℝ) ≤ 1000*v := Nat.floor_le (by linarith [hv.1])
    have hk : k < 1000 := by exact_mod_cast (by linarith [hv.2] : (k:ℝ) < 1000)
    have kr : 1000*v < (k:ℝ)+1 := Nat.lt_floor_add_one _
    have ht : 1000*v-k ∈ Icc (0:ℝ) 1 := ⟨sub_nonneg.mpr kl,by linarith⟩
    have e : paramA k (1000*v-k) = v := by unfold paramA; ring
    have q : v ∈ Ioc (lowCut b) 1 :=
      ⟨max_lt hv.1 ((min_le_right _ _).trans_lt h),hv.2.le⟩
    have z := upperWithCosts hn p hb ne hk ht (by rw [e]; exact hv) (by rw [e]; exact h)
    rw [e] at z
    have hv3 : 0 < v ∧ v < 3 := ⟨hv.1,by linarith [hv.2]⟩
    rw [clipped,indicator_of_mem q]
    simp only [zDensity,ite_eq_left hv3,Piece.idx,ite_eq_left (show ⌊1000*v⌋₊ < 1000 from hk),zSamples]
    refine le_trans ?_ z
    apply mul_le_mul_of_nonneg_left _ (unitPos _).le
    change mu * line (Scalar.Z k) (Scalar.Z (k+1)) (1000*v-k) + bonusFn b v - _ ≤ _
    linarith only

theorem lowColumn (hn : 4 ≤ n)
    (p : ∀ d, 1 ≤ d → d ≤ n+4 → volumeOK C d)
    (hb : -1 < b ∧ b < 1) (ne : b ≠ -1/2) :
    unit (n+5)*(mu * (∫ v in lowCut b..1, zDensity v) +
      (∫ v in (0:ℝ)..1, bonusFn b v) - (10^9*(124/100)/2)*(∫ v in (0:ℝ)..1, gateFn b v)) ≤
      ∫ v in (0:ℝ)..1, upperAt C (n+5) b v := by
  have x := (clippedInt b).const_mul mu
  have y := bonusVertical b
  have z := (gateVertical b).const_mul (10^9*(124/100)/2)
  have fi : IntervalIntegrable (upperAt C (n+5) b) volume 0 1 := fiber_int (upperMeas _ _ _) _ _
  have t := exceptOne zero_le_one (((x.add y).sub z).const_mul (unit (n+5))) fi (U b)
    (fun _ hv nv => lowColumnPoint hn p hb ne hv nv)
  rw [intervalIntegral.integral_const_mul,intervalIntegral.integral_sub (x.add y) z,
    intervalIntegral.integral_add x y,intervalIntegral.integral_const_mul,
    intervalIntegral.integral_const_mul,clippedEq] at t
  exact t

#print axioms lowColumnPoint
#print axioms lowColumn
end
end Signed.Flow
