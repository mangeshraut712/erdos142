import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith

/- Local scalar implications for folding_rate.tex.
   No claim of formalizing measurable selections, regularity or limits. -/
namespace FoldRate

/-- An offending coordinate forces both chords to have length at least
    2s, even when the projected endpoints coincide. -/
theorem bad_pair (x y z s : ℝ) (n : ℤ) (hn : n ≠ 0)
    (hx : s≤x ∧ x≤1-s) (hy : s≤y ∧ y≤1-s) (hz : s≤z ∧ z≤1-s)
    (h : x+z-2*y=n) : 2*s ≤ |x-y| ∧ 2*s ≤ |z-y| := by
  rcases lt_or_gt_of_ne hn with hneg | hpos
  · have h1 : n≤ -1 := by omega
    have h2 : (n:ℝ)≤ -1 := by exact_mod_cast h1
    constructor
    · exact le_trans (by linarith : 2*s ≤ -(x-y)) (neg_le_abs (x-y))
    · exact le_trans (by linarith : 2*s ≤ -(z-y)) (neg_le_abs (z-y))
  · have h1 : 1≤n := by omega
    have h2 : 1≤(n:ℝ) := by exact_mod_cast h1
    constructor
    · exact le_trans (by linarith : 2*s ≤ x-y) (le_abs_self (x-y))
    · exact le_trans (by linarith : 2*s ≤ z-y) (le_abs_self (z-y))

/-- A small step in a projected chart stays on the real branch. -/
theorem interior (x y z s h : ℝ) (i j : ℤ) (hy : s≤y ∧ y≤1-s)
    (hx : 0≤x ∧ x<1) (hz : 0≤z ∧ z<1) (hh : |h|<s)
    (a : x=y-h+i) (b : z=y+h+j) : x+z=2*y := by
  rw [abs_lt] at hh
  have elim : ∀ (k : ℤ), -1<(k:ℝ) → (k:ℝ)<1 → k=0 := by
    intro k hl hr
    have ll : -1<k := by exact_mod_cast hl
    have rr : k<1 := by exact_mod_cast hr
    omega
  have hi := elim i (by linarith) (by linarith)
  have hj := elim j (by linarith) (by linarith)
  subst i
  subst j
  norm_num at a b
  linarith

theorem finite_defect (x y z : ℝ) (i : ℤ) (hx : 0≤x ∧ x<1)
    (hy : 0≤y ∧ y<1) (hz : 0≤z ∧ z<1)
    (h : x+z-2*y=i) : i= -1 ∨ i=0 ∨ i=1 := by
  have a : -2<(i:ℝ) := by linarith
  have b : (i:ℝ)<2 := by linarith
  have aa : -2<i := by exact_mod_cast a
  have bb : i<2 := by exact_mod_cast b
  omega

theorem realize (i : ℤ) (hi : i= -1 ∨ i=0 ∨ i=1) :
    ∃ x y z : ℝ, 0≤x ∧ x<1 ∧ 0≤y ∧ y<1 ∧ 0≤z ∧ z<1 ∧ x+z-2*y=i := by
  rcases hi with rfl | rfl | rfl
  · exact ⟨0,1/2,0,by norm_num⟩
  · exact ⟨0,0,0,by norm_num⟩
  · exact ⟨1/2,0,1/2,by norm_num⟩

theorem interval_cost (p q r a l : ℝ)
    (hp : p≤a+l) (hr : r≤a+l) (hq : a≤q) : p+r-2*q ≤ 2*l := by
  linarith

theorem projection_square (x y z : ℝ) (h : x+z=2*y) :
    x^2/2+z^2/2-2*(y^2/2)=(x-y)^2 := by
  have h1 : z=2*y-x := by linarith
  rw [h1]
  nlinarith

#print axioms bad_pair
#print axioms interior
#print axioms finite_defect
#print axioms realize
#print axioms interval_cost
#print axioms projection_square
end FoldRate
