import Mathlib.Algebra.Order.Ring.Abs
import Mathlib.Data.Int.ModEq
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Finset.Powerset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Discrete constituents of profile_shears.tex. The asymptotic
parameter choices, conditional expectation and interpolation matrix
are separate written arguments. -/

namespace ProfileShears

open Finset

def err (x y z : ℤ) : ℤ := x - 2*y + z

theorem lifted_error (x y z d a b c : ℤ)
    (h : err (x+d*a) (y+d*b) (z+d*c) = 0) :
    err x y z = -d * err a b c := by
  unfold err at *
  linarith

theorem bounded (a b c L : ℤ)
    (ha : 0 ≤ a ∧ a < L) (hb : 0 ≤ b ∧ b < L)
    (hc : 0 ≤ c ∧ c < L) :
    |err a b c| ≤ 2*(L-1) := by
  unfold err
  rw [abs_le]
  omega

theorem near_word (x y z d a b c L : ℤ)
    (hd : 0 < d)
    (ha : 0 ≤ a ∧ a < L) (hb : 0 ≤ b ∧ b < L)
    (hc : 0 ≤ c ∧ c < L)
    (h : err (x+d*a) (y+d*b) (z+d*c) = 0) :
    d ∣ err x y z ∧ |err x y z| ≤ 2*d*(L-1) := by
  rw [lifted_error x y z d a b c h, abs_mul, abs_neg, abs_of_pos hd]
  constructor
  · exact ⟨-err a b c, by ring⟩
  · have e := mul_le_mul_of_nonneg_left (bounded a b c L ha hb hc) hd.le
    linarith

theorem reordering (x s i j l d a b c L : ℤ)
    (hd : 0 < d) (hs : 0 < s) (hu : err i j l ≠ 0)
    (ha : 0 ≤ a ∧ a < L) (hb : 0 ≤ b ∧ b < L)
    (hc : 0 ≤ c ∧ c < L)
    (h : err (x+i*s+d*a) (x+j*s+d*b) (x+l*s+d*c) = 0) :
    d ∣ err i j l * s ∧ s ≤ 2*d*(L-1) := by
  have t := near_word _ _ _ d a b c L hd ha hb hc h
  have he : err (x+i*s) (x+j*s) (x+l*s) = err i j l * s := by
    unfold err
    ring
  rw [he, abs_mul, abs_of_pos hs] at t
  refine ⟨t.1, le_trans ?_ t.2⟩
  have hne : 1 ≤ |err i j l| := by
    have hpos := abs_pos.mpr hu
    omega
  simpa using mul_le_mul_of_nonneg_right hne hs.le

theorem residue_order (a b c k p : ℤ)
    (ha : 0 ≤ a ∧ a < k) (hb : 0 ≤ b ∧ b < k)
    (hc : 0 ≤ c ∧ c < k)
    (hp : 2*k < p) (hm : p ∣ err a b c) :
    err a b c = 0 := by
  have h := bounded a b c k ha hb hc
  by_contra hn
  have hle := Int.le_of_dvd (abs_pos.mpr hn) ((dvd_abs _ _).mpr hm)
  omega

theorem shifted_injective (u : ℤ → ℤ) (p d : ℤ) (hd : p ∣ d) :
    Function.Injective fun x : ℤ => x + d*u (x%p) := by
  intro x y h
  dsimp only at h
  have hdv : p ∣ x-y := by
    apply dvd_trans hd
    exact ⟨u (y%p) - u (x%p), by linarith⟩
  have hm : x%p = y%p := Int.modEq_iff_dvd.mpr (by
    convert dvd_neg.mpr hdv using 1
    ring)
  rw [hm] at h
  exact add_right_cancel h

section Saturation

variable {A : Type*} [DecidableEq A]

def degree (H : Finset (Finset A)) (S : Finset A) : ℕ :=
  (H.filter fun E => S ⊆ E).card

theorem full_count (H U : Finset (Finset A)) (k s M : ℕ)
    (hk : ∀ E ∈ H, E.card = k)
    (hs : ∀ S ∈ U, S.card = s)
    (hu : ∀ S ∈ U, M ≤ degree H S) :
    U.card * M ≤ H.card * k.choose s := by
  classical
  calc
    U.card * M = ∑ _S ∈ U, M := by simp
    _ ≤ ∑ S ∈ U, degree H S := sum_le_sum hu
    _ = ∑ S ∈ U, ∑ E ∈ H, if S ⊆ E then 1 else 0 := by
      simp [degree]
    _ = ∑ E ∈ H, ∑ S ∈ U, if S ⊆ E then 1 else 0 := sum_comm
    _ ≤ ∑ _E ∈ H, k.choose s := by
      apply sum_le_sum
      intro E hE
      rw [← sum_filter, sum_const, nsmul_eq_mul, Nat.cast_id, mul_one]
      rw [← hk E hE, ← card_powersetCard]
      apply card_le_card
      intro S hS
      obtain ⟨h1,h2⟩ := mem_filter.mp hS
      exact mem_powersetCard.mpr ⟨h2, hs S h1⟩
    _ = H.card * k.choose s := by simp

theorem add_one (H : Finset (Finset A)) (F S : Finset A) (M : ℕ)
    (h : degree H S ≤ M)
    (hu : S ⊆ F → degree H S < M) :
    degree (insert F H) S ≤ M := by
  unfold degree at *
  rw [filter_insert]
  by_cases hs : S ⊆ F
  · simp only [hs, ↓reduceIte]
    exact (card_insert_le _ _).trans (hu hs)
  · simp only [hs, ↓reduceIte]
    exact h

end Saturation

section Completions

variable {k Q m : ℕ}

/-- The coordinates at two positions determine an integer affine word.
The hypothesis also allows the two chosen positions to be non-adjacent. -/
theorem two_inputs (V : Fin k → Fin Q → ℤ)
    (hv : ∀ i, Function.Injective (V i))
    (i j : Fin k) (hij : i ≠ j)
    (w w' : Fin k → Fin Q)
    (a d a' d' : ℤ)
    (hw : ∀ t, V t (w t) = a + t.val*d)
    (hw' : ∀ t, V t (w' t) = a' + t.val*d')
    (hi : w i = w' i) (hj : w j = w' j) :
    w = w' := by
  have e1 : a + (i.val : ℤ)*d = a' + (i.val : ℤ)*d' := by
    rw [← hw, ← hw', hi]
  have e2 : a + (j.val : ℤ)*d = a' + (j.val : ℤ)*d' := by
    rw [← hw, ← hw', hj]
  have p : ((i.val : ℤ) - j.val) * (d - d') = 0 := by linarith
  have nz : (i.val : ℤ) - j.val ≠ 0 := by
    intro hz
    apply hij
    apply Fin.ext
    omega
  have dd : d = d' := sub_eq_zero.mp ((mul_eq_zero.mp p).resolve_left nz)
  rw [dd] at e1
  have aa := add_right_cancel e1
  funext t
  apply hv
  rw [hw, hw', dd, aa]

def affineInputs (V : Fin k → Fin Q → ℤ) (w : Fin k → Fin Q) : Prop :=
  ∃ a d : ℤ, ∀ t, V t (w t) = a + t.val*d

theorem completion_count (V : Fin k → Fin Q → ℤ)
    (hv : ∀ i, Function.Injective (V i))
    (i j : Fin k) (hij : i ≠ j)
    (W : Finset (Fin k → Fin Q))
    (hW : ∀ w ∈ W, affineInputs V w) :
    W.card ≤ Q^2 := by
  have h : W.card ≤ (univ : Finset (Fin Q × Fin Q)).card := by
    apply card_le_card_of_injOn (fun w => (w i, w j))
    · intro w _
      exact mem_univ _
    · intro w hw w' hw' he
      obtain ⟨a,d,ha⟩ := hW w hw
      obtain ⟨a',d',ha'⟩ := hW w' hw'
      obtain ⟨h1,h2⟩ := Prod.mk.inj he
      exact two_inputs V hv i j hij w w' a d a' d' ha ha' h1 h2
  simpa [pow_two] using h

theorem forbidden_sum (Z T k s M : ℕ)
    (hs : M*T^(k-s) ≤ k.choose s * Z) :
    M*(3*T)^(k-s) ≤ 3^(k-s)*k.choose s*Z := by
  rw [mul_pow]
  calc
    _ = 3^(k-s)*(M*T^(k-s)) := by ring
    _ ≤ _ := by
      rw [mul_assoc]
      exact Nat.mul_le_mul_left _ hs

end Completions

#print axioms lifted_error
#print axioms bounded
#print axioms near_word
#print axioms reordering
#print axioms residue_order
#print axioms shifted_injective
#print axioms full_count
#print axioms add_one
#print axioms two_inputs
#print axioms completion_count
#print axioms forbidden_sum

end ProfileShears
