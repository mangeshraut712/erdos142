import ConcreteP
import PanelArc
namespace Signed.Lower
open AllLengths RimInput MeasureTheory Set Flow Error Filter
noncomputable section
set_option maxHeartbeats 1600000
set_option maxRecDepth 4500

def GroundTarget : Prop :=
  (leastArea Scalar.left 61430 500 + leastArea Scalar.right 8430 500)/16000 -
      RightCost.integralCost - 13 ≤ baseline ground

theorem groundEquiv : PanelTarget ↔ GroundTarget := by
  unfold PanelTarget GroundTarget
  exact panelEquiv Scalar.left Scalar.right RightCost.integralCost (baseline ground)

theorem rateFromComparisons (groundBound : GroundTarget) (cash : CellTarget)
    (ret : Retained) (high : HighTarget) (terminal : ZEnvelope tableHigh)
    (m : ℕ) (hm : 2 ≤ m) :
    ∀ᶠ d : ℕ in atTop, ∃ A : Finset (Fin d → ZMod m), Good A ∧
      ((562123/1000000:ℝ)*m)^d ≤ A.card :=
  concreteRate (groundEquiv.mpr groundBound) cash ret high terminal m hm
def RetainedStep : Prop :=
  ∀ n : ℕ, 76 ≤ n → priorMass n → HighZ concrete (n+1) →
    ∀ i < 443, KeptEstimate concrete (n+1) i

theorem retainedFromHigh (e : Envelope tableHigh) (step : RetainedStep) : Retained := by
  intro n
  induction n using Nat.strong_induction_on with
  | h n ih =>
    intro hn p
    apply step n hn p
    by_cases init : n+1 ≤ 77
    · exact highZInitial concrete (by omega) init
    obtain ⟨m,rfl⟩ : ∃ m, n=m+4 := ⟨n-4,by omega⟩
    have q : priorMass m := fun j l u => p j l (by omega)
    have earlier : RetainedTo m := fun j hj => ih j (by omega)
    exact posToZ (by omega) q (positiveFromEnvelope earlier e (by omega) q)

theorem rateFromStep (groundBound : GroundTarget) (cash : CellTarget)
    (step : RetainedStep) (high : HighTarget) (terminal : ZEnvelope tableHigh)
    (m : ℕ) (hm : 2 ≤ m) :
    ∀ᶠ d : ℕ in atTop, ∃ A : Finset (Fin d → ZMod m), Good A ∧
      ((562123/1000000:ℝ)*m)^d ≤ A.card :=
  rateFromComparisons groundBound cash
    (retainedFromHigh ⟨tableStart,high,terminal⟩ step) high terminal m hm

#print axioms retainedFromHigh
#check rateFromStep
#print axioms rateFromStep
#print axioms groundEquiv
#check rateFromComparisons
#print axioms rateFromComparisons
end
end Signed.Lower
