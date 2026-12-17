import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-! Local arithmetic for the paired-slot audit and the fractional tilt. -/
namespace PairedAudit

theorem delta_inequality (d x y i a b H p q E R : ℝ)
    (hd : i = H-d) (ha : a = H-x) (hb : b = H-y)
    (hp : p ≤ b-i+R) (hq : q ≤ a-i+R)
    (hs : d ≤ 2*p+2*q+E) :
    2*x+2*y ≤ 3*d + E+4*R := by
  linarith only [hd,ha,hb,hp,hq,hs]

theorem average_step (d x y E : ℝ)
    (h : 2*x+2*y ≤ 3*d + E) :
    (x+y)/2 ≤ (3/4)*d + E/4 := by
  linarith only [h]

theorem normalizer (x y z u b t w : ℝ)
    (ht : 0 ≤ t) (hy : y ≤ 2*u)
    (hw : y ≤ b*w) (hz : z ≤ (1+t)*y-x) :
    z+x ≤ 2*u+t*b*w := by
  linarith only [hy,hz,mul_le_mul_of_nonneg_left hw ht]

theorem geometric (m : ℕ) :
    (3/4:ℝ) * (9/8)^m ≤ (3/2)^m := by
  have g : (9/8:ℝ)^m ≤ (3/2)^m := pow_le_pow_left₀ (by norm_num) (by norm_num) m
  linarith only [g,show (0:ℝ) ≤ (9/8)^m by positivity]

theorem weighted_sum (m : ℕ) (a : ℕ → ℝ)
    (z : a 0 = 0)
    (step : ∀ j < m, a (j+1) ≤ (8/9)*a j+1) : a m ≤ 9 := by
  induction m with
  | zero => linarith only [z]
  | succ m ih =>
    have p := ih (fun j hj => step j (Nat.lt_succ_of_lt hj))
    linarith only [step m (Nat.lt_succ_self m), p]

theorem spectral_step (D A B v K : ℝ)
    (hv : v ≤ 1) (hd : 2*A-K ≤ D)
    (h : (1-v)*D ≤ 2*(B-A)+K) (hk : 0 ≤ K) (hp : 0 ≤ v) :
    (2-v)*A ≤ B+K := by
  have p : 0 ≤ 1-v := by linarith only [hv]
  linarith only [h,mul_le_mul_of_nonneg_left hd p,mul_nonneg hk hp]

end PairedAudit
#print axioms PairedAudit.delta_inequality
#print axioms PairedAudit.average_step
#print axioms PairedAudit.normalizer
#print axioms PairedAudit.geometric
#print axioms PairedAudit.weighted_sum
#print axioms PairedAudit.spectral_step
