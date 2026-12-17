import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Finset.Max
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Positivity
open Finset

namespace Layers
variable {α : Type*} [DecidableEq α]
def inside (E : Finset (Finset α)) (B : Finset α) := E.filter (· ⊆ B)
def free (E : Finset (Finset α)) (V : Finset α) :=
  V.powerset.filter (fun I => inside E I = ∅)

theorem peel (E : Finset (Finset α)) (he : ∀ e ∈ E, 2 ≤ e.card)
    (B : Finset α) : ∃ I ∈ free E B,
    (B \ I).card + (inside E (B \ I)).card ≤ (inside E B).card := by
  have h0 : ∅ ∈ free E B := by
    refine mem_filter.mpr ⟨mem_powerset.mpr (empty_subset _), ?_⟩
    apply eq_empty_of_forall_notMem
    intro e h
    obtain ⟨hm,hs⟩ := mem_filter.mp h
    have := (he e hm).trans (card_le_card hs)
    simp at this
  obtain ⟨I,hI,hmax⟩ := exists_max_image (free E B) card ⟨_,h0⟩
  refine ⟨I,hI,?_⟩
  obtain ⟨hi,hi0⟩ := mem_filter.mp hI
  have hiB := mem_powerset.mp hi
  let T := inside E B \ inside E (B \ I)
  have hw : ∀ x ∈ B \ I, ∃ e ∈ T, e \ I = {x} := by
    intro x hx
    obtain ⟨xb,xi⟩ := mem_sdiff.mp hx
    have hn : (inside E (insert x I)).Nonempty := by
      by_contra h
      have hh := hmax (insert x I) (mem_filter.mpr
        ⟨mem_powerset.mpr (insert_subset xb hiB), not_nonempty_iff_eq_empty.mp h⟩)
      rw [card_insert_of_notMem xi] at hh
      omega
    obtain ⟨e,he'⟩ := hn
    obtain ⟨hm,hs⟩ := mem_filter.mp he'
    have xe : x ∈ e := by
      by_contra hx'
      have hsub : e ⊆ I := fun y hy => (mem_insert.mp (hs hy)).resolve_left
        (by intro hyx; subst y; contradiction)
      have : e ∈ inside E I := mem_filter.mpr ⟨hm,hsub⟩
      simp [hi0] at this
    refine ⟨e, mem_sdiff.mpr ⟨mem_filter.mpr ⟨hm,Subset.trans hs
      (insert_subset xb hiB)⟩,?_⟩,?_⟩
    · intro h
      have hsub : e ⊆ {x} := by
        intro y hy
        exact mem_singleton.mpr ((mem_insert.mp (hs hy)).resolve_right
          (mem_sdiff.mp ((mem_filter.mp h).2 hy)).2)
      have := (he e hm).trans (card_le_card hsub)
      simp at this
    · ext y
      simp only [mem_sdiff,mem_singleton]
      exact ⟨fun h => (mem_insert.mp (hs h.1)).resolve_right h.2,
        by rintro rfl; exact ⟨xe,xi⟩⟩
  classical
  let f (x : α) := if h : x ∈ B \ I then (hw x h).choose else ∅
  have hf : ∀ x ∈ B \ I, f x ∈ T ∧ f x \ I = {x} := by
    intro x hx
    simpa only [f,dite_eq_left hx] using (hw x hx).choose_spec
  have hle : (B \ I).card ≤ T.card := by
    apply card_le_card_of_injOn f (fun x hx => (hf x hx).1)
    intro x hx y hy heq
    have h := (hf x hx).2
    rw [heq,(hf y hy).2] at h
    simpa using h.symm
  have hsub : inside E (B \ I) ⊆ inside E B := by
    intro e h
    obtain ⟨hm,hs⟩ := mem_filter.mp h
    exact mem_filter.mpr ⟨hm,Subset.trans hs sdiff_subset⟩
  exact (Nat.add_le_add_right hle _).trans_eq (card_sdiff_add_card_eq_card hsub)

noncomputable def Z (E : Finset (Finset α)) (V : Finset α) (z : ℝ) :=
  ∑ I ∈ free E V, z ^ I.card
noncomputable def W (E : Finset (Finset α)) (V : Finset α) (z u : ℝ) :=
  ∑ B ∈ V.powerset, z ^ B.card * u ^ (inside E B).card

theorem step (E : Finset (Finset α)) (he : ∀ e ∈ E, 2 ≤ e.card)
    (V : Finset α) (z u : ℝ) (hz : 0 ≤ z) (hu : 0 ≤ u) (hu1 : u ≤ 1) :
    W E V z u ≤ Z E V z * W E V (z*u) u := by
  let I := fun B => (peel E he B).choose
  let g := fun B => (I B,B \ I B)
  let w := fun p : Finset α × Finset α =>
    z ^ p.1.card * ((z*u) ^ p.2.card * u ^ (inside E p.2).card)
  have hi (B : Finset α) : I B ⊆ B :=
    mem_powerset.mp (mem_filter.mp (peel E he B).choose_spec.1).1
  have recov (B : Finset α) : (g B).2 ∪ (g B).1 = B :=
    sdiff_union_of_subset (hi B)
  have inj : Set.InjOn g ↑V.powerset := by
    intro B _ C _ h
    exact (recov B).symm.trans ((congrArg (fun p : Finset α × Finset α =>
      p.2 ∪ p.1) h).trans (recov C))
  have sub : V.powerset.image g ⊆ (free E V ×ˢ V.powerset) := by
    intro p hp
    obtain ⟨B,hB,rfl⟩ := mem_image.mp hp
    have hv := mem_powerset.mp hB
    exact mem_product.mpr ⟨mem_filter.mpr ⟨mem_powerset.mpr (Subset.trans (hi B) hv),
      (mem_filter.mp (peel E he B).choose_spec.1).2⟩,
      mem_powerset.mpr (Subset.trans sdiff_subset hv)⟩
  calc
    W E V z u ≤ ∑ B ∈ V.powerset, w (g B) := by
      apply sum_le_sum
      intro B _
      have h : (B \ I B).card + (inside E (B \ I B)).card ≤ (inside E B).card :=
        (peel E he B).choose_spec.2
      refine (mul_le_mul_of_nonneg_left (pow_le_pow_of_le_one hu hu1 h)
        (pow_nonneg hz B.card)).trans_eq ?_
      have hc := card_sdiff_add_card_eq_card (hi B)
      simp only [w,g, pow_add,mul_pow,← mul_assoc]
      rw [mul_comm (z ^ (I B).card) (z ^ (B \ I B).card),← pow_add,hc]
    _ = ∑ p ∈ V.powerset.image g, w p := (sum_image inj).symm
    _ ≤ ∑ p ∈ free E V ×ˢ V.powerset, w p :=
      sum_le_sum_of_subset_of_nonneg sub (by intros; unfold w; positivity)
    _ = _ := by simp only [sum_product,w,Z,W,sum_mul,mul_sum]; exact sum_comm
end Layers
#print axioms Layers.peel
#print axioms Layers.step

namespace Layers
variable {α : Type*} [DecidableEq α]

theorem iterate (E : Finset (Finset α)) (he : ∀ e ∈ E, 2 ≤ e.card)
    (V : Finset α) (z u : ℝ) (hz : 0 ≤ z) (hu : 0 ≤ u) (hu1 : u ≤ 1)
    (n : ℕ) :
    W E V z u ≤ (∏ i ∈ range n, Z E V (z*u^i)) * W E V (z*u^n) u := by
  induction n generalizing z with
  | zero => simp
  | succ n ih =>
    have hn : 0 ≤ Z E V z := sum_nonneg (fun _ _ => by positivity)
    refine (step E he V z u hz hu hu1).trans
      ((mul_le_mul_of_nonneg_left (ih (z*u) (mul_nonneg hz hu)) hn).trans_eq ?_)
    rw [prod_range_succ',pow_zero,mul_one,mul_comm _ (Z E V z),mul_assoc]
    simp only [pow_succ',mul_assoc]
end Layers
#print axioms Layers.iterate
