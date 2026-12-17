import Loops
namespace Signed.Step
open NestedCheck
set_option maxHeartbeats 2000000
set_option maxRecDepth 12000

theorem extendSpec (f : ℕ → ℕ) (k : ℕ) :
    extend (primitive f 2000) k = ∑ j ∈ Finset.range k, withFree f j := by
  let l := min 2000 k
  have low : l ≤ 2000 := min_le_left _ _
  have hi : l ≤ k := min_le_right _ _
  have a : (∑ j ∈ Finset.range l, withFree f j) = ∑ j ∈ Finset.range l, f j := by
    refine Finset.sum_congr rfl fun j hj => ?_
    exact ite_eq_left ((Finset.mem_range.mp hj).trans_le low)
  have b : (∑ j ∈ Finset.Ico l k, withFree f j) = 1420000*(k-2000) := by
    have e : (∑ j ∈ Finset.Ico l k, withFree f j) = ∑ _ ∈ Finset.Ico l k, 1420000 := by
      refine Finset.sum_congr rfl fun j hj => ?_
      obtain ⟨jl,jr⟩ := Finset.mem_Ico.mp hj
      exact ite_eq_right (by unfold l at jl; omega)
    rw [e,Finset.sum_const,Nat.card_Ico,smul_eq_mul,mul_comm]
    rw [show k-l=k-2000 by unfold l; omega]
  rw [← Finset.sum_range_add_sum_Ico _ hi,a,b]
  unfold extend
  rw [primitiveSpec _ _ _ low]
  rfl

theorem bandSpec (f : ℕ → ℕ) (l u : ℕ) :
    NestedCheck.band (primitive f 2000) l u = total l u (withFree f) := by
  unfold NestedCheck.band total
  rw [extendSpec,extendSpec]
  apply congrArg NestedCheck.weight
  rcases le_total l u with h|h
  · rw [← Finset.sum_range_add_sum_Ico _ h,Nat.add_sub_cancel_left]
  · rw [← Finset.sum_range_add_sum_Ico _ h,Finset.Ico_eq_empty_of_le h,Finset.sum_empty]
    omega

def rows := tabulate 2000 (fun i => primitive (base i) 2000)
def entries := tabulate 2000 (fun i =>
  if i < 140 then #[] else primitive (NestedCheck.inner rows i) 2000)

theorem innerSpec (i j : ℕ) (hj : j < 2000) : NestedCheck.inner rows i j = innerBill i j := by
  unfold NestedCheck.inner innerBill
  split
  · rfl
  · have q : rows[j]? = some (primitive (base j) 2000) :=
      (tabSpec 2000 (fun k => primitive (base k) 2000)).2 j hj
    rw [q]
    exact bandSpec _ _ _

theorem midSpec (i j : ℕ) (lo : 140 ≤ j) (hi : j < 2000) :
    NestedCheck.band (entries[j]?.getD #[]) (NestedCheck.bottom i j) (top i j) = midBill i j := by
  have e : entries[j]? = some (if j < 140 then #[] else primitive (NestedCheck.inner rows j) 2000) :=
    (tabSpec 2000 (fun k => if k < 140 then #[] else primitive (NestedCheck.inner rows k) 2000)).2 j hi
  rw [e,ite_eq_right (by omega : ¬ j < 140),Option.getD_some,bandSpec]
  unfold midBill total
  apply congrArg NestedCheck.weight
  refine Finset.sum_congr rfl fun k _ => ?_
  unfold withFree
  split
  · next h => exact innerSpec j k h
  · rfl

theorem outerSum (a : Array (Array ℕ)) (i : ℕ) :
    outer a i = total (start i) (stop i)
      (fun j => NestedCheck.band (a[j]?.getD #[]) (NestedCheck.bottom i j) (top i j)) := by
  let f (j : ℕ) := NestedCheck.band (a[j]?.getD #[]) (NestedCheck.bottom i j) (top i j)
  exact congrArg NestedCheck.weight (sumLoop (start i) (stop i) f)

theorem outerSpec (i : ℕ) : outer entries i = formula i := by
  rw [outerSum]
  unfold formula total
  apply congrArg NestedCheck.weight
  refine Finset.sum_congr rfl fun j hj => ?_
  obtain ⟨l,r⟩ := Finset.mem_Ico.mp hj
  exact midSpec i j ((le_max_left _ _).trans l) (r.trans_le (min_le_left _ _))

#print axioms outerSpec
end Signed.Step
