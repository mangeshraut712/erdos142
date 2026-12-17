import Primitive
import Range
namespace Signed
open Piece
noncomputable section
set_option maxHeartbeats 1600000

theorem Scalar.prefixProof : Prefix Scalar.Z Scalar.pref := by
  refine ⟨Scalar.primitiveZero,?_⟩
  intro i hi
  have h := Scalar.everyRow i hi
  simp only [Scalar.rowCheck,Bool.and_eq_true,decide_eq_true_eq] at h
  exact h.1.1

def zIntegral := Piece.integral (fun k => (Scalar.Z k:ℝ))

theorem scalarEval (x : ℕ) (hx : x ≤ 3000000) :
    (Scalar.primitive x:ℝ) ≤ zIntegral x ∧ zIntegral x < Scalar.primitive x + 1 := by
  have h := Piece.eval Scalar.prefixProof 1 x (by decide) hx
  simp only [Nat.mul_one,Nat.cast_one,div_one] at h
  have e : Piece.numer Scalar.Z Scalar.pref x / 2000000000 = Scalar.primitive x := by
    unfold Scalar.primitive Piece.numer
    dsimp only
    rw [Nat.mul_comm 1000000]
    rfl
  rw [e] at h
  exact h

namespace Profiles
theorem rowPrefix {i : ℕ} (hi : i < 201) (h : pass i = true) :
    Prefix (data i) (pref i) := by
  have ne : i ≠ 201 := by omega
  simp only [pass,ite_eq_right ne,Bool.and_eq_true,decide_eq_true_eq] at h
  refine ⟨h.1,?_⟩
  intro k hk
  have t := List.all_eq_true.mp h.2 k (List.mem_range.mpr (by omega))
  simp only [accepts,valid,ite_eq_right ne,ite_eq_left hk,Bool.and_eq_true,
    decide_eq_true_eq] at t
  exact t.2.1.2.1

theorem combine {a b p q : ℕ → ℕ} (x y : ℕ) (hp : Prefix a p) (hq : Prefix b q) :
    Prefix (fun k => x*a k+y*b k) (fun k => x*p k+y*q k) := by
  constructor
  · simp [hp.1,hq.1]
  · intro i hi
    dsimp only
    rw [hp.2 i hi,hq.2 i hi]
    split <;> ring

theorem mixPrefix (rows : Rows 0 202) (r : ℕ) (hr : r ≤ 2000) :
    Prefix (mix data r) (mix pref r) := by
  have p (i : ℕ) (hi : i < 201) := rowPrefix hi (rows i (Nat.zero_le _) (by omega))
  exact combine (10-r%10) (r%10) (p (r/10) (by omega)) (p (min 200 (r/10+1)) (by omega))

def xIntegral (r : ℕ) := Piece.integral (fun k => (mix data r k:ℝ)/10)

theorem tableEval (rows : Rows 0 202) (r x : ℕ) (hr : r ≤ 2000) (hx : x ≤ 3000000) :
    (prim r x:ℝ) ≤ xIntegral r x ∧ xIntegral r x < prim r x + 1 := by
  have h := Piece.eval (mixPrefix rows r hr) 10 x (by decide) hx
  exact h

#print axioms scalarEval
#print axioms tableEval
end Profiles
end
end Signed
