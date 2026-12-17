import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith

namespace StepExpansion

theorem signs (a b d J : ℝ) (h : a+b ≤ d+J) :
    a ≤ (d+J)/2 ∨ b ≤ (d+J)/2 := by
  by_contra! hc
  linarith only [hc.1,hc.2,h]

theorem bad_mass (d l J x : ℝ)
    (h : 2*J+3*l+4 ≤ d) (hp : 0 < d-l)
    (hu : x*(d-l) ≤ (d+J)/2+1) :
    x ≤ 3/4 := by
  apply le_of_mul_le_mul_right _ hp
  linarith only [h,hu]

theorem transfer (m s t x : ℝ)
    (hm : 0 < m)
    (h : x/4 ≤ 2*m*s)
    (h' : s ≤ t+x/(16*m)) :
    x/(16*m) ≤ t := by
  have e : 16*m*(x/(16*m)) = x := by
    rw [mul_div_cancel₀ x (show 16*m ≠ 0 by positivity)]
  apply le_of_mul_le_mul_left _ hm
  linarith only [h,e,mul_le_mul_of_nonneg_left h' hm.le]

end StepExpansion

#print axioms StepExpansion.signs
#print axioms StepExpansion.bad_mass
#print axioms StepExpansion.transfer

