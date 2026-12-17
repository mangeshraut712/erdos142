import Mathlib.Tactic.Ring
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
open Finset

namespace Batch
theorem lattice (a b u i : ℤ)
    (lu : 0 ≤ u) (li : 0 ≤ i) (ha : a = 0) (hb : b = 0)
    (sub : u+i ≤ a+b) : u = 0 ∧ i = 0 := by omega

theorem tied_balance (loss gain charged created blocked overlap many : ℤ)
    (tied : charged = created)
    (old : loss + overlap = charged)
    (newEdges : gain + blocked = created + many)
    (top : loss ≤ gain) :
    blocked ≤ overlap + many ∧
    (overlap = 0 → many = 0 → 0 ≤ blocked → loss = gain) := by omega

theorem crowd (t dx n pair multi : ℤ)
    (optimal : t*(n-1) + dx ≤ n*t - pair + multi) :
    pair ≤ t-dx+multi := by linarith

theorem per_site (d D k y u : ℝ) (hd : 1 ≤ d) (hdD : d ≤ D)
    (hy : 0 ≤ y) (hyD : y*D ≤ 1) 
    (h1 : 1 ≤ k*u) (h2 : d-1 ≤ k*d-k^2*u) :
    y*d*(D-1) ≤ k*d-k^2*u + y*k*u*(D-d) := by
  have first := mul_le_mul_of_nonneg_right h1
    (mul_nonneg hy (sub_nonneg.mpr hdD))
  have second := mul_nonneg (sub_nonneg.mpr hd) (sub_nonneg.mpr hyD)
  linarith only [h2,first,second]

theorem local_step (d k u r : ℝ) (hk : 1 ≤ k)
    (hu : 1 ≤ k*u) (h : d-1 ≤ k*d-k^2*u)
    (recurrence : k*r = k*u + 1-u) :
    1 ≤ k*r ∧ d+1-1 ≤ k*(d+1)-k^2*r := by
  constructor
  · have := mul_nonneg (sub_nonneg.mpr hk) (show 0 ≤ u by
      by_contra! hneg
      linarith [mul_neg_of_pos_of_neg (show 0 < k by linarith) hneg])
    linarith
  · linarith [congrArg (fun z : ℝ => k*z) recurrence]

theorem tail_fraction (z x k : ℝ) (hk : 1 ≤ k)
    (hz : 0 ≤ z) (hx : 0 ≤ x) (cap : k*z ≤ 1) :
    k*z*(1-z) - (k-1)*z*x ≤ 1-z := by
  have lower := mul_nonneg (sub_nonneg.mpr hk) hz
  have hz1 : z ≤ 1 := by linarith
  linarith only [mul_nonneg lower hx, mul_nonneg (sub_nonneg.mpr cap)
    (sub_nonneg.mpr hz1)]

end Batch
#print axioms Batch.lattice
#print axioms Batch.tied_balance
#print axioms Batch.crowd
#print axioms Batch.per_site
#print axioms Batch.local_step
#print axioms Batch.tail_fraction
