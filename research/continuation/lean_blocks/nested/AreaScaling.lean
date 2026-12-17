import MomentBridge
import Primitive
namespace Signed.Step
open Scalar MeasureTheory
noncomputable section
set_option maxHeartbeats 2200000

theorem areaMono (b : ℕ → ℕ) : Monotone (area b) := by
  intro x y h
  have p : 0 ≤ ∫ t in x..y, smallMass b t := by
    refine intervalIntegral.integral_nonneg h fun t _ => ?_
    exact Finset.sum_nonneg fun i _ =>
      mul_nonneg (by positivity) (sub_nonneg.mpr (clipMono _ _))
  have q : 0 ≤ ∫ t in x..y, tailMass t := by
    refine intervalIntegral.integral_nonneg h fun t _ => ?_
    have : 0 ≤ excess t := le_max_left _ _
    unfold tailMass
    positivity
  rw [smallInt] at p
  rw [largeInt] at q
  unfold area
  linarith only [p,q]

def micro (y : ℕ) := (y:ℝ)/1000000

theorem posMicro (y i : ℕ) : pos (micro y - micro i) = micro (y-i) := by
  unfold pos micro
  rcases le_total y i with h|h
  · have a := (Nat.cast_le (α:=ℝ)).mpr h
    rw [Nat.sub_eq_zero_of_le h,max_eq_left (by linarith : (y:ℝ)/1000000-i/1000000 ≤ 0)]
    simp
  · have a := (Nat.cast_le (α:=ℝ)).mpr h
    rw [Nat.cast_sub h,max_eq_right (by linarith : (0:ℝ) ≤ (y:ℝ)/1000000-i/1000000)]
    ring

theorem edgeMicro (i : ℕ) : edge i = micro (i*500) := by
  unfold edge micro
  push_cast
  ring

theorem signedMom : Moments 500 886 1000000 Gval Gmass Gmom :=
  ⟨gMoments.1,gMoments.2.1,gMoments.2.2.2⟩

theorem squareScale (y : ℕ) :
    squareSum Gval (micro y) = (regionG y:ℝ)/10^12 := by
  unfold regionG squareSum
  rw [momentEval signedMom (by decide),Finset.sum_div]
  refine Finset.sum_congr rfl fun i _ => ?_
  unfold square tilt
  rw [edgeMicro,edgeMicro,posMicro,posMicro]
  unfold micro
  ring

theorem tailScale (y : ℕ) : tailArea (micro y) = (full y:ℝ)/(2*10^13) := by
  have e : excess (micro y) = micro (y-443000) := by
    rw [← posMicro]
    unfold excess pos
    rw [show micro 443000 = 443/1000 by norm_num [micro]]
  unfold tailArea full
  rw [e]
  unfold micro
  push_cast
  ring

theorem areaScale (y : ℕ) :
    area Gval (micro y) = (regionG y:ℝ)/(2*10^12) + (full y:ℝ)/(2*10^13) := by
  unfold area
  rw [squareScale,tailScale]
  ring

theorem fullMono : Monotone full := by
  intro x y h
  unfold full
  dsimp only
  gcongr

theorem rounded (z s : ℕ) :
    (negative z s:ℝ) ≤ 1000/(3*(563/1000)) *
      (area Gval (micro z) - area Gval (micro z - 3*micro s/2)) := by
  let t := z-3*s/2
  have a : micro z - 3*micro s/2 ≤ micro t := by
    have e : 2*z ≤ 2*t+3*s := by unfold t; omega
    have q := (Nat.cast_le (α:=ℝ)).mpr e
    push_cast at q
    unfold micro
    linarith only [q]
  refine le_trans (b:=1000/(3*(563/1000)) * (area Gval (micro z) - area Gval (micro t))) ?_
    (mul_le_mul_of_nonneg_left (sub_le_sub_left (areaMono Gval a) _) (by norm_num))
  have tz : t ≤ z := Nat.sub_le _ _
  have q : regionG t ≤ regionG z := momentMono signedMom (by decide) tz
  have f := (Piece.rounding (full z-full t) 33780000000 (by decide)).1
  have g := (Piece.rounding (regionG z-regionG t) 3378000000 (by decide)).1
  rw [Nat.cast_sub (fullMono tz)] at f
  rw [Nat.cast_sub q] at g
  rw [areaScale,areaScale]
  unfold negative
  dsimp only
  rw [Nat.cast_add]
  refine (add_le_add f g).trans (le_of_eq ?_)
  push_cast
  ring

#print axioms rounded
end
end Signed.Step
