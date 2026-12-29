import Std
namespace Price
def tot (f : Nat → Int) : Nat → Int
  | 0 => 0
  | n+1 => tot f n + f n

-- x and y are reciprocal prices, scaled by a common denominator.
-- m and the two row bounds are scaled in the same units, b = t times internal count.
theorem trigger (m e b y G : Int) (pos : 0<y)
    (lower : m-b*y ≤ G) (gap : G<m-e*y) : e<b := by
  by_cases h : b≤e
  · have := Int.mul_le_mul_of_nonneg_right h (show 0≤y by omega)
    omega
  · omega

theorem gain (m e b x y G H : Int) (pos : 0<y) (xy : y≤x)
    (budget : 0≤b) (mono : G≤H) (lower : m-b*y≤H) :
    max (m-e*y-H) 0 ≤ max (m-e*x-G) 0 + b*(x-y) := by
  have c := Int.mul_nonneg budget (show 0≤x-y by omega)
  by_cases h : H<m-e*y
  · have k := trigger m e b y H pos lower h
    have := Int.mul_le_mul_of_nonneg_right (show e≤b by omega) (show 0≤x-y by omega)
    rw [Int.mul_sub,Int.mul_sub] at this
    rw [Int.mul_sub]
    omega
  · omega

theorem accumulate (n : Nat) (d cost : Nat → Int) (start : d 0 = 0)
    (h : ∀ i, i<n → d (i+1) ≤ d i + cost i) : d n ≤ tot cost n := by
  induction n with
  | zero => simp [start,tot]
  | succ n ih =>
    have := ih (fun i a => h i (by omega))
    have := h n (by omega)
    rw [tot]
    omega

theorem interchange (n m : Nat) (f : Nat → Nat → Int) :
    tot (fun i => tot (f i) m) n =
    tot (fun j => tot (fun i => f i j) n) m := by
  induction n with
  | zero =>
    simp only [tot]
    induction m with
    | zero => rfl
    | succ m ih => rw [tot]; omega
  | succ n ih =>
    rw [tot,ih]
    clear ih
    induction m with
    | zero => simp [tot]
    | succ m ih =>
      simp only [tot] at ih ⊢
      omega

theorem scale (n : Nat) (f g : Nat → Int) (b : Int)
    (h : ∀ i, i<n → f i ≤ b*g i) : tot f n ≤ b*tot g n := by
  induction n with
  | zero => simp [tot]
  | succ n ih =>
    have := ih (fun i a => h i (by omega))
    have := h n (by omega)
    rw [tot,tot,Int.mul_add]
    omega

theorem joint (n m : Nat) (gap mass : Nat → Int) (cost : Nat → Nat → Int)
    (b : Int)
    (each : ∀ i, i<n → gap i ≤ tot (cost i) m)
    (shared : ∀ j, j<m → tot (fun i => cost i j) n ≤ b*mass j) :
    tot gap n ≤ b*tot mass m := by
  have h : tot gap n ≤ 1*tot (fun i => tot (cost i) m) n :=
    scale n gap _ 1 (by simpa using each)
  rw [Int.one_mul,interchange] at h
  exact Int.le_trans h (scale m _ mass b shared)
end Price
#print axioms Price.trigger
#print axioms Price.gain
#print axioms Price.accumulate
#print axioms Price.interchange
#print axioms Price.scale
#print axioms Price.joint
