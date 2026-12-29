import Std
namespace Trace
-- All variables represent rationals. E is the ordinary edge slope at x₀.
-- u,w denote the scores above the comparison level z at x,y.
-- R = t x₀ e_p on the segment. The cost variable in Tail is the sum
-- of R times reciprocal-price width.
theorem segment (E e x y u w R : Rat)
    (Epos : 0 ≤ E) (step : x ≤ y) (next : w = u-(y-x)*e)
    (lower : 0 ≤ w) (upper : w ≤ u) (slope : e ≤ E)
    (row : u+x*e ≤ R) :
    E*(x*u-y*w) + u*u - w*w ≤ E*((y-x)*R) := by
  have hw : 0 ≤ (y-x)*(u+w) := Rat.mul_nonneg (by grind) (by grind)
  have k := Rat.mul_le_mul_of_nonneg_left slope hw
  have j := Rat.mul_le_mul_of_nonneg_left row
              (Rat.mul_nonneg Epos (show 0 ≤ y-x by grind))
  rw [next] at k ⊢
  grind only

-- A finite chain of genuine affine segments on the late part of the
-- reciprocal-price interval, starting at (x,u) and ending at score z.
inductive Tail (E : Rat) : Rat → Rat → Rat → Prop where
  | stop (x : Rat) : Tail E x 0 0
  | add {x y u w e R cost : Rat}
      (step : x ≤ y) (next : w = u-(y-x)*e)
      (lower : 0 ≤ w) (upper : w ≤ u) (slope : e ≤ E)
      (row : u+x*e ≤ R) (more : Tail E y w cost) :
      Tail E x u ((y-x)*R+cost)

theorem telescope {E x u cost : Rat} (pos : 0 ≤ E)
    (chain : Tail E x u cost) :
    E*x*u + u*u ≤ E*cost := by
  induction chain with
  | stop => grind
  | add step next lower upper slope row more ih =>
    have a := segment _ _ _ _ _ _ _ pos step next lower upper slope row
    grind only

-- Both optimizers are admissible at both reciprocal prices.
theorem monotoneSize (x y i j e f : Rat) (hx : 0 ≤ x)
    (prices : x < y) (atx : j-x*f ≤ i-x*e) (aty : i-y*e ≤ j-y*f) :
    j ≤ i := by
  have a : (y-x)*f ≤ (y-x)*e := by grind only
  have b := Rat.le_of_mul_le_mul_left a (by grind : 0 < y-x)
  have d := Rat.mul_le_mul_of_nonneg_left b hx
  grind

-- c is the gap. d is x₀ E, q is h/x₀. The two nonnegative charges
-- P and L are t times the integrals of e_p before and after x₀.
theorem tailCharge {E x c t L : Rat} (he : 0 ≤ E)
    (chain : Tail E x c (x*(t*L))) :
    (x*E)*c+c*c ≤ (x*E)*(t*L) := by
  have := telescope he chain
  grind only

theorem traceBound (d c q P L t : Rat) (pos : 0 < d)
    (q0 : 0 ≤ q) (q1 : q ≤ 1)
    (pre : (1-q)*(c+d) ≤ t*P)
    (post : d*c+c*c ≤ d*(t*L)) :
    (4-3*q)*c ≤ t*(P+L) := by
  have z : 0 ≤ (d-c)*(d-c) := by
    by_cases h : c ≤ d
    · exact Rat.mul_nonneg (by grind) (by grind)
    · have := Rat.mul_nonneg (show 0 ≤ c-d by grind) (show 0 ≤ c-d by grind)
      grind only
  have a := Rat.mul_nonneg (show 0 ≤ 1-q by grind) z
  have b : 0 ≤ q*(c*c) := by
    apply Rat.mul_nonneg q0
    by_cases h : 0 ≤ c
    · exact Rat.mul_nonneg h h
    · have := Rat.mul_nonneg (show 0 ≤ -c by grind) (show 0 ≤ -c by grind)
      grind only
  have j := Rat.mul_le_mul_of_nonneg_left pre (Rat.le_of_lt pos)
  apply Rat.le_of_mul_le_mul_left _ pos
  grind only

theorem endpointOne (d c q P L t B : Rat) (pos : 0 < d)
    (pre : (1-q)*(c+d) ≤ t*P)
    (post : d*c+c*c ≤ d*(t*L))
    (adj : q*(c+d) ≤ t*B) :
    4*c ≤ t*(P+L+B) := by
  have bound := traceBound d c 0 (P+B) L t pos (by decide) (by decide)
                 (by grind only) post
  grind only

theorem endpointTwo (c q P L t B D : Rat) (hc : 0 ≤ c)
    (trace : (4-3*q)*c ≤ t*(P+L))
    (adj : q*(c+D) ≤ t*B) (hd : 0 ≤ c+D) :
    4*c*(c+D) ≤ t*((P+L)*(c+D)+3*c*B) := by
  have a := Rat.mul_le_mul_of_nonneg_right trace hd
  have b := Rat.mul_le_mul_of_nonneg_left adj hc
  grind only
end Trace
#print axioms Trace.segment
#print axioms Trace.telescope
#print axioms Trace.monotoneSize
#print axioms Trace.tailCharge
#print axioms Trace.traceBound
#print axioms Trace.endpointOne
#print axioms Trace.endpointTwo
