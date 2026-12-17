import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith

namespace LocalPruning

/-- Rectangle deletion bound in the local moment comparison. -/
theorem avoid_crossing {p q t E : ℝ} (hE : E < 3*t^2/4)
    (hdelete : 1 ≤ (1-p)*(1-q) + (1-t)*(p+q) + E)
    (hsmall : p+q ≤ 2*t) : p+q < t := by
  by_contra! h
  have hp : 0 ≤ (p+q-t)*(3*t-p-q) :=
    mul_nonneg (by linarith) (by linarith)
  linarith only [hE, hdelete, hp, sq_nonneg (p-q)]

/-- Numerical specialization including the error from the second moment. -/
theorem numeric {p q r : ℝ} (hr : r^2 ≤ 10 / (10^36 : ℝ))
    (hdelete : 1 - 1/10^36 ≤ (1-p)*(1-q) + (1-1/10^7)*(p+q) + r)
    (hsmall : p+q ≤ 2*(1/10^7)) : p+q < 1/10^7 := by
  apply avoid_crossing (E := r+1/10^36) _ _ hsmall
  · linarith only [hr, sq_nonneg (r-4/10^18)]
  · linarith only [hdelete]

#print axioms avoid_crossing
#print axioms numeric
end LocalPruning
