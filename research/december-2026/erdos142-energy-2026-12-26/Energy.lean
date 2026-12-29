import Std
namespace Energy
-- Exact scaled integer identities. In the positive case charges overlap,
-- in the negative case the complement consists of the gaps.
def tot (f : Nat → Int) : Nat → Int
  | 0 => 0
  | n+1 => tot f n + f n

theorem linear (f g : Nat → Int) (n : Nat) :
    tot (fun i => f i + g i) n = tot f n + tot g n := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [tot,ih]; omega

theorem cap (f : Nat → Int) (n : Nat) (E : Int)
    (h : ∀ i, i<n → f i ≤ E) : tot f n ≤ (n:Int)*E := by
  induction n with
  | zero => simp [tot]
  | succ n ih =>
    have := ih (fun i t => h i (by omega))
    have := h n (by omega)
    simp only [tot,Int.natCast_succ,Int.add_mul,Int.one_mul]
    omega

theorem positive (pieces seg : Nat → Int) (n : Nat) (T E : Int)
    (overlap : tot pieces (n+1)=T+tot seg n)
    (h : ∀ i, i<n+1 → pieces i≤E) :
    tot seg n - (n:Int)*E ≤ E-T := by
  have a := cap pieces (n+1) E h
  rw [Int.natCast_succ, Int.add_mul, Int.one_mul] at a
  omega

theorem negative (gaps seg : Nat → Int) (n : Nat) (T E : Int)
    (disjoint : tot gaps (n+1)+tot seg n=T)
    (h : ∀ i, i<n+1 → gaps i≤E) :
    -tot seg n - (n:Int)*E ≤ E-T := by
  have a := cap gaps (n+1) E h
  rw [Int.natCast_succ, Int.add_mul, Int.one_mul] at a
  omega

theorem squares (f : Nat → Int) (n : Nat)
    (h : ∀ i, i<n → 0≤f i) :
    0≤tot f n ∧ tot (fun i => f i * f i) n ≤ tot f n * tot f n := by
  induction n with
  | zero => simp [tot]
  | succ n ih =>
    obtain ⟨a,b⟩ := ih (fun i t => h i (by omega))
    have c := h n (by omega)
    have d := Int.mul_nonneg a c
    simp only [tot]
    grind

theorem energy (x E w : Int)
    (a : x≤E+w) (b : -x≤E+w) :
    x*x≤2*(E*E+w*w) := by
  have p := Int.mul_nonneg (show 0≤E+w-x by omega) (show 0≤E+w+x by omega)
  by_cases t : w≤E
  · have r := Int.mul_nonneg (show 0≤E-w by omega) (show 0≤E-w by omega)
    grind
  · have r := Int.mul_nonneg (show 0≤w-E by omega) (show 0≤w-E by omega)
    grind

theorem variance (x a d : Int) (h : x=0 ∨ a≤x) (pos : 0≤a) :
    d*(a-d)+(a-2*d)*(x-d) ≤ (x-d)*(x-d) := by
  rcases h with h | h
  · subst x; grind
  · have := Int.mul_nonneg (show 0≤x by omega) (show 0≤x-a by omega)
    grind
end Energy
#print axioms Energy.linear
#print axioms Energy.cap
#print axioms Energy.positive
#print axioms Energy.negative
#print axioms Energy.squares
#print axioms Energy.energy
#print axioms Energy.variance
