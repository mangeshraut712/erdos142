import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

/- An algebraic sharp bound for the two affine tests in the counting step.
   s is the positive square root of (4-t). No progression count is postulated. -/
namespace AffineGramAudit

theorem coordinate (x u y v t s : ℝ) (hs : s^2 = 4-t) :
    (x+u)^2 + (y+v)^2 - s*((x+u)*(y+v)-t*(u*v)) =
      (2*x+(2-t)*u-s*(y+v))^2 / 4 +
      t*((s*u-y+v)^2 / 4) + t*(x*u+y*v) := by
  calc
    _ = (2*x+(2-t)*u-s*(y+v))^2 / 4 +
      t*((s*u-y+v)^2 / 4) + t*(x*u+y*v)
      + ((4-t)-s^2)*((y+v)^2+t*u^2)/4 := by ring
    _ = _ := by rw [hs]; ring

theorem sharp_bound {ι : Type*} (I : Finset ι)
    (x u y v : ι → ℝ) {t s : ℝ} (ht : 0 ≤ t) (hs : s^2 = 4-t) (hp : 0 < s)
    (hx : ∑ i ∈ I, (x i + u i)^2 = 1) (hy : ∑ i ∈ I, (y i + v i)^2 = 1)
    (hu : 0 ≤ ∑ i ∈ I, x i * u i) (hv : 0 ≤ ∑ i ∈ I, y i * v i) :
    (∑ i ∈ I, (x i+u i)*(y i+v i)) - t * (∑ i ∈ I, u i*v i) ≤ 2/s := by
  have he := Finset.sum_congr (s₂ := I) rfl (fun i _ => coordinate (x i) (u i) (y i) (v i) t s hs)
  simp only [Finset.sum_sub_distrib, Finset.sum_add_distrib, ← Finset.mul_sum] at he
  have ha : 0 ≤ ∑ i ∈ I, (2*x i+(2-t)*u i-s*(y i+v i))^2 / 4 :=
    Finset.sum_nonneg (fun i _ => div_nonneg (sq_nonneg _) (by norm_num))
  have hb : 0 ≤ ∑ i ∈ I, (s*u i-y i+v i)^2 / 4 :=
    Finset.sum_nonneg (fun i _ => div_nonneg (sq_nonneg _) (by norm_num))
  rw [le_div_iff₀ hp]
  linarith only [he, hx, hy, ha, mul_nonneg ht hb, mul_nonneg ht (add_nonneg hu hv)]

/-- Coefficients of two explicit affine vectors, proving simultaneous
realizability of their two nonnegative self kernels and cross kernel. -/
theorem kernels (a s t u v : ℝ) (ha : a^2 = 3-t) (hs : s^2 = 4-t) (hp : 0 < s) :
    (a/s)*(a/s) + (u/s)*(v/s) = (3-t+u*v)/s^2 ∧
    (a*(1+u)/s^2)*(a*(1+v)/s^2) + ((a^2-u)/s^2)*((a^2-v)/s^2)
       = (3-t+u*v)/s^2 ∧
    (a/s)*(a*(1+v)/s^2) + (u/s)*((a^2-v)/s^2)
       = ((3-t)*(1+u+v)-u*v)/s^3 := by
  have hn : s ≠ 0 := ne_of_gt hp
  have hr : a^2 + 1 = s^2 := by linarith only [ha, hs]
  refine ⟨?_, ?_, ?_⟩
  · field_simp
    linarith only [ha]
  · rw [← ha]
    field_simp
    rw [← hr]
    ring
  · rw [← ha]
    field_simp
    ring

theorem attains (s t : ℝ) (hs : s^2 = 4-t) (hp : 0 < s) :
    ((3-t)*(1+1+1)-(1-t))/s^3 = 2/s ∧
    (3-t+1)/s^2 = 1 := by
  have hn : s ≠ 0 := ne_of_gt hp
  constructor <;> field_simp <;> linarith only [hs]

#print axioms kernels
#print axioms attains
#print axioms coordinate
#print axioms sharp_bound
end AffineGramAudit
