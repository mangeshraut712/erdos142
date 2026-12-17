import GateCostLink
import Mathlib.MeasureTheory.Integral.Prod
namespace Signed.Flow
open MeasureTheory Set RimInput AllLengths GateCost
noncomputable section
set_option maxHeartbeats 2400000
set_option maxRecDepth 15000

def gateDomain : Set (ℝ × ℝ) := {z | z.2 ∈ Ioc start finish ∧
    z.1 ∈ Ioc (B z.2 (width z.2)) (B z.2 0)}
def gateFn (b v : ℝ) := gateDomain.indicator (Function.uncurry deletion) (b,v)

theorem domainMeas : MeasurableSet gateDomain := by
  have g : Continuous (fun z : ℝ × ℝ => B z.2 (width z.2)) := by
    unfold B width GateCost.cap D0 V; fun_prop
  have h : Continuous (fun z : ℝ × ℝ => B z.2 0) := by unfold B; fun_prop
  exact (measurable_snd measurableSet_Ioc).inter
    ((isOpen_lt g continuous_fst).measurableSet.inter (isClosed_le continuous_fst h).measurableSet)

theorem continuousDel : Continuous (Function.uncurry deletion) := by
  have e (v : ℝ) : density v = poly (29/100-7/100*v) (156/100) 0 0 := by
    funext s; unfold density poly; ring
  change Continuous (fun z : ℝ × ℝ => deletion z.1 z.2)
  unfold deletion
  simp_rw [e,integralPoly]
  unfold anti gate D0 V U
  fun_prop

theorem rectangleInt :
    IntegrableOn (Function.uncurry gateFn) (uIoc (-1:ℝ) 1 ×ˢ uIoc (0:ℝ) 1) := by
  rw [uIoc_of_le (by norm_num : (-1:ℝ) ≤ 1),uIoc_of_le (by norm_num : (0:ℝ) ≤ 1)]
  have p : IntegrableOn (Function.uncurry deletion) (Icc (-1:ℝ) 1 ×ˢ Icc (0:ℝ) 1) :=
    continuousDel.continuousOn.integrableOn_compact (isCompact_Icc.prod isCompact_Icc)
  exact (p.mono_set (Set.prod_mono Ioc_subset_Icc_self Ioc_subset_Icc_self)).indicator domainMeas

theorem originalHorizontal (v : ℝ) :
    (∫ b in (-1:ℝ)..1, gateFn b v) = (Ioc start finish).indicator originalGate v := by
  rw [intervalIntegral.integral_of_le (by norm_num : (-1:ℝ) ≤ 1)]
  by_cases h : v ∈ Ioc start finish
  · have a := (GateCost.bounds h.1.le h.2).2.1
    have l : -1 ≤ B v (width v) := by
      have t : width v ≤ v-start := min_le_left _ _
      unfold start at t
      unfold B
      linarith
    have u : B v 0 ≤ 1 := by
      have t := h.2.trans_lt cuts.2.2.2
      unfold B
      linarith
    have p : B v (width v) ≤ B v 0 := by unfold B; linarith
    have e : (fun b => gateFn b v) =
        (Ioc (B v (width v)) (B v 0)).indicator (fun b => deletion b v) := by
      funext b
      simp only [gateFn,indicator,gateDomain,mem_ofPred_eq,h,true_and,Function.uncurry]
    rw [e,setIntegral_indicator measurableSet_Ioc,
      Set.inter_eq_self_of_subset_right (Ioc_subset_Ioc l u),indicator_of_mem h,
      originalGate,intervalIntegral.integral_of_le p]
  · have e : (fun b => gateFn b v) = fun _ => 0 := by
      funext b
      exact indicator_of_notMem (fun g => h g.1) _
    rw [e,indicator_of_notMem h]
    simp

theorem originalVertical {b v : ℝ} (hb : -1/2 < b) (hv : U b < v) :
    gateFn b v = deletion b v := by
  by_cases h : D0 v < gate b v
  · have t := GateCost.support hb.le hv.le le_rfl h
    have e : 0 < GateCost.cap v-28/100*(v-U b) := by
      change D0 v < D0 v + max 0 (GateCost.cap v-28/100*(v-U b)) at h
      exact (lt_max_iff.mp (by linarith : 0 < max 0 (GateCost.cap v-28/100*(v-U b)))).resolve_left (lt_irrefl _)
    have l : start < U b := by unfold start U; linarith
    have p : v-U b < width v := lt_min (by linarith) (by linarith)
    have q : (b,v) ∈ gateDomain := by
      refine ⟨⟨l.trans hv,t.2.1⟩,?_⟩
      change b ∈ Ioc (B v (width v)) (B v 0)
      unfold B
      unfold U at p hv
      constructor <;> linarith
    exact indicator_of_mem q _
  · have j : gate b v = D0 v :=
      le_antisymm (le_of_not_gt h) (le_add_of_nonneg_right (le_max_left _ _))
    have g : deletion b v = 0 := by rw [deletion,j,intervalIntegral.integral_same]
    simp [gateFn,indicator,Function.uncurry,g]

theorem gateSwap :
    (∫ b in (-1:ℝ)..1, ∫ v in (0:ℝ)..1, gateFn b v) = ∫ v in start..finish, originalGate v := by
  have l : (0:ℝ) ≤ start := by norm_num [start]
  have u : finish ≤ 1 := by linarith [cuts.2.2.2]
  have p : start ≤ finish := (cuts.1.trans (cuts.2.1.trans cuts.2.2.1)).le
  rw [intervalIntegral_intervalIntegral_swap rectangleInt]
  simp_rw [originalHorizontal]
  rw [intervalIntegral.integral_of_le zero_le_one,setIntegral_indicator measurableSet_Ioc,
    Set.inter_eq_self_of_subset_right (Ioc_subset_Ioc l u),intervalIntegral.integral_of_le p]

theorem gateTotal :
    (∫ b in (-1:ℝ)..1, ∫ v in (0:ℝ)..1, gateFn b v)*10^9*(124/100)/(32*mu) ≤ 16795 := by
  have h := gateBill
  obtain ⟨a,b,c,_⟩ := cuts
  have p := originalInt le_rfl a.le (b.trans c).le
  have q := originalInt a.le b.le c.le
  have r := originalInt (a.trans b).le c.le le_rfl
  unfold originalBill at h
  rw [intervalIntegral.integral_add_adjacent_intervals p q,
    intervalIntegral.integral_add_adjacent_intervals (p.trans q) r] at h
  rw [gateSwap]
  exact h

#print axioms originalVertical
#print axioms gateTotal
end
end Signed.Flow

namespace Signed.Flow
open MeasureTheory Set RimInput AllLengths Error
noncomputable section
set_option maxHeartbeats 2000000

theorem gateInactive {b v : ℝ} (hb : b ≤ -1/2) : gateFn b v = 0 := by
  have t : GateCost.width v ≤ v-GateCost.start := min_le_left _ _
  have l : -1/2 ≤ B v (GateCost.width v) := by
    unfold GateCost.start at t
    unfold B
    linarith
  apply indicator_of_notMem
  intro h
  have p : B v (GateCost.width v) < b := h.2.1
  linarith

def signedBonus (b v : ℝ) :=
  if b < -1/2 then signedWin (cut v 0) (V v) else 0

theorem upperLowPaid {C : Chart} {n : ℕ} (hn : 4 ≤ n)
    (p : ∀ d, 1 ≤ d → d ≤ n+4 → volumeOK C d)
    {b : ℝ} (hb : -1 < b ∧ b < 1) (ne : b ≠ -1/2)
    {k : ℕ} (hk : k < 1000) {t : ℝ} (ht : t ∈ Icc (0:ℝ) 1)
    (hv : 0 < paramA k t ∧ paramA k t < 1) (u : U b < paramA k t) :
    unit (n+5)*(mu * line (Scalar.Z k) (Scalar.Z (k+1)) t + 482 + signedBonus b (paramA k t)
      - (10^9*(124/100)*gateFn b (paramA k t))/2) ≤ upperAt C (n+5) b (paramA k t) := by
  refine le_trans ?_ (gateProfile hn p hb hk ht hv u)
  apply mul_le_mul_of_nonneg_left _ (unitPos _).le
  rcases lt_or_gt_of_ne ne with h|h
  · simp [gateInactive h.le,correction,signedBonus,h]
  · rw [signedBonus,ite_eq_right h.not_gt,originalVertical h u]
    linarith only [charge h.le u.le hv]

#check upperLowPaid
#print axioms upperLowPaid
end
end Signed.Flow
