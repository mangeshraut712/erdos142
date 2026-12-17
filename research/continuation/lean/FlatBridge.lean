import QuadraticBudget
import Mathlib.Tactic.Positivity

/-! A purely finite bridge. A uniform bound on EVERY unweighted score of
an arbitrary k-graph implies a bound on the mass of the uncapped quadratic
budget. No conclusion about AP supersaturation on intervals is assumed. -/
namespace FlatBridge
open LocalCuts FractionalRounding Finset
variable {α : Type*} [DecidableEq α]
noncomputable section

def edges (E : Finset (Finset α)) (S : Finset α) : ℕ :=
  (E.filter (fun e => e ⊆ S)).card

def objective (E : Finset (Finset α)) (V : Finset α) (H : ℝ) (p : α → ℝ) : ℝ :=
  H * mass V p - edgeSum E p

theorem objective_pin (E : Finset (Finset α)) (V : Finset α) (H : ℝ) (p : α → ℝ)
    (x : α) :
    objective E V H p =
    (1-p x)*objective E V H (pin p x 0) + p x*objective E V H (pin p x 1) := by
  have hm := pin_payoff ∅ V p x
  simp only [payoff, edgeSum, sum_empty, sub_zero] at hm
  have ht := pin_payoff E V p x
  unfold payoff at ht
  unfold objective
  linarith [congrArg (fun x : ℝ => H*x) hm]

theorem pin_all (E : Finset (Finset α)) (V T : Finset α) (H : ℝ) (p : α → ℝ)
    (hp : ∀ x ∈ V, 0 ≤ p x ∧ p x ≤ 1) (sub : T ⊆ V) :
    ∃ q : α → ℝ, (∀ x ∈ V, 0 ≤ q x ∧ q x ≤ 1) ∧
      (∀ x ∈ T, q x = 0 ∨ q x = 1) ∧ objective E V H p ≤ objective E V H q := by
  induction T using Finset.induction_on with
  | empty => exact ⟨p, hp, by simp, le_rfl⟩
  | @insert a T ha ih =>
    obtain ⟨q, hq, hT, hpay⟩ := ih ((subset_insert _ _).trans sub)
    obtain ⟨lo, hi⟩ := hq a (sub (mem_insert_self _ _))
    have ch : ∃ b : ℝ, (b = 0 ∨ b = 1) ∧
        objective E V H q ≤ objective E V H (pin q a b) := by
      rcases le_total (objective E V H (pin q a 0)) (objective E V H (pin q a 1)) with h|h
      · refine ⟨1, Or.inr rfl, ?_⟩
        rw [objective_pin E V H q a]
        linarith [mul_le_mul_of_nonneg_left h (sub_nonneg.mpr hi)]
      · refine ⟨0, Or.inl rfl, ?_⟩
        rw [objective_pin E V H q a]
        linarith [mul_le_mul_of_nonneg_left h lo]
    obtain ⟨b, hb, hch⟩ := ch
    refine ⟨pin q a b, ?_, ?_, hpay.trans hch⟩
    · intro x hx
      by_cases eq : x = a
      · subst x
        rcases hb with rfl|rfl <;> simp [pin]
      · simpa only [pin, ite_eq_right eq] using hq x hx
    · intro x hx
      rcases mem_insert.mp hx with rfl|h
      · simpa [pin] using hb
      · simpa only [pin, ite_eq_right (show x ≠ a by rintro rfl; exact ha h)] using hT x h

theorem integral_score {E : Finset (Finset α)} {V : Finset α} {H : ℝ} {p : α → ℝ}
    (inc : ∀ e ∈ E, e ⊆ V)
    (hp : ∀ x ∈ V, 0 ≤ p x ∧ p x ≤ 1) :
    ∃ B ⊆ V, objective E V H p ≤ H * B.card - edges E B := by
  obtain ⟨q, hq, hi, hpay⟩ := pin_all E V V H p hp (Subset.refl V)
  let B := V.filter (fun x => q x = 1)
  have hm : mass V q = (B.card : ℝ) := by
    unfold mass
    refine Eq.trans (b := ∑ x ∈ V, if q x = 1 then (1 : ℝ) else 0) ?_ (sum_boole _ _)
    refine sum_congr rfl ?_
    intro x hx
    rcases hi x hx with h|h <;> simp [h]
  have hs : (edges E B : ℝ) ≤ edgeSum E q := by
    unfold edges
    rw [← sum_boole]
    refine sum_le_sum ?_
    intro e he
    split_ifs with h
    · exact le_of_eq (prod_eq_one (fun x hx => (mem_filter.mp (h hx)).2)).symm
    · exact prod_nonneg (fun x hx => (hq x (inc e he hx)).1)
  refine ⟨B, filter_subset _ _, hpay.trans ?_⟩
  unfold objective
  rw [hm]
  exact sub_le_sub_left hs _

theorem cap_point {z : ℝ} (hz : 0 ≤ z) :
    0 ≤ min 1 (2*z) ∧ min 1 (2*z) ≤ 1 ∧ z + z*(1-z) ≤ min 1 (2*z) := by
  exact ⟨le_min zero_le_one (by linarith), min_le_left _ _,
    le_min (by nlinarith [sq_nonneg (1-z)]) (by nlinarith [sq_nonneg z])⟩

theorem extraction {E : Finset (Finset α)} {V : Finset α} {k : ℕ} {G : ℝ} {z : α → ℝ}
    (size : ∀ e ∈ E, e.card = k) (inc : ∀ e ∈ E, e ⊆ V) (hg : 0 ≤ G)
    (hz : ∀ x ∈ V, 0 ≤ z x) (feas : edgeSum E z ≤ G * slack V z) :
    ∃ B ⊆ V, (2:ℝ)^k*G*mass V z ≤ (2:ℝ)^k*G*B.card - edges E B := by
  let p := fun x => min 1 (2*z x)
  have hp (x) (hx : x ∈ V) : 0 ≤ p x ∧ p x ≤ 1 :=
    ⟨(cap_point (hz x hx)).1, (cap_point (hz x hx)).2.1⟩
  have hm : mass V z + slack V z ≤ mass V p := by
    unfold mass slack
    rw [← sum_add_distrib]
    exact sum_le_sum (fun x hx => (cap_point (hz x hx)).2.2)
  have he : edgeSum E p ≤ (2:ℝ)^k*edgeSum E z := by
    unfold edgeSum
    rw [mul_sum]
    refine sum_le_sum ?_
    intro e het
    have h := prod_le_prod₀ (s := e) (f := p) (g := fun x => 2*z x)
      (fun x hx => (hp x (inc e het hx)).1) (fun x _ => min_le_right _ _)
    rwa [prod_mul_distrib, prod_const, size e het] at h
  obtain ⟨B,hB,hval⟩ := integral_score (H := (2:ℝ)^k*G) inc hp
  refine ⟨B,hB,le_trans ?_ hval⟩
  unfold objective
  have hpw : 0 ≤ (2:ℝ)^k := by positivity
  have hg' := mul_le_mul_of_nonneg_left hm (mul_nonneg hpw hg)
  linarith [he.trans (mul_le_mul_of_nonneg_left feas hpw)]

theorem flat_bridge {E : Finset (Finset α)} {V : Finset α} {k : ℕ} {G U : ℝ}
    (size : ∀ e ∈ E, e.card = k) (inc : ∀ e ∈ E, e ⊆ V) (hg : 0 < G)
    (all : ∀ B ⊆ V, (2:ℝ)^k*G*B.card - edges E B ≤ (2:ℝ)^k*G*U) :
    LargeUpper E V G U := by
  intro z hz feas
  obtain ⟨B,hB,hval⟩ := extraction size inc hg.le hz feas
  exact le_of_mul_le_mul_left (hval.trans (all B hB)) (by positivity)

#print axioms objective_pin
#print axioms pin_all
#print axioms integral_score
#print axioms cap_point
#print axioms extraction
#print axioms flat_bridge
end
end FlatBridge

