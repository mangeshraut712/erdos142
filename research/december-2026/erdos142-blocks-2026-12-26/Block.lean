import Std
namespace Block
def total (f : Nat → Int) : Nat → Int
 | 0 => 0
 | n+1 => total f n + f n

theorem diff (f g : Nat → Int) (n : Nat) :
    total (fun i => f i - g i) n = total f n - total g n := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [total,ih]; omega

theorem shift (f : Nat → Int) (m w : Nat) :
    total (fun i => f (w+i)) m = total f (w+m) - total f w := by
  induction m with
  | zero => simp [total]
  | succ m ih =>
    rw [total,ih,Nat.add_succ,total]
    omega

theorem telescope (f : Nat → Int) (m w : Nat) :
    total (fun i => f (w+i) - f i) m =
    total (fun i => f (m+i) - f i) w := by
  rw [diff (fun i => f (w+i)) f, diff (fun i => f (m+i)) f,
      shift, shift, Nat.add_comm w m]
  omega

theorem bound (f : Nat → Int) (n : Nat) (K : Int)
    (h : ∀ i, i<n → f i ≤ K) : total f n ≤ (n:Int)*K := by
  induction n with
  | zero => simp [total]
  | succ n ih =>
    have := ih (fun i a => h i (by omega))
    have := h n (by omega)
    simp only [total,Int.natCast_succ,Int.add_mul,Int.one_mul]
    omega

-- Integer version of the sliding-window inequality. f is accumulated loss.
theorem window (f : Nat → Int) (m w : Nat)
    (mono : ∀ i j, i ≤ j → f i ≤ f j) :
    total (fun i => f (w+i) - f i) m ≤ (w:Int)*(f (m+w)-f 0) := by
  rw [telescope]
  apply bound
  intro i h
  have := mono 0 i (by omega)
  have := mono (m+i) (m+w) (by omega)
  omega

-- Step profile with L steps, c copies per step, q divides f of them.
theorem charge (L c q f P m : Nat) (hq : 0<q) (hp : q≤P)
    (hl : q≤L) (quot : L<q*(f+1)) (budget : 2*P*m≤L*c) :
    m≤c*f := by
  have hf : 1≤f := by
    cases f with
    | zero => simp at quot; omega
    | succ f => omega
  have h1 := Nat.mul_le_mul_left q (show f+1≤2*f by omega)
  have h2 := Nat.mul_le_mul_right (2*f) hp
  have h3 : L ≤ 2*P*f := by grind
  have h4 := Nat.mul_le_mul_right c h3
  have h5 : 2*P*m ≤ 2*P*(c*f) := by grind
  exact Nat.le_of_mul_le_mul_left h5 (by omega)
end Block
#print axioms Block.diff
#print axioms Block.shift
#print axioms Block.telescope
#print axioms Block.bound
#print axioms Block.window
#print axioms Block.charge
