import FastProof
namespace Signed.Lower
open Profiles OrdinaryCells
set_option maxHeartbeats 1900000
set_option maxRecDepth 7500

def partialRow (j i : ℕ) :=
  let k := i/10
  let h := i%10
  100*Profiles.pref j k + h*(20-h)*data j k + h*h*data j (k+1)
def readPay (a i : ℕ) :=
  let t := 2*(a%100)+1
  (200-t)*partialRow (100+a/100) i + t*partialRow (100+(a/100+1)) i
def smallCharge (a j : ℕ) := readPay a (min 5640 j) - readPay a (min 5640 (bottom a))
def quickRect (a r : ℕ) :=
  if enabled a r then smallCharge a (tops a r (height a)).1 +
    2*smallCharge a (if admits (gap a r) r then (tops a r (height a)).2.1 else 0)
  else 0

theorem prefHead {j : ℕ} (hj : j ≤ 200) : Profiles.pref j 0 = 0 := by
  have h := allRows j (Nat.zero_le _) (by omega)
  simp only [pass,Bool.and_eq_true,ite_eq_right (by omega : j ≠ 201),decide_eq_true_eq] at h
  exact h.1

theorem prefNext {j k : ℕ} (hj : j ≤ 200) (hk : k < 564) :
    Profiles.pref j (k+1) = Profiles.pref j k + (data j k + data j (k+1)) := by
  have h := allRows j (Nat.zero_le _) (by omega)
  simp only [pass,Bool.and_eq_true] at h
  have m := List.all_eq_true.mp h.2 k (List.mem_range.mpr (by omega))
  simp only [accepts,ite_eq_right (by omega : j ≠ 201),Profiles.valid,
    ite_eq_left (by omega : k < 3001),ite_eq_right (by omega : k ≠ 1000),
    Bool.and_eq_true,decide_eq_true_eq] at m
  exact m.2.1.2.1

theorem partialNext {j i : ℕ} (hj : j ≤ 200) (hi : i < 5640) :
    partialRow j (i+1) = partialRow j i +
      ((20-(2*(i%10)+1))*data j (i/10)+(2*(i%10)+1)*data j (i/10+1)) := by
  unfold partialRow
  dsimp only
  by_cases m : i%10=9
  · rw [show (i+1)/10=i/10+1 by omega,show (i+1)%10=0 by omega,m,prefNext hj (by omega)]
    ring
  · rw [show (i+1)/10=i/10 by omega,show (i+1)%10=i%10+1 by omega]
    have h (x y z b : ℕ) (hb : b < 9) :
        100*x+(b+1)*(20-(b+1))*y+(b+1)*(b+1)*z =
        100*x+b*(20-b)*y+b*b*z+((20-(2*b+1))*y+(2*b+1)*z) := by
      interval_cases b <;> ring
    exact h _ _ _ _ (by omega)

theorem readEq {a i : ℕ} (ha : a < 5000) (hi : i ≤ 5640) : readPay a i = cumulativePay a i := by
  have l : 100+a/100 ≤ 200 := by omega
  have u : 100+(a/100+1) ≤ 200 := by omega
  induction i with
  | zero => simp [cumulativePay,readPay,partialRow,prefHead l,prefHead u]
  | succ i ih =>
    have t : i < 5640 := hi
    rw [cumulativePay,Finset.sum_range_succ,← show readPay a i =
      ∑ j ∈ Finset.range i, amountCell a j from ih t.le]
    simp only [readPay,partialNext l t,partialNext u t,amountCell,cell,
      tableAt _ _ (by omega : i/10 < 565),tableAt _ _ (by omega : i/10+1 < 565)]
    ring

theorem smallEq {a : ℕ} (ha : a < 5000) (i : ℕ) : smallCharge a i = pay a i := by
  unfold smallCharge pay
  rw [readEq ha (min_le_left _ _),readEq ha (min_le_left _ _)]

theorem quickEq {a : ℕ} (ha : a < 5000) (r : ℕ) : quickRect a r = rect a r := by
  unfold quickRect rect
  rw [smallEq ha,smallEq ha]

def direct := tallyNat (fun a => tallyNat (quickRect a) 5000) 5000

theorem directEq : direct = fast rowTable := by
  rw [fastEq,prefixReduction,direct,certificate,tallyEq]
  refine Finset.sum_congr rfl ?_
  intro a ha
  rw [tallyEq]
  exact Finset.sum_congr rfl (fun r _ => quickEq (Finset.mem_range.mp ha) r)

#print axioms readEq
#print axioms directEq
end Signed.Lower
