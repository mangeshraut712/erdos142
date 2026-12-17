import PowerVariation
import PowerLevels
import Mathlib.Analysis.Real.Sqrt

/-! Finite path counts for a freely signed kernel. The full double
sum over labels corresponds by translations to the two variables
in a path from one retained vertex to another. -/
namespace PowerPaths
open Finset Smoothing
noncomputable section
variable {G : Type*} [Fintype G] [AddCommGroup G]

def omega (g : G → ℝ) (x y : G) : ℝ :=
  ∑ v, g (x+v)^2 * g (y+v)^2

def row (g h : G → ℝ) (y : G) : ℝ :=
  ∑ x, h x^2 / omega g x y

def VCost (f g h : G → ℝ) : ℝ :=
  ∑ y, h y^2 / f y * row g h y

def pathMass (g h : G → ℝ) (w : G) : ℝ :=
  ∑ s, ∑ d, sm h h s ^ 2 * (g d ^ 2 * g (w-s+d) ^ 2)

theorem omega_nn (g : G → ℝ) (x y : G) : 0 ≤ omega g x y :=
  sum_nonneg fun _ _ => mul_nonneg (sq_nonneg _) (sq_nonneg _)

theorem row_nn (g h : G → ℝ) (y : G) : 0 ≤ row g h y :=
  sum_nonneg fun _ _ => div_nonneg (sq_nonneg _) (omega_nn _ _ _)

theorem cost_nn {f : G → ℝ} (hf : ∀ i, 0 ≤ f i) (g h : G → ℝ) :
    0 ≤ VCost f g h :=
  sum_nonneg fun _ _ => mul_nonneg (div_nonneg (sq_nonneg _) (hf _)) (row_nn _ _ _)

theorem path_nn (g h : G → ℝ) (w : G) : 0 ≤ pathMass g h w :=
  sum_nonneg fun _ _ => sum_nonneg fun _ _ =>
    mul_nonneg (sq_nonneg _) (mul_nonneg (sq_nonneg _) (sq_nonneg _))

theorem all_paths (g h : G → ℝ) :
    ∑ w, pathMass g h w = fourth h * energy g ^ 2 := by
  unfold pathMass fourth
  rw [sum_comm]
  conv_rhs => rw [energy, sum_mul]
  refine sum_congr rfl ?_
  intro s _
  rw [sum_comm]
  conv_rhs => rw [sq (energy g), energy, sum_mul, mul_sum]
  refine sum_congr rfl ?_
  intro d _
  rw [mul_sum, mul_sum]
  apply Fintype.sum_equiv ((Equiv.subRight s).trans (Equiv.addRight d))
  intro w
  rfl

theorem pathIdentity (g h : G → ℝ) (y y' : G) :
    ∑ x, sm h h (y+x) ^ 2 * omega g x y' = pathMass g h (y+y') := by
  unfold pathMass
  apply Fintype.sum_equiv (Equiv.addLeft y)
  intro x
  rw [omega, mul_sum]
  apply Fintype.sum_equiv (Equiv.addLeft x)
  intro v
  change _ = sm h h (y+x)^2 *
    (g (x+v)^2 * g (y+y'-(y+x)+(x+v))^2)
  rw [show y+y'-(y+x)+(x+v) = y'+v by abel]

theorem pathCauchy {g h : G → ℝ} {y y' : G}
    (pos : ∀ x, h x ≠ 0 → 0 < omega g x y') :
    score h y ^ 2 ≤ row g h y' * pathMass g h (y+y') := by
  let a := fun x => Real.sqrt (omega g x y')
  have sqr (x) : a x ^ 2 = omega g x y' := Real.sq_sqrt (omega_nn ..)
  have e1 : score h y = ∑ x, h x / a x * (sm h h (y+x) * a x) := by
    refine sum_congr rfl ?_
    intro x _
    by_cases hx : h x = 0
    · simp [hx]
    have ha : 0 < a x := Real.sqrt_pos.mpr (pos x hx)
    rw [mul_comm (sm h h (y+x)), ← mul_assoc, div_mul_cancel₀ _ ha.ne']
  have e2 : row g h y' = ∑ x, (h x / a x)^2 := by
    simp only [row, div_pow, sqr]
  have e3 : pathMass g h (y+y') = ∑ x, (sm h h (y+x)*a x)^2 := by
    simp only [← pathIdentity, mul_pow, sqr]
  rw [e1,e2,e3]
  exact sum_mul_sq_le_sq_mul_sq univ _ _

theorem cap_pos {f g w : G → ℝ} {c : G}
    (hwg : ∀ x, w x ≤ f x * |g (x+c)|) {x y : G}
    (hx : 0 < w x) (hy : 0 < w y) : 0 < omega g x y := by
  have ne {a : G} (ha : 0 < w a) : g (a+c) ≠ 0 := by
    intro hz
    have h := hwg a
    rw [hz, abs_zero, mul_zero] at h
    exact not_le.mpr ha h
  apply lt_of_lt_of_le (mul_pos (sq_pos_of_ne_zero (ne hx)) (sq_pos_of_ne_zero (ne hy)))
  exact single_le_sum (f := fun v => g (x+v)^2*g (y+v)^2)
    (fun _ _ => mul_nonneg (sq_nonneg _) (sq_nonneg _)) (mem_univ c)

theorem row_le {g h w : G → ℝ} (hn : ∀ x, 0 ≤ h x)
    (hw : ∀ x, h x ≤ w x) (y : G) : row g h y ≤ row g w y := by
  apply sum_le_sum
  intro x _
  exact div_le_div_of_nonneg_right (pow_le_pow_left₀ (hn x) (hw x) 2) (omega_nn ..)

#print axioms all_paths
#print axioms pathIdentity
#print axioms pathCauchy
#print axioms cap_pos
#print axioms row_le
end
end PowerPaths
