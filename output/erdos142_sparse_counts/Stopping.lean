import Mathlib.Data.Finset.Powerset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Nat.Choose.Basic

/- The finite stopping test holds for every hereditary family.
   The proof uses no asymptotic estimate or external extremal bound. -/
namespace SmallFreeSets

variable {α : Type*}

def layer (family : Finset (Finset α)) (t : ℕ) :=
  family.filter (fun S => S.card = t)

def crosses (family : Finset (Finset α)) (g t : ℕ) :=
  t.factorial * (layer family t).card ≤ (g * t)^t

theorem upper {family : Finset (Finset α)}
    (hereditary : ∀ A ∈ family, ∀ B : Finset α, B ⊆ A → B ∈ family)
    {g t : ℕ} (ht : 0 < t) (h : crosses family g t)
    {A : Finset α} (hA : A ∈ family) :
    A.card < (g + 1) * t := by
  have inc : A.powersetCard t ⊆ layer family t := by
    intro B hB
    obtain ⟨hs, hc⟩ := Finset.mem_powersetCard.mp hB
    exact Finset.mem_filter.mpr ⟨hereditary A hA B hs, hc⟩
  have cnt := Finset.card_le_card inc
  rw [Finset.card_powersetCard] at cnt
  have bound : (A.card + 1 - t)^t ≤ (g*t)^t := by
    calc
      _ ≤ A.card.descFactorial t := Nat.pow_sub_le_descFactorial _ _
      _ = t.factorial * A.card.choose t := Nat.descFactorial_eq_factorial_mul_choose _ _
      _ ≤ t.factorial * (layer family t).card := Nat.mul_le_mul_left _ cnt
      _ ≤ _ := h
  rw [Nat.add_mul, Nat.one_mul]
  apply Nat.lt_of_not_ge
  intro hge
  have base : g*t < A.card + 1 - t := by omega
  exact (Nat.not_lt_of_ge bound) (Nat.pow_lt_pow_left base ht.ne')

theorem terminates {family : Finset (Finset α)} {V : Finset α}
    (inside : ∀ A ∈ family, A ⊆ V) {g t : ℕ}
    (bound : V.card ≤ g*t) : crosses family g t := by
  have inc : layer family t ⊆ V.powersetCard t := by
    intro B hB
    obtain ⟨hf, hc⟩ := Finset.mem_filter.mp hB
    exact Finset.mem_powersetCard.mpr ⟨inside B hf, hc⟩
  have cnt := Finset.card_le_card inc
  rw [Finset.card_powersetCard] at cnt
  unfold crosses
  calc
    _ ≤ t.factorial * V.card.choose t := Nat.mul_le_mul_left _ cnt
    _ = V.card.descFactorial t := (Nat.descFactorial_eq_factorial_mul_choose _ _).symm
    _ ≤ V.card^t := Nat.descFactorial_le_pow _ _
    _ ≤ _ := Nat.pow_le_pow_left bound _

/-- Each good s-sample has at least one free t-subset. Count all
extensions of every eligible t-subset, allowing overcounting. -/
theorem sample_bound [DecidableEq α]
    (B : Finset α) (family good : Finset (Finset α)) (t s : ℕ)
    (samples : ∀ S ∈ good, S ⊆ B ∧ S.card = s)
    (witness : ∀ S ∈ good, ∃ T ∈ layer family t, T ⊆ S) :
    good.card ≤ (layer family t).card * (B.card - t).choose (s - t) := by
  let eligible := (layer family t).filter (fun T => T ⊆ B)
  let completions := fun T : Finset α =>
    ((B \ T).powersetCard (s - t)).image (fun U => T ∪ U)
  have inc : good ⊆ eligible.biUnion completions := by
    intro S hS
    obtain ⟨hs, hc⟩ := samples S hS
    obtain ⟨T, ht, hts⟩ := witness S hS
    have ct : T.card = t := (Finset.mem_filter.mp ht).2
    refine Finset.mem_biUnion.mpr ⟨T, Finset.mem_filter.mpr
      ⟨ht, Finset.Subset.trans hts hs⟩, ?_⟩
    refine Finset.mem_image.mpr ⟨S \ T, Finset.mem_powersetCard.mpr
      ⟨?_, ?_⟩, Finset.union_sdiff_of_subset hts⟩
    · intro x hx
      obtain ⟨h1, h2⟩ := Finset.mem_sdiff.mp hx
      exact Finset.mem_sdiff.mpr ⟨hs h1, h2⟩
    · rw [Finset.card_sdiff_of_subset hts, hc, ct]
  have size : ∀ T ∈ eligible, (completions T).card ≤
      (B.card - t).choose (s - t) := by
    intro T hT
    obtain ⟨ht, htb⟩ := Finset.mem_filter.mp hT
    have ct : T.card = t := (Finset.mem_filter.mp ht).2
    apply Finset.card_image_le.trans
    rw [Finset.card_powersetCard, Finset.card_sdiff_of_subset htb, ct]
  exact (Finset.card_le_card inc).trans
    ((Finset.card_biUnion_le_card_mul eligible completions _ size).trans
      (Nat.mul_le_mul_right _ (Finset.card_filter_le _ _)))

#print axioms sample_bound
#print axioms upper
#print axioms terminates
end SmallFreeSets
