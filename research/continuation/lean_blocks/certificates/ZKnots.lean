import LowComplete
namespace Signed.Flow
open MeasureTheory AllLengths RimInput Set Step Profiles Error
noncomputable section
set_option maxHeartbeats 2500000
set_option maxRecDepth 18000

def zWin (a w : ℝ) := bandValue a (max 0 (w-1)) w/2

def zPaid (r u : ℕ) : ℝ :=
  let x := min 1000000 (u-1000000)
  (prim r (min 1000000 u):ℝ)+((freeFloor*x/1000000:ℕ):ℝ)-(prim r x:ℝ)-1

theorem zPrice {r u : ℕ} (hr : r ≤ 2000) (hu : u ≤ 2000000) :
    zPaid r u ≤ 2 * zWin (gridA r) (micro u) := by
  unfold zPaid zWin
  dsimp only
  rcases le_total u 1000000 with h|h
  · have m : (u:ℝ) ≤ 1000000 := by exact_mod_cast h
    rw [min_eq_right h,Nat.sub_eq_zero_of_le h,Nat.min_zero,
      max_eq_left (by unfold micro; linarith : micro u-1 ≤ 0)]
    simp only [Nat.mul_zero,Nat.zero_div,Nat.cast_zero]
    linarith only [(gridRound hr h).1,show 0 ≤ (prim r 0:ℝ) by positivity]
  · have m : (1000000:ℝ) ≤ u := by exact_mod_cast h
    have t : u-1000000 ≤ 1000000 := by omega
    have e : micro (u-1000000) = micro u - 1 := by
      unfold micro
      rw [Nat.cast_sub h]
      push_cast
      ring
    have b : 1 ≤ micro u := by unfold micro; linarith
    have g := freeBand (gridA r) le_rfl b
    have f := freeRounded (u-1000000)
    rw [e] at f
    have c := (gridRound hr t).2
    rw [e] at c
    have l := (gridRound hr (le_refl 1000000)).1
    rw [show micro 1000000 = 1 by norm_num [micro]] at l
    rw [min_eq_left h,min_eq_right t,max_eq_right (sub_nonneg.mpr b)]
    linarith only [g,f,c,l,gridAdd hr 0 (micro u-1) (micro u),gridAdd hr 0 1 (micro u)]

theorem zNet {k : ℕ} (hk : k ≤ 1000) :
    2*net 201 k = zPaid (param k) (cutPlus 201 k - 2000000) := by
  unfold net payment entry zPaid
  simp only [ite_eq_right (by omega : ¬1000 < k),
    ite_eq_right (show ¬(201 ≠ (201:ℕ) ∧ k ≤ 1000 ∧ 997500 ≤ cutPlus 201 k - 2000000 ∧
      cutPlus 201 k - 2000000 ≤ 1002500) by simp)]
  push_cast
  ring

theorem zKnot {k : ℕ} (hk : k ≤ 1000) :
    mu*(Scalar.Z k:ℝ)+742 ≤ zWin (gridW k) (V (gridW k)) := by
  have p := atKnot (Profiles.knots 201 k (by decide) (by omega))
  have eq : goal 201 k = mu*(Scalar.Z k:ℝ) := by simp [goal,targetValue]
  have ep : payment 201 k = 0 := by simp [payment]
  rw [eq,ep,add_zero] at p
  have a : gridW k = gridA (param k) := by
    simp only [gridW,gridA,param,ite_eq_left hk]
    push_cast
    ring
  have r : param k ≤ 2000 := by rw [param,ite_eq_left hk]; omega
  have c : cutPlus 201 k = 2564000+1414*k := by
    simp [cutPlus,param,hk]
    omega
  have u : cutPlus 201 k-2000000 ≤ 2000000 := by omega
  have e : V (gridW k) = micro (cutPlus 201 k-2000000) := by
    unfold V gridW micro
    rw [c,Nat.cast_sub (by omega : 2000000 ≤ 2564000+1414*k)]
    push_cast
    ring
  rw [e,a]
  linarith only [p,zNet hk,zPrice r u]

#print axioms zKnot
end
end Signed.Flow
