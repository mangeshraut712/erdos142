import LocalCuts
import Mathlib.Algebra.Order.Field.Rat

namespace LocalCuts
variable {α : Type*}

/-- A finite score has a maximizer whose score strictly drops on every
proper subset. The tie is settled by the smallest cardinality. -/
theorem strict_maximizer (B : Finset α) (s : Finset α → ℚ) :
    ∃ W ⊆ B, s B ≤ s W ∧ ∀ T ⊂ W, s T < s W := by
  obtain ⟨X, xmem, top⟩ := Finset.exists_max_image B.powerset s
    ⟨B, Finset.mem_powerset.mpr (Finset.Subset.refl _)⟩
  let ties := B.powerset.filter (fun T => s T = s X)
  obtain ⟨W, wmem, wmin⟩ := Finset.exists_min_image ties Finset.card
    ⟨X, Finset.mem_filter.mpr ⟨xmem, rfl⟩⟩
  obtain ⟨win, ww⟩ := Finset.mem_filter.mp wmem
  have wb := Finset.mem_powerset.mp win
  refine ⟨W, wb, (top B (Finset.mem_powerset.mpr (Finset.Subset.refl _))).trans ww.ge, ?_⟩
  intro T tw
  have tin : T ∈ B.powerset := Finset.mem_powerset.mpr (tw.1.trans wb)
  rw [ww]
  refine lt_of_le_of_ne (top T tin) ?_
  intro eq
  exact (Finset.card_lt_card tw).not_ge (wmin _ (Finset.mem_filter.mpr ⟨tin, eq⟩))

variable [DecidableEq α]

def score (E : Finset (Finset α)) (u : α → ℚ) (a : ℚ) (W : Finset α) : ℚ :=
  (∑ x ∈ W, u x) - rank E W - a * W.card

theorem cover_large {E : Finset (Finset α)} {u : α → ℚ} {a : ℚ}
    {W S C : Finset α} (ne : ∅ ∉ E) (sub : S ⊆ W)
    (localRank : ∑ x ∈ S, u x ≤ (rank E S : ℚ))
    (drop : score E u a (W \ S) < score E u a W)
    (hc : Covers E W S C) :
    a * S.card < (C.card : ℚ) := by
  have hcut : (rank E S : ℚ) + rank E (W \ S) ≤ rank E W + (C.card : ℚ) := by
    exact_mod_cast rank_cut ne sub hc
  have sizes : ((W \ S).card : ℚ) + S.card = W.card := by
    exact_mod_cast Finset.card_sdiff_add_card_eq_card sub
  have sums := Finset.sum_sdiff (f := u) sub
  unfold score at drop
  linarith only [hcut, congrArg (fun z : ℚ => a*z) sizes, sums, drop, localRank]

/-- An arbitrary rational assignment respecting all small rank inequalities
forces a crossing matching on each small cut of a single critical subset.
The size of that subset is controlled by the original excess and the
singleton upper bounds on the weights. -/
theorem matching_obstruction {E : Finset (Finset α)} {u : α → ℚ} {a : ℚ}
    {k t : ℕ} {B : Finset α} (ne : ∅ ∉ E)
    (bounded : ∀ e ∈ E, e.card ≤ k)
    (nonneg : 0 ≤ a) (unit : ∀ x ∈ B, u x ≤ 1)
    (localRank : ∀ S ⊆ B, S.card ≤ t → ∑ x ∈ S, u x ≤ (rank E S : ℚ)) :
    ∃ W ⊆ B, score E u a B ≤ score E u a W ∧ score E u a B ≤ W.card ∧
      ∀ S ⊆ W, S.Nonempty → S.card ≤ t →
        ∃ A, Packing E W S A ∧ a * S.card < (A.card : ℚ)*k := by
  obtain ⟨W, wb, high, dec⟩ := strict_maximizer B (score E u a)
  have mass : ∑ x ∈ W, u x ≤ (W.card : ℚ) := by
    simpa using Finset.sum_le_card_nsmul W u 1 (fun x hx => unit x (wb hx))
  refine ⟨W, wb, high, high.trans ?_, ?_⟩
  · unfold score
    exact (sub_le_self _ (mul_nonneg nonneg (Nat.cast_nonneg _))).trans
      ((sub_le_self _ (Nat.cast_nonneg _)).trans mass)
  intro S sw sn small
  have strict : W \ S ⊂ W := by
    obtain ⟨x, hx⟩ := sn
    exact (Finset.ssubset_iff_of_subset Finset.sdiff_subset).mpr
      ⟨x, sw hx, fun h => (Finset.mem_sdiff.mp h).2 hx⟩
  obtain ⟨A, matchA, cover⟩ := maximal_packing (E := E) W S
  have h := cover_large ne sw (localRank S (sw.trans wb) small) (dec _ strict) cover
  have b := Finset.card_biUnion_le_card_mul A id k (fun e he => bounded e (matchA.1 e he).1)
  refine ⟨A, matchA, h.trans_le ?_⟩
  exact_mod_cast b

#print axioms strict_maximizer
#print axioms cover_large
#print axioms matching_obstruction
end LocalCuts
