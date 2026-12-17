import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
open Finset
namespace Parity
theorem peel (s c e o R : ℤ)
    (core : e+o=c) (ge : 2*(s-c)+2*e ≤ R) (go : 2*(s-c)+2*o ≤ R) :
    2*s-c+|e-o| ≤ R := by
  rcases le_total e o with h|h
  · rw [abs_of_nonpos (sub_nonpos.mpr h)]
    omega
  · rw [abs_of_nonneg (sub_nonneg.mpr h)]
    omega

theorem light (s C A U : ℤ)
    (lost : 2*C + 3*(3*s-2*C-U) ≤ A) :
    9*s ≤ 3*U + 4*C + A := by omega

theorem both (e o R u v d g : ℝ)
    (l : 2*e+u ≤ R) (r : 2*o+v ≤ R)
    (hd : 0 ≤ d) (hg : g ≤ (u+v)*d) :
    g ≤ 2*(R-(e+o))*d := by
  have h : u+v ≤ 2*(R-(e+o)) := by linarith
  exact hg.trans (mul_le_mul_of_nonneg_right h hd)

theorem packed (B W T X L : ℝ)
    (x : 0 < X) (h : W ≤ X*L) (low : B*T ≤ W) :
    B*T/X ≤ L := by
  rw [div_le_iff₀ x]
  linarith
end Parity
#print axioms Parity.peel
#print axioms Parity.light
#print axioms Parity.both
#print axioms Parity.packed
