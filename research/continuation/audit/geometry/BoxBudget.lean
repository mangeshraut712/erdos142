import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.GroupWithZero.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-! Lifting differences in a small symmetric convex neighborhood,
one-point losses in the Vandermonde product, and the charge budget
used in thinning_barrier.tex. -/
namespace BoxBudget
open Finset
variable {G : Type*} [AddCommGroup G]

def diff (x : ℕ → G) : ℕ → ℕ → G
  | 0, t => x t
  | n+1, t => diff x n (t+1) - diff x n t

theorem diff_good (U : ℕ → G → Prop) (x : ℕ → G)
    (hs : ∀ i a b, U i a → U i b → U (i+1) (a-b))
    {t n : ℕ} (h : ∀ j, t ≤ j → j ≤ t+n → U 0 (x j)) :
    U n (diff x n t) := by
  induction n generalizing t with
  | zero => exact h t le_rfl le_rfl
  | succ n ih =>
    rw [diff]
    apply hs
    · exact ih (fun j hj hu => h j (by omega) (by omega))
    · exact ih (fun j hj hu => h j hj (by omega))

theorem no_carry (U : ℕ → G → Prop) (Λ : G → Prop) (x : ℕ → G)
    (hs : ∀ i a b, U i a → U i b → U (i+1) (a-b))
    {t n : ℕ} (h : ∀ j, t ≤ j → j ≤ t+n → U 0 (x j))
    (hz : ∀ a, U n a → Λ a → a = 0)
    (hl : Λ (diff x n t)) :
    diff x n t = 0 := hz _ (diff_good U x hs h) hl

theorem nearest (a x t : ℝ) (h : |x-a| ≤ |x-t|) :
    |a-t| ≤ 2*|x-t| := by
  have h1 := abs_sub_le a x t
  rw [abs_sub_comm a x] at h1
  linarith

theorem nearest_product {I : Type*} (S : Finset I)
    (b : I → ℝ) (a x : ℝ) (h : ∀ i ∈ S, |x-a| ≤ |x-b i|) :
    (∏ i ∈ S, |a-b i|) ≤ (2 : ℝ)^S.card * ∏ i ∈ S, |x-b i| := by
  calc
    _ ≤ ∏ i ∈ S, (2 * |x-b i|) := by
      exact prod_le_prod₀ (fun i _ => abs_nonneg _) fun i hi => nearest _ _ _ (h i hi)
    _ = _ := by rw [prod_mul_distrib, prod_const]

theorem volume_split {I : Type*} (S : Finset I)
    (mass : I → ℝ) (cost : I → ℝ) (C : ℝ)
    (hl : ∀ i ∈ S, mass i ≤ C * cost i) :
    (∑ i ∈ S, mass i) ≤ C * ∑ i ∈ S, cost i := by
  rw [mul_sum]
  exact sum_le_sum hl

theorem charge {P U C R w : ℝ} (k : ℕ) (hw : 0 < w)
    (hC : 0 ≤ C) (hP : P ≤ C * U) (hU : w^(k+1)*U ≤ R*w) :
    w^k*P ≤ C*R := by
  apply le_of_mul_le_mul_right _ hw
  have h1 := mul_le_mul_of_nonneg_left hP (show 0 ≤ w^(k+1) by positivity)
  have h2 := mul_le_mul_of_nonneg_left hU hC
  rw [pow_succ] at h1 h2
  linarith only [h1,h2]

theorem residue_grid (u D : ℕ) (hu : 2 ≤ u) (hD : 1 ≤ D) :
    3 * ((u + 2^D - 1) / 2^D) ≤ 2*u := by
  have h : 2 ≤ 2^D := calc
    _ = 2^1 := by decide
    _ ≤ 2^D := Nat.pow_le_pow_right (by decide) hD
  have h1 : (u + 2^D - 1) / 2^D ≤ (u+1)/2 := by
    rw [Nat.div_le_iff_le_mul_add_pred (by omega : 0 < 2^D)]
    have hh : u ≤ 2*((u+1)/2) := by omega
    have hm := Nat.mul_le_mul_right ((u+1)/2) h
    omega
  omega

theorem powers (n : ℕ) :
    2^n * ∏ j ∈ range n, ((2:ℕ)^j)^2 = 2^(n^2) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [prod_range_succ, pow_succ 2 n]
    calc
      _ = (2^n * ∏ j ∈ range n, ((2:ℕ)^j)^2) * 2 * (2^n)^2 := by ring
      _ = _ := by rw [ih, ← pow_succ, ← pow_mul, ← pow_add]; congr 1; ring

#print axioms diff_good
#print axioms no_carry
#print axioms nearest
#print axioms nearest_product
#print axioms volume_split
#print axioms charge
#print axioms residue_grid
#print axioms powers
end BoxBudget
