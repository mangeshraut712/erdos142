import Correspondence
import Quarter
import Dyadic

/-! Apply the geometric separation argument to the verified reciprocal
theorem in the set convention. The chosen phase is independent of F. -/
namespace PrivateAudit

theorem separate_tails (k b : ℕ) (hk : 3 ≤ k) :
    ∃ M : ℕ, 2*b < M ∧ ∀ S : Set ℕ, S.IsAPOfLengthFree k → (∀ x ∈ S, M ≤ x) →
    ∃ t ∈ Set.Icc (0:ℝ) (1/2), ∀ F : Set ℕ, F.IsAPOfLengthFree k → (∀ i ∈ F, i ≤ b) →
    ∀ c : ℤ, (F ∪ {i ∈ S | Dyadic.colour t i = c}).IsAPOfLengthFree k := by
  have h := qualitative_iff_subtype.mpr erdos_3
  obtain ⟨M,hm,hu⟩ := Dyadic.extend_both h k b hk
  have hk' : 1 < k := by omega
  refine ⟨M,hm,?_⟩
  intro S hs ht
  obtain ⟨t,hw,hgood⟩ := hu S ((free_iff hk').mp hs) ht
  refine ⟨t,hw,?_⟩
  intro F hf hb c
  exact (free_iff hk').mpr (hgood F ((free_iff hk').mp hf) hb c)

theorem half_all_weights (k b : ℕ) (hk : 3 ≤ k) :
    ∃ M : ℕ, 2*b < M ∧
      ∀ S : Finset ℕ, (S : Set ℕ).IsAPOfLengthFree k → (∀ x ∈ S, M ≤ x) →
        ∀ w : ℕ → ℝ, ∃ T ⊆ S, (∑ i ∈ S, w i) ≤ 2*(∑ i ∈ T, w i) ∧
          ∀ F : Set ℕ, F.IsAPOfLengthFree k → (∀ i ∈ F, i ≤ b) →
            (F ∪ (T : Set ℕ)).IsAPOfLengthFree k := by
  have h := qualitative_iff_subtype.mpr erdos_3
  obtain ⟨M,hm,hu⟩ := Dyadic.half_weight h k b hk
  have hk' : 1 < k := by omega
  refine ⟨M,hm,?_⟩
  intro S hs ht w
  obtain ⟨T,hw,hgood,hall⟩ := hu S ((free_iff hk').mp hs) ht w
  refine ⟨T,hw,hgood,?_⟩
  intro F hf hb
  exact (free_iff hk').mpr (hall F ((free_iff hk').mp hf) hb)

#print axioms separate_tails
#print axioms half_all_weights
end PrivateAudit
