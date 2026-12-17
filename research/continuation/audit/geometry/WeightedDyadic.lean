import DyadicRank
import Mathlib.Tactic.Linarith

/- Half weight on the highest endpoint bit.  The rank inequality below uses
   the repeated diagonal theorem from DyadicRank.  Polynomial expansion and
   volume averaging are given separately in the written proof. -/
namespace WeightedDyadic

open Fintype
set_option maxHeartbeats 2000000

/-- After the two terms containing low top-bit degrees are removed, a
    surviving term has a low effective weight on some index. -/
theorem split (i j k a b u t d : ℕ) (ha : t ≤ a) (hb : t ≤ b)
    (h : i+u*a+j+u*b+2*k ≤ d) :
    4*i+2*u*a ≤ d ∨ 4*j+2*u*b ≤ d ∨ 4*k+2*u*t ≤ d := by
  have h1 := Nat.mul_le_mul_left u ha
  have h2 := Nat.mul_le_mul_left u hb
  by_cases h3 : 4*i+2*u*a ≤ d
  · exact Or.inl h3
  by_cases h4 : 4*j+2*u*b ≤ d
  · exact Or.inr (Or.inl h4)
  exact Or.inr (Or.inr (by nlinarith))

/-- Every top subset up to the threshold can be paired with each
    retained center index. -/
theorem pair (k a u t d : ℕ) (ha : a ≤ t) (h : 4*k+2*u*t ≤ d) :
    4*k+2*u*a ≤ d :=
  (Nat.add_le_add_left (Nat.mul_le_mul_left (2*u) ha) _).trans h

variable {K Y B L A C D : Type}
    [Field K] [Fintype Y] [Fintype B] [Fintype L] [Fintype A]
    [Fintype C] [Fintype D]

omit [Fintype B] in
/-- A low-degree coefficient depending arbitrarily on the lower bits
    costs at most card Y terms after splitting into fibers. -/
theorem grouped [DecidableEq Y]
    (top : Y × B → L → K) (v : Y → L → K)
    (x : Y × B) :
    (∑ i, top x i * v x.1 i) =
    ∑ p : Y × L, (if x.1 = p.1 then top x p.2 else 0) * v p.1 p.2 := by
  classical
  rw [Fintype.sum_prod_type]
  simp only [ite_mul,zero_mul]
  simp

/-- Here L is the set of top subsets below threshold, A that at or below
    threshold, C the residual center monomials, D the common budget. -/
theorem count (h₁ : 4*card L ≤ card B) (h₂ : card B ≤ 4*card A)
    (c : C × A → D) (hc : Function.Injective c)
    (hs : card Y * card B ≤
      card (Y × L ⊕ D) + card (Y × L ⊕ D) + card C * card B) :
    card Y * card B ≤ 12*card D := by
  have h₃ := card_le_of_injective c hc
  rw [card_prod] at h₃
  have hl := Nat.mul_le_mul_left (card Y) h₁
  have hr := Nat.mul_le_mul_left (card C) h₂
  rw [card_sum,card_prod] at hs
  nlinarith

theorem projected [DecidableEq Y] [DecidableEq B]
    (h₁ : 4*card L ≤ card B) (h₂ : card B ≤ 4*card A)
    (c : C × A → D) (hc : Function.Injective c)
    (f : Y × B → (Y × L ⊕ D) → K)
    (u : (Y × L ⊕ D) → Y → Y × B → K)
    (g : (Y × L ⊕ D) → Y × B → K)
    (w : (Y × L ⊕ D) → Y → Y × B → K)
    (v : Y → C → K) (p : C → Y × B → Y × B → K)
    (dec : ∀ (x z : Y × B) (y : Y),
        (if x = z then if x.1 = y then (1:K) else 0 else 0) =
        (∑ i, f x i * u i y z) + (∑ l, w l y x * g l z) +
        ∑ j, v y j * p j x z) :
    card Y * card B ≤ 12*card D :=
  count h₁ h₂ c hc (DyadicRank.slices f u g w v p dec)

#print axioms split
#print axioms pair
#print axioms grouped
#print axioms count
#print axioms projected

end WeightedDyadic
