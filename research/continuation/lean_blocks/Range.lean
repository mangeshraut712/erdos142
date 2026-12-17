import Knots
namespace Signed.Profiles
def Rows (l u : Nat) := ∀ i : Nat, l ≤ i → i < u → pass i = true
theorem pop (n u : Nat) (h : pass n = true) (r : Rows (n+1) u) : Rows n u := by
  intro i hi h'
  rcases Nat.eq_or_lt_of_le hi with e|e
  · exact e ▸ h
  · exact r i e h'
theorem endRows (n : Nat) : Rows n n := fun _ h h' => (Nat.not_lt_of_le h h').elim
theorem chain (l m u : Nat) (h : Rows l m) (g : Rows m u) : Rows l u := by
  intro i lo hi
  exact if e : i < m then h i lo e else g i (Nat.le_of_not_lt e) hi
end Signed.Profiles
