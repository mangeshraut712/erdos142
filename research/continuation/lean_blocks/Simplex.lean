import GateIntegral
namespace Signed.Simplex
open MeasureTheory GateCost
noncomputable section
set_option maxHeartbeats 3500000
set_option maxRecDepth 4000

theorem quartic (a b c d e : ℝ) :
    (∫ x in (0:ℝ)..1, poly a b c d x + e*x^4) = a+b/2+c/3+d/4+e/5 := by
  have h : Continuous (poly a b c d) := by unfold poly; fun_prop
  have g : Continuous (fun x : ℝ => e*x^4) := continuous_const.mul (continuous_id.pow 4)
  rw [intervalIntegral.integral_add (h.intervalIntegrable 0 1) (g.intervalIntegrable 0 1),
    integralPoly,intervalIntegral.integral_const_mul,integral_pow]
  unfold anti
  norm_num
  ring

def cubic (a b c d e f g h i j x y : ℝ) :=
  a+b*x+c*y+d*x^2+e*x*y+f*y^2+g*x^3+h*x^2*y+i*x*y^2+j*y^3

def avg (f : ℝ → ℝ → ℝ) :=
  2 * ∫ x in (0:ℝ)..1, ∫ y in (0:ℝ)..(1-x), f x y

theorem cubature (a b c d e f g h i j : ℝ) :
    avg (cubic a b c d e f g h i j) =
      a + (b+c)/3 + (d+f)/6 + e/12 + (g+j)/10 + (h+i)/30 := by
  let A := a+c/2+f/3+j/4
  let B := b-a+(e-2*c)/2+(i-3*f)/3-j
  let C := d-b+(h-2*e+c)/2+f-i+3*j/2
  let D := g-d+(e-2*h)/2+i-f/3-j
  let E := -g+h/2-i/3+j/4
  have hv (x : ℝ) : (∫ y in (0:ℝ)..(1-x), cubic a b c d e f g h i j x y) =
      poly A B C D x + E*x^4 := by
    have id : cubic a b c d e f g h i j x =
        poly (a+b*x+d*x^2+g*x^3) (c+e*x+h*x^2) (f+i*x) j := by
      funext y; unfold cubic poly; ring
    rw [id,integralPoly]
    unfold A B C D E poly anti
    ring
  unfold avg
  simp_rw [hv]
  rw [quartic]
  unfold A B C D E
  ring

structure Triple where
  a : ℝ
  b : ℝ
  c : ℝ

def Triple.sum (p : Triple) := p.a+p.b+p.c
def dot (p q : Triple) := p.a*q.a+p.b*q.b+p.c*q.c
def aff (p : Triple) (x y : ℝ) := (1-x-y)*p.a + x*p.b + y*p.c
def moment3 (p q r : Triple) :=
  (p.sum*q.sum*r.sum + dot p q*r.sum + dot q r*p.sum + dot p r*q.sum +
    2*(p.a*q.a*r.a+p.b*q.b*r.b+p.c*q.c*r.c))/60

theorem triple (p q r : Triple) :
    avg (fun x y => aff p x y * aff q x y * aff r x y) = moment3 p q r := by
  let a := p.a
  let b := p.b-p.a
  let c := p.c-p.a
  let d := q.a
  let e := q.b-q.a
  let f := q.c-q.a
  let g := r.a
  let h := r.b-r.a
  let i := r.c-r.a
  have eq : (fun x y => aff p x y * aff q x y * aff r x y) =
      cubic (a*d*g) (b*d*g+a*e*g+a*d*h) (c*d*g+a*f*g+a*d*i)
      (b*e*g+b*d*h+a*e*h) (b*f*g+c*e*g+b*d*i+c*d*h+a*e*i+a*f*h)
      (c*f*g+c*d*i+a*f*i) (b*e*h) (b*e*i+b*f*h+c*e*h)
      (c*f*h+c*e*i+b*f*i) (c*f*i) := by
    funext x y
    unfold aff cubic a b c d e f g h i
    ring
  rw [eq,cubature]
  unfold a b c d e f g h i moment3 dot Triple.sum
  ring

theorem double (p q : Triple) :
    avg (fun x y => aff p x y * aff q x y) = (p.sum*q.sum + dot p q)/12 := by
  have e : aff ⟨1,1,1⟩ = fun _ _ => 1 := by funext; simp only [aff]; ring
  have t := triple p q ⟨1,1,1⟩
  simp only [e,mul_one] at t
  rw [t]
  simp only [moment3,dot,Triple.sum]
  ring

theorem single (p : Triple) : avg (aff p) = p.sum/3 := by
  have e : aff ⟨1,1,1⟩ = fun _ _ => 1 := by funext; simp only [aff]; ring
  have t := double p ⟨1,1,1⟩
  simp only [e,mul_one] at t
  rw [t]
  simp only [dot,Triple.sum]
  ring

#print axioms single
#print axioms double
#print axioms triple
end
end Signed.Simplex
