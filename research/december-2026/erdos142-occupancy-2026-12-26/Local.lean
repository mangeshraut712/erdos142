import Std
namespace Local
-- A switched row inequality after multiplying by v/t.
theorem switchCost (m e w gain score cap : Rat)
    (hw : 0 < w)
    (row : w*m-e+gain ≤ w*score) (hs : score ≤ cap) :
    w*(m-cap)+gain ≤ e := by
  have := Rat.mul_le_mul_of_nonneg_left hs (Rat.le_of_lt hw)
  grind only

-- Individual Taylor step in (AR6), scaled local gain g.
theorem stability (X Y s h u g p : Rat)
    (taylor : p ≤ 1+(1+s)*u+2*s*h*h)
    (row : (1+u)*X-p+g ≤ Y)
    (side : u=h ∨ u= -h) :
    u*(X-(1+s))-2*s*u*u+g ≤ Y-X+1 := by
  rcases side with a|a <;> rw [a] at taylor row ⊢ <;> grind only

-- A necessary bound for AU.2 after the two reflections.
theorem reflection (P z D total l r : Int)
    (hp : 3*z ≤ P) (hd : 3 ≤ D)
    (bound : total ≤ (P-z)*(1+D)-l-r)
    (a : (P-2*z)*(D-2) ≤ l) (b : (P-2*z)*(D-2) ≤ r) :
    total ≤ 2*P := by
  have nz := Int.mul_nonneg (show 0 ≤ P-3*z by omega) (show 0 ≤ D-3 by omega)
  grind only

-- AU.1 opposite endpoint and midpoint offsets at the site a+L.
theorem nearRight (L u v : Int) (hu : 0≤u) (hv : 0≤v)
    (hu' : u<L) (hv' : v<L)
    (hg : -L-u+2*v ≤ -(2*L-1) ∨ 2*L-1 ≤ -L-u+2*v) :
    u=L-1 ∧ v=0 := by omega

theorem midRight (L u v : Int) (hu : 0≤u) (hv : 0≤v)
    (hu' : u<L) (hv' : v<L)
    (hg : 2*L-u-v ≤ -(2*L-1) ∨ 2*L-1 ≤ 2*L-u-v) :
    (u=0 ∧ v=1) ∨ (u=1 ∧ v=0) ∨ (u=0 ∧ v=0) := by omega

-- Endpoint budget (216), with all fractions cleared by doubling.
theorem endBound (D V small big single : Nat)
    (h : 2*V=small+big+single)
    (hs : small≤2*D) (hb : big+2≤D) (he : single≤4) :
    2*V ≤ 3*D+2 := by omega

-- AX.2 formula, with z = 2^j u and L a power of two of even size.
theorem pathWidth (L z : Nat) (he : L%2=0)
    (hp : 1≤z) (hs : 128*z≤L) :
    let x := L/3+z
    let y := L/6+2*z
    let h := x-y
    L<8*h ∧ 4*h<L ∧ h≤y ∧ x+h≤L/2 := by
  dsimp
  omega

theorem centerWidth (D u : Nat)
    (hp : 1≤u) (hs : 128*u≤D) :
    let x := D/3+u
    let h := D-2*x
    D<4*h ∧ 3*h<D ∧ h≤x := by
  dsimp
  omega

-- Lower bound on the score after summing over paths, prior to asymptotics.
theorem paths (V G F d a R K : Rat)
    (all : (V+G)*(F+d)-G*a*F ≤ R+K*d) :
    (V+G)*F + (V+G-K)*d-G*a*F ≤ R := by grind only

theorem improvement (V G F d a R K b : Rat)
    (hyp : (V+G)*F + (V+G-K)*d-G*a*F ≤ R)
    (hd : b*F ≤ d) (pos : 0≤d) (hf : 0≤F) (hg : 0≤G)
    (omitted : 4*a≤b) (ratio : 2*K≤2*V+G) :
    4*((V+G)*F)+G*b*F ≤ 4*R := by
  have h1 := Rat.mul_le_mul_of_nonneg_right ratio pos
  have h2 := Rat.mul_le_mul_of_nonneg_left hd hg
  have h3 := Rat.mul_le_mul_of_nonneg_right omitted (Rat.mul_nonneg hg hf)
  grind only
end Local
#print axioms Local.switchCost
#print axioms Local.stability
#print axioms Local.reflection
#print axioms Local.nearRight
#print axioms Local.midRight
#print axioms Local.endBound
#print axioms Local.pathWidth
#print axioms Local.centerWidth
#print axioms Local.paths
#print axioms Local.improvement
