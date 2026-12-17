import DyadicRank
import Mathlib.Tactic.Linarith
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic

namespace FourFoldRank
set_option maxHeartbeats 2400000
open Fintype

/-- Last two endpoint bits on q=4u. When the top bits consume at least
    491/1000 of the coordinates each, the highest center bit costs at most
    18/1000. After grouping the top and middle bits, the residual
    effective weight is asymmetric. -/
theorem split (a b c d e i j k t n u : ℕ)
    (h1 : 491*n ≤ 1000*a) (h2 : 491*n ≤ 1000*b)
    (hc : t≤c) (hd : t≤d) (ht : a+b+e ≤ n)
    (hw : i+u*c+2*u*a+j+u*d+2*u*b+2*k+2*u*e+n ≤ 4*u*n) :
    1000*e ≤ 18*n ∧
    (10*(4*i+2*u*c+n) ≤ 21*u*n ∨
     10*(4*j+2*u*d+n) ≤ 21*u*n ∨
     1000*(4*k+2*u*t+4*u*e+n) ≤ 1972*u*n) := by
  refine ⟨by omega,?_⟩
  by_cases hx : 10*(4*i+2*u*c+n) ≤ 21*u*n
  · exact Or.inl hx
  by_cases hz : 10*(4*j+2*u*d+n) ≤ 21*u*n
  · exact Or.inr (Or.inl hz)
  right
  right
  nlinarith [Nat.mul_le_mul_left u h1, Nat.mul_le_mul_left u h2,
             Nat.mul_le_mul_left u hc, Nat.mul_le_mul_left u hd]

/-- Sending the privately occurring diagonal variable to one and all
    other variables to zero witnesses a nonzero determinant. -/
theorem specialized {R K I : Type} [CommRing R] [Field K] [Fintype I] [DecidableEq I]
    (f : R →+* K) (A : Matrix I I R)
    (h : ∀ i j, f (A i j) = if i=j then 1 else 0) :
    A.det ≠ 0 := by
  have e : f.mapMatrix A = 1 := by
    ext i j
    simpa [Matrix.one_apply] using h i j
  intro ha
  have h1 := f.map_det A
  rw [ha,map_zero,e,Matrix.det_one] at h1
  exact zero_ne_one h1

/-- A tensor of disjoint invertible slices has the same bound as a
    repeated diagonal.  The rows are changed separately in every block. -/
theorem blocks {K Y I L J B : Type} [Field K] [Fintype Y] [Fintype B]
    [Fintype I] [Fintype J] [Fintype L] [DecidableEq Y] [DecidableEq B]
    (A R : Y → Matrix B B K) (inverse : ∀ y, R y * A y = 1)
    (f : Y × B → I → K) (u : I → Y → Y × B → K)
    (g : L → Y × B → K) (w : L → Y → Y × B → K)
    (v : Y → J → K) (h : J → Y × B → Y × B → K)
    (dec : ∀ (x z : Y × B) (y : Y),
        (if x.1 = z.1 then if x.1 = y then A y x.2 z.2 else 0 else 0) =
        (∑ i, f x i * u i y z) + (∑ l, w l y x * g l z) +
        ∑ j, v y j * h j x z) :
    card Y * card B ≤ card I + card L + card J * card B := by
  let f' (x : Y × B) (i : I) := ∑ b, R x.1 x.2 b * f (x.1,b) i
  let w' (l : L) (y : Y) (x : Y × B) := ∑ b, R x.1 x.2 b * w l y (x.1,b)
  let h' (j : J) (x z : Y × B) := ∑ b, R x.1 x.2 b * h j (x.1,b) z
  apply DyadicRank.slices f' u g w' v h'
  rintro ⟨s,a⟩ ⟨t,k⟩ y
  have work := Finset.sum_congr (s₁ := Finset.univ) (s₂ := Finset.univ)
    (rfl : (Finset.univ : Finset B) = Finset.univ)
    (fun b _ => congrArg (R s a b * ·) (dec (s,b) (t,k) y))
  simp only [mul_add,Finset.mul_sum,Finset.sum_add_distrib] at work
  have first : (∑ b, R s a b *
    (if s = t then if s = y then A y b k else 0 else 0)) =
      if (s,a) = (t,k) then if s = y then (1:K) else 0 else 0 := by
    by_cases hst : s = t
    · subst t
      by_cases hsy : s = y
      · subst y
        simpa [Matrix.mul_apply,Matrix.one_apply] using
          congrArg (fun M : Matrix B B K => M a k) (inverse s)
      · simp [hsy]
    · simp [hst]
  rw [first] at work
  rw [work]
  simp only [f',w',h',Finset.sum_mul,Finset.mul_sum]
  rw [Finset.sum_comm (f := fun b i => R s a b * (f (s,b) i * u i y (t,k))),
    Finset.sum_comm (f := fun b l => R s a b * (w l y (s,b) * g l (t,k))),
    Finset.sum_comm (f := fun b j => R s a b * (v y j * h j (s,b) (t,k)))]
  simp only [mul_assoc]
  congr 1
  apply Finset.sum_congr rfl
  intro j _
  apply Finset.sum_congr rfl
  intro b _
  exact mul_left_comm _ _ _

#print axioms blocks
#print axioms split
#print axioms specialized
end FourFoldRank
