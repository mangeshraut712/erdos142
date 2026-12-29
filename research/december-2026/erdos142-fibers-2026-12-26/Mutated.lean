import Std
namespace Fibers

-- All sites and labels are integers. q divides t, with no gcd hypothesis.
theorem lift (x i q a u r b j : Int)
    (hx : x = i + q*u) (hr : u-x = r+a*b) :
    q*(x+r+a*j)+i-x = (q*a)*(j-b) := by
  grind

theorem unique (x y t b : Int) (ht : 0 < t)
    (h : x-y = t*b) (lo : -t < x-y) (hi : x-y < t) : x=y := by
  by_cases hp : 0 < b
  · have := Int.mul_le_mul_of_nonneg_left (show 1 ≤ b by omega) (by omega : 0 ≤ t)
    grind
  by_cases hn : b < 0
  · have := Int.mul_le_mul_of_nonneg_left (show b ≤ -1 by omega) (by omega : 0 ≤ t)
    grind
  have : b = 0 := by omega
  grind

theorem collision (x z y t i j q u b c : Int)
    (ht : 0 < t) (hi : 0 ≤ i) (hi' : i < t) (hj : 0 ≤ j) (hj' : j < t)
    (hx : y=x+t+i) (hz : y=z+j)
    (hb : q*y+u-x=t*b) (hc : q*y+u-z=t*c) : z=x+t := by
  apply unique z (x+t) t (b-c-1) ht
  · grind
  · omega
  · omega

theorem extra (a q r j : Int) (ha : 0 < a) (hr : r < a)
    (hj : 2*(j+1) ≤ q) : 2*(r+a*j) < q*a := by
  have := Int.mul_le_mul_of_nonneg_left hj (show 0 ≤ a by omega)
  grind

theorem defect (x y z i j k q u t b c d : Int)
    (he : (x+i)+(z+k)=2*(y+j))
    (hx : q*(x+i)+u-x=t*b) (hy : q*(y+j)+u-y=t*c)
    (hz : q*(z+k)+u-z=t*d) :
    i+k-2*j=t*(b+d-2*c) ∧ x+z-2*y= -(i+k-2*j) := by
  have h := congrArg (fun a : Int => q*a) he
  grind

theorem extremes (t i j k b : Int) (ht : 0<t)
    (hi : 0≤i) (hj : 0≤j) (hk : 0≤k)
    (hi' : 2*i<3*t) (hj' : 2*j<3*t) (hk' : 2*k<3*t)
    (he : i+k-2*j=t*b) :
    (b = -2 ∧ j≥t ∧ i<t ∧ k<t) ∨ b = -1 ∨ b = 0 ∨ b = 1 ∨
    (b = 2 ∧ (i≥t ∨ k≥t) ∧ j<t) := by
  by_cases hp : 3 ≤ b
  · have := Int.mul_le_mul_of_nonneg_left hp (show 0 ≤ t by omega)
    grind
  by_cases hn : b ≤ -3
  · have := Int.mul_le_mul_of_nonneg_left hn (show 0 ≤ t by omega)
    grind
  have : b = -2 ∨ b = -1 ∨ b = 0 ∨ b = 1 ∨ b = 2 := by omega
  grind

-- Normalized aggregate score, after summation and division by q.
theorem absorb (s h slack cost : Int)
    (bound : 8*s ≤ 24*h + 24*slack + cost + 4*s) :
    4*s ≤ 24*(h+slack) + cost := by omega
end Fibers

namespace Fibers
theorem labelBounds (a q r j : Int) (ha : 0<a) (hr : 0≤r) (hr' : r<a)
    (hj : 0≤j) (hj' : j<q) : 0≤r+a*j ∧ r+a*j<q*a := by
  have := Int.mul_nonneg (show 0≤a by omega) hj
  have := Int.mul_le_mul_of_nonneg_left (show j+1≤q by omega) (show 0≤a by omega)
  grind

theorem distinctLabels (a r j k : Int) (ha : 0<a)
    (eq : r+a*j=r+a*k) : j=k := by
  exact Int.eq_of_mul_eq_mul_left (by omega : a≠0) (by omega)

-- The only possible source at a given target displacement is its remainder lift.
theorem carry (y h x i q t u b n l r s c : Int) (ht : 0<t)
    (h0 : q*y+u-(y-i)=t*b)
    (hn : q*(y+n*h)+u-x=t*l)
    (hs : (1-q)*h=r+t*s)
    (hc : 0≤i+n*r-t*c) (hc' : i+n*r-t*c<t)
    (hl : 0≤y+n*h-x) (hl' : y+n*h-x<t) :
    x=(y-i)+n*(h-r)+t*c := by
  have eq : y+n*h-x = i+n*r-t*c := by
    apply unique _ _ t (l-b+n*s+c) ht
    · have := congrArg (fun z : Int => n*z) hs
      grind
    · omega
    · omega
  grind

-- Sum one upper bound per row, using a common positive denominator.
def total (f : Nat → Int) : Nat → Int
  | 0 => 0
  | n+1 => total f n + f n

theorem sumScores (n : Nat) (sizes edges : Nat → Int) (price cap : Int)
    (each : ∀ i, i<n → price*sizes i ≤ cap+edges i) :
    price*total sizes n ≤ (n:Int)*cap + total edges n := by
  induction n with
  | zero => simp [total]
  | succ n ih =>
    have := ih (fun i h => each i (by omega))
    have := each n (by omega)
    simp only [total, Int.natCast_succ, Int.add_mul, Int.mul_add, Int.one_mul]
    omega

-- P clears Rv, L clears the supporting slack, both encoded here as integers.
theorem countBound (q P L m h s size edges cost : Int)
    (hq : 0<q) (hp : 0<P)
    (gain : 3*q*(m-h)+q*s ≤ 3*size)
    (score : (24*q*P)*size ≤ q*((24*q*P)*(m+L))+edges)
    (budget : edges ≤ 4*q*q*(cost+P*s)) :
    P*s ≤ 6*P*(h+L)+cost := by
  have G := Int.mul_le_mul_of_nonneg_left gain
    (show 0≤8*q*P from Int.mul_nonneg (by omega) (by omega))
  have H : (4*q*q)*(P*s) ≤ (4*q*q)*(6*P*(h+L)+cost) := by grind
  have pos : 0<4*q*q := Int.mul_pos (by omega) hq
  exact Int.le_of_mul_le_mul_left H pos
end Fibers

namespace Fibers
theorem bad_lift (x i q a u r b j : Int)
    (hx : x = i + q*u) (hr : u-x = r+a*b) :
    q*(x+r+a*j)+i-x = (q*a)*(j+b) := by
  grind

theorem bad_unique (x y t b : Int) (ht : 0 < t)
    (h : x-y = t*b) (lo : -t < x-y) (hi : x-y ≤ t) : x=y := by
  by_cases hp : 0 < b
  · have := Int.mul_le_mul_of_nonneg_left (show 1 ≤ b by omega) (by omega : 0 ≤ t)
    grind
  by_cases hn : b < 0
  · have := Int.mul_le_mul_of_nonneg_left (show b ≤ -1 by omega) (by omega : 0 ≤ t)
    grind
  have : b = 0 := by omega
  grind

theorem bad_collision (x z y t i j q u b c : Int)
    (ht : 0 < t) (hi : 0 ≤ i) (hi' : i < t) (hj : 0 ≤ j) (hj' : j < t)
    (hx : y=x+t+i) (hz : y=z+j)
    (hb : q*y+u-x=t*b) (hc : q*y+u-z=t*c) : z=x := by
  apply unique z (x+t) t (b-c-1) ht
  · grind
  · omega
  · omega

theorem bad_extra (a q r j : Int) (ha : 0 < a) (hr : r < a)
    (hj : 2*j ≤ q) : 2*(r+a*j) < q*a := by
  have := Int.mul_le_mul_of_nonneg_left hj (show 0 ≤ a by omega)
  grind

theorem bad_defect (x y z i j k q u t b c d : Int)
    (he : (x+i)+(z+k)=2*(y+j))
    (hx : q*(x+i)+u-x=t*b) (hy : q*(y+j)+u-y=t*c)
    (hz : q*(z+k)+u-z=t*d) :
    i+k-2*j=t*(b+d-c) ∧ x+z-2*y= -(i+k-2*j) := by
  have h := congrArg (fun a : Int => q*a) he
  grind

theorem bad_extremes (t i j k b : Int) (ht : 0<t)
    (hi : 0≤i) (hj : 0≤j) (hk : 0≤k)
    (hi' : 2*i<4*t) (hj' : 2*j<3*t) (hk' : 2*k<3*t)
    (he : i+k-2*j=t*b) :
    (b = -2 ∧ j≥t ∧ i<t ∧ k<t) ∨ b = -1 ∨ b = 0 ∨ b = 1 ∨
    (b = 2 ∧ (i≥t ∨ k≥t) ∧ j<t) := by
  by_cases hp : 3 ≤ b
  · have := Int.mul_le_mul_of_nonneg_left hp (show 0 ≤ t by omega)
    grind
  by_cases hn : b ≤ -3
  · have := Int.mul_le_mul_of_nonneg_left hn (show 0 ≤ t by omega)
    grind
  have : b = -2 ∨ b = -1 ∨ b = 0 ∨ b = 1 ∨ b = 2 := by omega
  grind

theorem bad_absorb (s h slack cost : Int)
    (bound : 8*s ≤ 24*h + 24*slack + cost + 4*s) :
    5*s ≤ 24*(h+slack) + cost := by omega
end Fibers

theorem bad_labelBounds (a q r j : Int) (ha : 0<a) (hr : 0≤r) (hr' : r<a)
    (hj : 0≤j) (hj' : j≤q) : 0≤r+a*j ∧ r+a*j<q*a := by
  have := Int.mul_nonneg (show 0≤a by omega) hj
  have := Int.mul_le_mul_of_nonneg_left (show j+1≤q by omega) (show 0≤a by omega)
  grind

theorem bad_distinctLabels (a r j k : Int) (ha : 0≤a)
    (eq : r+a*j=r+a*k) : j=k := by
  exact Int.eq_of_mul_eq_mul_left (by omega : a≠0) (by omega)

theorem bad_carry (y h x i q t u b n l r s c : Int) (ht : 0<t)
    (h0 : q*y+u-(y-i)=t*b)
    (hn : q*(y+n*h)+u-x=t*l)
    (hs : (1-q)*h=r+t*s)
    (hc : 0≤i+n*r-t*c) (hc' : i+n*r-t*c<t)
    (hl : 0≤y+n*h-x) (hl' : y+n*h-x<t) :
    x=(y-i)+n*(h-r)-t*c := by
  have eq : y+n*h-x = i+n*r-t*c := by
    apply unique _ _ t (l-b+n*s+c) ht
    · have := congrArg (fun z : Int => n*z) hs
      grind
    · omega
    · omega
  grind

theorem bad_sumScores (n : Nat) (sizes edges : Nat → Int) (price cap : Int)
    (each : ∀ i, i<n → price*sizes i ≤ cap+edges i+1) :
    price*total sizes n ≤ (n:Int)*cap + total edges n := by
  induction n with
  | zero => simp [total]
  | succ n ih =>
    have := ih (fun i h => each i (by omega))
    have := each n (by omega)
    simp only [total, Int.natCast_succ, Int.add_mul, Int.mul_add, Int.one_mul]
    omega

theorem bad_countBound (q P L m h s size edges cost : Int)
    (hq : 0<q) (hp : 0<P)
    (gain : 3*q*(m-h)+q*s ≤ 3*size)
    (score : (24*q*P)*size ≤ q*((24*q*P)*(m+L))+edges)
    (budget : edges ≤ 4*q*q*(cost+P*s)) :
    P*s ≤ 5*P*(h+L)+cost := by
  have G := Int.mul_le_mul_of_nonneg_left gain
    (show 0≤8*q*P from Int.mul_nonneg (by omega) (by omega))
  have H : (4*q*q)*(P*s) ≤ (4*q*q)*(6*P*(h+L)+cost) := by grind
  have pos : 0<4*q*q := Int.mul_pos (by omega) hq
  exact Int.le_of_mul_le_mul_left H pos
end Fibers

end Fibers
