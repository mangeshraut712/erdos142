import Std
namespace Threshold
-- Reciprocal price x, with all score units cleared.
theorem fullLine (j z x e : Int) :
    j-e*x ≤ z ↔ j-z ≤ x*e := by rw [Int.mul_comm x]; omega

theorem rowLine (j z x e : Int) :
    j-e*x < z ↔ j-z < x*e := by rw [Int.mul_comm x]; omega

-- G is the scaled row score. The free branch ensures G >= R.
theorem obstruction (F G r R loss : Int) (row : R ≤ G)
    (gap : G-r < F-r-loss) : R < F-loss := by omega

-- Interpolating between two endpoints with a common strict upper bound.
theorem ratioBound (a b u v s t c : Int)
    (hs : 0≤s) (ht : 0≤t) (h : a≤c*u) (k : b≤c*v) :
    s*a+t*b ≤ c*(s*u+t*v) := by
  have A := Int.mul_le_mul_of_nonneg_left h hs
  have B := Int.mul_le_mul_of_nonneg_left k ht
  grind

-- Sample with probability p/d. q denotes p^(k-1), w denotes d^(k-1).
theorem sampling (p d q w j z e R : Int)
    (balance : p*z=d*R)
    (expectation : p*w*j≤d*w*R+p*q*e)
    (pos : 0<p) : w*(j-z)≤q*e := by
  have b := congrArg (fun x : Int => w*x) balance
  have h : p*(w*(j-z)) ≤ p*(q*e) := by grind
  exact Int.le_of_mul_le_mul_left h pos

def total (g : Nat → Int) : Nat → Int
  | 0 => 0
  | n+1 => total g n + g n

-- A scaled sum of all contributions on a common price partition.
theorem area (n : Nat) (cost mass : Nat → Int) (B : Int)
    (h : ∀ i, i<n → cost i ≤ B*mass i) :
    total cost n ≤ B*total mass n := by
  induction n with
  | zero => simp [total]
  | succ n ih =>
    have := ih (fun i a => h i (by omega))
    have := h n (by omega)
    rw [total,total,Int.mul_add]
    omega

-- Strict failure of the proposed weighted budget.
theorem incompatible (G lower cap : Int) (h : G≤cap)
    (gain : lower≤G) (large : cap<lower) : False := by omega
end Threshold
#print axioms Threshold.fullLine
#print axioms Threshold.rowLine
#print axioms Threshold.obstruction
#print axioms Threshold.ratioBound
#print axioms Threshold.sampling
#print axioms Threshold.area
#print axioms Threshold.incompatible
