import FromReciprocal
import OAI.Combinatorics.Progressions.Results.Conclusions

/-! The external input is the public OpenAI proof of problem 3. -/
open Filter Asymptotics

namespace PrivateAudit

theorem erdos_3 : ∀ A : Set ℕ,
    (¬ Summable fun a : A ↦ 1 / (a : ℝ)) →
    ∃ᶠ (k : ℕ) in atTop, ∃ S ⊆ A, S.IsAPOfLength k :=
  reciprocal_in_subtype_form OAI.Erdos3.manuscriptReciprocalProgressionTheorem

theorem erdos_142_logarithmic (k : ℕ) (hk : 1 < k) :
    (fun N => (Set.IsAPOfLengthFree.maxCard k N : ℝ)) =o[atTop]
    (fun N : ℕ => (N : ℝ) / (N : ℝ).log) :=
  logarithmic_variant OAI.Erdos3.manuscriptQuantitativeDensityTheorem k hk

theorem erdos_142_from_qualitative (k : ℕ) (hk : 1 < k) :
    (fun N => (Set.IsAPOfLengthFree.maxCard k N : ℝ)) =o[atTop]
    (fun N : ℕ => (N : ℝ) / (N : ℝ).log) :=
  logarithmic_from_reciprocal OAI.Erdos3.manuscriptReciprocalProgressionTheorem k hk

theorem ternary_series (k : ℕ) (hk : 3 ≤ k) :
    Summable (fun n : ℕ => (OAI.Erdos3.extremalNumber k (3^n) : ℝ) / 3^n) :=
  ternary_summable OAI.Erdos3.manuscriptReciprocalProgressionTheorem k hk

theorem any_log_power (k : ℕ) (hk : 1 < k) (B : ℝ) :
    (fun N => (Set.IsAPOfLengthFree.maxCard k N : ℝ)) =o[atTop]
    (fun N : ℕ => (N : ℝ) / (Real.log (N : ℝ)) ^ B) :=
  power_log_bound OAI.Erdos3.manuscriptQuantitativeDensityTheorem k hk B

#print axioms OAI.Erdos3.manuscriptReciprocalProgressionTheorem
#print axioms OAI.Erdos3.manuscriptQuantitativeDensityTheorem
#print axioms erdos_3
#print axioms erdos_142_logarithmic
#print axioms erdos_142_from_qualitative
#print axioms ternary_series
#print axioms any_log_power
end PrivateAudit
