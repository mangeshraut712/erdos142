import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-! Finite algebra and conditional bounds in TREES.tex. -/
namespace TreeColumns
variable {ι : Type*}

theorem branch_mean (x δ : ℝ) :
    x*((1-δ)*x+δ)+(1-x)*((1-δ)*x)=x := by
  ring

theorem branch_variance (x δ : ℝ) :
    x*((1-δ)*x+δ-1/2)^2+(1-x)*((1-δ)*x-1/2)^2
    ≤ (x-1/2)^2+δ^2/4 := by
  have h := sq_nonneg (δ*(x-1/2))
  linarith only [h]

theorem conditioning (m p : ℝ) (hm : m ≤ 1/256)
    (hp : (1-p)/16 ≤ m) : 15/16 ≤ p := by
  linarith only [hm,hp]

theorem populations (δ t : ℝ) (hδ : δ*t=2) :
    (1-δ)*(t/2)+δ*t=t/2+1 ∧
    (1-δ)*(t/2)+δ*(t/2)=t/2 := by
  constructor <;> linarith only [hδ]

theorem preserve (I : Finset ι) (x w : ι → ℝ) (a δ : ℝ)
    (hx : (∑ i ∈ I, x i) = a)
    (hw : (∑ i ∈ I, w i) = a) :
    (∑ i ∈ I, ((1-δ)*x i+δ*w i))=a := by
  rw [Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.mul_sum, hx, hw]
  ring

theorem domination (I : Finset ι) (p q f : ι → ℝ)
    (hf : ∀ i ∈ I, 0 ≤ f i)
    (h : ∀ i ∈ I, p i ≤ 8*q i) :
    (∑ i ∈ I, p i*f i) ≤ 8 * ∑ i ∈ I, q i*f i := by
  rw [Finset.mul_sum]
  exact Finset.sum_le_sum fun i hi => by
    rw [← mul_assoc]
    exact mul_le_mul_of_nonneg_right (h i hi) (hf i hi)

theorem activation (x y z g J t : ℝ) (ht : 0 < t)
    (hspan : x-y ≤ 16*t*g)
    (hcoin : z ≤ x-g/2+J) :
    z ≤ (1-1/(32*t))*x+1/(32*t)*y+J := by
  have h : (32*t)*(1/(32*t))=1 := mul_div_cancel₀ _ (by positivity)
  apply le_of_mul_le_mul_left _ (show 0 < 32*t by positivity)
  linarith only [hspan,mul_le_mul_of_nonneg_left hcoin ht.le,
       congrArg (fun u : ℝ => u*x) h,congrArg (fun u : ℝ => u*y) h]

theorem residual (a b c l : ℕ) :
    (1+a+b-c ≤ l) ↔ (1+a+b ≤ c+l) := by
  omega

theorem exponential_step (x y z t : ℝ) (hx : x ≤ 2) (hy : y ≤ 2)
    (hp : 0 ≤ x) (hz : 0 ≤ z) (hq : z ≤ 1/16)
    (h : t ≤ 1+2*z*x*y) :
    t ≤ 2 := by
  have hxy : x*y ≤ 4 := by
    linarith only [mul_le_mul_of_nonneg_left hy hp,hx]
  linarith only [mul_le_mul_of_nonneg_left hxy hz,hq,h]

end TreeColumns
#print axioms TreeColumns.branch_mean
#print axioms TreeColumns.branch_variance
#print axioms TreeColumns.conditioning
#print axioms TreeColumns.populations
#print axioms TreeColumns.preserve
#print axioms TreeColumns.domination
#print axioms TreeColumns.activation
#print axioms TreeColumns.residual
#print axioms TreeColumns.exponential_step
