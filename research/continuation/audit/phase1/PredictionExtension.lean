import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Finite deductions from PREDICTION_EXTENSION.tex.
The entropy identities, total variation and tensor inputs are hypotheses.
-/
namespace PredictionExtension

theorem weighted_selection {ι : Type*} (s : Finset ι) (w J A : ι → ℝ)
    (n D r k target : ℝ) (hs : s.Nonempty)
    (hw : ∀ i ∈ s, 0 < w i) (hm : ∀ i ∈ s, w i ≤ n)
    (ha : ∀ i ∈ s, 0 ≤ A i)
    (hfull : (∑ i ∈ s, A i) ≤ 2*n*D)
    (hr : 0 ≤ r) (hn : 0 ≤ n)
    (hbound : (∑ i ∈ s, w i * J i) + 4*r*n^2*D + k*(∑ i ∈ s, w i)
      ≤ target*(∑ i ∈ s, w i)) :
    ∃ i ∈ s, J i + 2*r*A i + k ≤ target := by
  have hA := Finset.sum_le_sum (fun i hi => mul_le_mul_of_nonneg_right (hm i hi) (ha i hi))
  rw [← Finset.mul_sum] at hA
  have hB := mul_le_mul_of_nonneg_left (hA.trans (mul_le_mul_of_nonneg_left hfull hn)) hr
  by_contra h
  have step (i : ι) (hi : i ∈ s) :
      target*w i < w i * J i + 2*r*(w i*A i) + k*w i := by
    have hi' : target < J i + 2*r*A i + k := lt_of_not_ge (fun ht => h ⟨i,hi,ht⟩)
    linarith only [mul_lt_mul_of_pos_right hi' (hw i hi)]
  have bad := Finset.sum_lt_sum_of_nonempty hs step
  rw [← Finset.mul_sum, Finset.sum_add_distrib, Finset.sum_add_distrib,
    ← Finset.mul_sum, ← Finset.mul_sum] at bad
  linarith only [bad,hbound,hB]

theorem gate (a x r d k : ℝ) (hr : 0 ≤ r) (hr' : r ≤ 1/2)
    (hx : x ≤ 16) (h : a ≤ x+2*r*(d-x)+k)
    (hc : 2*r*d+k ≤ 1/5) : a ≤ 20 := by
  have p := mul_le_mul_of_nonneg_left hx (by linarith : 0 ≤ 1-2*r)
  linarith

theorem oscillation_decay (v : ℕ → ℝ) (h₀ : v 0 ≤ 2)
    (h : ∀ n, v (n+1) ≤ v n / 2) (n : ℕ) :
    v n ≤ 2*(1/2)^n := by
  induction n with
  | zero =>
    rw [pow_zero, mul_one]
    exact h₀
  | succ n ih =>
    rw [pow_succ]
    linarith only [ih, h n]

theorem tensor_pair (a b c g : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hc : c^2 ≤ a*b) (hg : g ≤ c) :
    g ≤ (a+b)/2 := by
  by_cases h : c ≤ 0
  · linarith
  have h1 : (2*c)^2 ≤ (a+b)^2 := by nlinarith [sq_nonneg (a-b)]
  have h2 : 2*c ≤ a+b := by
    by_contra h3
    have h4 : 0 < (2*c-a-b)*(2*c+a+b) :=
      mul_pos (by linarith) (by linarith)
    linarith only [h4,h1]
  linarith

theorem posterior_choice {ι : Type*} (s : Finset ι) (W a B : ι → ℝ)
    (cap cutoff : ℝ) (hn : ∀ i ∈ s, 0 ≤ W i)
    (hm : ∑ i ∈ s, W i = 1) (hc : ∀ i ∈ s, B i ≤ cap)
    (hmean : 111/100 < ∑ i ∈ s, W i * B i)
    (hbad : (∑ i ∈ s, if a i < cutoff then W i * cap else 0) ≤ 1/100) :
    ∃ i ∈ s, cutoff ≤ a i ∧ 11/10 ≤ B i := by
  by_contra h
  have step (i : ι) (hi : i ∈ s) :
      W i * B i ≤ (11/10)*W i + (if a i < cutoff then W i * cap else 0) := by
    by_cases h1 : a i < cutoff
    · rw [ite_eq_left h1]
      linarith only [hn i hi, mul_le_mul_of_nonneg_left (hc i hi) (hn i hi)]
    · rw [ite_eq_right h1]
      have h2 : B i < 11/10 := lt_of_not_ge (fun h3 => h ⟨i, hi, le_of_not_gt h1, h3⟩)
      linarith only [mul_le_mul_of_nonneg_left h2.le (hn i hi)]
  have H := Finset.sum_le_sum step
  rw [Finset.sum_add_distrib, ← Finset.mul_sum, hm] at H
  linarith only [H,hmean,hbad]

theorem price (L u q p : ℝ) (hL : 10 ≤ L) (hu : u=L+10) (hp : p ≤ 1)
    (hq : q < 19/10*L+2) : p + (q+1/2)*u ≤ 19/10*u^2 := by
  rw [hu]
  nlinarith

#print axioms weighted_selection
#print axioms gate
#print axioms oscillation_decay
#print axioms tensor_pair
#print axioms posterior_choice
#print axioms price
end PredictionExtension

