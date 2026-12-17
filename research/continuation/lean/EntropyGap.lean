import QuadraticBudget
import Mathlib.Analysis.SpecialFunctions.Log.Basic

/-! The entropy upper budget dominates the polynomial budget.  This proves
a comparison with the actual rank under explicit finite optimality conditions. -/
namespace FractionalRounding
open LocalCuts Finset
variable {α : Type*}
noncomputable section

def entropy (V : Finset α) (p : α → ℝ) : ℝ := ∑ x ∈ V, -p x * Real.log (p x)

def EntropyUpper (E : Finset (Finset α)) (V : Finset α) (G U : ℝ) : Prop :=
  ∀ p : α → ℝ, (∀ x ∈ V, 0 ≤ p x) → edgeSum E p ≤ G * entropy V p → mass V p ≤ U

theorem slack_le_entropy {V : Finset α} {p : α → ℝ} (hp : ∀ x ∈ V, 0 ≤ p x) :
    slack V p ≤ entropy V p := by
  apply sum_le_sum
  intro x hx
  rcases (hp x hx).eq_or_lt with h|h
  · rw [← h]
    simp
  · linarith [mul_le_mul_of_nonneg_left (Real.log_le_sub_one_of_pos h) h.le]

theorem entropy_upper {E : Finset (Finset α)} {V : Finset α} {G U : ℝ}
    (G0 : 0 ≤ G) (e : EntropyUpper E V G U) : LargeUpper E V G U := by
  intro p hp h
  exact e p hp (h.trans (mul_le_mul_of_nonneg_left (slack_le_entropy hp) G0))

variable [DecidableEq α]

/-- Q can be any mass supremum at the capped quadratic budget one.
U can be any valid upper certificate for the entropy budget G.
Neither hypothesis mentions the independent-set rank. -/
theorem criterion {E : Finset (Finset α)} {V : Finset α} {h : ℕ} {G U Q : ℝ}
    (size : ∀ e ∈ E, e.card = h+1) (inc : ∀ e ∈ E, e ⊆ V)
    (budget : 4*(2:ℝ)^h ≤ G) (e : EntropyUpper E V G U)
    (upper : ∀ p : α → ℝ, SmallOK E V p → mass V p ≤ Q)
    (least : ∀ v : ℝ, (∀ p : α → ℝ, SmallOK E V p → mass V p ≤ v) → Q ≤ v) :
    (rank E V : ℝ) ≤ Q ∧ Q ≤ U ∧
      3*(U - (rank E V : ℝ)) ≤ 7*(U - Q) := by
  have G0 : 0 ≤ G := by linarith [pow_nonneg (show (0:ℝ) ≤ 2 by norm_num) h]
  have hu := entropy_upper G0 e
  have ne : ∅ ∉ E := by
    intro hempty
    have hsize := size ∅ hempty
    simp at hsize
  obtain ⟨p, hp, eq⟩ := rank_feasible (V := V) ne
  refine ⟨eq ▸ upper p hp, least U ?_, ?_⟩
  · intro z hz
    linarith [boost size budget hu hz, slack_nonneg hz.1]
  · have hq : Q ≤ (4*U + 3*(rank E V : ℝ))/7 := by
      apply least
      intro z hz
      linarith [budget_gap size inc budget hu hz]
    linarith

#print axioms slack_le_entropy
#print axioms entropy_upper
#print axioms criterion
end
end FractionalRounding
