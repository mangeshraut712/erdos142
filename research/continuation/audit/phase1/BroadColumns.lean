import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-! Scalar and combinatorial bounds accompanying BROAD.tex. -/
namespace BroadColumns

theorem ratio (a : ℝ) (ha : 2 ≤ a) :
    1+(a+1)^2 ≤ 2*(1+a^2) := by
  nlinarith only [ha]

theorem power_ratio (a : ℕ) (ha : 2 ≤ a) :
    (1+a^2)^4 ≤ 2^(7*a) := by
  induction a, ha using Nat.le_induction with
  | base => norm_num
  | succ a ha ih =>
    have h : 1+(a+1)^2 ≤ 2*(1+a^2) := by
      nlinarith only [ha]
    calc
      _ ≤ (2*(1+a^2))^4 := Nat.pow_le_pow_left h _
      _ = 2^4 * (1+a^2)^4 := by rw [mul_pow]
      _ ≤ 2^7 * 2^(7*a) := Nat.mul_le_mul (by norm_num) ih
      _ = _ := by rw [← pow_add]; congr 1; omega

theorem demand (q D : ℝ) (h : 1 ≤ D)
    (hfail : q*D^2 ≤ 1) :
    (1-q)+q*D ≤ 2 := by
  by_cases hp : 0 ≤ q
  · have ha : D ≤ D^2 := by nlinarith only [h]
    linarith only [hfail,hp,mul_le_mul_of_nonneg_left ha hp]
  · have hq : q*(D-1) ≤ 0 := mul_nonpos_of_nonpos_of_nonneg
      (le_of_not_ge hp) (sub_nonneg.mpr h)
    linarith only [hq]

theorem overflow (a X : ℝ) (ha : 2 ≤ a)
    (hh : X ≤ 1+2/(2*a)^4*3) :
    X ≤ 1+1/a := by
  refine le_trans hh ?_
  have hp : 0 < a := by linarith only [ha]
  have hq : 2^3 ≤ a^3 := pow_le_pow_left₀ (by norm_num) ha 3
  apply add_le_add_right
  field_simp
  nlinarith only [hq]

end BroadColumns
#print axioms BroadColumns.ratio
#print axioms BroadColumns.power_ratio
#print axioms BroadColumns.demand
#print axioms BroadColumns.overflow
