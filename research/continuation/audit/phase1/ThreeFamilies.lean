import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Variances, signed coincidences and averaged excess bounds in THREE_FAMILIES. -/
namespace ThreeFamilies

variable {ι : Type*}

theorem endpoint_variance (m b c t v : ℝ) :
    m-2*t+2*b+c-4*t*v-2*t+4*t*(v+1) = m+2*b+c := by ring

theorem arithmetic (a h x y z : ℤ) :
    (a+h+2*x+2*y)+(a-h-2*x-2*z)=2*(a+y-z) ∧
    (a+h+2*x+2*y = a-h-2*x-2*z ↔ 2*x = -h-y-z) := by
  refine ⟨by ring, ?_⟩
  constructor <;> intro e <;> linarith

theorem bad_mass (I : Finset ι) (p f : ι → ℝ) (d : ℝ)
    (hp : ∀ i ∈ I, 0 ≤ p i) (hw : (∑ i ∈ I, p i)=1)
    (hd : 0 < d)
    (hl : (1-1/10^10)*d ≤ ∑ i ∈ I, p i*f i)
    (hu : (∑ i ∈ I, p i*max (f i-(1+1/10^7)*d) 0) ≤ d/10^8) :
    (∑ i ∈ I, p i*(if f i < 999/1000*d then 1 else 0)) ≤ 12/10^5 := by
  have h :
      (d/1000)*(∑ i ∈ I, p i*(if f i < 999/1000*d then 1 else 0)) ≤
      (1+1/10^7)*d*(∑ i ∈ I, p i) - (∑ i ∈ I, p i*f i) +
      ∑ i ∈ I, p i*max (f i-(1+1/10^7)*d) 0 := by
    simp only [Finset.mul_sum, ← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
    refine Finset.sum_le_sum fun i hi => ?_
    rw [mul_comm _ (p i), ← mul_sub, ← mul_add, mul_left_comm]
    apply mul_le_mul_of_nonneg_left _ (hp i hi)
    split
    · rename_i h
      linarith only [h,hd,le_max_right (f i-(1+1/10^7)*d) 0]
    · linarith only [le_max_left (f i-(1+1/10^7)*d) 0]
  rw [hw] at h
  apply le_of_mul_le_mul_left _ hd
  linarith only [h,hl,hu,hd]

theorem lost_edges (I : Finset ι) (p D w : ι → ℝ) (a : ℝ)
    (hp : ∀ i ∈ I, 0 ≤ p i) (hw : ∀ i ∈ I, 0 ≤ w i) (ht : ∀ i ∈ I, w i ≤ 1) :
    (∑ i ∈ I, p i*w i*D i) ≤ a*(∑ i ∈ I, p i*w i) +
      ∑ i ∈ I, p i*max (D i-a) 0 := by
  rw [Finset.mul_sum, ← Finset.sum_add_distrib]
  refine Finset.sum_le_sum fun i hi => ?_
  linarith only [
    mul_le_mul_of_nonneg_left (le_max_left (D i-a) 0) (mul_nonneg (hp i hi) (hw i hi)),
    mul_le_mul_of_nonneg_left (ht i hi) (mul_nonneg (hp i hi) (le_max_right (D i-a) 0))]

theorem retained_margin (d : ℝ) (hd : 0 < d) :
    999/1000*d < (1-1/10^10)*d - 2*(12/10^5*(1+1/10^7)*d + d/10^8) := by
  linarith only [hd]

theorem cost (L h : ℝ) (hL : 10 ≤ L) (hh : h ≤ 10*L+2) :
    2*(16*h+1)*(L+10) + L+1 ≤ 450*(L+10)^2 := by
  nlinarith only [hL, sq_nonneg L, mul_le_mul_of_nonneg_right hh
    (show 0 ≤ L+10 by linarith)]

end ThreeFamilies

#print axioms ThreeFamilies.endpoint_variance
#print axioms ThreeFamilies.arithmetic
#print axioms ThreeFamilies.bad_mass
#print axioms ThreeFamilies.lost_edges
#print axioms ThreeFamilies.retained_margin
#print axioms ThreeFamilies.cost

