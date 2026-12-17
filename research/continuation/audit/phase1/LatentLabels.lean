import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Finite mixture and scalar clipping certificates for LATENT_LABELS.tex.
The component Gaussian comparison and the full inverse are analytic inputs.
-/
namespace LatentLabels

variable {ι κ : Type*}

theorem component (T : Finset κ) (μ f g : κ → ℝ) (a b : ℝ)
    (hμ : ∀ t ∈ T, 0 ≤ μ t) (ha : 0 < a) (hb : 0 < b)
    (hf : (∑ t ∈ T, μ t * f t ^ 2) ≤ a^2)
    (hg : (∑ t ∈ T, μ t * g t ^ 2) ≤ b^2) :
    (∑ t ∈ T, μ t * (f t * g t)) ≤ a*b := by
  have h : 2*a*b * (∑ t ∈ T, μ t * (f t * g t)) ≤
      b^2 * (∑ t ∈ T, μ t * f t ^ 2) + a^2 * (∑ t ∈ T, μ t * g t ^ 2) := by
    simp only [Finset.mul_sum, ← Finset.sum_add_distrib]
    refine Finset.sum_le_sum fun t ht => ?_
    linarith only [mul_nonneg (hμ t ht) (sq_nonneg (b*f t-a*g t))]
  apply le_of_mul_le_mul_left _ (show 0 < 2*a*b by positivity)
  linarith only [h,mul_le_mul_of_nonneg_left hf (sq_nonneg b),
    mul_le_mul_of_nonneg_left hg (sq_nonneg a)]

theorem mixture (I : Finset ι) (T : Finset κ) (μ : κ → ℝ)
    (w a : ι → ℝ) (f : ι → κ → ℝ)
    (hμ : ∀ t ∈ T, 0 ≤ μ t) (hw : ∀ i ∈ I, 0 ≤ w i)
    (ha : ∀ i ∈ I, 0 < a i)
    (hf : ∀ i ∈ I, (∑ t ∈ T, μ t * f i t ^ 2) ≤ (a i)^2) :
    (∑ t ∈ T, μ t * (∑ i ∈ I, w i * f i t)^2) ≤
        (∑ i ∈ I, w i * a i)^2 := by
  let u (i j : ι) (t : κ) := w i*w j*(μ t*(f i t*f j t))
  calc
    _ = ∑ t ∈ T, ∑ i ∈ I, ∑ j ∈ I, u i j t := by
      simp only [sq, Finset.sum_mul, Finset.mul_sum]
      refine Finset.sum_congr rfl fun t _ => Finset.sum_congr rfl fun i _ =>
        Finset.sum_congr rfl fun j _ => ?_
      unfold u
      ring
    _ = ∑ i ∈ I, ∑ j ∈ I, ∑ t ∈ T, u i j t := by
      rw [Finset.sum_comm]
      exact Finset.sum_congr rfl fun i _ => Finset.sum_comm
    _ ≤ _ := by
      rw [sq, Finset.sum_mul]
      refine Finset.sum_le_sum fun i hi => ?_
      rw [Finset.mul_sum]
      refine Finset.sum_le_sum fun j hj => ?_
      unfold u
      rw [← Finset.mul_sum]
      have h := component T μ (f i) (f j) (a i) (a j) hμ
        (ha i hi) (ha j hj) (hf i hi) (hf j hj)
      linarith only [mul_le_mul_of_nonneg_left h (mul_nonneg (hw i hi) (hw j hj))]

theorem clip_drop (x : ℝ) (h0 : 0 ≤ x) (h1 : x ≤ 1) :
    x/4 ≤ 1 - Real.exp (-(x/2)) := by
  have h : Real.exp (-(x/2)) ≤ 1-x/4 := by
    rw [Real.exp_neg, ← one_div, div_le_iff₀ (Real.exp_pos _)]
    have h2 : (1+x/2) ≤ Real.exp (x/2) := by
      linarith only [Real.add_one_le_exp (x/2)]
    have hx : 0 ≤ 1-x/4 := by linarith
    nlinarith only [mul_le_mul_of_nonneg_left h2 hx,
      mul_nonneg h0 (sub_nonneg.mpr h1),h0]
  linarith

theorem floor_margin : Real.exp (-10) ≤ 1/1000 := by
  have h1 : 2 ≤ Real.exp 1 := by
    linarith only [Real.add_one_le_exp 1]
  have h10 : 1000 ≤ Real.exp 10 := by
    rw [show (10:ℝ) = ↑(10:ℕ) * (1:ℝ) by norm_num, Real.exp_nat_mul]
    linarith only [pow_le_pow_left₀ (show (0:ℝ) ≤ 2 by norm_num) h1 10]
  rw [Real.exp_neg, ← one_div, div_le_div_iff₀ (Real.exp_pos _) (by norm_num : (0:ℝ)<1000)]
  linarith

theorem terminal_margin :
    1/100 ≤ (Real.exp (39/2000) - Real.exp (-10))^2 - Real.exp (1/50) := by
  have h := Real.exp_bound_div_one_sub_of_interval
    (by norm_num : (0:ℝ) ≤ 1/50) (by norm_num : (1:ℝ)/50 < 1)
  have ha : 2037/2000 ≤ Real.exp (39/2000) - Real.exp (-10) := by
    linarith only [Real.add_one_le_exp (39/2000),floor_margin]
  linarith only [h,pow_le_pow_left₀ (show (0:ℝ) ≤ 2037/2000 by norm_num) ha 2]

end LatentLabels

#print axioms LatentLabels.component
#print axioms LatentLabels.mixture
#print axioms LatentLabels.clip_drop
#print axioms LatentLabels.floor_margin
#print axioms LatentLabels.terminal_margin
