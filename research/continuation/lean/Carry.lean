import Mathlib.Algebra.BigOperators.Field
import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-! Binary columns at a leaf. The draw has reversed index r=t-1-j.
The active pair at index i is positive when r=t-1-i and negative
when r<t-1-i. This proves its weighted identity, scalar law and
existence of an admissible completion. -/
namespace Carry
open Finset
noncomputable section

theorem signed (j : ℕ) :
    (2:ℤ)^j - ∑ i ∈ range j, (2:ℤ)^i = 1 := by
  induction j with
  | zero => simp
  | succ j h =>
    rw [sum_range_succ, pow_succ]
    linarith

theorem mass (r : ℕ) : ∑ i ∈ range r, (2:ℝ)^i = (2:ℝ)^r - 1 := by
  induction r with
  | zero => simp
  | succ r h =>
    rw [sum_range_succ, h, pow_succ]
    ring

def den (t : ℕ) : ℝ := (2:ℝ)^t - 1
def d (t : ℕ) : ℝ := 1 / (2 * den t)
def weight (t r : ℕ) : ℝ := (2:ℝ)^r / den t

theorem normalize (t : ℕ) (h : 0 < den t) :
    (∑ r ∈ range t, weight t r) = 1 := by
  unfold weight
  rw [← sum_div, mass]
  exact div_self h.ne'

theorem positive_negative (t r : ℕ) :
    weight t r / 2 - (∑ i ∈ range r, weight t i) / 2 = d t := by
  unfold weight d
  rw [← sum_div, mass]
  ring

theorem small (t r : ℕ) (h : 8 ≤ den t) (hr : r < t) :
    0 ≤ weight t r / 2 ∧ weight t r / 2 ≤ 3/8 ∧
    0 ≤ (∑ i ∈ range r, weight t i) / 2 ∧
    (∑ i ∈ range r, weight t i) / 2 ≤ 1/4 := by
  have h' : 0 < den t := by linarith
  have h1 : (1:ℝ) ≤ 2^r := one_le_pow₀ (by norm_num)
  have hb : (2:ℝ)^(r+1) ≤ (2:ℝ)^t := pow_le_pow_right₀ (by norm_num) hr
  rw [pow_succ] at hb
  have ha : den t = 2^t - 1 := rfl
  unfold weight
  rw [← sum_div, mass]
  refine ⟨div_nonneg (div_nonneg (by linarith) h'.le) (by norm_num),
    ?_, div_nonneg (div_nonneg (by linarith) h'.le) (by norm_num), ?_⟩
  · rw [div_le_iff₀ (by norm_num : (0:ℝ) < 2), div_le_iff₀ h']
    linarith
  · rw [div_le_iff₀ (by norm_num : (0:ℝ) < 2), div_le_iff₀ h']
    linarith

theorem fill {p P Q δ : ℝ} (hp : 3/8 ≤ p) (hp' : p ≤ 5/8)
    (hP : P ≤ 3/8) (hQ : Q ≤ 1/4) (hgap : P-Q=δ) :
    ∃ z : ℝ, 0 ≤ z ∧ z ≤ 1 ∧
      P + (1-P-Q)*z = p+δ ∧ Q + (1-P-Q)*z = p := by
  have h : 0 < 1-P-Q := by linarith
  refine ⟨(p-Q)/(1-P-Q), div_nonneg (by linarith) h.le, ?_, ?_, ?_⟩
  · rw [div_le_iff₀ h]
    linarith
  · rw [mul_div_cancel₀ _ h.ne']
    linarith
  · rw [mul_div_cancel₀ _ h.ne']
    linarith

theorem leaf (t r : ℕ) (h : 8 ≤ den t) (hr : r < t)
    {p : ℝ} (hp : 3/8 ≤ p) (hp' : p ≤ 5/8) :
    let P := weight t r / 2
    let Q := (∑ i ∈ range r, weight t i) / 2
    ∃ z : ℝ, 0 ≤ z ∧ z ≤ 1 ∧
      P + (1-P-Q)*z = p+d t ∧ Q + (1-P-Q)*z = p := by
  obtain ⟨_, hP, _, hQ⟩ := small t r h hr
  exact fill hp hp' hP hQ (positive_negative t r)

theorem path (t : ℕ) {h : ℝ} (hp : 0 < h) (ht : 8*h ≤ den t) :
    h*d t/2 ≤ 1/32 := by
  have hz : 0 < 2 * den t := by linarith
  unfold d
  rw [← mul_div_assoc, div_le_iff₀ (by norm_num : (0:ℝ) < 2), div_le_iff₀ hz]
  linarith

theorem coin {D H a g c : ℝ} (hc : 0 < c)
    (h : a ≤ 8*c*g) (he : D ≤ H-g/2) :
    D ≤ H - a/(16*c) := by
  have h' : a/(16*c) ≤ g/2 := by
    rw [div_le_iff₀ (by linarith : 0 < 16*c)]
    linarith
  linarith

#print axioms signed
#print axioms normalize
#print axioms positive_negative
#print axioms small
#print axioms leaf
#print axioms path
#print axioms coin
end
end Carry
