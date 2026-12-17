import Mathlib.Analysis.Complex.ExponentialBounds
import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
A check of the exponential and expectation comparison in
CHEAP_OBSTRUCTION.tex, conditional on the counting bound and on
the sum of the marginal collision estimates.
-/
open Real
namespace TagCorrelation

theorem scalar {x y v : ℝ} (hx : 0 ≤ x) (hx' : x ≤ 1)
    (hy : 0 ≤ y) (hv : 0 ≤ v) (hv' : v ≤ 1/16) :
    exp (x+4*v) * ((1-x)^2+y) ≤ 1+6*v+4*y := by
  have h₀ : exp x * (1-x)^2 ≤ 1 := by
    have h₁ : (1-x)^2 ≤ exp (-x) := by
      nlinarith [exp_nonneg (-x), add_one_le_exp (-x)]
    calc
      _ ≤ exp x * exp (-x) := mul_le_mul_of_nonneg_left h₁ (exp_nonneg x)
      _ = 1 := by rw [← exp_add, add_neg_cancel, exp_zero]
  have h₂ : exp (4*v) ≤ 1 / (1 - 4*v) :=
    exp_bound_div_one_sub_of_interval (by linarith) (by linarith)
  have h₃ : exp (4*v) ≤ 1+6*v := by
    apply h₂.trans
    apply (div_le_iff₀ (by linarith : 0 < 1-4*v)).mpr
    nlinarith
  have h₄ : exp (4*v) ≤ 4/3 := by
    apply h₂.trans
    apply (div_le_iff₀ (by linarith : 0 < 1-4*v)).mpr
    linarith
  have h₅ : exp (x+4*v) ≤ 4 := by
    rw [exp_add]
    have hx3 := le_trans (exp_le_exp.mpr hx') exp_one_lt_three.le
    linarith only [mul_le_mul hx3 h₄ (exp_nonneg (4*v)) (by norm_num : (0:ℝ) ≤ 3)]
  have h₆ : exp (x+4*v) * (1-x)^2 ≤ 1+6*v := by
    rw [add_comm x, exp_add, mul_assoc]
    have h := mul_le_mul_of_nonneg_left h₀ (exp_nonneg (4*v))
    linarith
  rw [mul_add]
  exact add_le_add h₆ (mul_le_mul_of_nonneg_right h₅ hy)

theorem averaged {ι : Type*} (S : Finset ι) (w x y z : ι → ℝ)
    {v M I : ℝ} (hv : 0 ≤ v) (hv' : v ≤ 1/16)
    (hw : ∀ i ∈ S, 0 ≤ w i) (hws : ∑ i ∈ S, w i = 1)
    (hx : ∀ i ∈ S, 0 ≤ x i) (hx' : ∀ i ∈ S, x i ≤ 1)
    (hy : ∀ i ∈ S, 0 ≤ y i)
    (hz : ∀ i ∈ S, z i ≤ exp (x i+4*v) * ((1-x i)^2+y i))
    (hc : ∑ i ∈ S, w i * y i ≤ v*(1+2*M*I)) :
    ∑ i ∈ S, w i * z i ≤ 1 + (10+8*M*I)*v := by
  have h (i : ι) (hi : i ∈ S) :
      w i * z i ≤ (1 + 6*v)*w i + 4*(w i * y i) := by
    calc
      _ ≤ w i * (1 + 6*v + 4*y i) :=
        mul_le_mul_of_nonneg_left ((hz i hi).trans
          (scalar (hx i hi) (hx' i hi) (hy i hi) hv hv')) (hw i hi)
      _ = _ := by ring
  have H := Finset.sum_le_sum h
  simp only [Finset.sum_add_distrib, ← Finset.mul_sum, hws, mul_one] at H
  linarith only [H, hc]

#print axioms scalar
#print axioms averaged
end TagCorrelation

