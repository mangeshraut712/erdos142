import FractionalRounding
import Mathlib.Tactic.FieldSimp

/-! A finite comparison between the free number and two polynomial budgets.
The large budget needs only a valid upper bound. The small one needs only
one feasible point. Neither is a hidden assumption about the free number. -/
namespace FractionalRounding
open LocalCuts Finset
variable {α : Type*}
noncomputable section

def slack (V : Finset α) (p : α → ℝ) : ℝ := ∑ x ∈ V, p x * (1-p x)

def SmallOK (E : Finset (Finset α)) (V : Finset α) (p : α → ℝ) : Prop :=
  (∀ x ∈ V, 0 ≤ p x ∧ p x ≤ 1) ∧ edgeSum E p ≤ slack V p

def LargeUpper (E : Finset (Finset α)) (V : Finset α) (G U : ℝ) : Prop :=
  ∀ p : α → ℝ, (∀ x ∈ V, 0 ≤ p x) → edgeSum E p ≤ G * slack V p → mass V p ≤ U

theorem slack_nonneg {V : Finset α} {p : α → ℝ}
    (hp : ∀ x ∈ V, 0 ≤ p x ∧ p x ≤ 1) : 0 ≤ slack V p :=
  sum_nonneg (fun x hx => mul_nonneg (hp x hx).1 (sub_nonneg.mpr (hp x hx).2))

theorem slack_le (V : Finset α) (p : α → ℝ) : slack V p ≤ mass V p := by
  exact sum_le_sum (fun x _ => show p x * (1-p x) ≤ p x by nlinarith [sq_nonneg (p x)])

theorem scale_mass (V : Finset α) (p : α → ℝ) (t : ℝ) :
    mass V (fun x => t*p x) = t*mass V p := by simp [mass, mul_sum]

theorem scale_edges {E : Finset (Finset α)} {h : ℕ}
    (size : ∀ e ∈ E, e.card = h+1) (p : α → ℝ) (t : ℝ) :
    edgeSum E (fun x => t*p x) = t*t^h*edgeSum E p := by
  unfold edgeSum
  rw [mul_sum]
  refine sum_congr rfl ?_
  intro e he
  rw [prod_mul_distrib, prod_const, size e he, pow_succ, mul_comm (t^h)]

theorem scale_slack (V : Finset α) (p : α → ℝ) (t : ℝ) :
    slack V (fun x => t*p x) = t*(t*slack V p - (t-1)*mass V p) := by
  unfold slack mass
  rw [mul_sum, mul_sum, ← sum_sub_distrib, mul_sum]
  refine sum_congr rfl ?_
  intro x _
  ring

theorem scale_choice {m q : ℝ} (q0 : 0 ≤ q) (qm : q ≤ m) :
    ∃ t : ℝ, 1 ≤ t ∧ t ≤ 2 ∧ 4 * (t-1)*m = 3*q := by
  by_cases hz : m = 0
  · exact ⟨1, le_rfl, by norm_num, by linarith⟩
  have mp : 0 < m := lt_of_le_of_ne (q0.trans qm) (Ne.symm hz)
  refine ⟨1+3*q/(4*m), ?_, ?_, ?_⟩
  · exact le_add_of_nonneg_right (div_nonneg (by linarith) (by linarith))
  · have hx : 3*q/(4*m) ≤ 1 := (div_le_iff₀ (by linarith : 0 < 4*m)).mpr (by linarith)
    linarith
  · field_simp
    ring

theorem boost {E : Finset (Finset α)} {V : Finset α} {h : ℕ}
    {p : α → ℝ} {G U : ℝ}
    (size : ∀ e ∈ E, e.card = h+1) (budget : 4*(2:ℝ)^h ≤ G)
    (upper : LargeUpper E V G U) (small : SmallOK E V p) :
    3 * slack V p ≤ 4*(U - mass V p) := by
  have q0 := slack_nonneg small.1
  obtain ⟨t, t1, t2, teq⟩ := scale_choice q0 (slack_le V p)
  have t0 : 0 ≤ t := by linarith
  have th := pow_le_pow_left₀ t0 t2 h
  have th0 := pow_nonneg t0 h
  have G0 : 0 ≤ G := by linarith
  have low : t*(slack V p / 4) ≤ slack V (fun x => t * p x) := by
    rw [scale_slack]
    apply mul_le_mul_of_nonneg_left _ t0
    nlinarith [mul_le_mul_of_nonneg_right t1 q0]
  have he : edgeSum E (fun x => t*p x) ≤ G * slack V (fun x => t * p x) := by
    rw [scale_edges size]
    calc
      _ ≤ t*t^h*slack V p := mul_le_mul_of_nonneg_left small.2 (mul_nonneg t0 th0)
      _ ≤ t*(G/4)*slack V p := by
        apply mul_le_mul_of_nonneg_right _ q0
        apply mul_le_mul_of_nonneg_left _ t0
        linarith
      _ = G*(t*(slack V p / 4)) := by ring
      _ ≤ _ := mul_le_mul_of_nonneg_left low G0
  have hu := upper _ (fun x hx => mul_nonneg t0 (small.1 x hx).1) he
  rw [scale_mass] at hu
  linarith

variable [DecidableEq α]

theorem budget_gap {E : Finset (Finset α)} {V : Finset α} {h : ℕ}
    {p : α → ℝ} {G U : ℝ}
    (size : ∀ e ∈ E, e.card = h+1) (inc : ∀ e ∈ E, e ⊆ V)
    (budget : 4*(2:ℝ)^h ≤ G)
    (upper : LargeUpper E V G U) (small : SmallOK E V p) :
    3 * (U - (rank E V : ℝ)) ≤ 7*(U - mass V p) := by
  have ne : ∅ ∉ E := by
    intro hempty
    have hsize := size ∅ hempty
    simp at hsize
  have ha := alter ne inc small.1
  linarith [boost size budget upper small, small.2]

theorem rank_feasible {E : Finset (Finset α)} {V : Finset α}
    (ne : ∅ ∉ E) :
    ∃ p : α → ℝ, SmallOK E V p ∧ mass V p = (rank E V : ℝ) := by
  obtain ⟨I, sub, hi, hc⟩ := rank_attained ne V
  let p : α → ℝ := fun x => if x ∈ I then 1 else 0
  have hp (x) (_ : x ∈ V) : 0 ≤ p x ∧ p x ≤ 1 := by
    unfold p
    split_ifs <;> norm_num
  have he : edgeSum E p = 0 := by
    refine sum_eq_zero ?_
    intro e he
    obtain ⟨x, hx, hn⟩ := not_subset.mp (hi e he)
    exact prod_eq_zero hx (by simp [p, hn])
  have hm : mass V p = (rank E V : ℝ) := by
    unfold mass p
    rw [sum_boole, filter_mem_eq_inter, inter_eq_right.mpr sub, hc]
  exact ⟨p, ⟨hp, he.le.trans (slack_nonneg hp)⟩, hm⟩

#print axioms scale_edges
#print axioms scale_slack
#print axioms scale_choice
#print axioms boost
#print axioms budget_gap
#print axioms rank_feasible
end
end FractionalRounding
