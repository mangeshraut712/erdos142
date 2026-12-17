import Critical

/-! The excess over a multiple of the true rank gives expansion in
    weight, independent of the total ambient size and the degree cap. -/
namespace LocalCuts
variable {α : Type*} [DecidableEq α]

def weightedScore (E : Finset (Finset α)) (u : α → ℚ) (a : ℚ)
    (W : Finset α) : ℚ := (∑ x ∈ W, u x) - (1+a)*rank E W

theorem weighted_cover {E : Finset (Finset α)} {u : α → ℚ} {a : ℚ}
    {W S C : Finset α} (ne : ∅ ∉ E) (sub : S ⊆ W) (an : 0 ≤ a)
    (localRank : ∑ x ∈ S, u x ≤ (rank E S : ℚ))
    (drop : weightedScore E u a (W \ S) < weightedScore E u a W)
    (hc : Covers E W S C) :
    a * rank E S < (1+a) * C.card := by
  have hcut : (rank E S : ℚ) + rank E (W \ S) ≤ rank E W + (C.card : ℚ) := by
    exact_mod_cast rank_cut ne sub hc
  have scaled := mul_le_mul_of_nonneg_left hcut (show 0 ≤ 1+a by linarith)
  have sums := Finset.sum_sdiff (f := u) sub
  unfold weightedScore at drop
  linarith only [sums, drop, localRank, scaled]

theorem weighted_boundary {E : Finset (Finset α)} {u : α → ℚ} {a : ℚ}
    {W S C : Finset α} (ne : ∅ ∉ E) (sub : S ⊆ W) (an : 0 ≤ a)
    (localRank : ∑ x ∈ S, u x ≤ (rank E S : ℚ))
    (csub : C ⊆ W \ S)
    (drop : weightedScore E u a (W \ (S ∪ C)) < weightedScore E u a W)
    (hc : Covers E W S C) :
    a * rank E S < ∑ x ∈ C, u x := by
  have nc : S ⊆ W \ C := by
    intro x hx
    exact Finset.mem_sdiff.mpr ⟨sub hx,fun h => (Finset.mem_sdiff.mp (csub h)).2 hx⟩
  have cut : Covers E (W \ C) S ∅ := by
    intro e ce _
    apply hc e
    · refine ⟨ce.1, ce.2.1.trans Finset.sdiff_subset, ce.2.2.1, ?_⟩
      intro h
      apply ce.2.2.2
      intro x hx
      exact Finset.mem_sdiff.mpr ⟨ce.2.1 hx, (Finset.mem_sdiff.mp (h hx)).2⟩
    · exact Finset.disjoint_left.mpr (fun _ hx => (Finset.mem_sdiff.mp (ce.2.1 hx)).2)
  have eq : (W \ C) \ S = W \ (S ∪ C) := by
    ext
    simp only [Finset.mem_sdiff, Finset.mem_union]
    tauto
  have hcut := rank_cut ne nc cut
  rw [eq,Finset.card_empty,Nat.add_zero] at hcut
  obtain ⟨I, subI, freeI, cardI⟩ := rank_attained (E := E) ne (W \ C)
  have more := rank_ge (subI.trans (Finset.sdiff_subset (s := W) (t := C))) freeI
  rw [←cardI] at more
  have ready : (rank E S : ℚ) + rank E (W \ (S ∪ C)) ≤ rank E W := by
    exact_mod_cast hcut.trans more
  have scaled := mul_le_mul_of_nonneg_left ready (show 0 ≤ 1+a by linarith)
  have dis : Disjoint S C := Finset.disjoint_left.mpr
    (fun _ sx cx => (Finset.mem_sdiff.mp (csub cx)).2 sx)
  have sums := Finset.sum_sdiff (f := u) (Finset.union_subset sub (csub.trans Finset.sdiff_subset))
  rw [Finset.sum_union dis] at sums
  unfold weightedScore at drop
  linarith only [sums, drop, localRank, scaled]

theorem weighted_critical {E : Finset (Finset α)} {u : α → ℚ} {a : ℚ}
    {k t : ℕ} {B : Finset α} (ne : ∅ ∉ E)
    (bounded : ∀ e ∈ E, e.card ≤ k) (nonneg : 0 ≤ a)
    (localRank : ∀ S ⊆ B, S.card ≤ t → ∑ x ∈ S, u x ≤ (rank E S : ℚ)) :
    ∃ W ⊆ B, weightedScore E u a B ≤ weightedScore E u a W ∧
      ∀ S ⊆ W, S.Nonempty → S.card ≤ t →
        (∀ C ⊆ W \ S, Covers E W S C → a * rank E S < ∑ x ∈ C, u x) ∧
        ∃ A, Packing E W S A ∧ a * rank E S < (1+a) * (A.card : ℚ)*k := by
  obtain ⟨W, wb, high, dec⟩ := strict_maximizer B (weightedScore E u a)
  refine ⟨W, wb, high, ?_⟩
  intro S sw sn small
  have loc := localRank S (sw.trans wb) small
  obtain ⟨x,hx⟩ := sn
  constructor
  · intro C cs hc
    have strict : W \ (S ∪ C) ⊂ W :=
      (Finset.ssubset_iff_of_subset Finset.sdiff_subset).mpr
        ⟨x,sw hx,fun h => (Finset.mem_sdiff.mp h).2 (Finset.mem_union_left _ hx)⟩
    exact weighted_boundary ne sw nonneg loc cs (dec _ strict) hc
  · have strict : W \ S ⊂ W :=
      (Finset.ssubset_iff_of_subset Finset.sdiff_subset).mpr
        ⟨x,sw hx,fun h => (Finset.mem_sdiff.mp h).2 hx⟩
    obtain ⟨A, matchA, cover⟩ := maximal_packing (E := E) W S
    have h := weighted_cover ne sw nonneg loc (dec _ strict) cover
    have b := Finset.card_biUnion_le_card_mul A id k (fun e he => bounded e (matchA.1 e he).1)
    refine ⟨A, matchA, h.trans_le ?_⟩
    rw [mul_assoc]
    exact mul_le_mul_of_nonneg_left (by exact_mod_cast b) (by linarith)

#print axioms weighted_cover
#print axioms weighted_boundary
#print axioms weighted_critical
end LocalCuts
