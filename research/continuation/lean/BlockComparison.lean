import Smoothing
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

/-! A finite comparison for the bounded-length integer sum theorem.
K x v is the law of the padded value v given x.  U is its first
truncation, and t is a threshold on the first output marginal. -/
namespace BlockComparison
open Finset
noncomputable section
variable {X Y V : Type*} [Fintype X] [Fintype Y]

def block (π : X → Y → ℝ) (K : X → V → ℝ) (v : V) (y : Y) :=
  ∑ x, π x y * K x v

def p (π : X → Y → ℝ) (y : Y) := ∑ x, π x y
def q (π : X → Y → ℝ) (K : X → V → ℝ) (v : V) := ∑ y, block π K v y

def kept (π : X → Y → ℝ) (K U : X → V → ℝ) (t : ℝ) (v : V) (y : Y) :=
  if t ≤ q π K v then block π U v y else (0:ℝ)

variable {π : X → Y → ℝ} {K U : X → V → ℝ} {t C δ : ℝ}

theorem nonnegative (hπ : ∀ x y, 0 ≤ π x y) (hu : ∀ x v, 0 ≤ U x v)
    (v : V) (y : Y) : 0 ≤ kept π K U t v y := by
  unfold kept
  split
  · exact sum_nonneg fun x _ => mul_nonneg (hπ x y) (hu x v)
  · exact le_rfl

theorem sub (hπ : ∀ x y, 0 ≤ π x y) (hk : ∀ x v, 0 ≤ K x v)
    (hu : ∀ x v, U x v ≤ K x v)
    (v : V) (y : Y) : kept π K U t v y ≤ block π K v y := by
  unfold kept
  split
  · exact sum_le_sum fun x _ => mul_le_mul_of_nonneg_left (hu x v) (hπ x y)
  · exact sum_nonneg fun x _ => mul_nonneg (hπ x y) (hk x v)

theorem compare (hπ : ∀ x y, 0 ≤ π x y) (hk : ∀ x v, 0 ≤ K x v)
    (hc : 0 ≤ C) (hu : ∀ x v, U x v ≤ C*t)
    (v : V) (y : Y) : kept π K U t v y ≤ C * (q π K v * p π y) := by
  unfold kept
  split
  next hh =>
    rw [← mul_assoc, p, mul_sum]
    apply sum_le_sum
    intro x _
    rw [mul_comm (C * _)]
    exact mul_le_mul_of_nonneg_left ((hu x v).trans (mul_le_mul_of_nonneg_left hh hc))
      (hπ x y)
  next =>
    have hv : 0 ≤ q π K v :=
      sum_nonneg fun j _ => sum_nonneg fun i _ => mul_nonneg (hπ i j) (hk i v)
    exact mul_nonneg hc (mul_nonneg hv (sum_nonneg fun x _ => hπ x y))

variable [Fintype V]

theorem total (π : X → Y → ℝ) (K : X → V → ℝ) :
    (∑ v, q π K v) = ∑ x, ∑ y, π x y * ∑ v, K x v := by
  unfold q block
  simp only [mul_sum]
  conv_lhs =>
    arg 2
    ext v
    rw [sum_comm]
  rw [sum_comm]
  exact sum_congr rfl fun x _ => sum_comm

theorem retained (hπ : ∀ x y, 0 ≤ π x y)
    (hp : ∑ x, ∑ y, π x y = 1)
    (hh : ∀ x v, U x v ≤ K x v)
    (hu : ∀ x, 1 - δ ≤ ∑ v, U x v)
    (hq : (∑ v, if t ≤ q π K v then 0 else q π K v) ≤ δ) :
    1 - 2*δ ≤ ∑ v, ∑ y, kept π K U t v y := by
  have h1 : 1 - δ ≤ ∑ v, q π U v := by
    rw [total]
    calc
      _ = (∑ x, ∑ y, π x y) * (1-δ) := by rw [hp, one_mul]
      _ ≤ _ := by
        rw [sum_mul]
        refine sum_le_sum fun x _ => ?_
        rw [sum_mul]
        exact sum_le_sum fun y _ => mul_le_mul_of_nonneg_left (hu x) (hπ x y)
  have h2 : (∑ v, q π U v) ≤
      (∑ v, ∑ y, kept π K U t v y) +
        ∑ v, if t ≤ q π K v then 0 else q π K v := by
    rw [← sum_add_distrib]
    refine sum_le_sum fun v _ => ?_
    by_cases a : t ≤ q π K v
    · simp only [kept, ite_eq_left a, add_zero]
      exact le_rfl
    · rw [ite_eq_right a]
      simp only [kept, ite_eq_right a, sum_const_zero, zero_add]
      exact sum_le_sum fun y _ => sum_le_sum fun x _ =>
        mul_le_mul_of_nonneg_left (hh x v) (hπ x y)
  linarith

#print axioms nonnegative
#print axioms sub
#print axioms compare
#print axioms total
#print axioms retained
end
end BlockComparison
