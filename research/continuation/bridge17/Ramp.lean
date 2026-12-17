import Mathlib.Tactic.Ring
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
open Finset

namespace Ramp
theorem local_cost (v y f l : ℝ) (hl : 0 ≤ l)
    (line : f + l * (1 - f - y) ≤ v)
    (del : 1 - y ≤ v) :
    (1-l)*f + l + (1-l)*max (v-f) 0 ≤ v + l*y := by
  rcases le_total (v-f) 0 with h | h
  · rw [max_eq_right h]; linarith
  · rw [max_eq_left h]; linarith [mul_le_mul_of_nonneg_left del hl]

theorem spill (K u v G T J err : ℝ) (g : G = K*u)
    (interval : K*(v-u)-err ≤ T) (overlap : T-(1-G) ≤ J) :
    K*v-1-err ≤ J := by linarith

theorem balance (K f l r : ℝ) (hk : 0 < K)
    (hyp : (1-l)*f^2+l=r^2) :
    r ≤ (1-l)*f+l + (1-l)*(1-K*f)^2/(2*K) + l*(K-1)^2/(2*K) := by
  have eq : 2*K*((1-l)*f+l + (1-l)*(1-K*f)^2/(2*K) +
      l*(K-1)^2/(2*K) - r) = (K*r-1)^2 := by
    have h1 := congrArg (fun z : ℝ => K^2*z) hyp
    have hn : 2*K ≠ 0 := by positivity
    rw [mul_sub, mul_add, mul_add, mul_div_cancel₀ _ hn, mul_div_cancel₀ _ hn]
    linarith
  by_contra! h
  have neg := mul_neg_of_pos_of_neg (show 0 < 2*K by positivity) (sub_neg.mpr h)
  linarith [sq_nonneg (K*r-1)]

theorem cutoff (r f : ℝ) (hr : r < 1) (h : f < r) :
    (r^2-f^2) * (1-f) < (r-f)*(1-f^2) := by
  linarith only [mul_pos (mul_pos (sub_pos.mpr h) (sub_pos.mpr (h.trans hr)))
    (sub_pos.mpr hr)]


end Ramp
#print axioms Ramp.local_cost
#print axioms Ramp.spill
#print axioms Ramp.balance
#print axioms Ramp.cutoff

namespace Ramp


theorem transfer {ι : Type*} (s : Finset ι) (w count bound : ι → ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i) (m a t : ℝ)
    (edge : ∀ i ∈ s, m - t * count i ≤ bound i)
    (budget : t * (∑ i ∈ s, w i * count i) ≤ (∑ i ∈ s, w i) * a) :
    (∑ i ∈ s, w i) * (m - a) ≤ ∑ i ∈ s, w i * bound i := by
  have h : (∑ i ∈ s, w i * (m - t * count i)) ≤ ∑ i ∈ s, w i * bound i :=
    sum_le_sum (fun i hi => mul_le_mul_of_nonneg_left (edge i hi) (hw i hi))
  have heq : (∑ i ∈ s, w i * (t * count i)) = t * ∑ i ∈ s, w i * count i := by
    rw [mul_sum]
    exact sum_congr rfl (fun i _ => mul_left_comm _ _ _)
  simp only [mul_sub,sum_sub_distrib,heq,←sum_mul] at h
  rw [mul_sub]
  linarith only [budget,h]

theorem window (N p m j : ℕ) (hp : 0 < p)
    (h : N ≤ p * m * j) (i : ℕ) (hi : i * p < N) :
    i < j*m := by
  apply (Nat.mul_lt_mul_right hp).mp
  rw [show j*m*p = p*m*j by ring]
  omega
end Ramp
#print axioms Ramp.transfer
#print axioms Ramp.window

namespace Ramp
theorem collision_swap (s : Finset ℕ) (n r g : ℕ → ℕ)
    (D M : ℕ) (hD : D ∈ s) (high : M ≤ n D) (lost : 0 < r D)
    (bound : ∀ i ∈ s, r i ≤ n i)
    (tie : let l := M - 1; (∑ i ∈ s, (n i - l)) ≤
      ∑ i ∈ s, (n i - r i + g i - l)) :
    ∃ i ∈ s, g i > 0 ∧ n i - r i + g i ≥ M := by
  by_contra! h
  let l := M - 1
  have aux : ∀ i ∈ s, (n i - r i + g i) - l ≤ n i - l := by
    intro i hi
    have := h i hi
    unfold l
    omega
  have hlt : (n D - r D + g D) - l < n D - l := by
    have := bound D hD
    have := h D hD
    unfold l
    omega
  exact (not_lt.mpr (tie)) (sum_lt_sum aux ⟨D,hD,hlt⟩)
end Ramp
#print axioms Ramp.collision_swap
