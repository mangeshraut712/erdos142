import Mathlib.Combinatorics.Pigeonhole
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.ZMod.Basic
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- The assumption refers to every triple in the block including repeated endpoints.
   Nothing in the proof inverts two. -/
namespace TypeTransfer
open Finset
variable {d m q : ℕ} {B : Finset (Fin d → ZMod m)}

noncomputable def counts (x : Fin q → ↥B) : ↥B → Fin (q+1) :=
  fun b => ⟨#{i | x i = b}, by
    have h := card_filter_le univ (fun i => x i = b)
    simp only [card_univ, Fintype.card_fin] at h
    exact Nat.lt_succ_of_le h⟩

theorem byCounts (x : Fin q → ↥B) (f : ↥B → ℝ) :
    ∑ i, f (x i) = ∑ b, ((counts x b).val : ℝ) * f b := by
  calc
    _ = ∑ i, ∑ b : ↥B, if x i = b then f b else 0 := by simp
    _ = ∑ b : ↥B, ∑ i, if x i = b then f b else 0 := sum_comm
    _ = _ := by
      apply sum_congr rfl
      intro b _
      rw [← sum_filter, sum_const, nsmul_eq_mul]
      rfl

theorem typeTransfer (B : Finset (Fin d → ZMod m)) (q : ℕ)
    (f : ↥B → ℝ)
    (weak : ∀ x y z : ↥B, x.val + z.val = y.val + y.val →
      f y + f y ≤ f x + f z)
    (strict : ∀ x y z : ↥B, x.val + z.val = y.val + y.val → x ≠ z →
      f y + f y < f x + f z) :
    ∃ S : Finset (Fin q → ↥B),
      B.card ^ q / (q+1)^B.card ≤ S.card ∧
      ∀ x ∈ S, ∀ y ∈ S, ∀ z ∈ S,
        (∀ i, (x i).val + (z i).val = (y i).val + (y i).val) → x = z := by
  classical
  have hc : Fintype.card (↥B → Fin (q+1)) * (B.card ^ q / (q+1)^B.card)
      ≤ Fintype.card (Fin q → ↥B) := by
    simp only [Fintype.card_fun, Fintype.card_fin, Fintype.card_coe]
    exact Nat.mul_div_le _ _
  obtain ⟨c,hc'⟩ := Fintype.exists_le_card_fiber_of_mul_le_card
    (counts (B := B) (q := q)) hc
  refine ⟨(univ.filter (fun x : Fin q → ↥B => counts x = c)), hc', ?_⟩
  intro x hx y hy z hz h
  have he (w : Fin q → ↥B) (hw : w ∈ ({v | counts v = c} : Finset (Fin q → ↥B))) :
      ∑ i, f (w i) = ∑ b, ((c b).val : ℝ) * f b := by
    rw [byCounts, (mem_filter.mp hw).2]
  funext i
  by_contra hi
  have hh : ∑ j, (f (y j) + f (y j)) < ∑ j, (f (x j) + f (z j)) :=
    sum_lt_sum (fun j _ => weak _ _ _ (h j))
      ⟨i, mem_univ i, strict _ _ _ (h i) hi⟩
  simp only [sum_add_distrib, he x hx, he y hy, he z hz] at hh
  exact lt_irrefl _ hh
#print axioms typeTransfer
end TypeTransfer
