import Mathlib.Data.Int.Basic
/- Local rigidity for three-term progressions in a list of nine integers.
   All sixteen triples are tested, and all seven midpoint identities follow.
   Finite kernel-checked step from phase_cover.tex. -/
namespace GeometryRigidity

def ProperInSomeOrder (a b c : ℤ) : Prop :=
 a ≠ b ∧ (a+b=2*c ∨ b+c=2*a ∨ a+c=2*b)
set_option maxHeartbeats 4000000 in
theorem rigid9 (a b c d e f g h i : ℤ)
    (h048 : ProperInSomeOrder a e i)
    (h258 : ProperInSomeOrder c f i)
    (h468 : ProperInSomeOrder e g i)
    (h678 : ProperInSomeOrder g h i)
    (h147 : ProperInSomeOrder b e h)
    (h357 : ProperInSomeOrder d f h)
    (h567 : ProperInSomeOrder f g h)
    (h036 : ProperInSomeOrder a d g)
    (h246 : ProperInSomeOrder c e g)
    (h456 : ProperInSomeOrder e f g)
    (h135 : ProperInSomeOrder b d f)
    (h345 : ProperInSomeOrder d e f)
    (h024 : ProperInSomeOrder a c e)
    (h234 : ProperInSomeOrder c d e)
    (h123 : ProperInSomeOrder b c d)
    (h012 : ProperInSomeOrder a b c) :
    a+c=2*b ∧ b+d=2*c ∧ c+e=2*d ∧ d+f=2*e ∧ e+g=2*f ∧ f+h=2*g ∧ g+i=2*h := by
  unfold ProperInSomeOrder at *
  grind (splits := 96)

/-- Given this test on the initial nine sites of a sequence, every
    adjacent triple there is an ordered progression. -/
theorem ordered (f : ℕ → ℤ)
    (ht : ∀ i j k : ℕ, i < j → j < k → k < 9 → i+k = 2*j →
      ProperInSomeOrder (f i) (f j) (f k)) :
    ∀ i : ℕ, i ≤ 6 → f i + f (i+2) = 2*f (i+1) := by
  have h := rigid9 (f 0) (f 1) (f 2) (f 3) (f 4) (f 5) (f 6) (f 7) (f 8)
    (ht 0 4 8 (by decide) (by decide) (by decide) (by decide))
    (ht 2 5 8 (by decide) (by decide) (by decide) (by decide))
    (ht 4 6 8 (by decide) (by decide) (by decide) (by decide))
    (ht 6 7 8 (by decide) (by decide) (by decide) (by decide))
    (ht 1 4 7 (by decide) (by decide) (by decide) (by decide))
    (ht 3 5 7 (by decide) (by decide) (by decide) (by decide))
    (ht 5 6 7 (by decide) (by decide) (by decide) (by decide))
    (ht 0 3 6 (by decide) (by decide) (by decide) (by decide))
    (ht 2 4 6 (by decide) (by decide) (by decide) (by decide))
    (ht 4 5 6 (by decide) (by decide) (by decide) (by decide))
    (ht 1 3 5 (by decide) (by decide) (by decide) (by decide))
    (ht 3 4 5 (by decide) (by decide) (by decide) (by decide))
    (ht 0 2 4 (by decide) (by decide) (by decide) (by decide))
    (ht 2 3 4 (by decide) (by decide) (by decide) (by decide))
    (ht 1 2 3 (by decide) (by decide) (by decide) (by decide))
    (ht 0 1 2 (by decide) (by decide) (by decide) (by decide))

  intro i hi
  have hr : i=0 ∨ i=1 ∨ i=2 ∨ i=3 ∨ i=4 ∨ i=5 ∨ i=6 := by omega
  rcases hr with rfl|rfl|rfl|rfl|rfl|rfl|rfl <;> simp_all

#print axioms rigid9
#print axioms ordered
end GeometryRigidity
