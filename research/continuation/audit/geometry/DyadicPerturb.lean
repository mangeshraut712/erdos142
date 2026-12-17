import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
namespace DyadicPerturb

theorem available (a b c : ℝ) (ha : a ≤ 1/4) (hb : b ≤ 1/4)
    (hc : c < 1/2) : a+b+c < 1 := by linarith

theorem lift (a b x z e : ℝ)
    (h1 : 0 ≤ 2*x-2*b) (h2 : 0 ≤ 2*z-2*a)
    (ha : x-a ≤ e) (hb : z-b ≤ e) : a-b ≤ e ∧ b-a ≤ e := by
  constructor <;> linarith

theorem stable (e x y z x' z' c d f : ℝ) (he : 0 < e)
    (hc : x-c ≤ e) (hd : d-y ≤ e) (hf : z-f ≤ e)
    (hx : x'-x ≤ e) (hz : z'-z ≤ e) (h : 10*e ≤ x'+z'-2*y) :
    0 < c+f-2*d := by linarith

#print axioms available
#print axioms lift
#print axioms stable
end DyadicPerturb
