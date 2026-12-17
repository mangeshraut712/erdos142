import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Finite algebraic checks used in SHARP_SCALE.tex and shell_1235.tex.
The theta comparisons, asymptotic estimates and analytic Fourier
envelopes remain arguments in the written proof.
-/
namespace SharpScale

theorem dual_weights {ι : Type*} (s : Finset ι) (a b : ι → ℝ) :
    (∑ i ∈ s, a i * b i)^2 ≤
      (∑ i ∈ s, (a i)^2) * (∑ i ∈ s, (b i)^2) := by
  have h : 0 ≤ ∑ i ∈ s, ∑ j ∈ s, (a i * b j - b i * a j)^2 :=
    Finset.sum_nonneg fun i _ => Finset.sum_nonneg fun j _ => sq_nonneg _
  have e :
      (∑ i ∈ s, ∑ j ∈ s, (a i * b j - b i * a j)^2) =
      (∑ i ∈ s, (a i)^2) * (∑ i ∈ s, (b i)^2) +
      (∑ i ∈ s, (b i)^2) * (∑ i ∈ s, (a i)^2) -
      (∑ i ∈ s, a i * b i) * (∑ i ∈ s, a i * b i) -
      (∑ i ∈ s, a i * b i) * (∑ i ∈ s, a i * b i) := by
    simp only [Finset.sum_mul, Finset.mul_sum, ← Finset.sum_add_distrib,
      ← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
    ring
  linarith only [h,e]

theorem volume_identity (q : ℝ) :
    (1+q)^2 = (1+2*q) + q^2 := by ring

theorem radius_gap (step x i j : ℝ)
    (hs : 8 ≤ step) (hij : i ≤ j)
    (low : -200 ≤ x + step*i) (high : x + step*j ≤ 200) :
    j - i ≤ 50 := by
  have h := mul_nonneg (sub_nonneg.mpr hs) (sub_nonneg.mpr hij)
  linarith only [h,low,high]

theorem mass_margin (good bad α δ : ℝ)
    (hg : good ≤ (51 / 100000000 : ℝ)*(1 + 1/10^12)*δ)
    (hb : bad ≤ (1/10^15 : ℝ)*δ)
    (ha : (1-1/10^12)*δ ≤ α) (hd : 0 ≤ δ) :
    good + bad ≤ α/10^6 := by
  linarith only [hg,hb,ha,hd]

theorem paired_test (x y : ℝ)
    (hx : x ≤ 1+1/10^10) (hy : 0 ≤ y)
    (h : 1-3/10^14 ≤ x*y) : 1-2/10^10 ≤ y := by
  have hxy := mul_le_mul_of_nonneg_right hx hy
  linarith only [h,hxy]

end SharpScale

#print axioms SharpScale.dual_weights
#print axioms SharpScale.volume_identity
#print axioms SharpScale.radius_gap
#print axioms SharpScale.mass_margin
#print axioms SharpScale.paired_test
