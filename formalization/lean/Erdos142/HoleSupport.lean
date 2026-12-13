/-
Copyright (c) 2026 Mangesh Raut. All rights reserved.
Released under Apache 2.0 license as described in the file LICENSE.
Authors: Mangesh Raut
-/
import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Basic
import Mathlib.Data.Finset.Basic

/-!
# Pointwise Hole Support for Four-Term Progression-Free Sets

This file formalizes the algebraic core of the multi-channel completion field
for subsets of `ZMod p` containing no non-trivial 4-term arithmetic progressions.

## Main Definitions:
- `IsAP4Free A`: A subset `A ⊆ ZMod p` contains no 4-term progression with step `h ≠ 0`.
- `q_channel j A v`: The $j$-th completion channel evaluated at point `v`.
- `q_total A v`: The total completion field `∑ j, q_channel j A v`.

## Main Theorems:
- `pointwise_hole_support`: For any 4-AP-free set `A`, `v ∈ A → q_channel j A v = 0`.
- `indicator_mul_q_eq_zero`: Pointwise identity `B(v) * q_channel j A v = 0`.
- `total_hole_support`: `B(v) * q_total A v = 0`.
-/

namespace Erdos142

variable {p : ℕ} [Fact (Nat.Prime p)]

/-- A set `A ⊆ ZMod p` is free of non-trivial 4-term arithmetic progressions. -/
def IsAP4Free (A : Finset (ZMod p)) : Prop :=
  ∀ (x h : ZMod p), h ≠ 0 →
    ¬ (x ∈ A ∧ (x + h) ∈ A ∧ (x + 2 * h) ∈ A ∧ (x + 3 * h) ∈ A)

/-- Indicator function of a subset `A` as a real-valued function. -/
noncomputable def indicator (A : Finset (ZMod p)) (x : ZMod p) : ℝ :=
  if x ∈ A then 1 else 0

/-- Weight kernel for the step `h` (e.g. tent kernel, non-negative). -/
variable (W : ZMod p → ℝ) (hW_nonneg : ∀ h, 0 ≤ W h)

/-- The 4 anchor slots j ∈ {0, 1, 2, 3}. -/
def Slot : Finset ℕ := {0, 1, 2, 3}

/-- The j-th completion channel summand for point v and step h. -/
noncomputable def slotProd (j : ℕ) (A : Finset (ZMod p)) (v h : ZMod p) : ℝ :=
  match j with
  | 0 => indicator A (v + h) * indicator A (v + 2 * h) * indicator A (v + 3 * h)
  | 1 => indicator A (v - h) * indicator A (v + h) * indicator A (v + 2 * h)
  | 2 => indicator A (v - 2 * h) * indicator A (v - h) * indicator A (v + h)
  | 3 => indicator A (v - 3 * h) * indicator A (v - 2 * h) * indicator A (v - h)
  | _ => 0

/-- The j-th completion channel field at point v. -/
noncomputable def qChannel (W : ZMod p → ℝ) (j : ℕ) (A : Finset (ZMod p)) (v : ZMod p) : ℝ :=
  ∑ h in (Finset.univ.filter (· ≠ 0)), W h * slotProd j A v h

/-- Total completion field at point v. -/
noncomputable def qTotal (W : ZMod p → ℝ) (A : Finset (ZMod p)) (v : ZMod p) : ℝ :=
  ∑ j in Slot, qChannel W j A v

/-- Indicator of x is non-zero iff x ∈ A. -/
lemma indicator_ne_zero_iff (A : Finset (ZMod p)) (x : ZMod p) :
    indicator A x ≠ 0 ↔ x ∈ A := by
  dsimp [indicator]
  split_ifs with h
  · simp
  · simp

/-- If slotProd is non-zero and v ∈ A, then there exists a non-trivial 4-AP in A. -/
lemma slotProd_ne_zero_imp_ap (A : Finset (ZMod p)) (j : ℕ) (hj : j ∈ Slot)
    (v h : ZMod p) (hv : v ∈ A) (hprod : slotProd j A v h ≠ 0) :
    ∃ x : ZMod p, x ∈ A ∧ (x + h) ∈ A ∧ (x + 2 * h) ∈ A ∧ (x + 3 * h) ∈ A := by
  simp only [Slot, Finset.mem_insert, Finset.mem_singleton] at hj
  rcases hj with rfl | rfl | rfl | rfl
  · -- Case j = 0: x = v
    dsimp [slotProd] at hprod
    have h3_ind : indicator A (v + 3 * h) ≠ 0 := right_ne_zero_of_mul hprod
    have h12_ind := left_ne_zero_of_mul hprod
    have h1_ind : indicator A (v + h) ≠ 0 := left_ne_zero_of_mul h12_ind
    have h2_ind : indicator A (v + 2 * h) ≠ 0 := right_ne_zero_of_mul h12_ind
    rw [indicator_ne_zero_iff] at h1_ind h2_ind h3_ind
    exact ⟨v, hv, h1_ind, h2_ind, h3_ind⟩
  · -- Case j = 1: x = v - h
    dsimp [slotProd] at hprod
    have h2_ind : indicator A (v + 2 * h) ≠ 0 := right_ne_zero_of_mul hprod
    have h01_ind := left_ne_zero_of_mul hprod
    have h0_ind : indicator A (v - h) ≠ 0 := left_ne_zero_of_mul h01_ind
    have h1_ind : indicator A (v + h) ≠ 0 := right_ne_zero_of_mul h01_ind
    rw [indicator_ne_zero_iff] at h0_ind h1_ind h2_ind
    refine ⟨v - h, h0_ind, ?_, ?_, ?_⟩
    · have heq : (v - h) + h = v := sub_add_cancel v h
      rw [heq]; exact hv
    · have heq : (v - h) + 2 * h = v + h := by ring
      rw [heq]; exact h1_ind
    · have heq : (v - h) + 3 * h = v + 2 * h := by ring
      rw [heq]; exact h2_ind
  · -- Case j = 2: x = v - 2*h
    dsimp [slotProd] at hprod
    have h1_ind : indicator A (v + h) ≠ 0 := right_ne_zero_of_mul hprod
    have h01_ind := left_ne_zero_of_mul hprod
    have h0_ind : indicator A (v - 2 * h) ≠ 0 := left_ne_zero_of_mul h01_ind
    have hm1_ind : indicator A (v - h) ≠ 0 := right_ne_zero_of_mul h01_ind
    rw [indicator_ne_zero_iff] at h0_ind hm1_ind h1_ind
    refine ⟨v - 2 * h, h0_ind, ?_, ?_, ?_⟩
    · have heq : (v - 2 * h) + h = v - h := by ring
      rw [heq]; exact hm1_ind
    · have heq : (v - 2 * h) + 2 * h = v := by ring
      rw [heq]; exact hv
    · have heq : (v - 2 * h) + 3 * h = v + h := by ring
      rw [heq]; exact h1_ind
  · -- Case j = 3: x = v - 3*h
    dsimp [slotProd] at hprod
    have hm1_ind : indicator A (v - h) ≠ 0 := right_ne_zero_of_mul hprod
    have h01_ind := left_ne_zero_of_mul hprod
    have h0_ind : indicator A (v - 3 * h) ≠ 0 := left_ne_zero_of_mul h01_ind
    have hm2_ind : indicator A (v - 2 * h) ≠ 0 := right_ne_zero_of_mul h01_ind
    rw [indicator_ne_zero_iff] at h0_ind hm2_ind hm1_ind
    refine ⟨v - 3 * h, h0_ind, ?_, ?_, ?_⟩
    · have heq : (v - 3 * h) + h = v - 2 * h := by ring
      rw [heq]; exact hm2_ind
    · have heq : (v - 3 * h) + 2 * h = v - h := by ring
      rw [heq]; exact hm1_ind
    · have heq : (v - 3 * h) + 3 * h = v := by ring
      rw [heq]; exact hv

/--
Pointwise Hole Support Theorem:
If A is 4-AP-free, then for every anchor slot j ∈ {0, 1, 2, 3} and every point v ∈ A,
the completion field q_j(v) vanishes identically.
-/
theorem pointwise_hole_support (A : Finset (ZMod p)) (hA : IsAP4Free A)
    (j : ℕ) (hj : j ∈ Slot) (v : ZMod p) (hv : v ∈ A) :
    qChannel W j A v = 0 := by
  dsimp [qChannel]
  apply Finset.sum_eq_zero
  intro h hh
  have h_ne : h ≠ 0 := (Finset.mem_filter.mp hh).2
  by_cases hprod : slotProd j A v h = 0
  · rw [hprod, MulZeroClass.mul_zero]
  · exfalso
    have hap := slotProd_ne_zero_imp_ap A j hj v h hv hprod
    rcases hap with ⟨x, hx0, hx1, hx2, hx3⟩
    exact hA x h h_ne ⟨hx0, hx1, hx2, hx3⟩

/-- Pointwise algebraic identity: B(v) * q_j(v) = 0 everywhere on ZMod p. -/
theorem indicator_mul_q_channel_eq_zero (A : Finset (ZMod p)) (hA : IsAP4Free A)
    (j : ℕ) (hj : j ∈ Slot) (v : ZMod p) :
    indicator A v * qChannel W j A v = 0 := by
  by_cases hv : v ∈ A
  · rw [pointwise_hole_support W A hA j hj v hv, MulZeroClass.mul_zero]
  · dsimp [indicator]
    rw [if_neg hv, MulZeroClass.zero_mul]

/-- Total completion field is supported strictly on the holes: B(v) * q(v) = 0. -/
theorem indicator_mul_q_total_eq_zero (A : Finset (ZMod p)) (hA : IsAP4Free A) (v : ZMod p) :
    indicator A v * qTotal W A v = 0 := by
  dsimp [qTotal]
  rw [Finset.mul_sum]
  apply Finset.sum_eq_zero
  intro j hj
  exact indicator_mul_q_channel_eq_zero W A hA j hj v

end Erdos142
