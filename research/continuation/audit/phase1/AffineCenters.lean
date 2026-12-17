import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Finite projections and height bounds in AFFINE_CENTERS.tex.
-/
namespace AffineCenters

variable {ι : Type*}

theorem conditional_embedding (I : Finset ι) (i y : ι → ℝ) :
    (∑ j ∈ I, i j*y j)^2 + ∑ j ∈ I, (y j)^2 ≤
        (1 + ∑ j ∈ I, (i j)^2) * ∑ j ∈ I, (y j)^2 := by
  linarith only [Finset.sum_mul_sq_le_sq_mul_sq I i y]

theorem joint_covariance (I : Finset ι) (r : ι → ℝ) (V D R : ι → ι → ℝ)
    (t s : ℝ) (hd : (∑ i ∈ I, ∑ j ∈ I, r i*r j*D i j) = 1) :
    (∑ i ∈ I, ∑ j ∈ I, r i*r j*(V i j-t*D i j+s*(D i j-R i j))) =
      (∑ i ∈ I, ∑ j ∈ I, r i*r j*V i j) - t +
      s*(1-∑ i ∈ I, ∑ j ∈ I, r i*r j*R i j) := by
  calc
    _ = (∑ i ∈ I, ∑ j ∈ I, r i*r j*V i j) -
      t*(∑ i ∈ I, ∑ j ∈ I, r i*r j*D i j) +
      s*((∑ i ∈ I, ∑ j ∈ I, r i*r j*D i j) -
        ∑ i ∈ I, ∑ j ∈ I, r i*r j*R i j) := by
          simp only [Finset.mul_sum, mul_sub, ← Finset.sum_add_distrib,
            ← Finset.sum_sub_distrib]
          refine Finset.sum_congr rfl fun i hi => Finset.sum_congr rfl fun j hj => ?_
          ring
    _ = _ := by rw [hd,mul_one]

theorem interpolate (u v a b s t : ℝ) (hp : 0 < t) (hs : 0 ≤ s) (ht : s ≤ t)
    (ha : u ≤ a) (hb : a ≤ v) (hc : u ≤ a+t*b) (hd : a+t*b ≤ v) :
    u ≤ a+s*b ∧ a+s*b ≤ v := by
  constructor
  · apply le_of_mul_le_mul_left _ hp
    linarith only [mul_le_mul_of_nonneg_left ha (sub_nonneg.mpr ht),
      mul_le_mul_of_nonneg_left hc hs]
  · apply le_of_mul_le_mul_left _ hp
    linarith only [mul_le_mul_of_nonneg_left hb (sub_nonneg.mpr ht),
      mul_le_mul_of_nonneg_left hd hs]

theorem threshold (g : ℝ) :
    Real.exp (g-3/1000) ≤ 998/1000 * Real.exp g := by
  rw [Real.exp_sub, div_le_iff₀ (Real.exp_pos _)]
  have he : (1003:ℝ)/1000 ≤ Real.exp (3/1000) := by
    linarith only [Real.add_one_le_exp ((3:ℝ)/1000)]
  linarith only [mul_le_mul_of_nonneg_left he (Real.exp_pos g).le,
    Real.exp_pos g]

theorem truncate (I : Finset ι) (p B : ι → ℝ) (g : ℝ)
    (hp : ∀ i ∈ I, 0 ≤ p i) (hw : (∑ i ∈ I, p i) = 1)
    (he : 999/1000 * Real.exp g ≤ ∑ i ∈ I, p i*B i) :
    Real.exp g / 1000 ≤ ∑ i ∈ I, p i *
      (if Real.exp (g-3/1000) ≤ B i then B i else 0) := by
  have h : (∑ i ∈ I, p i*B i) ≤
      (∑ i ∈ I, p i * (if Real.exp (g-3/1000) ≤ B i then B i else 0)) +
      Real.exp (g-3/1000) := by
    calc
      _ ≤ (∑ i ∈ I, p i * (if Real.exp (g-3/1000) ≤ B i then B i else 0)) +
        (∑ i ∈ I, p i) * Real.exp (g-3/1000) := by
          rw [Finset.sum_mul, ← Finset.sum_add_distrib]
          refine Finset.sum_le_sum fun i hi => ?_
          rw [← mul_add]
          apply mul_le_mul_of_nonneg_left _ (hp i hi)
          split
          · linarith only [Real.exp_pos (g-3/1000)]
          · rename_i hh
            linarith only [hh]
      _ = _ := by rw [hw,one_mul]
  linarith only [h,he,threshold g]

end AffineCenters

#print axioms AffineCenters.conditional_embedding
#print axioms AffineCenters.joint_covariance
#print axioms AffineCenters.interpolate
#print axioms AffineCenters.threshold
#print axioms AffineCenters.truncate

