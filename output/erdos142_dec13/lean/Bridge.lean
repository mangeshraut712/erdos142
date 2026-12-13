import OAI.Combinatorics.Progressions.Results.Basic
import FormalConjecturesForMathlib.Combinatorics.AP.Basic

/-!
An interface between openai/math (revision adc7f124) and the AP definitions
used by Formal Conjectures. The deep inputs are explicit arguments here.
Instantiations appear separately in ApplyResults.lean.
-/

open Asymptotics Filter
open OAI.Erdos3
open scoped BigOperators

namespace PrivateAudit

/-- A positive-step word gives a subset of exactly the required cardinality. -/
theorem word_to_set {A : Set ℕ} {k : ℕ} (h : HasAP A k) :
    ∃ S ⊆ A, S.IsAPOfLength k := by
  obtain ⟨a, d, hd, h⟩ := h
  let f : ℕ → ℕ := fun i => a + i * d
  have hf : Function.Injective f := by
    intro i j he
    exact Nat.eq_of_mul_eq_mul_right hd (Nat.add_left_cancel he)
  refine ⟨f '' {i : ℕ | i < k}, ?_, a, d, ?_, ?_⟩
  · rintro _ ⟨i, hi, rfl⟩
    exact h i hi
  · rw [ENat.card_coe_set_eq, hf.encard_image]
    simpa using Set.Nat.encard_range k
  · ext x
    simp [Set.mem_image, f]

/-- The indexing convention for reciprocal sums, including the optional site 0. -/
theorem reciprocal_in_subtype_form (h : ReciprocalProgressionTheorem) :
    ∀ A : Set ℕ, (¬ Summable fun a : A ↦ 1 / (a : ℝ)) →
    ∃ᶠ (k : ℕ) in atTop, ∃ S ⊆ A, S.IsAPOfLength k := by
  intro A hA
  have h' : ¬ Summable (reciprocalTerm A) := by
    intro hs
    apply hA
    change Summable (fun a : A => (fun n : ℕ => 1 / (n : ℝ)) a.val)
    refine (summable_subtype_iff_indicator (s := A) (f := fun n : ℕ => 1 / (n : ℝ))).mpr ?_
    convert hs using 1
    funext n
    classical
    by_cases hn : n ∈ A <;> simp [reciprocalTerm, hn]
  exact Frequently.of_forall fun k => word_to_set (h A h' k)

/-- One inequality suffices to transport the upper bound, including k = 2. -/
theorem maxCard_le {k l : ℕ} (hk : 1 < k) (hkl : k ≤ l) (N : ℕ) :
    Set.IsAPOfLengthFree.maxCard k N ≤ extremalNumber l N := by
  unfold Set.IsAPOfLengthFree.maxCard
  apply csSup_le
  · refine ⟨0, ∅, Finset.empty_subset _, ?_, rfl⟩
    intro S hS h
    have hempty : S = ∅ := Set.eq_empty_of_subset_empty (by simpa only [Finset.coe_empty] using hS)
    have hpos : (0 : ℕ∞) < k := by exact_mod_cast (show 0 < k by omega)
    exact (Set.not_isAPOfLength_empty hpos (hempty ▸ h)).elim
  · rintro _ ⟨S, hS, hfree, rfl⟩
    apply card_le_extremalNumber hS
    intro hap
    obtain ⟨T, hT, hlen⟩ := word_to_set (hap.of_le hkl)
    have h₁ : (1 : ℕ∞) < k := by exact_mod_cast hk
    exact (not_le_of_gt h₁) (hfree T hT hlen)

/-- Once the exponent on log log N exceeds one, every fixed real power
of log N is absorbed. The constants and cutoff may depend on the length. -/
theorem power_log_bound (quant : QuantitativeDensityTheorem)
    (k : ℕ) (hk : 1 < k) (B : ℝ) :
    (fun N : ℕ => (Set.IsAPOfLengthFree.maxCard k N : ℝ)) =o[atTop]
    (fun N : ℕ => (N : ℝ) / (Real.log (N : ℝ)) ^ B) := by
  let l := max 3 k
  obtain ⟨C, c, η, hC, hc, hη, hquant⟩ := quant l (le_max_left _ _)
  have hlog : Tendsto (fun N : ℕ => Real.log (N : ℝ)) atTop atTop :=
    Real.tendsto_log_atTop.comp tendsto_natCast_atTop_atTop
  have hloglog : Tendsto (fun N : ℕ => Real.log (Real.log (N : ℝ))) atTop atTop :=
    Real.tendsto_log_atTop.comp hlog
  have hpower := (tendsto_rpow_atTop hη).comp hloglog
  apply IsLittleO.of_bound
  intro ε hε
  filter_upwards [eventually_ge_atTop 3, hlog.eventually (eventually_gt_atTop 0),
    hloglog.eventually (eventually_gt_atTop 0),
    hpower.eventually (eventually_ge_atTop ((B + 1) / c)),
    hloglog.eventually (eventually_ge_atTop (Real.log C - Real.log ε))] with
    N hN hln hll hpow hratio
  let x := Real.log (Real.log (N : ℝ))
  have hx : 0 < x := hll
  have hbase : 0 < Real.log (N : ℝ) := hln
  have hmajor : (B+1) * x ≤ c * x ^ (1 + η) := by
    have hh : B+1 ≤ x ^ η * c :=
      (div_le_iff₀ hc).mp (show (B+1)/c ≤ x ^ η from hpow)
    rw [Real.rpow_add hx, Real.rpow_one]
    nlinarith only [mul_le_mul_of_nonneg_right hh hx.le]
  have hs : C * Real.exp (-c * x ^ (1+η)) * (Real.log (N : ℝ)) ^ B ≤ ε := by
    apply (Real.log_le_log_iff (by positivity) hε).mp
    rw [Real.log_mul (by positivity) (by positivity), Real.log_mul hC.ne'
      (Real.exp_pos _).ne', Real.log_exp, Real.log_rpow hbase]
    change Real.log C + -c * x ^ (1+η) + B * x ≤ Real.log ε
    linarith only [hmajor, show Real.log C - Real.log ε ≤ x from hratio]
  rw [Real.norm_of_nonneg (by positivity), Real.norm_of_nonneg (by positivity)]
  have hbound := (Nat.cast_le (α := ℝ)).mpr
    (maxCard_le hk (show k ≤ l from le_max_right _ _) N)
  refine le_trans (hbound.trans (hquant N hN)) ?_
  rw [← mul_div_assoc]
  apply (le_div_iff₀ (by positivity)).mpr
  calc
    _ = (C * Real.exp (-c * x ^ (1+η)) * Real.log (N : ℝ) ^ B) * N := by
        dsimp [x]
        ring
    _ ≤ ε * (N : ℝ) := mul_le_mul_of_nonneg_right hs (by positivity)

theorem logarithmic_variant (quant : QuantitativeDensityTheorem)
    (k : ℕ) (hk : 1 < k) :
    (fun N => (Set.IsAPOfLengthFree.maxCard k N : ℝ)) =o[atTop]
    (fun N : ℕ => (N : ℝ) / (N : ℝ).log) := by
  simpa only [Real.rpow_one] using power_log_bound quant k hk 1

end PrivateAudit
