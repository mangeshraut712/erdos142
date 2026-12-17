import OneBlock
import Separation
import RightIntegral
namespace Signed.Assembly
open AllLengths Filter Set MeasureTheory
noncomputable section
set_option maxHeartbeats 1500000

def bits : Finset (ℤ × ℤ × ℤ) :=
  {(0,0,0),(0,0,1),(0,1,0),(0,1,1),(1,0,0),(1,0,1),(1,1,0)}

theorem count : bits.card = 7 := by decide +kernel

def upper (j : ℕ) := interior (truncSet (j+2) (HSet (tower concrete j).Z))
def lower (j : ℕ) (k : ℤ × ℤ × ℤ) :=
  interior (truncSet (j+2) (piece concrete (tower concrete j).Z (tower concrete j).prev k))

def highMass (j : ℕ) := volume.real (upper j) / unit (j+1)
def lowMass (j : ℕ) := (∑ k ∈ bits, volume.real (lower j k)) / unit (j+1)

theorem parts (j : ℕ) (hj : 3 ≤ j) :
    highMass j + lowMass j ≤ measured j := by
  have g := combine_terminal (C := concrete) (F := (tower concrete j).prev)
    (towerSound concrete j).zSafe bits (lower j) (upper j) isOpen_interior
    interior_subset (fun _ _ => isOpen_interior) (fun _ _ => interior_subset)
  have h : massRegion concrete (j+2) =
      interior (truncSet (j+2) (terminal concrete (tower concrete j).Z (tower concrete j).prev)) := by
    change interior (truncSet (j+2) (advance concrete (j+2) (tower concrete j)).F) = _
    simp only [advance,ite_eq_right (show ¬ j+2 ≤ 4 by omega)]
  unfold highMass lowMass
  rw [measured_eq,h,← add_div]
  exact div_le_div_of_nonneg_right g (unitPos _).le

/-- Open analytic obligations. Each right-hand measure is fixed by the actual
recursive sets. No choice of abstract costs or additional volume is allowed. -/
structure SliceBounds (j : ℕ) where
  l : ℕ → ℝ → ℝ
  r : ℕ → ℝ → ℝ
  h : ℕ → ℝ → ℝ
  left : PanelBound l Scalar.left 61430 500
  right : PanelBound r Scalar.right 8430 500
  high : PanelBound h Scalar.high 8430 2000
  gapL : ℝ
  gapH : ℝ
  gaps : 0 ≤ gapL ∧ 0 ≤ gapH ∧ gapL + gapH ≤ 13
  top : area h 2000/16000 + Scalar.signedHigh - GateCost.integralCost - gapH ≤ highMass j
  bottom : (area l 500+area r 500)/16000 + 663671 + 7*(Scalar.signedLow:ℝ) -
    RightCost.integralCost - gapL ≤ lowMass j

def assemble {j : ℕ} (hj : 3 ≤ j) (h : SliceBounds j) : VolumeComparison j where
  l := h.l
  r := h.r
  h := h.h
  left := h.left
  right := h.right
  high := h.high
  extra := 663671
  signedH := Scalar.signedHigh
  signedL := Scalar.signedLow
  lossR := RightCost.integralCost
  lossH := GateCost.integralCost
  omitted := h.gapL + h.gapH
  cells := le_rfl
  negativeH := le_rfl
  negativeL := le_rfl
  rightBound := RightCost.right
  gateBound := GateCost.high
  gaps := h.gaps.2.2
  inclusion := by
    refine le_trans ?_ (parts j hj)
    unfold ordinaryArea
    exact le_trans (le_of_eq (by ring)) (add_le_add h.top h.bottom)

theorem sufficient {j : ℕ} (hj : 3 ≤ j) (h : SliceBounds j) :
    scale * mu^(j+2) ≤ volume.real (massRegion concrete (j+2)) :=
  comparison_mass (assemble hj h)

#print axioms parts
#print axioms sufficient
end
end Signed.Assembly
