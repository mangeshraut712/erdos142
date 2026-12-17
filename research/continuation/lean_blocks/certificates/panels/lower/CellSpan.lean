import CellBlocks
namespace Signed.Lower
set_option maxHeartbeats 2000000
set_option maxRecDepth 12000

def spanR (a : ℕ) := min 5000 ((1000*a+3240000)/1169)
def eligibleTotal := tallyNat (fun a => tallyNat (quickRect a) (spanR a)) 5000

theorem eligible (a r : ℕ) :
    r < spanR a ↔ r < 5000 ∧ 1169*(r+1) ≤ 1000*a+3240000 := by
  unfold spanR
  omega

theorem rowTrim (a : ℕ) :
    tallyNat (quickRect a) (spanR a) = tallyNat (quickRect a) 5000 := by
  rw [tallyEq,tallyEq]
  refine Finset.sum_subset (Finset.range_mono (min_le_left 5000 _)) ?_
  intro r hr h
  have z : ¬ enabled a r :=
    fun b => h (Finset.mem_range.mpr ((eligible a r).mpr ⟨Finset.mem_range.mp hr,b.1⟩))
  exact ite_eq_right z

theorem eligibleEq : eligibleTotal = fast rowTable := by
  rw [← directEq]
  have h : (fun a => tallyNat (quickRect a) (spanR a)) = fun a => tallyNat (quickRect a) 5000 :=
    funext rowTrim
  rw [eligibleTotal,h]
  rfl

theorem countEligible : tallyNat spanR 5000 = 22095093 := by decide +kernel

theorem threshold (x : ℕ) :
    663671*(4000*10^12*64*562123001) ≤ x*10^9 ↔ 95504571954347776000000 ≤ x := by
  omega

theorem requiredTotal : CellTarget ↔ 95504571954347776000000 ≤ eligibleTotal := by
  rw [eligibleEq]
  exact threshold _

#print axioms countEligible
#print axioms eligibleEq
#print axioms requiredTotal
end Signed.Lower
