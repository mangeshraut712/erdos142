import AddCells
namespace Signed.Lower
open OrdinaryCells
noncomputable section
set_option maxHeartbeats 1800000
set_option maxRecDepth 6000

def cumulativePay (a n : ℕ) := ∑ i ∈ Finset.range n, amountCell a i
def pay (a j : ℕ) := cumulativePay a (min 5640 j) - cumulativePay a (min 5640 (bottom a))
def enabled (a r : ℕ) := 1169*(r+1) ≤ 1000*a+3240000 ∧ 0 < (tops a r (height a)).2.2
instance (a r : ℕ) : Decidable (enabled a r) := by unfold enabled; infer_instance

theorem prefixTrunc (a j n : ℕ) :
    (∑ i ∈ Finset.range n, if i < j then amountCell a i else 0) = cumulativePay a (min n j) := by
  induction n with
  | zero => simp [cumulativePay]
  | succ n ih =>
    rw [Finset.sum_range_succ,ih]
    by_cases h : n < j
    · rw [min_eq_left h.le,min_eq_left h,ite_eq_left h]
      exact (Finset.sum_range_succ _ _).symm
    · rw [min_eq_right (by omega : j ≤ n),min_eq_right (by omega : j ≤ n+1),
        ite_eq_right h,add_zero]

theorem payEq (a j : ℕ) :
    (∑ i ∈ Finset.range 5640, if bottom a ≤ i ∧ i < j then amountCell a i else 0) = pay a j := by
  unfold pay
  by_cases h : bottom a ≤ j
  · have aux : (∑ i ∈ Finset.range 5640, if bottom a ≤ i ∧ i < j then amountCell a i else 0)
        + cumulativePay a (min 5640 (bottom a)) = cumulativePay a (min 5640 j) := by
      rw [← prefixTrunc,← prefixTrunc,← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl ?_
      intro i _
      split_ifs <;> omega
    omega
  · have z : cumulativePay a (min 5640 j) ≤ cumulativePay a (min 5640 (bottom a)) := by
      rw [← prefixTrunc,← prefixTrunc]
      apply Finset.sum_le_sum
      intro i _
      split_ifs <;> omega
    rw [Nat.sub_eq_zero_of_le z]
    apply Finset.sum_eq_zero
    intro i _
    exact ite_eq_right (by omega)

theorem bookEq (k : Bit) {r a : ℕ} (hr : r < 5000) (ha : a < 5000) :
    book k r a = if enabled a r then pay a (cap a r k) else 0 := by
  unfold book
  split
  · rename_i e
    rw [← payEq]
    refine Finset.sum_congr rfl ?_
    intro i hi
    have v : Valid a r i k ↔ bottom a ≤ i ∧ i < cap a r k :=
      ⟨fun h => ⟨h.above,h.below⟩,fun h =>
        ⟨ha,hr,Finset.mem_range.mp hi,e.1,h.1,e.2,h.2⟩⟩
    simp only [credit,v]
  · rename_i e
    refine Finset.sum_eq_zero ?_
    intro i _
    have nv : ¬ Valid a r i k := fun v => e ⟨v.base,v.slack⟩
    simp only [credit,ite_eq_right nv]

theorem bitsSum (f : Bit → ℕ) :
    (∑ k ∈ Assembly.bits, f k) = f (0,0,0) + (f (0,0,1) + (f (0,1,0) + (f (0,1,1) +
      (f (1,0,0) + (f (1,0,1) + f (1,1,0)))))) := by
  unfold Assembly.bits
  iterate 6 rw [Finset.sum_insert (by decide)]
  exact Finset.sum_singleton _ _

def rect (a r : ℕ) :=
  if enabled a r then pay a (tops a r (height a)).1 +
    2*pay a (if admits (gap a r) r then (tops a r (height a)).2.1 else 0)
  else 0

theorem rectEq {r a : ℕ} (hr : r < 5000) (ha : a < 5000) :
    (∑ k ∈ Assembly.bits, book k r a) = rect a r := by
  simp_rw [bookEq _ hr ha]
  rw [bitsSum]
  have z : pay a 0 = 0 := by simp [pay,cumulativePay]
  unfold rect
  by_cases h : enabled a r
  · simp only [ite_eq_left h,cap]
    simp [z]
    ring
  · simp only [ite_eq_right h,add_zero]

def certificate := ∑ a ∈ Finset.range 5000, ∑ r ∈ Finset.range 5000, rect a r

theorem prefixReduction : raw = certificate := by
  unfold raw total ledger certificate
  simp_rw [show ∀ k, (∑ r ∈ Finset.range 5000, ∑ a ∈ Finset.range 5000, book k r a) =
    ∑ a ∈ Finset.range 5000, ∑ r ∈ Finset.range 5000, book k r a from
      fun k => Finset.sum_comm]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl ?_
  intro a ha
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl ?_
  intro r hr
  exact rectEq (Finset.mem_range.mp hr) (Finset.mem_range.mp ha)

#print axioms payEq
#print axioms rectEq
#print axioms prefixReduction
end
end Signed.Lower
