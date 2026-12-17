import SignedTop
import GateFubini
namespace Signed.Flow
open MeasureTheory Set RimInput AllLengths Error
noncomputable section
set_option maxHeartbeats 2200000

def bonusSite := {z : ℝ × ℝ | -1 < z.1 ∧ z.1 < -1/2 ∧ U z.1 < z.2}
def bonusFn (b v : ℝ) := bonusSite.indicator (fun z => extraZ z.2) (b,v)

theorem bonusMeas : MeasurableSet bonusSite :=
  ((isOpen_lt continuous_const continuous_fst).inter
    ((isOpen_lt continuous_fst continuous_const).inter
      (isOpen_lt (show Continuous (fun z : ℝ × ℝ => U z.1) by unfold U; fun_prop)
        continuous_snd))).measurableSet

theorem bonusInt :
    IntegrableOn (Function.uncurry bonusFn) (uIoc (-1:ℝ) 1 ×ˢ uIoc (0:ℝ) 1) := by
  rw [uIoc_of_le (by norm_num : (-1:ℝ) ≤ 1),uIoc_of_le (by norm_num : (0:ℝ) ≤ 1)]
  have p : IntegrableOn (fun z : ℝ × ℝ => extraZ z.2) (Icc (-1:ℝ) 1 ×ˢ Icc (0:ℝ) 1) :=
    (extraCont.comp continuous_snd).continuousOn.integrableOn_compact (isCompact_Icc.prod isCompact_Icc)
  exact (p.mono_set (Set.prod_mono Ioc_subset_Icc_self Ioc_subset_Icc_self)).indicator bonusMeas

theorem bonusHorizontal {v : ℝ} (hv : 0 ≤ v) :
    (∫ b in (-1:ℝ)..1, bonusFn b v) = extraRow v := by
  let x := -1 + bonusWidth v
  have l : -1 ≤ x := by
    have h : 0 ≤ bonusWidth v := le_min (by norm_num) (by positivity)
    unfold x
    linarith
  have u : x ≤ 1 := by
    have h : bonusWidth v ≤ 1/2 := min_le_left _ _
    unfold x
    linarith
  have sub : Ioo (-1:ℝ) x ⊆ Ioc (-1:ℝ) 1 :=
    fun _ h => ⟨h.1,h.2.le.trans u⟩
  have e : (fun b => bonusFn b v) = (Ioo (-1:ℝ) x).indicator (fun _ => extraZ v) := by
    funext b
    have q : (b,v) ∈ bonusSite ↔ b ∈ Ioo (-1:ℝ) x := by
      change (-1 < b ∧ b < -1/2 ∧ U b < v) ↔ (-1 < b ∧ b < x)
      have m : b < x ↔ b+1 < bonusWidth v := by unfold x; constructor <;> intro <;> linarith
      rw [m]
      unfold bonusWidth U
      rw [lt_min_iff]
      constructor
      · rintro ⟨a,c,d⟩
        exact ⟨a,by linarith,by linarith⟩
      · rintro ⟨a,c,d⟩
        exact ⟨a,by linarith,by linarith⟩
    simp only [bonusFn,indicator,q]
  rw [e,intervalIntegral.integral_of_le (by norm_num : (-1:ℝ) ≤ 1),
    setIntegral_indicator measurableSet_Ioo,Set.inter_eq_self_of_subset_right sub,
    ← integral_Ioc_eq_integral_Ioo,← intervalIntegral.integral_of_le l,
    intervalIntegral.integral_const,smul_eq_mul]
  unfold extraRow x
  ring

theorem bonusTotal :
    (Scalar.signedHigh:ℝ)*mu*16 ≤ ∫ b in (-1:ℝ)..1, ∫ v in (0:ℝ)..1, bonusFn b v := by
  rw [intervalIntegral_intervalIntegral_swap bonusInt]
  exact signedArea.trans_eq (intervalIntegral.integral_congr_Ioo_of_le
    zero_le_one (fun _ h => (bonusHorizontal h.1.le).symm))

theorem upperWithCosts {C : Chart} {n : ℕ} (hn : 4 ≤ n)
    (p : ∀ d, 1 ≤ d → d ≤ n+4 → volumeOK C d)
    {b : ℝ} (hb : -1 < b ∧ b < 1) (ne : b ≠ -1/2)
    {k : ℕ} (hk : k < 1000) {t : ℝ} (ht : t ∈ Icc (0:ℝ) 1)
    (hv : 0 < paramA k t ∧ paramA k t < 1) (u : U b < paramA k t) :
    unit (n+5)*(mu * line (Scalar.Z k) (Scalar.Z (k+1)) t + 482 + bonusFn b (paramA k t)
      - (10^9*(124/100)*gateFn b (paramA k t))/2) ≤ upperAt C (n+5) b (paramA k t) := by
  have e : bonusFn b (paramA k t) = signedBonus b (paramA k t) := by
    simp [bonusFn,bonusSite,indicator,hb.1,u,extraZ,signedBonus]
  rw [e]
  exact upperLowPaid hn p hb ne hk ht hv u

#print axioms bonusTotal
#print axioms upperWithCosts
end
end Signed.Flow
