import Smoothing

/-! Additive square-moment accumulation for a list of laws. A list
can be any subfamily in reverse order, with one explicit condition on
each possible partial sum of support points. -/
namespace Smoothing
open Finset
noncomputable section
variable {G : Type*} [Fintype G] [AddCommGroup G]

theorem Law.sm_law {p q : G → ℝ} (hp : Law p) (hq : Law q) : Law (sm p q) := by
  refine ⟨fun x => sum_nonneg (fun y _ => mul_nonneg (hp.1 y) (hq.1 (x-y))), ?_⟩
  rw [sum_average hp, hq.2]

theorem compose (p q f : G → ℝ) : sm (sm p q) f = sm p (sm q f) := by
  funext x
  simp only [sm, sum_mul, mul_sum]
  rw [sum_comm]
  apply sum_congr rfl
  intro y _
  apply Fintype.sum_equiv (Equiv.subRight y)
  intro z
  change p y * q (z-y) * f (x-z) = p y * (q (z-y) * f (x-y-(z-y)))
  rw [sub_sub_sub_cancel_right, mul_assoc]

variable {I : Type*}
def Allowed (p : I → G → ℝ) (U : I → Set G) : List I → G → Prop
  | [], _ => True
  | i::is, x => x ∈ U i ∧ ∀ y, p i y ≠ 0 → Allowed p U is (x+y)

def chain (p : I → G → ℝ) : List I → (G → ℝ) → (G → ℝ)
  | [], f => f
  | i::is, f => chain p is (sm (p i) f)

theorem allowed_step (p : I → G → ℝ) (U : I → Set G) (i : I) (is : List I)
    (σ : G → ℝ) (hσ : ∀ x, σ x ≠ 0 → Allowed p U (i::is) x) :
    ∀ x, sm (p i) σ x ≠ 0 → Allowed p U is x := by
  intro x hx
  by_contra h
  apply hx
  apply sum_eq_zero
  intro y _
  by_cases hp : p i y = 0
  · rw [hp, zero_mul]
  by_cases hq : σ (x-y) = 0
  · rw [hq, mul_zero]
  have hstep := hσ (x-y) hq
  rw [Allowed] at hstep
  exact (h (by simpa using hstep.2 y hp)).elim

/-- Square-moment bound. No uniformity or symmetry of the kernels is required. -/
theorem accumulate (p q : I → G → ℝ) (U : I → Set G) (a c : I → ℝ)
    (hp : ∀ i, Law (p i)) (hq : ∀ i, Law (q i)) (f : G → ℝ)
    (buffer : ∀ i τ, Law τ → (∀ x, τ x ≠ 0 → x ∈ U i) → a i ≤ energy (sm (q i) (sm τ f)))
    (drop : ∀ i, energy (sm (p i) (sm (q i) f)) ≤ c i)
    (is : List I) (σ : G → ℝ) (hσ : Law σ)
    (room : ∀ x, σ x ≠ 0 → Allowed p U is x) :
    (is.map fun i => a i - c i).sum ≤ energy (sm σ f) - energy (chain p is (sm σ f)) := by
  induction is generalizing σ with
  | nil => simp [chain]
  | cons i is ih =>
    have hi := ih (sm (p i) σ) ((hp i).sm_law hσ) (allowed_step p U i is σ room)
    rw [compose] at hi
    have ha := buffer i σ hσ (fun x hx => ((Allowed.eq_2 ..).mp (room x hx)).1)
    have hc : energy (sm (p i) (sm (q i) (sm σ f))) ≤ c i := by
      rw [commute (q i) σ, commute (p i) σ]
      exact (contraction hσ _).trans (drop i)
    have ht := data_processing (hp i) (hq i) (sm σ f)
    rw [List.map_cons, List.sum_cons, chain]
    linarith

#print axioms data_processing
#print axioms accumulate
end
end Smoothing
