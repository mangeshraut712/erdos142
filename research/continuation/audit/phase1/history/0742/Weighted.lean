import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

/- Algebra in the weighted affine test.
   t is the deficit, M is the common bound for the two raw self norms.
   g=1+t-M>0 and h is the reciprocal of the best test value. -/

namespace AffineGramAudit

def form (a b c x u : ℝ) : ℝ := a*x^2 + 2*b*x*u + c*u^2

theorem form_nonneg (a b c x u : ℝ) (ha : 0 < a) (he : a*c = b^2) :
    0 ≤ form a b c x u := by
  have h : a * form a b c x u = (a*x+b*u)^2 := by
    unfold form
    calc
      _ = (a*x+b*u)^2 + (a*c-b^2)*u^2 := by ring
      _ = _ := by rw [he]; ring
  apply nonneg_of_mul_nonneg_right _ ha
  rw [h]
  exact sq_nonneg _

theorem weighted_coordinate (x u y v t M g h : ℝ)
    (hg : g = 1 + t - M) (hh : 4*t*h^2 = 4*t-g^2) (hp : 0 < h) (hu : h < 1) :
    g*(x*u+y*v) ≤
    ((x+u)^2+(M-1)*u^2) + ((y+v)^2+(M-1)*v^2) -
         2*h*((x+u)*(y+v)-t*(u*v)) := by
  have he (z : ℝ) (hz : 4*t*z^2 = 4*t-g^2) :
      (1+z)*(M+z*(1-t))=(1-g/2+z)^2 := by
    rw [show M = 1+t-g by linarith only [hg]]
    linarith only [hz]
  have ha := form_nonneg (1+h) (1-g/2+h) (M+h*(1-t)) (x-y) (u-v)
    (by linarith only [hp]) (he h hh)
  have hb := form_nonneg (1+ -h) (1-g/2+ -h) (M+ -h*(1-t)) (x+y) (u+v)
    (by linarith only [hu]) (he (-h) (by rw [neg_sq]; exact hh))
  unfold form at ha hb
  linarith only [ha,hb]

theorem weighted_sharp_bound {ι : Type*} (I : Finset ι)
    (x u y v : ι → ℝ) {t M g h : ℝ}
    (hg : g = 1 + t - M) (hg0 : 0 ≤ g)
    (hh : 4*t*h^2 = 4*t-g^2) (hp : 0 < h) (hl : h < 1)
    (hx : ∑ i ∈ I, ((x i + u i)^2+(M-1)*(u i)^2) ≤ 1)
    (hy : ∑ i ∈ I, ((y i + v i)^2+(M-1)*(v i)^2) ≤ 1)
    (hu : 0 ≤ ∑ i ∈ I, x i * u i) (hv : 0 ≤ ∑ i ∈ I, y i * v i) :
    (∑ i ∈ I, (x i+u i)*(y i+v i)) - t * (∑ i ∈ I, u i*v i) ≤ 1/h := by
  have he := Finset.sum_le_sum (s := I)
    (fun i _ => weighted_coordinate (x i) (u i) (y i) (v i) t M g h hg hh hp hl)
  simp only [Finset.sum_sub_distrib, Finset.sum_add_distrib, ← Finset.mul_sum] at he hx hy
  rw [le_div_iff₀ hp]
  linarith only [he, hx, hy, mul_nonneg hg0 (add_nonneg hu hv)]

theorem optimizing_square (M t g b : ℝ) (hg : g = 1 + t - M) :
    ((1-M*b)-(1-t)*b)^2+4*(1-M*b)*b =
      1+2*g*b-(4*t-g^2)*b^2 := by
  rw [hg]; ring

theorem optimizing_value (t g : ℝ) (hp : 0 < 4*t-g^2) :
    1+2*g*(g/(4*t-g^2))-(4*t-g^2)*(g/(4*t-g^2))^2 = 4*t/(4*t-g^2) := by
  have hn := ne_of_gt hp
  field_simp
  ring

#print axioms form_nonneg
#print axioms weighted_coordinate
#print axioms weighted_sharp_bound
#print axioms optimizing_square
#print axioms optimizing_value

end AffineGramAudit
