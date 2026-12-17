import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith

/-!
Exact constants for THRESHOLD.tex. The hypotheses are log-scale.
-/
namespace ThresholdGain

theorem margin (b d n z : ℝ) (hb : 4/100 ≤ b)
    (hd : -11/10000 ≤ d) (hn : n ≤ 22/10) (hz : z ≤ 2/10000) :
    11/1000 + b/10 < 495/1000*b + d/2 - 2/1000 - 8/10000*n - z := by
  linarith

theorem growth (b y x a : ℝ)
    (ha : a ≤ y + 11/10000)
    (hx : 11/1000 + b/10 + 4999/5000*y ≤ x) :
    9/1000 + b/10 - a/10000 ≤ -1/10000 + x - 9999/10000*a := by
  linarith

theorem minimum_step (b a : ℝ) (hb : 4/100 ≤ b) (ha : a ≤ 0) :
    13/1000 ≤ 9/1000 + b/10 - a/10000 := by
  linarith

#print axioms margin
#print axioms growth
#print axioms minimum_step
end ThresholdGain

