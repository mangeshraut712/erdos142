import FlowSeed
import UpperVolume
namespace Signed.Flow
open AllLengths RimInput MeasureTheory Set Filter Step
noncomputable section
set_option maxHeartbeats 1600000

theorem highSub (C : Chart) (j : ℕ) (hj : 3 ≤ j) :
    HighRegion C j ⊆ massRegion C (j+2) := by
  have e : (tower C (j+2-1)).F = terminal C (tower C j).Z (tower C j).prev := by
    change (advance C (j+2) (tower C j)).F = _
    simp only [advance,ite_eq_right (show ¬ j+2 ≤ 4 by omega)]
  unfold massRegion region
  rw [e]
  exact interior_mono (fun _ h => Or.inr h)

theorem outerSeed (C : Chart) (n : ℕ) (hn : 2 ≤ n) (b : ℝ) (hb : b ∈ Ioo (-1:ℝ) 1) :
    amp n / 8 ≤ outerMass C (n+1) b := by
  let f := amount (n+1) (tower C (n+1)).Z b
  have int : ∀ l u, IntervalIntegrable f volume l u := amount_int _ _ _
  have p := intervalIntegral.integral_mono_on_of_le_Ioo (by norm_num : (2:ℝ) ≤ 5/2)
    (intervalIntegrable_const (c:=amp n)) (int _ _) (by
      intro v hv
      have r := allZ C n b v hb ⟨by linarith [hv.1],by linarith [hv.2]⟩
      rwa [state,ite_eq_left hv.2.le] at r)
  have q := p.trans (intervalIntegral.integral_mono_interval le_rfl (by norm_num)
    (by norm_num : (5/2:ℝ) ≤ 3) (Eventually.of_forall fun _ => measureReal_nonneg) (int _ _))
  rw [intervalIntegral.integral_const,smul_eq_mul] at q
  refine le_trans ?_ (upperSlice C (n+1) (by omega) hb (by norm_num : (1:ℝ) ≤ 2)
    (by unfold U; linarith [hb.2]) (by norm_num))
  change _ ≤ (∫ t in (2:ℝ)..3, f t)/4
  linarith only [q]

theorem massFlow (C : Chart) (n : ℕ) (hn : 2 ≤ n) :
    amp n / 16 ≤ volume.real (massRegion C (n+3)) := by
  have p := intervalIntegral.integral_mono_on_of_le_Ioo (by norm_num : (-1:ℝ) ≤ 1)
    (intervalIntegrable_const (c:=amp n/8)) (outerInt C (n+1) _ _) (outerSeed C n hn)
  rw [intervalIntegral.integral_const,smul_eq_mul] at p
  refine le_trans ?_ (measureReal_mono (highSub C (n+1) (by omega)) (measure_ne_top _ _))
  linarith only [p,highIntegral C (n+1)]

theorem seedLimit (n : ℕ) (hn : n ≤ 74) : scale*mu^(n+3) ≤ amp n / 16 := by
  have r : 1 ≤ mu*(100/33) := by norm_num [mu]
  have e : scale * mu^3 * (mu*(100/33))^74 ≤ (1/20:ℝ)/16 := by norm_num [mu,scale]
  have m := (mul_le_mul_of_nonneg_left (pow_le_pow_right₀ r hn)
    (by norm_num [scale,mu] : 0 ≤ scale*mu^3)).trans e
  rw [mul_pow] at m
  apply le_of_mul_le_mul_right _ (show (0:ℝ)<(100/33)^n by positivity)
  unfold amp
  rw [pow_add,div_mul_eq_mul_div,mul_assoc (1/20:ℝ),← mul_pow,
    show (33/100:ℝ)*(100/33)=1 by norm_num,one_pow]
  linarith only [m]

theorem massStart (C : Chart) (d : ℕ) (hd : 1 ≤ d) (hu : d ≤ 77) :
    scale * mu^d ≤ volume.real (massRegion C d) := by
  by_cases b : d ≤ 41
  · exact massInitial C d hd b
  obtain ⟨n,rfl⟩ : ∃ n, d=n+3 := ⟨d-3,by omega⟩
  exact (seedLimit n (by omega)).trans (massFlow C n (by omega))

#check massStart
#print axioms massFlow
#print axioms massStart
end
end Signed.Flow
