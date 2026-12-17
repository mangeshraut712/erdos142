import Prefix
import CellEvaluator
namespace Signed.Lower
open OrdinaryCells
noncomputable section
set_option maxHeartbeats 1600000
set_option maxRecDepth 6000

theorem tallyEq (f : ℕ → ℕ) (m : ℕ) :
    tallyNat f m = ∑ i ∈ Finset.range m, f i := by
  induction m with
  | zero => simp [tallyNat]
  | succ m ih =>
    unfold tallyNat at ih ⊢
    rw [List.range_succ,List.map_append,List.sum_append,ih,Finset.sum_range_succ]
    simp

theorem scanEq (f : ℕ → ℕ) (m i : ℕ) (h : i ≤ m) :
    (scan f m)[i]?.getD 0 = ∑ j ∈ Finset.range i, f j := by
  induction m generalizing i with
  | zero =>
    have e : i = 0 := by omega
    subst i
    rw [Finset.range_zero,Finset.sum_empty]
    rfl
  | succ m ih =>
    rw [scan,Array.getElem?_push,scan_size]
    split
    · rename_i e
      subst i
      rw [Finset.sum_range_succ,Option.getD_some,ih m le_rfl]
    · exact ih i (by omega)

def prices (a : ℕ) := scan (amountCell a) 5640

theorem moneyEq (a j : ℕ) : money (prices a) (bottom a) j = pay a j := by
  unfold money prices pay cumulativePay
  rw [scanEq _ _ _ (min_le_left _ _),scanEq _ _ _ (min_le_left _ _)]

theorem fastRectEq (a r : ℕ) : fastRect (prices a) a r = rect a r := by
  change (if 1169*(r+1) ≤ 1000*a+3240000 then
    if 0 < (tops a r (height a)).2.2 then
      money (prices a) (bottom a) (tops a r (height a)).1 +
        2*money (prices a) (bottom a) (if admits (gap a r) r then (tops a r (height a)).2.1 else 0)
    else 0 else 0) = _
  rw [moneyEq,moneyEq]
  unfold rect
  by_cases h : enabled a r
  · rw [ite_eq_left h,ite_eq_left h.1,ite_eq_left h.2]
  · rw [ite_eq_right h]
    split
    · rename_i b
      exact ite_eq_right (fun t => h ⟨b,t⟩)
    · rfl

theorem fastEq : fast rowTable = raw := by
  rw [prefixReduction]
  unfold fast certificate
  rw [tallyEq]
  refine Finset.sum_congr rfl ?_
  intro a _
  change tallyNat (fastRect (prices a) a) 5000 = _
  rw [tallyEq]
  exact Finset.sum_congr rfl fun r _ => fastRectEq a r

def CellTarget : Prop := 663671*(4000*10^12*64*562123001) ≤ fast rowTable * 10^9

theorem cellEquiv : CellTarget ↔ 663671 ≤ deposit := by
  unfold CellTarget deposit mu
  rw [fastEq,le_div_iff₀ (by norm_num : (0:ℝ) < 4000*10^12*64*(562123001/10^9))]
  generalize raw = w
  have h : (663671*(4000*10^12*64*562123001) ≤ w * 10^9) ↔
      (663671:ℝ)*(4000*10^12*64*562123001) ≤ (w:ℝ)*10^9 := by norm_cast
  rw [h]
  constructor <;> intro e <;> linarith only [e]

#print axioms fastEq
#print axioms cellEquiv
end
end Signed.Lower
