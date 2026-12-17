import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/- Graph inequalities in resistance_real.tex. The weights need not be
   uniform, and repeated edges or loops are allowed. -/
namespace Resistance

variable {V E J : Type*}

theorem clip (x y z : ℝ) :
    (max x z - max y z)^2 + (min x z - min y z)^2 ≤ (x-y)^2 := by
  rcases le_total x z with hx|hx <;> rcases le_total y z with hy|hy
  · rw [max_eq_right hx, max_eq_right hy, min_eq_left hx, min_eq_left hy]
    linarith
  · rw [max_eq_right hx,max_eq_left hy,min_eq_left hx,min_eq_right hy]
    nlinarith [mul_nonneg (sub_nonneg.mpr hx) (sub_nonneg.mpr hy)]
  · rw [max_eq_left hx,max_eq_right hy,min_eq_right hx,min_eq_left hy]
    nlinarith [mul_nonneg (sub_nonneg.mpr hx) (sub_nonneg.mpr hy)]
  · rw [max_eq_left hx,max_eq_left hy,min_eq_right hx,min_eq_right hy]
    linarith

def energy (I : Finset E) (s t : E → V) (w : E → ℝ) (c : V → ℝ) : ℝ :=
  ∑ i ∈ I, w i * (c (s i) - c (t i))^2

def Bound (I : Finset E) (s t : E → V) (w : E → ℝ)
    (a b : V) (R : ℝ) : Prop :=
  ∀ c : V → ℝ, (c a-c b)^2 ≤ R * energy I s t w c

variable {I : Finset E} {s t : E → V} {w : E → ℝ}
variable {a b u : V} {R S : ℝ}

theorem energy_nonneg (hw : ∀ i ∈ I, 0 ≤ w i) (c : V → ℝ) :
    0 ≤ energy I s t w c := by
  exact Finset.sum_nonneg (fun i hi => mul_nonneg (hw i hi) (sq_nonneg _))

theorem split (hw : ∀ i ∈ I, 0 ≤ w i) (c : V → ℝ) (z : ℝ) :
    energy I s t w (fun v => max (c v) z) +
      energy I s t w (fun v => min (c v) z) ≤ energy I s t w c := by
  unfold energy
  rw [← Finset.sum_add_distrib]
  refine Finset.sum_le_sum ?_
  intro i hi
  rw [← mul_add]
  exact mul_le_mul_of_nonneg_left (clip _ _ _) (hw i hi)

theorem cauchy (x y r s a b : ℝ) (hr : 0 ≤ r) (hs : 0 ≤ s)
    (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hx : x^2 ≤ r*a) (hy : y^2 ≤ s*b) :
    (x+y)^2 ≤ (r+s)*(a+b) := by
  have hxy := mul_le_mul hx hy (sq_nonneg y) (mul_nonneg hr ha)
  have hsq : (2*x*y)^2 ≤ (r*b+s*a)^2 := by
    nlinarith [sq_nonneg (r*b-s*a)]
  have hcross : 2*x*y ≤ r*b+s*a := by
    by_contra! h
    have hpos : 0 ≤ r*b+s*a := by positivity
    nlinarith
  linarith

theorem forward (hw : ∀ i ∈ I, 0 ≤ w i) (hr : 0 ≤ R) (hs : 0 ≤ S)
    (h1 : Bound I s t w a u R) (h2 : Bound I s t w u b S)
    (c : V → ℝ) (hab : c b ≤ c a) :
    (c a - c b)^2 ≤ (R+S) * energy I s t w c := by
  let f := fun v => max (c v) (c u)
  let g := fun v => min (c v) (c u)
  have hf : 0 ≤ energy I s t w f := energy_nonneg hw _
  have hg : 0 ≤ energy I s t w g := energy_nonneg hw _
  have h := cauchy _ _ R S _ _ hr hs hf hg (h1 f) (h2 g)
  have hle : c a - c b ≤ (f a - f u) + (g u - g b) := by
    simp only [f,g,max_self,min_self]
    linarith [le_max_left (c a) (c u), min_le_left (c b) (c u)]
  calc
    _ ≤ ((f a - f u) + (g u - g b))^2 := by
      nlinarith [sub_nonneg.mpr hab]
    _ ≤ _ := h.trans (mul_le_mul_of_nonneg_left (split hw c _) (add_nonneg hr hs))

theorem reverse_bound (h : Bound I s t w a b R) : Bound I s t w b a R := by
  intro c
  rw [sub_sq_comm]
  exact h c

theorem triangle (hw : ∀ i ∈ I, 0 ≤ w i) (hr : 0 ≤ R) (hs : 0 ≤ S)
    (h1 : Bound I s t w a u R) (h2 : Bound I s t w u b S) :
    Bound I s t w a b (R+S) := by
  intro c
  rcases le_total (c b) (c a) with hab|hab
  · exact forward hw hr hs h1 h2 c hab
  rw [sub_sq_comm, add_comm R S]
  exact forward hw hs hr (reverse_bound h2) (reverse_bound h1) c hab

theorem weighted_trace (B : Finset J) (Z : E → J → ℝ)
    (r : E → ℝ) (hrow : ∀ i ∈ I, w i * r i = ∑ j ∈ B, (Z i j)^2)
    (hcol : ∀ j ∈ B, ∑ i ∈ I, (Z i j)^2 = 1) :
    ∑ i ∈ I, w i * r i = (B.card : ℝ) := by
  rw [Finset.sum_congr rfl hrow, Finset.sum_comm, Finset.sum_congr rfl hcol]
  simp

#print axioms clip
#print axioms energy_nonneg
#print axioms split
#print axioms cauchy
#print axioms forward
#print axioms reverse_bound
#print axioms triangle
#print axioms weighted_trace
end Resistance
