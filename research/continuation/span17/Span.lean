import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
open Finset
namespace Span
theorem occupancy (b h R k : ℤ) (free : b-h ≤ R)
    (inside : k*h ≤ b) (hk : 1 ≤ k) :
    (k-1)*b ≤ k*R ∧ b-k*h ≤ k*R-(k-1)*b := by
  have := mul_le_mul_of_nonneg_left free (show 0 ≤ k by omega)
  constructor <;> linarith

theorem partition (b h loss R k : ℤ) (free : b-(h-loss) ≤ R)
    (inside : k*h ≤ b) (hk : 1 ≤ k) :
    k*loss ≤ k*R-(k-1)*b := by
  have := mul_le_mul_of_nonneg_left free (show 0 ≤ k by omega)
  linarith

theorem score_gap (b h R cost k : ℤ) (hk : 1 ≤ k)
    (paid : cost ≤ R-(b-h)) :
    (2*k-1)*cost+(b-k*h) ≤ (2*k-1)*R-(k-1)*(2*b-h) := by
  have := mul_le_mul_of_nonneg_left paid (show 0 ≤ 2*k-1 by omega)
  linarith

theorem exceptional (W err X d : ℝ) (pay : W-err ≤ X*d)
    (hx : 0 < X) : (W-err)/X ≤ d := by
  rw [div_le_iff₀ hx]
  linarith

end Span
#print axioms Span.occupancy
#print axioms Span.partition
#print axioms Span.score_gap
#print axioms Span.exceptional
