import Universal
import ApplyResults

/-!
Equality of the finite extremal functions for each nontrivial length, equivalence
of the infinite statements and uniform tail control in the site convention.
-/
open OAI.Erdos3 Filter
namespace PrivateAudit

theorem set_to_word {A : Set ℕ} {k : ℕ} (hk : 1 < k)
    {S : Set ℕ} (hS : S ⊆ A) (h : S.IsAPOfLength k) : HasAP A k := by
  obtain ⟨a,d,hcard,he⟩ := h
  have hd : 0 < d := by
    by_contra! hh
    have hz : d = 0 := by omega
    have hpos : (0:ℕ∞) < k := by exact_mod_cast (show 0 < k by omega)
    have hs : S = {a} := by
      ext i
      rw [he]
      constructor
      · rintro ⟨n,_,rfl⟩
        simp [hz]
      · rintro rfl
        exact ⟨0,by simpa using hpos,by simp⟩
    have h1 : ENat.card S = 1 := by rw [hs]; simp
    have h2 : (1:ℕ∞) < k := by exact_mod_cast hk
    exact (ne_of_lt h2) (h1.symm.trans hcard)
  refine ⟨a,d,hd,?_⟩
  intro i hi
  apply hS
  rw [he]
  exact ⟨i,by exact_mod_cast hi,by simp⟩

theorem free_iff {A : Set ℕ} {k : ℕ} (hk : 1 < k) :
    A.IsAPOfLengthFree k ↔ APFree A k := by
  constructor
  · intro hf h
    obtain ⟨T,ht,he⟩ := word_to_set h
    exact (not_le.mpr (show (1:ℕ∞) < k by exact_mod_cast hk)) (hf T ht he)
  · intro hf T ht he
    exact (hf (set_to_word hk ht he)).elim

theorem extrema_equal (k N : ℕ) (hk : 1 < k) :
    Set.IsAPOfLengthFree.maxCard k N = extremalNumber k N := by
  refine le_antisymm (maxCard_le hk (le_refl _) N) ?_
  obtain ⟨S,hs,hf,hc⟩ := exists_extremalSet (k:=k) (by omega) N
  unfold Set.IsAPOfLengthFree.maxCard
  apply le_csSup
  · refine ⟨(Finset.Icc 1 N).card,?_⟩
    rintro _ ⟨T,ht,_,rfl⟩
    exact Finset.card_le_card ht
  · exact ⟨S,hs,(free_iff hk).mpr hf,hc⟩

theorem qualitative_iff_subtype : ReciprocalProgressionTheorem ↔
    ∀ A : Set ℕ, (¬ Summable fun a : A ↦ 1 / (a : ℝ)) →
      ∃ᶠ (k : ℕ) in atTop, ∃ S ⊆ A, S.IsAPOfLength k := by
  refine ⟨reciprocal_in_subtype_form,?_⟩
  intro h A ha k
  have hA : ¬ Summable (fun a : A ↦ 1 / (a : ℝ)) := by
    intro hs
    apply ha
    have hh := (summable_subtype_iff_indicator (s := A) (f := fun n : ℕ => 1 / (n : ℝ))).mp hs
    convert hh using 1
    funext i
    by_cases hi : i ∈ A <;> simp [hi, reciprocalTerm]
  obtain ⟨j,hj,S,hs,he⟩ := frequently_atTop.mp (h A hA) (max 2 k)
  exact (set_to_word (by omega : 1 < j) hs he).of_le (by omega)

theorem uniform_reciprocal (k : ℕ) (hk : 3 ≤ k) :
    ∀ ε > (0 : ℝ), ∃ M : ℕ, ∀ S : Finset ℕ,
      (S : Set ℕ).IsAPOfLengthFree k → (∀ n ∈ S, M ≤ n) → ∑ n ∈ S, 1 / (n : ℝ) < ε := by
  intro ε hε
  have h := qualitative_uniform_iff.mp (qualitative_iff_subtype.mpr erdos_3) k hk
  obtain ⟨M,hM⟩ := h ε hε
  refine ⟨M,?_⟩
  intro S hf hs
  simpa only [one_div] using hM S ((free_iff (by omega : 1 < k)).mp hf) hs

#print axioms extrema_equal
#print axioms qualitative_iff_subtype
#print axioms uniform_reciprocal
end PrivateAudit
