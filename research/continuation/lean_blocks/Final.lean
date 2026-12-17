import Assembly
import RealWindows
import HaarNegative
import AllRows
import Crossing
import TableIntegrals
import Lowers
import SamePlanes
import Strip
import SameForms
import Endpoint
import Forced
import Separation
import Bills
import NestedCheck

namespace Signed
open Signed.Error Set MeasureTheory AllLengths Filter
noncomputable section
set_option maxHeartbeats 1000000

namespace Profiles

theorem integral_x (r x : ℕ) (hr : r ≤ 2000) (hx : x ≤ 3000000) :
    (prim r x:ℝ) ≤ xIntegral r x ∧ xIntegral r x < prim r x + 1 :=
  tableEval allRows r x hr hx

theorem all_margins (i k : ℕ) (hi : i < 202) (hk : k < 3002) :
    goal i k + 742 + payment i k ≤ net i k :=
  atKnot (knots i k hi hk)

/-- Numerical link, conditional on the indicated estimates on the real
integral. No call of this lemma across the jump at one is intended. -/
theorem cell_bound {f : ℝ → ℝ → ℝ} {i j k : ℕ} {s t Js Jt actual : ℝ}
    (hi : i < 202) (hj : j < 202) (hk : k < 3001)
    (hs : s ∈ Icc (0:ℝ) 1) (ht : t ∈ Icc (0:ℝ) 1)
    (values : Corners f i j k)
    (row0 : Control (f 0) (4595/2) Jt)
    (row1 : Control (f 1) (4595/2) Jt)
    (col : Control (fun x => f x t) 940 Js)
    (jump : (Js+Jt)/4 ≤ interp payment i j k s t)
    (gaps : f s t ≤ actual + 13 + 1/2) :
    interp goal i j k s t + 5181/16 ≤ actual :=
  interior allRows hi hj hk hs ht values row0 row1 col jump gaps

#print axioms integral_x
#print axioms all_margins
#print axioms cell_bound
end Profiles

/-- This proposition is an open obligation. No inhabitant is asserted here. -/
def Remaining := scale*mu^blockDim ≤ volume.real (massRegion concrete blockDim)

theorem conditional (cert : Remaining) (m : ℕ) (hm : 2 ≤ m) :
    ∀ᶠ n : ℕ in atTop, ∃ A : Finset (Fin n → ZMod m), Good A ∧
      ((562123/1000000:ℝ) * m)^n ≤ A.card := one_block cert m hm

theorem from_slices (cert : Assembly.SliceBounds (blockDim-2)) (m : ℕ) (hm : 2 ≤ m) :
    ∀ᶠ n : ℕ in atTop, ∃ A : Finset (Fin n → ZMod m), Good A ∧
      ((562123/1000000:ℝ) * m)^n ≤ A.card := by
  have t := Assembly.sufficient (j := blockDim-2) (by decide) cert
  rw [Nat.sub_add_cancel (by decide : 2 ≤ blockDim)] at t
  exact conditional t m hm

#print axioms high_volume
#print axioms low_volume
#print axioms offset_volume
#print axioms signed_volume
#print axioms negative_volume
#print axioms Scalar.ordinary_bound
#print axioms from_slices
#print axioms RightCost.right
#print axioms concreteScore
#print axioms combine_terminal
#print axioms GateCost.high
#print axioms RightCost.bound
#print axioms Cost.allBills
#print axioms conditional
#print conditional
end
end Signed
