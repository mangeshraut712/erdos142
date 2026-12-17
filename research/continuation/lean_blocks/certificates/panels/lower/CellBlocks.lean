import QuickSum
namespace Signed.Lower
noncomputable section
set_option maxHeartbeats 1800000
set_option maxRecDepth 6500

def block (a l d : ℕ) := tallyNat (fun r => quickRect a (l+r)) d

theorem joinBlock (a l d e : ℕ) :
    block a l (d+e) = block a l d + block a (l+d) e := by
  unfold block
  rw [tallyEq,tallyEq,tallyEq,Finset.sum_range_add]
  simp only [Nat.add_assoc]

theorem rowOfBlock (a : ℕ) : block a 0 5000 = tallyNat (quickRect a) 5000 := by
  simp [block]

theorem rowFloor {a l d : ℕ} (h : l+d ≤ 5000) :
    block a l d ≤ tallyNat (quickRect a) 5000 := by
  have m := joinBlock a 0 (l+d) (5000-(l+d))
  rw [Nat.add_sub_of_le h,joinBlock a 0 l d,zero_add,rowOfBlock] at m
  exact le_trans (Nat.le_add_left _ _) (le_trans (Nat.le_add_right _ _) m.ge)

theorem included (f : ℕ → ℕ) {a m : ℕ} (ha : a < m) : f a ≤ tallyNat f m := by
  rw [tallyEq]
  exact Finset.single_le_sum (f:=f) (fun _ _ => Nat.zero_le _) (Finset.mem_range.mpr ha)

theorem totalFloor {a l d : ℕ} (ha : a < 5000) (h : l+d ≤ 5000) :
    block a l d ≤ raw := by
  have e : raw = direct := fastEq.symm.trans directEq.symm
  rw [e]
  exact (rowFloor (a:=a) h).trans (included (fun j => tallyNat (quickRect j) 5000) ha)

theorem sampleBlock : block 1990 0 32 = 76754175885024424 := by
  simp only [block,Nat.zero_add]
  decide +kernel

theorem sampleBound : 76754175885024424 ≤ raw := by
  rw [← sampleBlock]
  exact totalFloor (by decide) (by decide)

#print axioms joinBlock
#print axioms sampleBlock
#print axioms sampleBound
end
end Signed.Lower
