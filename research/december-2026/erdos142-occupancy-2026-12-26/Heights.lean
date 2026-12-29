import Std
namespace Heights

theorem digitCarry (a b c d : Int)
    (h : c+3*a=d+3*b) (l : -1≤c) (u : c≤1) (p : -1≤d) (q : d≤1) :
    c=d ∧ a=b := by omega

theorem digitDifference (P x y u v : Int) (hp : 0<P)
    (h : x+4*P*u=y+4*P*v)
    (a : -2*P<x) (b : x<2*P) (c : -2*P<y) (d : y<2*P) :
    x=y ∧ u=v := by
  have huv : u=v := by
    by_cases z : u<v
    · have h1 := Int.mul_le_mul_of_nonneg_left (show u+1≤v by omega)
          (show 0≤4*P by omega)
      grind
    · by_cases z' : v<u
      · have h2 := Int.mul_le_mul_of_nonneg_left (show v+1≤u by omega)
            (show 0≤4*P by omega)
        grind
      · omega
  rw [huv] at h
  omega

theorem secondMoment (x d : Int) :
   (x-d)*(x-d)+(x+d)*(x+d)-2*x*x=2*d*d := by grind only

theorem thirdMoment (x d : Int) :
   (x-d)*(x-d)*(x-d)+(x+d)*(x+d)*(x+d)-2*x*x*x=6*x*d*d := by grind only

theorem evenStart (x y z h : Int) :
   2*x+2*z=2*(2*y+h) ↔ x+z-2*y=h := by omega

theorem oddStart (x y z h : Int) :
   (2*x+h)+(2*z+h)=2*(2*y) ↔ x+z-2*y= -h := by omega

theorem binaryCost (g g' a b da db clip mix : Rat)
    (low : a+b-da-db-clip-mix ≤ g') :
    2*g-g' ≤ (g-a)+(g-b)+clip+da+db+mix := by grind only

theorem binaryBound (d f m u b : Rat)
    (gap : 2*d≤f+b+u+m) (deficit : 4*f≤d)
    (clip : 2*b≤d) (del : 2*u≤d) :
    3*d≤4*m := by grind only

theorem capacity (edges k cap full remaining needed : Nat)
    (hk : 0<k)
    (inc : full*cap ≤ edges*k)
    (maximal : remaining≤edges)
    (test : full*cap<needed → needed≤remaining) :
    needed≤edges*k := by
  by_cases z : full*cap<needed
  · have a := Nat.mul_le_mul_left edges hk
    rw [Nat.mul_one] at a
    exact Nat.le_trans (test z) (Nat.le_trans maximal a)
  · omega
end Heights
#print axioms Heights.digitCarry
#print axioms Heights.digitDifference
#print axioms Heights.secondMoment
#print axioms Heights.thirdMoment
#print axioms Heights.evenStart
#print axioms Heights.oddStart
#print axioms Heights.binaryCost
#print axioms Heights.binaryBound
#print axioms Heights.capacity
