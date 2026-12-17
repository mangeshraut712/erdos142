import LocalCuts
import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

/-! Deterministic alteration on a finite hypergraph, including the exact
multilinear interpolation and the deletion at an integral endpoint. -/
namespace FractionalRounding
open LocalCuts Finset
variable {α : Type*} [DecidableEq α]
noncomputable section

def mass (V : Finset α) (p : α → ℝ) : ℝ := ∑ x ∈ V, p x

def edgeSum (E : Finset (Finset α)) (p : α → ℝ) : ℝ :=
  ∑ e ∈ E, ∏ x ∈ e, p x

def payoff (E : Finset (Finset α)) (V : Finset α) (p : α → ℝ) : ℝ :=
  mass V p - edgeSum E p

def pin (p : α → ℝ) (a : α) (b : ℝ) : α → ℝ :=
  fun x => if x = a then b else p x

theorem pin_edge (p : α → ℝ) (a : α) (e : Finset α) :
    (∏ x ∈ e, p x) =
      (1-p a) * (∏ x ∈ e, pin p a 0 x) + p a * (∏ x ∈ e, pin p a 1 x) := by
  by_cases ha : a ∈ e
  · have hz := prod_eq_zero (f := pin p a 0) ha (by simp [pin])
    have ho : (∏ x ∈ e, pin p a 1 x) = ∏ x ∈ e.erase a, p x := by
      rw [← mul_prod_erase _ _ ha, show pin p a 1 a = 1 by simp [pin], one_mul]
      refine prod_congr rfl ?_
      intro x hx
      exact ite_eq_right (mem_erase.mp hx).1
    rw [hz, ho, mul_zero, zero_add, mul_prod_erase _ _ ha]
  · have hr (b : ℝ) : (∏ x ∈ e, pin p a b x) = ∏ x ∈ e, p x := by
      refine prod_congr rfl ?_
      intro x hx
      exact ite_eq_right (show x ≠ a by rintro rfl; exact ha hx)
    rw [hr, hr]
    ring

theorem pin_payoff (E : Finset (Finset α)) (V : Finset α) (p : α → ℝ) (a : α) :
    payoff E V p =
      (1-p a)*payoff E V (pin p a 0) + p a*payoff E V (pin p a 1) := by
  have hm : mass V p =
      (1-p a)*mass V (pin p a 0) + p a*mass V (pin p a 1) := by
    unfold mass
    rw [mul_sum, mul_sum, ← sum_add_distrib]
    refine sum_congr rfl ?_
    intro x _
    by_cases hx : x = a
    · subst x
      simp [pin]
    · simp only [pin, ite_eq_right hx]
      ring
  have hp : edgeSum E p =
      (1-p a)*edgeSum E (pin p a 0) + p a*edgeSum E (pin p a 1) := by
    unfold edgeSum
    rw [mul_sum, mul_sum, ← sum_add_distrib]
    exact sum_congr rfl (fun e _ => pin_edge p a e)
  unfold payoff
  rw [hm, hp]
  ring

/-- Pinning the coordinates one by one never needs to reduce the payoff. -/
theorem pin_many (E : Finset (Finset α)) (V T : Finset α) (p : α → ℝ)
    (hp : ∀ x ∈ V, 0 ≤ p x ∧ p x ≤ 1) (sub : T ⊆ V) :
    ∃ q : α → ℝ, (∀ x ∈ V, 0 ≤ q x ∧ q x ≤ 1) ∧
      (∀ x ∈ T, q x = 0 ∨ q x = 1) ∧ payoff E V p ≤ payoff E V q := by
  induction T using Finset.induction_on with
  | empty => exact ⟨p, hp, by simp, le_rfl⟩
  | @insert a T ha ih =>
    obtain ⟨q, hq, hT, hpay⟩ := ih ((subset_insert _ _).trans sub)
    obtain ⟨lo, hi⟩ := hq a (sub (mem_insert_self _ _))
    have ch : ∃ b : ℝ, (b = 0 ∨ b = 1) ∧ payoff E V q ≤ payoff E V (pin q a b) := by
      rcases le_total (payoff E V (pin q a 0)) (payoff E V (pin q a 1)) with h|h
      · refine ⟨1, Or.inr rfl, ?_⟩
        rw [pin_payoff E V q a]
        linarith [mul_le_mul_of_nonneg_left h (sub_nonneg.mpr hi)]
      · refine ⟨0, Or.inl rfl, ?_⟩
        rw [pin_payoff E V q a]
        linarith [mul_le_mul_of_nonneg_left h lo]
    obtain ⟨b, hb, hch⟩ := ch
    refine ⟨pin q a b, ?_, ?_, hpay.trans hch⟩
    · intro x hx
      by_cases eq : x = a
      · rcases hb with rfl|rfl <;> simp [pin, eq]
      · simpa only [pin, ite_eq_right eq] using hq x hx
    · intro x hx
      rcases mem_insert.mp hx with rfl|h
      · simpa [pin] using hb
      · simpa only [pin, ite_eq_right (show x ≠ a by rintro rfl; exact ha h)] using hT x h

theorem delete_edges {E : Finset (Finset α)} {V I : Finset α}
    (ne : ∅ ∉ E) (sub : I ⊆ V) :
    I.card ≤ rank E V + (E.filter (fun e => e ⊆ I)).card := by
  let D := E.filter (fun e => e ⊆ I)
  have ex (e : ↥D) : ∃ x, x ∈ (e : Finset α) := by
    apply nonempty_iff_ne_empty.mpr
    intro h
    exact ne (h ▸ (mem_filter.mp e.property).1)
  let f : ↥D → α := fun e => Classical.choose (ex e)
  let C := D.attach.image f
  have hcard : C.card ≤ D.card := card_image_le.trans (le_of_eq card_attach)
  have hf : Free E (I \ C) := by
    intro e he he'
    have hd : e ∈ D := mem_filter.mpr ⟨he, he'.trans sdiff_subset⟩
    let u : ↥D := ⟨e, hd⟩
    have hm : f u ∈ e := Classical.choose_spec (ex u)
    have hc : f u ∈ C := mem_image.mpr ⟨u, mem_attach _ _, rfl⟩
    exact (mem_sdiff.mp (he' hm)).2 hc
  have hh := rank_ge (sdiff_subset.trans sub) hf
  have hi : (I ∩ C).card ≤ D.card := (card_le_card inter_subset_right).trans hcard
  rw [← card_sdiff_add_card_inter I C]
  exact Nat.add_le_add hh hi

theorem alter {E : Finset (Finset α)} {V : Finset α} {p : α → ℝ}
    (ne : ∅ ∉ E) (inc : ∀ e ∈ E, e ⊆ V)
    (hp : ∀ x ∈ V, 0 ≤ p x ∧ p x ≤ 1) :
    mass V p - edgeSum E p ≤ (rank E V : ℝ) := by
  obtain ⟨q, hq, hi, hpay⟩ := pin_many E V V p hp (Subset.refl V)
  let I := V.filter (fun x => q x = 1)
  have hm : mass V q = (I.card : ℝ) := by
    unfold mass
    refine Eq.trans (b := ∑ x ∈ V, if q x = 1 then (1 : ℝ) else 0) ?_
      (sum_boole _ _)
    refine sum_congr rfl ?_
    intro x hx
    rcases hi x hx with h|h <;> simp [h]
  have hs : ((E.filter (fun e => e ⊆ I)).card : ℝ) ≤ edgeSum E q := by
    rw [← sum_boole]
    refine sum_le_sum ?_
    intro e he
    split_ifs with h
    · exact le_of_eq (prod_eq_one (fun x hx => (mem_filter.mp (h hx)).2)).symm
    · exact prod_nonneg (fun x hx => (hq x (inc e he hx)).1)
  have hx : (I.card : ℝ) ≤ (rank E V : ℝ) + ((E.filter (fun e => e ⊆ I)).card : ℝ) := by
    exact_mod_cast delete_edges ne (show I ⊆ V from filter_subset _ _)
  change payoff E V p ≤ _
  apply hpay.trans
  unfold payoff
  rw [hm]
  linarith

#print axioms pin_edge
#print axioms pin_payoff
#print axioms pin_many
#print axioms delete_edges
#print axioms alter
end
end FractionalRounding
