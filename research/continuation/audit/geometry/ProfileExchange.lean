import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Range
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Elementary finite components of profile_exchange.tex.
The convex separation and extreme point existence arguments are written. -/

namespace ProfileExchange
open Finset

/-- If the step is not greater than d, an outward end move fits. -/
theorem endpoint (a s d k N : ℤ)
    (hk : 3 ≤ k) (hs : s ≤ d) (hN : (k+1)*d ≤ N) :
    0 ≤ a-d ∨ a+(k-1)*s+d < N := by
  by_cases h : 0 ≤ a-d
  · exact Or.inl h
  right
  have he := mul_le_mul_of_nonneg_left hs (show 0 ≤ k-1 by omega)
  linarith

theorem no_affine_binary (a b c : ℤ)
    (ha : a = 0 ∨ a = 1) (hb : b = 0 ∨ b = 1) (hc : c = 0 ∨ c = 1)
    (h : a-2*b+c = 0) : a = b ∧ b = c := by omega

theorem coefficient_unique (a b d d' x : ℤ)
    (hn : b ≠ 0) (he : x = a+d*b) (he' : x = a+d'*b) :
    d = d' := by
  have h : (d-d')*b = 0 := by linarith
  exact sub_eq_zero.mp ((mul_eq_zero.mp h).resolve_right hn)

/-- Double count a finite family of experiments that lose each marked
edge on at least 1/D of all outcomes. -/
theorem marked_loss {X Y : Type*} [DecidableEq X]
    (U : Finset X) (Ω : Finset Y) (lost : Y → Finset X) (D C : ℕ)
    (hΩ : 0 < Ω.card)
    (hf : ∀ x ∈ U, Ω.card ≤ D * (Ω.filter fun y => x ∈ lost y).card)
    (hb : ∀ y ∈ Ω, (lost y).card ≤ C) :
    U.card ≤ D*C := by
  apply Nat.le_of_mul_le_mul_right _ hΩ
  calc
    U.card * Ω.card = ∑ _x ∈ U, Ω.card := by simp
    _ ≤ ∑ x ∈ U, D * (Ω.filter fun y => x ∈ lost y).card :=
      sum_le_sum hf
    _ = D * ∑ x ∈ U, ∑ y ∈ Ω, if x ∈ lost y then 1 else 0 := by
      simp [mul_sum]
    _ = D * ∑ y ∈ Ω, ∑ x ∈ U, if x ∈ lost y then 1 else 0 := by
      rw [sum_comm]
    _ ≤ D * ∑ _y ∈ Ω, C := by
      apply Nat.mul_le_mul_left
      apply sum_le_sum
      intro y hy
      rw [← sum_filter, sum_const, nsmul_eq_mul, Nat.cast_id, mul_one]
      apply le_trans _ (hb y hy)
      apply card_le_card
      exact fun _ hx => (mem_filter.mp hx).2
    _ = D * C * Ω.card := by simp; ring

theorem expansion (m e e' a L H D W : ℕ)
    (hret : e ≤ e'+W)
    (hnew : e'+L ≤ e+H)
    (hcost : m ≤ a+W) (hloss : a ≤ D*L) :
    m ≤ D*H + (D+1)*W := by
  have he : L ≤ H+W := by omega
  have h := Nat.mul_le_mul_left D he
  rw [mul_add] at h
  rw [add_mul, one_mul]
  omega

theorem level_sum (a H : ℕ) (ha : a ≤ H) :
    (∑ u ∈ range H, if u < a then 1 else 0) = a := by
  rw [← sum_filter]
  have he : (range H).filter (fun u => u < a) = range a := by
    ext u
    simp only [mem_filter, mem_range]
    omega
  rw [he]
  simp

theorem weighted_levels {A : Type*} [Fintype A]
    (m a : A → ℕ) (H : ℕ) (ha : ∀ x, a x ≤ H) :
    (∑ u ∈ range H, ∑ x, m x * (if u < a x then 1 else 0))
     = ∑ x, m x * a x := by
  rw [sum_comm]
  apply sum_congr rfl
  intro x _
  rw [← mul_sum, level_sum (a x) H (ha x)]

theorem integrate_cuts {A V Z : Type*} [Fintype A] [Fintype V] [Fintype Z]
    (m a : A → ℕ) (w : V → ℕ) (z : Z → ℕ)
    (H b c : ℕ) (ha : ∀ x, a x ≤ H) (hw : ∀ v, w v ≤ H) (hz : ∀ F, z F ≤ H)
    (cuts : ∀ u ∈ range H,
      (∑ x, m x * (if u < a x then 1 else 0)) ≤
        (∑ v, b * (if u < w v then 1 else 0)) +
        (∑ F, c * (if u < z F then 1 else 0))) :
    (∑ x, m x * a x) ≤ b*(∑ v, w v) + c*(∑ F, z F) := by
  have hs := sum_le_sum cuts
  rw [sum_add_distrib, weighted_levels m a H ha,
      weighted_levels (fun _ => b) w H hw, weighted_levels (fun _ => c) z H hz] at hs
  simpa only [mul_sum] using hs

/-- Sparse tight row in the rounding step. -/
theorem drop_row {A : Type*} [Fintype A] (n k : ℕ)
    (hn : 0 < n) (use : A → ℕ) (hr : n ≤ 2*Fintype.card A)
    (hc : (∑ i, use i) ≤ (k+1)*n) :
    ∃ i, use i ≤ 2*(k+1) := by
  by_contra h
  have hp : ∀ i, 2*(k+1)+1 ≤ use i := by
    intro i
    by_contra h'
    exact h ⟨i, by omega⟩
  have he : (∑ _i : A, (2*(k+1)+1)) ≤ ∑ i, use i :=
    sum_le_sum fun i _ => hp i
  rw [sum_const, card_univ, nsmul_eq_mul, Nat.cast_id] at he
  have h1 := Nat.mul_le_mul_left (k+1) hr
  have h2 : 0 < Fintype.card A := by omega
  linarith

#print axioms endpoint
#print axioms no_affine_binary
#print axioms coefficient_unique
#print axioms marked_loss
#print axioms expansion
#print axioms level_sum
#print axioms weighted_levels
#print axioms integrate_cuts
#print axioms drop_row
end ProfileExchange
