import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Finset.Max
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Rat.Lemmas
import Mathlib.Tactic.Linarith

/-! Finite cuts and local rank inequalities. The independence rank is defined
using the actual edges. No theorem about asymptotic extremal sizes is assumed. -/
namespace LocalCuts
variable {α : Type*} [DecidableEq α]

def Free (E : Finset (Finset α)) (B : Finset α) : Prop :=
  ∀ e ∈ E, ¬ e ⊆ B

def families (E : Finset (Finset α)) (B : Finset α) :=
  B.powerset.filter (fun I => ∀ e ∈ E, ¬ e ⊆ I)

def rank (E : Finset (Finset α)) (B : Finset α) : ℕ :=
  (families E B).sup Finset.card

theorem rank_ge {E : Finset (Finset α)} {I B : Finset α}
    (sub : I ⊆ B) (free : Free E I) : I.card ≤ rank E B := by
  exact Finset.le_sup (f := Finset.card)
    (Finset.mem_filter.mpr ⟨Finset.mem_powerset.mpr sub, free⟩ : I ∈ families E B)

theorem rank_attained {E : Finset (Finset α)} (ne : ∅ ∉ E) (B : Finset α) :
    ∃ I ⊆ B, Free E I ∧ rank E B = I.card := by
  have h : (families E B).Nonempty := by
    refine ⟨∅, Finset.mem_filter.mpr ⟨Finset.mem_powerset.mpr (Finset.empty_subset _), ?_⟩⟩
    intro e he es
    exact ne ((Finset.subset_empty.mp es) ▸ he)
  obtain ⟨I, hi, card⟩ := Finset.exists_mem_eq_sup (families E B) h Finset.card
  exact ⟨I, Finset.mem_powerset.mp (Finset.mem_filter.mp hi).1,
    (Finset.mem_filter.mp hi).2, card⟩

def Cross (E : Finset (Finset α)) (V S e : Finset α) : Prop :=
  e ∈ E ∧ e ⊆ V ∧ ¬ e ⊆ S ∧ ¬ e ⊆ V \ S

def Covers (E : Finset (Finset α)) (V S C : Finset α) : Prop :=
  ∀ e, Cross E V S e → ¬ Disjoint e C

/-- Deleting a cover of crossing edges allows two independent sets to be joined. -/
theorem join_free {E : Finset (Finset α)} {V S C I J : Finset α}
    (hs : S ⊆ V) (hi : I ⊆ S) (hj : J ⊆ V \ S)
    (fi : Free E I) (fj : Free E J) (hc : Covers E V S C) :
    Free E ((I ∪ J) \ C) := by
  intro e he h
  have hu : e ⊆ I ∪ J := h.trans Finset.sdiff_subset
  have hv : e ⊆ V := hu.trans (Finset.union_subset (hi.trans hs)
    (hj.trans Finset.sdiff_subset))
  have a : ¬ e ⊆ S := by
    intro es
    apply fi e he
    intro x hx
    rcases Finset.mem_union.mp (hu hx) with hI | hJ
    · exact hI
    · exact False.elim ((Finset.mem_sdiff.mp (hj hJ)).2 (es hx))
  have b : ¬ e ⊆ V \ S := by
    intro et
    apply fj e he
    intro x hx
    rcases Finset.mem_union.mp (hu hx) with hI | hJ
    · exact False.elim ((Finset.mem_sdiff.mp (et hx)).2 (hi hI))
    · exact hJ
  exact hc e ⟨he, hv, a, b⟩ (Finset.disjoint_left.mpr
     (fun _ hx => (Finset.mem_sdiff.mp (h hx)).2))

theorem rank_cut {E : Finset (Finset α)} {V S C : Finset α}
    (ne : ∅ ∉ E) (hs : S ⊆ V) (hc : Covers E V S C) :
    rank E S + rank E (V \ S) ≤ rank E V + C.card := by
  obtain ⟨I, hi, fi, ei⟩ := rank_attained ne S
  obtain ⟨J, hj, fj, ej⟩ := rank_attained ne (V \ S)
  have dis : Disjoint I J := Finset.disjoint_left.mpr
    (fun _ ix jx => (Finset.mem_sdiff.mp (hj jx)).2 (hi ix))
  have sub : (I ∪ J) \ C ⊆ V := Finset.sdiff_subset.trans
    (Finset.union_subset (hi.trans hs) (hj.trans Finset.sdiff_subset))
  have h := rank_ge sub (join_free hs hi hj fi fj hc)
  have hh := Finset.card_le_card (Finset.inter_subset_right (s₁ := I ∪ J) (s₂ := C))
  rw [ei, ej, ← Finset.card_union_of_disjoint dis,
    ← Finset.card_sdiff_add_card_inter (I ∪ J) C]
  exact Nat.add_le_add h hh

def Packing (E : Finset (Finset α)) (V S : Finset α)
    (A : Finset (Finset α)) : Prop :=
  (∀ e ∈ A, Cross E V S e) ∧ ∀ e ∈ A, ∀ f ∈ A, e ≠ f → Disjoint e f

theorem maximal_packing {E : Finset (Finset α)} (V S : Finset α) :
    ∃ A, Packing E V S A ∧ Covers E V S (A.biUnion id) := by
  classical
  let system := E.powerset.filter (Packing E V S)
  have nonempty : system.Nonempty := ⟨∅, by simp [system, Packing]⟩
  obtain ⟨A, mem, maxA⟩ := Finset.exists_max_image system Finset.card nonempty
  obtain ⟨sub, good⟩ := Finset.mem_filter.mp mem
  refine ⟨A, good, ?_⟩
  intro e cross dis
  have eout : e ∉ A := by
    intro ein
    apply cross.2.2.1
    intro x hx
    exact False.elim ((Finset.disjoint_left.mp dis hx)
      (Finset.mem_biUnion.mpr ⟨e, ein, hx⟩))
  have disj : ∀ f ∈ A, Disjoint e f := by
    intro f fin
    exact Finset.disjoint_left.mpr (fun _ ex fx =>
      Finset.disjoint_left.mp dis ex (Finset.mem_biUnion.mpr ⟨f, fin, fx⟩))
  have entry : insert e A ∈ system := by
    refine Finset.mem_filter.mpr ⟨Finset.mem_powerset.mpr
      (Finset.insert_subset cross.1 (Finset.mem_powerset.mp sub)), ?_, ?_⟩
    · intro f hf
      rcases Finset.mem_insert.mp hf with rfl | hf
      · exact cross
      · exact good.1 f hf
    · intro f hf g hg fg
      rcases Finset.mem_insert.mp hf with fe | fin <;>
        rcases Finset.mem_insert.mp hg with ge | gin
      · exact False.elim (fg (fe.trans ge.symm))
      · rw [fe]
        exact disj _ gin
      · rw [ge]
        exact (disj _ fin).symm
      · exact good.2 _ fin _ gin fg
  have bound := maxA _ entry
  rw [Finset.card_insert_of_notMem eout] at bound
  omega

#print axioms rank_cut
#print axioms maximal_packing
end LocalCuts
