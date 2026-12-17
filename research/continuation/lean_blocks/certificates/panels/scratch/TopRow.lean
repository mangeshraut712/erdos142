import HighPanel
import LowColumn
namespace Signed.Flow
open MeasureTheory Set Filter RimInput AllLengths Error
noncomputable section
set_option maxHeartbeats 2400000

def HighZ (C : Chart) (j : ℕ) : Prop :=
  ∀ b v : ℝ, -1 < b ∧ b < 1 → U b < v → 1 < v ∧ v < 3 →
    unit (j+1)*zDensity v ≤ amount j (tower C j).Z b v

def topRow (b : ℝ) := zTail (U b)

theorem topContinuous : Continuous topRow :=
  zTailCont.comp (show Continuous U by unfold U; fun_prop)

theorem topArea : area hPanel 2000 = 1000*(∫ b in (-1:ℝ)..1, topRow b) := by
  have eq (k : ℕ) : (∫ t in (0:ℝ)..1, hPanel k t) =
      1000*(∫ b in gridA k..gridA (k+1), topRow b) := by
    have e : hPanel k = fun t => topRow (1/1000*t+gridA k) := by
      funext t
      unfold hPanel topRow panelArg
      rw [show 1/1000*t+gridA k = gridA k+t/1000 by ring]
    rw [e,intervalIntegral.integral_comp_mul_add topRow (by norm_num : (1/1000:ℝ) ≠ 0),smul_eq_mul,
      show 1/1000*(0:ℝ)+gridA k = gridA k by ring,
      show 1/1000*(1:ℝ)+gridA k = gridA (k+1) by unfold gridA; push_cast; ring]
    norm_num
  have h := intervalIntegral.sum_integral_adjacent_intervals (a:=gridA) (n:=2000)
    (fun _ _ => topContinuous.intervalIntegrable _ _)
  unfold area
  simp_rw [eq]
  rw [← Finset.mul_sum,h,show gridA 0 = -1 by norm_num [gridA],
    show gridA 2000 = 1 by norm_num [gridA]]

theorem topSplit (b : ℝ) :
    topRow b = (∫ v in lowCut b..1, zDensity v) + zTail (max 1 (U b)) := by
  unfold topRow lowCut
  rw [zTailClip]
  rcases le_total (U b) 1 with h|h
  · rw [max_eq_left h,min_eq_right h]
    exact (intervalIntegral.integral_add_adjacent_intervals (zInt _ _) (zInt _ _)).symm
  · rw [max_eq_right h,min_eq_left h,max_eq_right zero_le_one,
      max_eq_right (zero_le_one.trans h),intervalIntegral.integral_same,zero_add]

variable {C : Chart} {j n : ℕ} {b : ℝ}

theorem highColumn (hj : 2 ≤ j) (p : HighZ C j) (hb : -1 < b ∧ b < 1) :
    unit (j+1)*zTail (max 1 (U b)) ≤ ∫ v in (1:ℝ)..3, upperAt C j b v := by
  have l : (1:ℝ) ≤ max 1 (U b) := le_max_left _ _
  have u : max 1 (U b) ≤ 3 := max_le (by norm_num) (by unfold U; linarith [hb.2])
  have fi (a : ℝ) : IntervalIntegrable (upperAt C j b) volume a 3 :=
    fiber_int (upperMeas _ _ _) _ _
  have e := intervalIntegral.integral_mono_on_of_le_Ioo u
    ((zInt _ _).const_mul (unit (j+1))) (fi _) (by
      intro v hv
      have g := (le_max_right (1:ℝ) _).trans_lt hv.1
      have w := l.trans_lt hv.1
      refine (p b v hb g ⟨w,hv.2⟩).trans (measureReal_mono ?_ (measure_ne_top _ _))
      intro x hx
      exact feedSub C j hj ⟨(b,v,x),⟨hb,⟨g,w⟩,hx⟩,rfl⟩)
  rw [intervalIntegral.integral_const_mul] at e
  exact e.trans (intervalIntegral.integral_mono_interval l u le_rfl
    (Eventually.of_forall (fun _ => measureReal_nonneg)) (fi _))

theorem highBoth (hn : 4 ≤ n) (p : ∀ d, 1 ≤ d → d ≤ n+4 → volumeOK C d)
    (z : HighZ C (n+5)) (hb : -1 < b ∧ b < 1) (ne : b ≠ -1/2) :
    unit (n+5)*(mu * topRow b + (∫ v in (0:ℝ)..1, bonusFn b v)
      - (10^9*(124/100)/2)*(∫ v in (0:ℝ)..1, gateFn b v)) ≤
      4 * outerMass C (n+5) b := by
  have f (x y : ℝ) : IntervalIntegrable (upperAt C (n+5) b) volume x y :=
    fiber_int (upperMeas _ _ _) _ _
  have m : (∫ v in (0:ℝ)..3, upperAt C (n+5) b v)/4 ≤ outerMass C (n+5) b :=
    sector (upperMeas C (n+5) b) (by norm_num) (by norm_num) le_rfl (f _ _) (fun _ _ => le_rfl)
  rw [← intervalIntegral.integral_add_adjacent_intervals (f 0 1) (f 1 3)] at m
  have e := highColumn (by omega) z hb
  rw [show unit (n+5+1) = unit (n+5)*mu by unfold unit; rw [pow_succ mu (n+5),mul_assoc]] at e
  rw [topSplit]
  linarith only [lowColumn hn p hb ne,e,m]

#print axioms topArea
#print axioms highColumn
#print axioms highBoth
end
end Signed.Flow
