import Mathlib.Tactic.Ring
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
open Finset

namespace Reveal
-- A joint state indexes a pivot together with the full finite experiment.
theorem weighted_regression {ι : Type*} (S : Finset ι)
    (w x p next g est : ι → ℝ) (hw : ∀ i ∈ S, 0 ≤ w i)
    (unbiased : ∑ i ∈ S, w i * ((x i - p i) * (g i - est i)) = 0)
    (posterior : ∑ i ∈ S, w i * ((x i - next i) * est i) = 0)
    {A B : ℝ}
    (increment : ∑ i ∈ S, w i * (next i - p i)^2 ≤ A)
    (moment : ∑ i ∈ S, w i * (est i)^2 ≤ B)
    (u v : ℝ) :
    2 * u * v * (∑ i ∈ S, w i * ((x i - p i) * g i)) ≤ u^2 * A + v^2 * B := by
  have reg : (∑ i ∈ S, w i * ((x i - p i) * g i)) =
      ∑ i ∈ S, w i * ((next i - p i) * est i) := by
    apply sub_eq_zero.mp
    rw [← sum_sub_distrib]
    calc
      _ = (∑ i ∈ S, w i * ((x i - p i) * (g i - est i))) +
          (∑ i ∈ S, w i * ((x i - next i) * est i)) := by
        rw [← sum_add_distrib]
        exact sum_congr rfl (fun i _ => by ring)
      _ = 0 := by rw [unbiased,posterior,add_zero]
  rw [reg]
  refine le_trans ?_ (add_le_add (mul_le_mul_of_nonneg_left increment (sq_nonneg u))
    (mul_le_mul_of_nonneg_left moment (sq_nonneg v)))
  rw [mul_sum,mul_sum,mul_sum,← sum_add_distrib]
  apply sum_le_sum
  intro i hi
  linarith only [mul_nonneg (hw i hi) (sq_nonneg (u * (next i - p i) - v * est i))]

theorem pick_round (R : ℕ) (hr : 0 < R) (m : ℕ → ℝ) (d : ℕ → ℝ)
    (step : ∀ j ∈ range R, d j = m (j+1) - m j) :
    ∃ j ∈ range R, (R : ℝ) * d j ≤ m R - m 0 := by
  apply exists_le_of_sum_le (nonempty_range_iff.mpr hr.ne')
  rw [← mul_sum, sum_congr rfl step, sum_range_sub, sum_const, card_range, nsmul_eq_mul]
end Reveal
#print axioms Reveal.weighted_regression
#print axioms Reveal.pick_round

namespace Reveal

theorem safe_upper (H d a e : ℝ) (hH : 0 ≤ H) (he : 0 ≤ e) (hs : e ≤ 1/2)
    (ha : |a-d| ≤ e * max H d) :
    d ≤ max (a+e*H) (a/(1-e)) ∧
    (d ≤ 2*H → max (a+e*H) (a/(1-e)) ≤ d+8*e*H) := by
  obtain ⟨lo,hi⟩ := abs_le.mp ha
  have hp : 0 < 1-e := by linarith
  constructor
  · rcases le_total H d with h | h
    · rw [max_eq_right h] at lo
      exact le_max_of_le_right ((le_div_iff₀ hp).mpr (by linarith))
    · rw [max_eq_left h] at lo
      exact le_max_of_le_left (by linarith)
  · intro hd
    have hx := mul_le_mul_of_nonneg_left (max_le (show H ≤ 2*H by linarith) hd) he
    have hz := mul_nonneg he hH
    apply max_le
    · linarith
    · apply (div_le_iff₀ hp).mpr
      linarith [mul_le_mul_of_nonneg_left hd he, mul_le_mul_of_nonneg_right hs hz]

theorem cap_step (prev best current : ℝ)
    (base : prev/2 ≤ best) (edge : current ≤ prev+1) :
    current ≤ 2*best+1 := by linarith

end Reveal
#print axioms Reveal.safe_upper
#print axioms Reveal.cap_step
