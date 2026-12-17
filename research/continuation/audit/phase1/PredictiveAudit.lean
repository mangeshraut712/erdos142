import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Local verification for the log-kernel and recurrence in PREDICTIVE_LAWS.tex.
The probability estimates and entropy chain rule remain written arguments.
-/
namespace PredictiveAudit

theorem exp_step (x : ℝ) (lo : 0 ≤ x) (hi : x ≤ 1/2) :
    Real.exp x - 1 ≤ 2*x := by
  have h1 : x < 1 := by linarith
  have h2 : 1/(1-x) ≤ 1+2*x := by
    rw [div_le_iff₀ (by linarith : 0 < 1-x)]
    nlinarith
  linarith only [(Real.exp_bound_div_one_sub_of_interval lo h1).trans h2]

theorem variance_step (V δ u H : ℝ) (lo : 0 ≤ δ+2*u/H) (hi : δ+2*u/H ≤ 1/2)
    (h : V ≤ Real.exp (δ+2*u/H) - 1) :
    V ≤ 2*δ+4*u/H := by
  calc
    V ≤ 2*(δ+2*u/H) := h.trans (exp_step _ lo hi)
    _ = 2*δ+4*u/H := by ring

theorem log_kernel (v u : ℝ) (hu : 1 ≤ u) (hv : Real.exp (-4*u) ≤ v) :
    -Real.log v ≤ 1-v+20*u*(v-1)^2 := by
  have vp := lt_of_lt_of_le (Real.exp_pos _) hv
  by_cases h : 1/2 ≤ v
  · have h1 := Real.log_le_sub_one_of_pos (inv_pos.mpr vp)
    rw [Real.log_inv] at h1
    have h2 : 1/v - 1 ≤ 1-v+20*u*(v-1)^2 := by
      rw [sub_le_iff_le_add, div_le_iff₀ vp]
      have hh : 1 ≤ 20*u*v := by nlinarith
      linarith only [mul_le_mul_of_nonneg_right hh (sq_nonneg (v-1))]
    rw [one_div] at h2
    exact h1.trans h2
  · have h1 := Real.log_le_log (Real.exp_pos _) hv
    rw [Real.log_exp] at h1
    have h2 : 1/4 ≤ (v-1)^2 := by nlinarith
    linarith only [h1, h, hu, mul_le_mul_of_nonneg_left h2
      (by linarith : 0 ≤ u)]

theorem log_mean {ι : Type*} (s : Finset ι) (p v : ι → ℝ) (u η : ℝ)
    (hu : 1 ≤ u)
    (hn : ∀ i ∈ s, 0 ≤ p i) (hv : ∀ i ∈ s, Real.exp (-4*u) ≤ v i)
    (hp : ∑ i ∈ s, p i = 1) (hm : ∑ i ∈ s, p i * v i = 1)
    (hV : 20*u*(∑ i ∈ s, p i * (v i - 1)^2) ≤ η) :
    -η ≤ ∑ i ∈ s, p i * Real.log (v i) := by
  have step (i : ι) (hi : i ∈ s) :
      -(p i * Real.log (v i)) ≤ p i - p i * v i + 20*u*(p i*(v i-1)^2) := by
    linarith only [mul_le_mul_of_nonneg_left (log_kernel (v i) u hu (hv i hi)) (hn i hi)]
  have c := Finset.sum_le_sum step
  rw [Finset.sum_neg_distrib, Finset.sum_add_distrib, Finset.sum_sub_distrib,
    ← Finset.mul_sum, hp, hm] at c
  linarith only [hV,c]

theorem recurrence (x y j err : ℝ)
    (hx : 16 ≤ x) (hy : x/48 ≤ y) (hy' : y ≤ x/24)
    (hJ : y*x-4*y-6*y^2-err ≤ j)
    (he : err ≤ 3/10) :
    x^2/200 ≤ j := by
  have hp : 0 ≤ y := by linarith
  have hh : x^2/96-err ≤ j := by
    linarith only [hJ, mul_le_mul_of_nonneg_right hx hp,
      mul_le_mul_of_nonneg_right hy' hp, mul_le_mul_of_nonneg_right hy
      (by linarith : 0 ≤ x)]
  nlinarith

theorem keep_good (x y : ℝ) (hy0 : 0 ≤ y)
    (h1 : x ≤ 2*y^2) (h2 : y ≤ 1/100000) :
    1-9*y ≤ (1-x-4*y)^2 := by
  nlinarith [sq_nonneg (x+4*y)]

#print axioms exp_step
#print axioms variance_step
#print axioms log_kernel
#print axioms log_mean
#print axioms recurrence
#print axioms keep_good
end PredictiveAudit

