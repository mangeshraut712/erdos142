import Std
namespace Join
-- The finite vertex list V is split by side. A set is its Boolean indicator.
abbrev Mask := Nat → Bool
def size (V : List Nat) (A : Mask) := (V.filter A).length
def part (A side : Mask) : Mask := fun x => A x && side x
def opp (side : Mask) : Mask := fun x => !(side x)
def erase (A Z : Mask) : Mask := fun x => A x && !(Z x)
def inside (E A : Mask) : Prop := ∀ x, E x = true → A x = true
def free (edge : Mask → Prop) (A : Mask) : Prop := ∀ E, edge E → ¬inside E A
def hits (edge : Mask → Prop) (side A Z : Mask) : Prop :=
  ∀ E, edge E → inside E A → ¬inside E side → ¬inside E (opp side) →
    ∃ x, E x = true ∧ Z x = true

theorem splitSize (V : List Nat) (A side : Mask) :
    size V (part A side) + size V (part A (opp side)) = size V A := by
  induction V with
  | nil => rfl
  | cons x V ih =>
    unfold size part opp at *
    cases h : A x <;> cases g : side x <;>
      simp [h,g] at * <;> omega

theorem survives (edge : Mask → Prop) (side A Z : Mask)
    (l : free edge (part A side)) (r : free edge (part A (opp side)))
    (cover : hits edge side A Z) : free edge (erase A Z) := by
  intro E e i
  have a : inside E A := fun x hx => (Bool.and_eq_true_iff.mp (i x hx)).1
  have b : ¬inside E side := fun h => l E e (fun x hx =>
    Bool.and_eq_true_iff.mpr ⟨a x hx, h x hx⟩)
  have c : ¬inside E (opp side) := fun h => r E e (fun x hx =>
    Bool.and_eq_true_iff.mpr ⟨a x hx, h x hx⟩)
  obtain ⟨x,hx,hz⟩ := cover E e a b c
  have := i x hx
  simp [erase,hz] at this

def cost (V : List Nat) (side A Z : Mask) (u : Nat) :=
  (u - size V (part A side)) + (u - size V (part A (opp side))) +
  size V (part A Z)

theorem exactCost (V : List Nat) (edge : Mask → Prop) (side : Mask) (u r : Nat)
    (bound : ∀ A, free edge A → size V A ≤ r)
    (attain : ∃ A, free edge A ∧ size V A = r)
    (cap : ∀ A, free edge A → size V (part A side) ≤ u ∧
        size V (part A (opp side)) ≤ u) :
    (∀ A Z, free edge (part A side) → free edge (part A (opp side)) →
      hits edge side A Z → 2*u-r ≤ cost V side A Z u) ∧
    (∃ A Z, free edge (part A side) ∧ free edge (part A (opp side)) ∧
      hits edge side A Z ∧ cost V side A Z u = 2*u-r) := by
  constructor
  · intro A Z l h cover
    have B := bound _ (survives edge side A Z l h cover)
    have s := splitSize V A side
    have t := splitSize V A Z
    change size V (part A (opp Z)) ≤ r at B
    unfold cost
    omega
  · obtain ⟨A,h,f⟩ := attain
    have sub : ∀ D, free edge (part A D) := by
      intro D E e i
      exact h E e (fun x hx => (Bool.and_eq_true_iff.mp (i x hx)).1)
    refine ⟨A,fun _ => false,sub side,sub (opp side),?_,?_⟩
    · intro E e i
      exact (h E e i).elim
    · have z : size V (part A (fun _ => false)) = 0 := by simp [size,part]
      have b := cap A h
      have s := splitSize V A side
      unfold cost
      omega

-- At length 15 the three gaps must hit step 1, step 3, and step 2.
theorem maxHalvesFail (x y z : Nat)
    (hx : x=3 ∨ x=4) (hy : y=10 ∨ y=11 ∨ y=12)
    (hz : 5≤z ∧ z≤9) (g : z≤x+5 ∧ y≤z+5)
    (m : x%3≠y%3 ∧ x%3≠z%3 ∧ y%3≠z%3)
    (p : ∀ a : Nat, a≤6 →
      (a≤x ∧ x≤a+8 ∧ x%2=a%2) ∨ (a≤y ∧ y≤a+8 ∧ y%2=a%2) ∨
      (a≤z ∧ z≤a+8 ∧ z%2=a%2)) : False := by
  have h0 := p 0 (by decide)
  have h1 := p 1 (by decide)
  have h5 := p 5 (by decide)
  have h6 := p 6 (by decide)
  have casesZ : z=5 ∨ z=6 ∨ z=7 ∨ z=8 ∨ z=9 := by omega
  rcases casesZ with h|h|h|h|h <;> subst z <;> omega
end Join
#print axioms Join.survives
#print axioms Join.splitSize
#print axioms Join.exactCost
#print axioms Join.maxHalvesFail
namespace Join
-- Exact denominator-cleared inequalities for the two partitions in (151).
theorem partitions (N n a b u small big s : Nat)
    (rounding : 2*n ≤ N+1)
    (low : a*u ≤ (n+a)*small)
    (high : N*big ≤ (b+N)*s) :
    (2*u)*(a*(N*big)) ≤ s*((N+1+2*a)*(b+N)*small) := by
  have t : 2*(n+a) ≤ N+1+2*a := by omega
  have t' := Nat.mul_le_mul_right small t
  have z : 2*u*a ≤ (N+1+2*a)*small := by grind
  have w := Nat.mul_le_mul z high
  grind

end Join
#print axioms Join.partitions
