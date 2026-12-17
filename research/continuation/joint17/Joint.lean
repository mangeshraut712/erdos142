import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
open Finset

namespace Joint
theorem tangent (r f z : ℝ) (deriv : r^2-f^2 = 2*r^2*z) :
    2*r^2*(1-z) = r^2+f^2 := by linarith

theorem budget (f : ℝ) :
    f*(1-f)+(1-f)^2/2 = (1-f^2)/2 := by ring

theorem ramp_cost (f b : ℝ) (hf : 0 < f) (hu : f < 1)
    (hb : f < b) :
    (1-f^2)/2 < f*(1-f) + b*(1-f)^2/(2*f) := by
  rw [← budget f]
  have h := mul_pos (sub_pos.mpr hb) (pow_pos (sub_pos.mpr hu) 2)
  field_simp
  linarith

theorem trim (e loss pairs remaining : ℤ)
    (saving : loss ≤ e-pairs)
    (cover : loss ≤ pairs + remaining) :
    pairs ≤ e-loss ∧ e-remaining ≤ 2*(e-loss) := by omega
end Joint
#print axioms Joint.tangent
#print axioms Joint.budget
#print axioms Joint.ramp_cost
#print axioms Joint.trim

theorem matching_ratio (k s i r : ℤ) (hk : 1 ≤ k)
    (bound : (k-1)*s+i ≤ r) :
    (k-1)*((2*k-1)*s+2*i)+i ≤ (2*k-1)*r := by
  have h := mul_le_mul_of_nonneg_left bound (show 0 ≤ 2*k-1 by omega)
  linarith
#print axioms matching_ratio
