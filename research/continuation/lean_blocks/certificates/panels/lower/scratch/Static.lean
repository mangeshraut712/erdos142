import ConcreteP
import PanelArc
namespace Signed.Lower
open AllLengths RimInput MeasureTheory Set Flow Error Filter
noncomputable section
set_option maxHeartbeats 1800000
set_option maxRecDepth 6000

def GroundTarget : Prop :=
  (leastArea Scalar.left 61430 500 + leastArea Scalar.right 8430 500)/16000 -
      RightCost.integralCost - 13 ≤ baseline ground

theorem groundEquiv : PanelTarget ↔ GroundTarget := by
  exact panelEquiv Scalar.left Scalar.right RightCost.integralCost (baseline ground)

theorem rateFromComparisons (groundBound : GroundTarget) (cash : CellTarget)
    (ret : Retained) (high : HighTarget) (terminal : ZEnvelope tableHigh)
    (m : ℕ) (hm : 2 ≤ m) :
    ∀ᶠ d : ℕ in atTop, ∃ A : Finset (Fin d → ZMod m), Good A ∧
      ((562123/1000000:ℝ)*m)^d ≤ A.card :=
  concreteRate (groundEquiv.mpr groundBound) cash ret high terminal m hm
#print axioms groundEquiv
#check rateFromComparisons
#print axioms rateFromComparisons
end
end Signed.Lower
