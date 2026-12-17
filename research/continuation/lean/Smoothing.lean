import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Group.Equiv.Defs
import Mathlib.Algebra.Group.Action.Defs
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! The square-moment data processing inequality for arbitrary finite
abelian groups, with unnormalized counting measure. -/
namespace Smoothing
open Finset
noncomputable section
variable {G : Type*} [Fintype G]

def Law (p : G → ℝ) : Prop := (∀ y, 0 ≤ p y) ∧ ∑ y, p y = 1
def energy (f : G → ℝ) : ℝ := ∑ x, f x ^ 2

theorem variance {p : G → ℝ} (hp : Law p) (f : G → ℝ) :
    ∑ y, p y * (f y - ∑ z, p z * f z)^2 =
      ∑ y, p y * f y ^ 2 - (∑ y, p y * f y)^2 := by
  set a := ∑ y, p y * f y with ha
  calc
    _ = ∑ y, (p y * f y ^ 2 - p y * f y * (2*a) + p y * a^2) := by
      apply sum_congr rfl
      intro y _
      ring
    _ = _ := by rw [sum_add_distrib, sum_sub_distrib, ← sum_mul, ← sum_mul, hp.2, ← ha]; ring

theorem jensen {p : G → ℝ} (hp : Law p) (f : G → ℝ) :
    (∑ y, p y * f y)^2 ≤ ∑ y, p y * f y ^ 2 := by
  apply sub_nonneg.mp
  rw [← variance hp]
  exact sum_nonneg fun y _ => mul_nonneg (hp.1 y) (sq_nonneg _)

variable [AddCommGroup G]
def sm (p f : G → ℝ) (x : G) : ℝ := ∑ y, p y * f (x-y)

theorem commute (p q f : G → ℝ) : sm p (sm q f) = sm q (sm p f) := by
  funext x
  simp only [sm, mul_sum]
  rw [sum_comm]
  apply sum_congr rfl
  intro y _
  apply sum_congr rfl
  intro z _
  rw [sub_right_comm, mul_left_comm]


theorem sum_average {p : G → ℝ} (hp : Law p) (f : G → ℝ) :
    ∑ x, sm p f x = ∑ x, f x := by
  simp only [sm]
  rw [sum_comm]
  calc
    _ = ∑ y, p y * ∑ x, f x := by
      apply sum_congr rfl
      intro y _
      rw [← mul_sum]
      exact congrArg (fun u => p y * u) ((Equiv.subRight y).sum_comp f)
    _ = _ := by rw [← sum_mul, hp.2, one_mul]

theorem contraction {p : G → ℝ} (hp : Law p) (f : G → ℝ) :
    energy (sm p f) ≤ energy f := by
  calc
    _ ≤ ∑ x, sm p (fun y => f y ^ 2) x :=
      sum_le_sum fun x _ => jensen hp (fun y => f (x-y))
    _ = energy f := sum_average hp _

def resid (p f : G → ℝ) (y x : G) : ℝ := f (x-y) - sm p f x

theorem loss {p : G → ℝ} (hp : Law p) (f : G → ℝ) :
    energy f - energy (sm p f) = ∑ y, p y * energy (resid p f y) := by
  unfold energy
  simp only [mul_sum]
  conv_rhs => rw [sum_comm]
  calc
    _ = ∑ x, (sm p (fun y => f y ^ 2) x - (sm p f x)^2) := by
      rw [sum_sub_distrib, sum_average hp]
    _ = _ := by
      apply sum_congr rfl
      intro x _
      exact (variance hp (fun y => f (x-y))).symm

theorem resid_average (p q f : G → ℝ) (y : G) :
    resid p (sm q f) y = sm q (resid p f y) := by
  funext x
  unfold resid
  rw [commute p q]
  change (∑ z, q z * f (x-y-z)) - (∑ z, q z * sm p f (x-z)) =
    ∑ z, q z * (f (x-z-y) - sm p f (x-z))
  simp only [mul_sub, ← sum_sub_distrib]
  apply sum_congr rfl
  intro z _
  rw [sub_right_comm x y z]

theorem data_processing {p q : G → ℝ} (hp : Law p) (hq : Law q) (f : G → ℝ) :
    energy (sm q f) - energy (sm p (sm q f)) ≤ energy f - energy (sm p f) := by
  rw [loss hp, loss hp]
  apply sum_le_sum
  intro y _
  rw [resid_average]
  exact mul_le_mul_of_nonneg_left (contraction hq _) (hp.1 y)
end
end Smoothing
