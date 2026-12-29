import Std
namespace Thresholds
-- Normalized finite implications of the joint selection.
-- QW abbreviates Q^sigma t^s. The row estimate is already cleared.
theorem rowGap (F J r L QW z : Rat)
    (hF : 0<F) (hz : 0<z) (small : z<1) (hr : 0≤r)
    (test : r<z*L) (cap : L*L ≤ QW)
    (estimate : J*QW ≤ F*(r*r)) : J < z*F := by
  have h1 := Rat.mul_lt_mul_of_pos_left test (by grind : 0 < z*L)
  have h2 := Rat.mul_le_mul_of_nonneg_left (Rat.le_of_lt test) hr
  have h3 := Rat.mul_le_mul_of_nonneg_left cap (Rat.mul_nonneg (Rat.le_of_lt hz) (Rat.le_of_lt hz))
  have h4 : 0 < L*L := by
    by_cases a : 0<L
    · exact Rat.mul_pos a a
    · have k := Rat.mul_le_mul_of_nonneg_left (show L ≤ 0 by grind) (Rat.le_of_lt hz)
      grind
  have pos : 0<QW := by grind
  have h5 := Rat.mul_lt_mul_of_pos_right small (Rat.mul_pos hz pos)
  have h6 : r*r < z*QW := by grind only
  have h7 := Rat.mul_lt_mul_of_pos_left h6 hF
  apply Rat.lt_of_mul_lt_mul_right _ (Rat.le_of_lt pos)
  grind only

theorem forced (m F d J t ep z : Rat)
    (score : F=m-d) (row : m-t*ep ≤ J)
    (gap : J<(1-z)*F) : d+z*F<t*ep := by grind only

theorem chargeBound (F d J t ep QW r : Rat) (hF : 0<F)
    (h : 0<QW) (bal : t*ep=d) (row : F+d-t*ep ≤ J)
    (cap : J*QW ≤ F*(r*r)) : QW ≤ r*r := by
  have m := Rat.mul_le_mul_of_nonneg_right (show F≤J by grind) (Rat.le_of_lt h)
  exact Rat.le_of_mul_le_mul_left (by grind) hF

-- Finite arithmetic for (193), for a given row price w and score J.
theorem fixedLine (F J m e w t c : Rat) (hw : 0<w) (ht : 0<t)
    (line : t*w*F = t*w*m-e) :
    J < F-c ↔ e < t*(w*(m-c)-w*J) := by
  have pos := Rat.mul_pos ht hw
  constructor
  · intro h
    have := Rat.mul_lt_mul_of_pos_left h pos
    grind only
  · intro h
    apply Rat.lt_of_mul_lt_mul_left _ (Rat.le_of_lt pos)
    grind only

-- Finite arithmetic for the tilted placements used by AP.2.
-- F is 4L times the integer number of denominator units plus one.
theorem tilt (a b c u v w D : Int) (pos : 0 < D)
    (gap : -D < u+w-2*v) (gap' : u+w-2*v < D)
    (eq : D*a+u+(D*c+w)=2*(D*b+v)) : a+c=2*b := by
  by_cases h : a+c<2*b
  · have j := Int.mul_le_mul_of_nonneg_left (show a+c+1≤2*b by omega) (show 0≤D by omega)
    grind
  · by_cases r : a+c=2*b
    · exact r
    · have j := Int.mul_le_mul_of_nonneg_left (show 2*b+1≤a+c by omega) (show 0≤D by omega)
      grind

theorem period (d a r L : Nat) (hd : 0 < d) (hr : r<d) :
   4*L*(a*d+r)+(a*d+r)/d = (4*L*d+1)*a+4*L*r := by
  have z : (a*d+r)/d=a := by
    rw [Nat.add_comm, Nat.add_mul_div_right _ _ hd, Nat.div_eq_of_lt hr, Nat.zero_add]
  rw [z]
  grind only

theorem discardCharge (e ep p t y v b : Int)
    (p1 : 1≤p) (nonneg : 0≤t)
    (row : v*y ≤ t*ep-e) (bound : p*ep ≤ e+(p-1)*b) :
    p*v*y+(p-t)*e ≤ t*(p-1)*b := by
  have h1 := Int.mul_le_mul_of_nonneg_left row (show 0≤p by omega)
  have h2 := Int.mul_le_mul_of_nonneg_left bound nonneg
  grind only
end Thresholds
#print axioms Thresholds.rowGap
#print axioms Thresholds.forced
#print axioms Thresholds.chargeBound
#print axioms Thresholds.fixedLine
#print axioms Thresholds.tilt
#print axioms Thresholds.period
#print axioms Thresholds.discardCharge
