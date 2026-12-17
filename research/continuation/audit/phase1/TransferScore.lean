import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith

namespace TransferScore

/-- Final-stage preservation inequality for the score in the inverse step.
The comparison is in logarithms. -/
theorem preserve {S D E T g c : ℝ}
    (hloss : S - E ≤ T - D)
    (hcost : 0 ≤ D)
    (hcap : T ≤ c*g) :
    S-E ≤ c*g := by linarith

/-- Returning from a regularized background to a raw input. Here the
exponent p is c+1, L is the lower bound for the raw log moment,
z the log normalization and E the sum of errors. -/
theorem transfer {L S z E r g c : ℝ}
    (hstart : L - E - (c+1)*z ≤ S)
    (hstop : S-r ≤ c*g) :
    L - E - z - r ≤ c*(g+z) := by linarith

/-- Numerical short case after elementary logarithmic estimates. -/
theorem short_case {L z E r g : ℝ}
    (hL : 9/(10^37 : ℝ) ≤ L) (hz : z ≤ 2/10^39)
    (he : E ≤ 2/10^42) (hr : r ≤ 1/10^42)
    (h : L-E-z-r ≤ 1*(g+z)) :
    1/(2*10^36) ≤ g+z := by linarith

/-- Numerical long case with losses at most one eighth of the main term. -/
theorem long_case {T z g c : ℝ} (hT : 0 < T) (hc : 0 < c)
    (h : (c+1)*T - ((c+1)*T)/8 ≤ c*(g+z)) :
    (3*T)/4 ≤ g+z := by
  by_contra! hbad
  have h' := mul_lt_mul_of_pos_left hbad hc
  linarith only [h,h',hT,mul_pos hc hT]

#print axioms preserve
#print axioms transfer
#print axioms short_case
#print axioms long_case
end TransferScore
