import Mathlib.Data.Nat.Choose.Lucas
import Mathlib.Tactic.Linarith

/- Digit separation used by the change of time. These algebraic lemmas do
   not formalize the random selection or the asymptotic estimates. -/
namespace JetTime

variable (p : ℕ) [hp : Fact p.Prime]

theorem digit (n i : ℕ) : n.choose (p^i) ≡ n / p^i [MOD p] := by
  induction i generalizing n with
  | zero => simp [Nat.ModEq]
  | succ i ih =>
    have h := Choose.choose_modEq_choose_mod_mul_choose_div_nat
      (n := n) (k := p^(i+1)) (p := p)
    rw [pow_succ', Nat.mul_mod_right, Nat.choose_zero_right, one_mul,
      Nat.mul_div_cancel_left _ hp.out.pos] at h
    have step := h.trans (ih (n/p))
    rw [Nat.div_div_eq_div_mul, ← pow_succ'] at step
    exact step

theorem recover_residue (x y b : ℕ)
    (h : ∀ i < b, x.choose (p^i) ≡ y.choose (p^i) [MOD p]) :
    x ≡ y [MOD p^b] := by
  induction b generalizing x y with
  | zero => simp [Nat.ModEq, Nat.mod_one]
  | succ b ih =>
    have aux : ∀ i < b, (x/p).choose (p^i) ≡ (y/p).choose (p^i) [MOD p] := by
      intro i hi
      refine (digit p _ i).trans (Nat.ModEq.trans ?_ (digit p _ i).symm)
      rw [Nat.div_div_eq_div_mul, Nat.div_div_eq_div_mul, ← pow_succ']
      exact ((digit p x (i+1)).symm.trans (h (i+1) (by omega))).trans
        (digit p y (i+1))
    have higher := (ih (x/p) (y/p) aux).mul_left' p
    have low : x % p = y % p := by
      simpa only [Nat.ModEq, pow_zero, Nat.choose_one_right] using h 0 (by omega)
    rw [pow_succ']
    calc
      x = x % p + p * (x / p) := (Nat.mod_add_div x p).symm
      _ ≡ x % p + p * (y / p) [MOD p * p^b] := higher.add_left _
      _ = y := by rw [low,Nat.mod_add_div]

theorem probe_modulus_size (a : ℕ) :
    a < (p ^ max 1 (Nat.log p a))^2 := by
  have h := Nat.lt_pow_succ_log_self hp.out.one_lt a
  rw [← pow_mul]
  exact h.trans_le (Nat.pow_le_pow_right hp.out.pos (by omega))

theorem separate (x y a : ℕ) (ha : 2 ≤ a)
    (h : ¬ x ≡ y [MOD p ^ max 1 (Nat.log p a)]) :
    ∃ v < a, ¬ x.choose v ≡ y.choose v [MOD p] := by
  by_contra! contra
  apply h
  apply recover_residue
  intro i hi
  apply contra
  by_cases h0 : i = 0
  · subst i
    rw [pow_zero]
    omega
  have hi' : i < Nat.log p a := by omega
  exact (Nat.pow_lt_pow_right hp.out.one_lt hi').trans_le
    (Nat.pow_log_le_self p (by omega))

omit hp in
theorem ten_sites (l s : ℕ) (hl : 11 ≤ l) (hs : 10*s ≤ l) :
    10+s ≤ l := by omega

theorem digit_separation_two (x y b : ℕ)
    (h : ¬ x ≡ y [MOD 2^b]) :
    ∃ i < b, ¬ x.choose (2^i) ≡ y.choose (2^i) [MOD 2] := by
  by_contra! g
  exact h (recover_residue 2 x y b g)

theorem grid_exponents :
    1043000 - 1000600 > (40000:ℕ) ∧
    1043000 + 501002 + 128 < 39996 * (128:ℕ) ∧
    1000500 - 128 > (1000200:ℕ) := by omega

#print axioms digit
#print axioms recover_residue
#print axioms probe_modulus_size
#print axioms separate
#print axioms ten_sites
#print axioms digit_separation_two
#print axioms grid_exponents
end JetTime
