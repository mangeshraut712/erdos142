import GridIntegral
import Exchange
import Induction
import Crossing
namespace Signed.Flow
open MeasureTheory AllLengths RimInput Set Step Major Profiles
noncomputable section
set_option maxHeartbeats 2400000

def plainWin (a w : ℝ) := bandValue a (max (-41/100) (min 2 w-1)) (min 2 w)

theorem priceWin (a : ℝ) (u : ℕ) :
    2*plainWin a (micro u) - (exchange u:ℝ) ≤ 4*proxy a (micro u) := by
  unfold plainWin proxy
  by_cases h : u ≤ 1886000
  · have e : (u:ℝ) ≤ 1886000 := by exact_mod_cast h
    have l : micro u ≤ 1886/1000 := by unfold micro; linarith
    rw [ite_eq_left l,min_eq_right (by linarith : micro u ≤ 2)]
    linarith [show 0 ≤ (exchange u:ℝ) by positivity]
  · have e : (1886000:ℝ) < u := by exact_mod_cast Nat.lt_of_not_ge h
    have l : 1886/1000 < micro u := by unfold micro; linarith
    have m : 1 ≤ min 2 (micro u) := le_min (by norm_num) (by linarith)
    rw [ite_eq_right l.not_ge,max_eq_right (by linarith : -41/100 ≤ min 2 (micro u)-1)]
    linarith only [roundedLoss (Nat.lt_of_not_ge h)]

theorem gridAdd {r : ℕ} (hr : r ≤ 2000) (x y z : ℝ) :
    bandValue (gridA r) x y + bandValue (gridA r) y z = bandValue (gridA r) x z :=
  intervalIntegral.integral_add_adjacent_intervals (gridInt hr x y) (gridInt hr y z)

theorem freeRounded (x : ℕ) : ((freeFloor*x/1000000:ℕ):ℝ) ≤ micro x * (freeFloor:ℝ) := by
  have q := (Piece.rounding (freeFloor*x) 1000000 (by decide)).1
  push_cast at q
  unfold micro
  linarith only [q]

def paid (r z u : ℕ) : ℝ :=
  let a := min 1000000 (u-1000000)
  (prim r (min 1000000 u):ℝ) + ((freeFloor*a/1000000:ℕ):ℝ) +
    (Scalar.negative z (1000000-u):ℝ) - (prim r a:ℝ) - 1

theorem paidWin {r z : ℕ} (hr : r ≤ 2000) (hl : 1000 ≤ r)
    (hz : cut (gridA r) 0 = micro z) (u : ℕ) :
    paid r z u ≤ plainWin (gridA r) (micro u) := by
  unfold paid plainWin
  dsimp only
  rcases le_total u 1000000 with h|h
  · have a : (1000:ℝ) ≤ r := by exact_mod_cast hl
    have p : 0 ≤ gridA r := by unfold gridA; linarith
    have m : (u:ℝ) ≤ 1000000 := by exact_mod_cast h
    have e : -micro (1000000-u) = micro u-1 := by
      unfold micro
      rw [Nat.cast_sub h]
      push_cast
      ring
    have c := clippedNegative p z (1000000-u) hz
    rw [e] at c
    rw [min_eq_right h,Nat.sub_eq_zero_of_le h,Nat.min_zero,
      min_eq_right (by unfold micro; linarith : micro u ≤ 2)]
    have q := gridAdd hr (max (-41/100) (micro u-1)) 0 (micro u)
    simp only [Nat.mul_zero,Nat.zero_div,Nat.cast_zero]
    linarith only [c,q,(gridRound hr h).1,show 0 ≤ (prim r 0:ℝ) by positivity]
  · let x := min 1000000 (u-1000000)
    have m : (1000000:ℝ) ≤ u := by exact_mod_cast h
    have e : micro x = min 2 (micro u)-1 := by
      unfold x micro
      rw [Nat.cast_min,Nat.cast_sub h]
      push_cast
      rcases le_total (u:ℝ) 2000000 with b|b
      · rw [min_eq_right (by linarith : (u:ℝ)-1000000 ≤ 1000000),
          min_eq_right (by linarith : (u:ℝ)/1000000 ≤ 2)]
        ring
      · rw [min_eq_left (by linarith : 1000000 ≤ (u:ℝ)-1000000),
          min_eq_left (by linarith : 2 ≤ (u:ℝ)/1000000)]
        ring
    have b : 1 ≤ min 2 (micro u) := le_min (by norm_num) (by unfold micro; linarith)
    have g := freeBand (gridA r) le_rfl b
    have f := freeRounded x
    rw [e] at f
    have c := (gridRound hr (show x ≤ 1000000 from min_le_left _ _)).2
    rw [e] at c
    have t := (gridRound hr (le_refl 1000000)).1
    rw [show micro 1000000 = 1 by norm_num [micro]] at t
    have neg : Scalar.negative z (1000000-u) = 0 := by simp [Scalar.negative,Nat.sub_eq_zero_of_le h]
    rw [min_eq_left h,neg,Nat.cast_zero,
      max_eq_right (by linarith : -41/100 ≤ min 2 (micro u)-1)]
    have j := gridAdd hr 0 (min 2 (micro u)-1) (min 2 (micro u))
    have i := gridAdd hr 0 1 (min 2 (micro u))
    unfold x at f c
    linarith only [g,f,c,t,j,i]

#print axioms paidWin
end
end Signed.Flow

namespace Signed.Flow
open MeasureTheory AllLengths RimInput Set Step Major Profiles
noncomputable section
set_option maxHeartbeats 2200000

def gridV (i : ℕ) := (i:ℝ)/100-1
def gridW (k : ℕ) := (k:ℝ)/1000

theorem netPaid {i k : ℕ} (hi : i ≤ 200) (hk : k ≤ 1000) :
    let u := cutPlus i k - 2000000
    let z := 610000 - 100*param k
    4*net i k = 2*paid (param k) z u - (exchange u:ℝ) := by
  have ne : i ≠ 201 := by omega
  unfold net entry payment paid
  have price : (i ≠ 201 ∧ k ≤ 1000 ∧ 997500 ≤ cutPlus i k-2000000 ∧
      cutPlus i k-2000000 ≤ 1002500) ↔
      997500 ≤ cutPlus i k-2000000 ∧ cutPlus i k-2000000 ≤ 1002500 :=
    ⟨fun q => q.2.2,fun q => ⟨ne,hk,q⟩⟩
  simp only [ite_eq_right (by omega : ¬1000 < k),ite_eq_right ne,price,
    Nat.cast_add,Nat.cast_mul,Nat.cast_ofNat,Nat.cast_one]
  split <;> push_cast <;> ring

theorem knotProxy {i k : ℕ} (hi : i ≤ 200) (hk : k ≤ 1000) :
    net i k ≤ proxy (gridW k) (cut (gridV i) (gridW k)) := by
  have e : gridW k = gridA (param k) := by
    simp only [gridW,gridA,param,ite_eq_left hk]
    push_cast
    ring
  have hr : param k ≤ 2000 := by rw [param,ite_eq_left hk]; omega
  have hl : 1000 ≤ param k := by rw [param,ite_eq_left hk]; omega
  have hz : cut (gridA (param k)) 0 = micro (610000-100*param k) := by
    rw [← e]
    unfold micro gridW cut
    rw [Nat.cast_sub (by omega : 100*param k ≤ 610000),param,ite_eq_left hk]
    push_cast
    ring
  have w : cut (gridV i) (gridW k) = micro (cutPlus i k - 2000000) := by
    unfold cutPlus gridV gridW cut micro
    rw [ite_eq_right (by omega : i ≠ 201)]
    rw [Nat.cast_sub (by omega : 2000000 ≤ 1110000+1500*param k-1000*i),
      Nat.cast_sub (by omega : 1000*i ≤ 1110000+1500*param k),param,ite_eq_left hk]
    push_cast
    ring
  rw [w,e]
  have g := paidWin hr hl hz (cutPlus i k - 2000000)
  have p := priceWin (gridA (param k)) (cutPlus i k - 2000000)
  have j := netPaid hi hk
  dsimp only at j
  linarith only [g,p,j]

#print axioms knotProxy
end
end Signed.Flow
