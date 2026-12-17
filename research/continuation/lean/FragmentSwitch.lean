import LocalCuts

/-! The inverse in the singleton switch. It works for arbitrary
inhomogeneous finite hypergraphs, without a codegree condition. -/
namespace FragmentSwitch
open Finset LocalCuts
variable {α : Type*} [DecidableEq α]
variable {H : Finset (Finset α)} {X F Y E : Finset α} {v : α}

def Minimal (H : Finset (Finset α)) (X F : Finset α) : Prop :=
  (∃ E ∈ H, E \ X = F) ∧ (∀ E ∈ H, E \ X ⊆ F → E \ X = F)

def finish (X F : Finset α) (v : α) := X ∪ F.erase v

theorem disjoint (h : Minimal H X F) : Disjoint F X := by
  obtain ⟨e, _, he⟩ := h.1
  rw [← he]
  exact disjoint_left.mpr fun _ h' => (mem_sdiff.mp h').2

theorem through (h : Minimal H X F) (he : E ∈ H)
    (hs : E ⊆ insert v (finish X F v)) (hv : v ∈ F) :
    E \ X = F := by
  apply h.2 E he
  intro i hi
  obtain ⟨hE,hX⟩ := mem_sdiff.mp hi
  rcases mem_insert.mp (hs hE) with e | h'
  · exact e.symm ▸ hv
  · exact (mem_erase.mp ((mem_union.mp h').resolve_left hX)).2

theorem forward (h : Minimal H X F) (hv : v ∈ F) :
    Free H (finish X F v) ∧ v ∉ finish X F v ∧
      ∃ E ∈ H, E ⊆ insert v (finish X F v) := by
  have hn : v ∉ X := disjoint_left.mp (disjoint h) hv
  have hn' : v ∉ finish X F v := by simp [finish, hn]
  refine ⟨?_, hn', ?_⟩
  · intro e he hs
    have heq := through h he (hs.trans (subset_insert v _)) hv
    have : v ∈ e \ X := heq.symm ▸ hv
    exact hn' (hs (mem_sdiff.mp this).1)
  · obtain ⟨e, he, hF⟩ := h.1
    refine ⟨e, he, ?_⟩
    intro x hx
    by_cases eq : x = v
    · exact mem_insert.mpr (Or.inl eq)
    refine mem_insert.mpr (Or.inr (mem_union.mpr ?_))
    by_cases h0 : x ∈ X
    · exact Or.inl h0
    refine Or.inr (mem_erase.mpr ⟨eq, ?_⟩)
    rw [← hF]
    exact mem_sdiff.mpr ⟨hx,h0⟩

theorem recover (h : Minimal H X F) (v : α) :
    finish X F v \ F.erase v = X := by
  ext i
  constructor
  · intro hi
    exact (mem_union.mp (mem_sdiff.mp hi).1).resolve_right (mem_sdiff.mp hi).2
  · intro hi
    refine mem_sdiff.mpr ⟨mem_union_left _ hi, ?_⟩
    intro hf
    exact disjoint_left.mp (disjoint h) (mem_erase.mp hf).2 hi

theorem fiber {k j : ℕ}
    (R : Finset (Finset α × Finset α))
    (hr : ∀ t ∈ R, Minimal H t.1 t.2 ∧ v ∈ t.2 ∧
                    t.2.card = j ∧ finish t.1 t.2 v = Y)
    (he : E ∈ H) (hs : E ⊆ insert v Y) (hv : v ∈ E) (hk : E.card ≤ k) :
    R.card ≤ (k-1).choose (j-1) := by
  have bound : R.card ≤ ((E.erase v).powersetCard (j-1)).card := by
    apply card_le_card_of_injOn (fun t => t.2.erase v)
    · intro t ht
      obtain ⟨h,hv',hc,hy⟩ := hr t ht
      have sub : E ⊆ insert v (finish t.1 t.2 v) := by rw [hy]; exact hs
      have heq := through h he sub hv'
      apply mem_powersetCard.mpr
      constructor
      · intro x hx
        obtain ⟨hne,hm⟩ := mem_erase.mp hx
        rw [← heq] at hm
        exact mem_erase.mpr ⟨hne, (mem_sdiff.mp hm).1⟩
      · rw [card_erase_of_mem hv', hc]
    · intro a ha b hb eq
      obtain ⟨h1,h2,_,h4⟩ := hr a ha
      obtain ⟨g1,g2,_,g4⟩ := hr b hb
      change a.2.erase v = b.2.erase v at eq
      apply Prod.ext
      · have r1 := recover h1 v
        have r2 := recover g1 v
        rw [h4, eq] at r1
        rw [g4] at r2
        exact r1.symm.trans r2
      · exact (insert_erase h2).symm.trans
          ((congrArg (insert v) eq).trans (insert_erase g2))
  rw [card_powersetCard, card_erase_of_mem hv] at bound
  exact bound.trans (Nat.choose_le_choose _ (Nat.sub_le_sub_right hk 1))

#print axioms disjoint
#print axioms through
#print axioms forward
#print axioms recover
#print axioms fiber
end FragmentSwitch
