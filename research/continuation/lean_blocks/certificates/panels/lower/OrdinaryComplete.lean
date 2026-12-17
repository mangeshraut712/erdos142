import OrdinaryMeasure
import FastProof
namespace Signed.Lower
open AllLengths RimInput MeasureTheory Set Flow Step Filter
noncomputable section
set_option maxHeartbeats 2000000
set_option maxRecDepth 7000

theorem skyZero (k : Bit) (r : ℝ) {a : ℝ} (l : a < 1) : sky k (r,a) = 0 := by
  have z : (r,a) ∉ loft k := fun p => l.not_ge
    (show 1 < a from (interior_subset p).2.2.2.2.1).le
  exact indicator_of_notMem z _

theorem groundFree (k : Bit) : Free k (ground k) := by
  intro r a _ _ _ m h
  have e : (fun s => sun k (r,a,s)) = fun _ => 0 := by
    funext s
    apply indicator_of_notMem
    intro p
    have b := (floorFacts p).2.2.2
    rcases h with rfl|⟨h,_,v⟩
    · simp at b
    · exact v (b.resolve_left (by rw [h]; decide)).2
  unfold ground
  rw [skyZero k r (by linarith : a < 1),e,intervalIntegral.integral_zero,add_zero]

theorem groundBase {n : ℕ} (p : priorMass n) (k : Bit) (hk : k ∈ Assembly.bits) :
    Base n k (ground k) := by
  refine ⟨⟨fun r _ _ => groundInt k r,groundOutside k,?_,?_⟩,groundInt k,groundFree k⟩
  · intro r _ _ a ha
    rw [ground,skyZero k r ha.2,add_zero,← intervalIntegral.integral_const_mul]
    exact intervalIntegral.integral_mono_on_of_le_Ioo (by norm_num)
      ((sunInt k r a).const_mul _) (depthInt _ _ _ _ _ _) (fun s _ => sunBound hk p r a s)
  · intro r _ _ a ha
    have e : (fun s => sun k (r,a,s)) = fun _ => 0 := by
      funext s
      exact indicator_of_notMem (fun m => ha.1.not_ge (floorFacts m).2.1.2.le) _
    unfold ground
    rw [e,intervalIntegral.integral_zero,zero_add,sky]
    by_cases h : (r,a) ∈ loft k
    · rw [indicator_of_mem h]
      have b := (freeBill (p (n+5) (by omega) (by omega))).trans
        (measureReal_mono (loftIn (n:=n+4) hk h) (measure_ne_top _ _))
      change unit (n+5) * (4*(mu*(Profiles.freeFloor:ℝ))) ≤ _
      have w : unit (n+5+1) = unit (n+5)*mu := by unfold unit; rw [pow_succ mu (n+5),mul_assoc]
      rw [w,mul_assoc] at b
      rw [mul_left_comm]
      exact mul_le_mul_of_nonneg_left b (by norm_num)
    · rw [indicator_of_notMem h,mul_zero]
      exact mul_nonneg (by norm_num) measureReal_nonneg

theorem lowerMass {n : ℕ} (hn : 4 ≤ n) (p : priorMass n) :
    7*(Scalar.signedLow:ℝ) + baseline ground + deposit ≤ Assembly.lowMass (n+5) :=
  withCells hn p (groundBase p)

/-- Static integral comparison. The two panels and their costs do not depend on n. -/
def PanelTarget : Prop :=
  ∃ l r : ℕ → ℝ → ℝ, PanelBound l Scalar.left 61430 500 ∧
    PanelBound r Scalar.right 8430 500 ∧
    (Signed.area l 500+Signed.area r 500)/16000 - RightCost.integralCost - 13 ≤ baseline ground

theorem fromStatic (panel : PanelTarget) (cash : CellTarget)
    {n : ℕ} (hn : 4 ≤ n) (p : priorMass n) : Nonempty (Bottom n) := by
  obtain ⟨l,r,hl,hr,h⟩ := panel
  refine ⟨⟨l,r,hl,hr,?_⟩⟩
  refine le_trans ?_ (lowerMass hn p)
  have alg (a b c d e : ℝ) (q : a-b-13 ≤ c) (w : 663671 ≤ d) :
      a+663671+e-b-13 ≤ e+c+d := by linarith
  exact alg _ _ _ _ _ h (cellEquiv.mp cash)

theorem rateFromStatic (panel : PanelTarget) (cash : CellTarget)
    (pos : ∀ n : ℕ, 73 ≤ n → priorMass n → PositiveInput n) (m : ℕ) (hm : 2 ≤ m) :
    ∀ᶠ d : ℕ in atTop, ∃ A : Finset (Fin d → ZMod m), Good A ∧
      ((562123/1000000:ℝ)*m)^d ≤ A.card :=
  rateFromOutstanding ⟨fun _ h p => fromStatic panel cash (by omega) p,pos⟩ m hm

#print axioms groundBase
#print axioms lowerMass
#print axioms fromStatic
#check rateFromStatic
#print axioms rateFromStatic
end
end Signed.Lower
