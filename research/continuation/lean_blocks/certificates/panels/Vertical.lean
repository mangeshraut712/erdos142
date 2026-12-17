import BonusFubini
namespace Signed.Flow
open MeasureTheory Set Filter RimInput AllLengths Error GateCost
noncomputable section
set_option maxHeartbeats 1800000

theorem gateExact :
    (∫ b in (-1:ℝ)..1, ∫ v in (0:ℝ)..1, gateFn b v)*10^9*(124/100)/(32*mu) =
      GateCost.integralCost := by
  have h := gateBillExact
  obtain ⟨a,b,c,_⟩ := cuts
  have p := originalInt le_rfl a.le (b.trans c).le
  have q := originalInt a.le b.le c.le
  have r := originalInt (a.trans b).le c.le le_rfl
  unfold originalBill at h
  rw [intervalIntegral.integral_add_adjacent_intervals p q,
    intervalIntegral.integral_add_adjacent_intervals (p.trans q) r] at h
  rw [gateSwap]
  exact h

theorem exceptOne {l u : ℝ} (h : l ≤ u) {f g : ℝ → ℝ}
    (fi : IntervalIntegrable f volume l u) (gi : IntervalIntegrable g volume l u)
    (c : ℝ) (p : ∀ x ∈ Ioo l u, x ≠ c → f x ≤ g x) :
    (∫ x in l..u, f x) ≤ ∫ x in l..u, g x := by
  rw [intervalIntegral.integral_of_le h,intervalIntegral.integral_of_le h]
  apply integral_mono_ae fi.1 gi.1
  rw [← Measure.restrict_congr_set Ioo_ae_eq_Ioc]
  have ne : ∀ᵐ x : ℝ ∂volume, x ≠ c := by
    rw [ae_iff]
    simp
  filter_upwards [ae_restrict_mem measurableSet_Ioo,ae_restrict_of_ae ne] with x hx hn
  exact p x hx hn

theorem rowIntegrable {f : ℝ → ℝ → ℝ}
    (hf : IntegrableOn (Function.uncurry f) (uIoc (-1:ℝ) 1 ×ˢ uIoc (0:ℝ) 1)) :
    IntervalIntegrable (fun b => ∫ v in (0:ℝ)..1, f b v) volume (-1) 1 := by
  have l : (-1:ℝ) ≤ 1 := by norm_num
  simp only [intervalIntegral.integral_of_le zero_le_one,
    intervalIntegrable_iff_integrableOn_Ioc_of_le l]
  change Integrable (Function.uncurry f) (((volume : Measure ℝ).prod volume).restrict (uIoc (-1:ℝ) 1 ×ˢ uIoc (0:ℝ) 1)) at hf
  rw [uIoc_of_le l,uIoc_of_le zero_le_one,← Measure.prod_restrict] at hf
  exact hf.integral_prod_left

theorem colIntegrable {f : ℝ → ℝ → ℝ} {s : Set (ℝ × ℝ)}
    (h : MeasurableSet s) (b : ℝ) (hi : Continuous (f b)) :
    IntervalIntegrable (fun v => s.indicator (Function.uncurry f) (b,v)) volume 0 1 := by
  rw [intervalIntegrable_iff_integrableOn_Ioc_of_le zero_le_one]
  have e : (fun v => s.indicator (Function.uncurry f) (b,v)) =
      (Prod.mk b ⁻¹' s).indicator (f b) := by
    funext v
    by_cases hv : (b,v) ∈ s
    · rw [indicator_of_mem hv,indicator_of_mem (show v ∈ Prod.mk b ⁻¹' s from hv)]
      rfl
    · rw [indicator_of_notMem hv,indicator_of_notMem (show v ∉ Prod.mk b ⁻¹' s from hv)]
  rw [e]
  exact (hi.intervalIntegrable 0 1).1.indicator ((measurable_const.prodMk measurable_id) h)

theorem bonusVertical (b : ℝ) : IntervalIntegrable (bonusFn b) volume 0 1 :=
  colIntegrable (f:=fun _ => extraZ) bonusMeas b extraCont

theorem gateVertical (b : ℝ) : IntervalIntegrable (gateFn b) volume 0 1 :=
  colIntegrable domainMeas b
    (continuousDel.comp (continuous_const.prodMk continuous_id))

theorem gateOutside {b v : ℝ} (h : v < U b) : gateFn b v = 0 := by
  apply indicator_of_notMem
  intro p
  have q : b ≤ B v 0 := p.2.2
  unfold B at q
  unfold U at h
  linarith

#print axioms gateExact
#print axioms exceptOne
#print axioms rowIntegrable
#print axioms bonusVertical
#print axioms gateVertical
#print axioms gateOutside
end
end Signed.Flow
