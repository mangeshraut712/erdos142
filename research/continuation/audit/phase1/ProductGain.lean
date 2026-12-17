import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace ProductGain

/-- Distinct-word extraction with an arbitrary mass function on words. -/
theorem extract {ι : Type*} (S : Finset ι) (ok : ι → Prop)
    [DecidablePred ok] (w p : ι → ℝ)
    (hw : ∀ i ∈ S, 0 < w i)
    (hp : 1 ≤ ∑ i ∈ S, w i * p i)
    (hbad : ∑ i ∈ S, (if ok i then 0 else w i * p i) ≤ 1/1000)
    (hmass : ∑ i ∈ S, w i = 1) :
    ∃ i ∈ S, ok i ∧ 999/1000 ≤ p i := by
  by_contra! h
  have hne : S.Nonempty := by
    by_contra hno
    rw [Finset.not_nonempty_iff_eq_empty.mp hno,Finset.sum_empty] at hmass
    linarith
  have hpw : (∑ i ∈ S, w i * p i) <
      ∑ i ∈ S, ((if ok i then 0 else w i * p i) + w i * (999/1000)) := by
    apply Finset.sum_lt_sum_of_nonempty hne
    intro i hi
    by_cases hok : ok i
    · rw [ite_eq_left hok, zero_add]
      exact mul_lt_mul_of_pos_left (h i hi hok) (hw i hi)
    · rw [ite_eq_right hok]
      linarith [hw i hi]
  rw [Finset.sum_add_distrib, ← Finset.sum_mul, hmass] at hpw
  linarith

/-- Loss estimate used when all volume ratios are telescoped. -/
theorem scale {n a b : ℝ} (hn : 1 ≤ n) (ha : 9999/10000 ≤ a)
    (hb : b ≤ n/10^12) :
    37/1000*n ≤ (377/10000)*a*n - b := by
  have h := mul_le_mul_of_nonneg_right ha (by linarith : 0 ≤ n)
  linarith only [h,hb,hn]

/-- Passing through one more collar and taking a logarithm. -/
theorem last {n g : ℝ} (hn : 1 ≤ n)
    (hprec : -(11/10000) ≤ n/10^12 - (37/1000)*n + g) :
    35/1000*n ≤ g := by linarith only [hn,hprec]

#print axioms extract
#print axioms scale
#print axioms last
end ProductGain
