import Std
namespace Windows
-- For a fixed stride q, row values are 0 or 1.
def count (f : Nat → Nat) (x : Nat) : Nat → Nat
  | 0 => 0
  | n+1 => count f x n + f (x+n)

theorem slide (f : Nat → Nat) (x n : Nat) :
    count f x n + f (x+n) = f x + count f (x+1) n := by
  induction n with
  | zero => simp [count]
  | succ n ih =>
    simp only [count, show x+1+n=x+(n+1) by omega]
    omega

theorem charge (f : Nat → Nat) (x n r : Nat)
    (cap : count f x n ≤ r) (left : f x = 1) (right : f (x+n)=0) :
    count f (x+1) n + 1 ≤ r := by
  have := slide f x n
  omega

-- Window starting at y has phase (y-l) mod l. The suffix is >= l.
theorem phase (y l n : Nat) (p : 0<l) (lo : 2*l≤y) (hi : y+2*l≤n) :
    ∃ a b : Nat, a<l ∧ y=l+a+b*l ∧ y+l≤n-l := by
  refine ⟨(y-l)%l,(y-l)/l,Nat.mod_lt _ p,?_,by omega⟩
  have := Nat.mod_add_div (y-l) l
  rw [Nat.mul_comm ((y-l)/l)]
  omega

theorem uniquePhase (l a b c d : Nat) (ha : a<l) (hc : c<l)
    (eq : l+a+b*l=l+c+d*l) : a=c := by
  have H : (a+b*l)%l=(c+d*l)%l := congrArg (fun t => t%l) (by omega : a+b*l=c+d*l)
  simpa [Nat.add_mul_mod_self_right,Nat.mod_eq_of_lt ha,Nat.mod_eq_of_lt hc] using H

-- Counts multiplied by N. s is the size lost, z is the total number of
-- middle windows, t the total length in the two end pieces of all rows.
theorem budget (N m l r s z t endMass middleMass deficit D endBudget : Nat)
    (size : N=z*l+t) (mass : m=s+endMass+middleMass)
    (slack : deficit+middleMass=z*r)
    (ends : N*endMass≤m*t+endBudget)
    (cap : N*r≤m*l+D) :
    N*deficit≤N*s+z*D+endBudget := by
  have := Nat.mul_le_mul_left z cap
  have t1 := congrArg (fun x => m*x) size
  have t2 := congrArg (fun x => N*x) mass
  have t3 := congrArg (fun x => N*x) slack
  grind

-- Pairs of displacement indices stay in arithmetic progression in the host.
theorem transport (x a b d l : Nat) :
    x+(a+b*d)*l = x+a*l+b*(d*l) := by grind

-- After clearing the common denominator the missing incidences cannot
-- exceed the deficit and deletions, summed over all the strides.
theorem combine (I Q rank hits misses err D del l : Nat)
    (total : I*Q=hits+misses)
    (hitBound : hits≤I*rank+err)
    (missBound : misses≤D+l*del+del) :
    I*Q≤I*rank+err+D+(l+1)*del := by
  rw [Nat.add_mul,Nat.one_mul]
  omega
end Windows
#print axioms Windows.slide
#print axioms Windows.charge
#print axioms Windows.phase
#print axioms Windows.uniquePhase
#print axioms Windows.budget
#print axioms Windows.transport
#print axioms Windows.combine
namespace Windows
-- A denotes the scaled lower bound for mass, B the scaled window length.
theorem plateau (A B : Nat) (bound : 4*(A-36*B) ≤ 3*A+120*B) :
    A≤264*B := by omega
-- Monotonic density comparison after clearing a common denominator.
theorem buffer (N l m u : Nat) (small : 4*l<N)
    (h : l*m+2*N≤N*u+3*l) : N+l*m≤N*u := by omega
end Windows
#print axioms Windows.plateau
#print axioms Windows.buffer
