import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

/-!
Finite implications of the counting and score bounds in RANK_BARRIER.tex.
-/
namespace RankBarrier

theorem dimension (s q : ℕ) (m cost overhead : ℝ)
    (hm : 0 < m) (hcost : cost + q*overhead < m)
    (h : s*m ≤ q*(m+overhead)+cost) : s ≤ q := by
  by_contra hsq
  have hi : q + 1 ≤ s := Nat.succ_le_of_lt (lt_of_not_ge hsq)
  have hr : (q:ℝ)+1 ≤ s := by
    rw [← Nat.cast_succ]
    exact Nat.cast_le.mpr hi
  have hp := mul_le_mul_of_nonneg_right hr hm.le
  linarith only [hp,hcost,h]

theorem compare_shift (p x : ℝ)
    (hp : 2/5 ≤ p) (hq : p ≤ 3/5)
    (hup : x ≤ 1/25) :
    13/10*p^2 < p - x := by
  have hz := mul_nonneg (sub_nonneg.mpr hp) (sub_nonneg.mpr hq)
  linarith only [hz,hp,hq,hup]

theorem digit (B a t : ℤ) (hB : 0 < B) (lo : -B < a) (hi : a < B)
    (h : a = B*t) : a = 0 := by
  by_cases hzero : t = 0
  · simpa [hzero] using h
  rcases lt_or_gt_of_ne hzero with ht|ht
  · have hu : t ≤ -1 := by omega
    have hh := mul_le_mul_of_nonneg_left hu hB.le
    linarith only [lo,h,hh]
  · have hu : 1 ≤ t := by omega
    have hh := mul_le_mul_of_nonneg_left hu hB.le
    linarith only [hi,h,hh]

end RankBarrier

#print axioms RankBarrier.dimension
#print axioms RankBarrier.compare_shift
#print axioms RankBarrier.digit
