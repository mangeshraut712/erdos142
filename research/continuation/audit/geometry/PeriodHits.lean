import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Sampling labels with replacement as in torsion_periods.tex.
The bounds count finite words exactly. No stochastic independence
between rows or between the residues in one draw is required. -/

namespace PeriodHits
open Finset
variable {A B R : Type*} [Fintype A] [Fintype B] [DecidableEq R]

/-- Sum over all words of length r, one letter per trial. -/
def draws : ℕ → (List A → ℕ) → ℕ
  | 0, f => f []
  | n+1, f => ∑ a, draws n (fun w => f (a :: w))

theorem draws_const (r v : ℕ) :
    draws r (fun _ : List A => v) = v * Fintype.card A ^ r := by
  induction r with
  | zero => simp [draws]
  | succ r ih =>
    rw [draws]
    simp only [ih, sum_const, card_univ, nsmul_eq_mul, Nat.cast_id, pow_succ]
    ring

theorem draws_mono (r : ℕ) (f g : List A → ℕ)
    (h : ∀ w, w.length = r → f w ≤ g w) :
    draws r f ≤ draws r g := by
  induction r generalizing f g with
  | zero => exact h [] rfl
  | succ r ih =>
    rw [draws, draws]
    exact sum_le_sum fun a _ => ih _ _ fun w hw => h (a :: w) (by simp [hw])

theorem draws_add (r : ℕ) (f g : List A → ℕ) :
    draws r (fun w => f w + g w) = draws r f + draws r g := by
  induction r generalizing f g with
  | zero => rfl
  | succ r ih =>
    rw [draws, draws, draws]
    simp_rw [ih, sum_add_distrib]

theorem draws_sum (r : ℕ) (f : B → List A → ℕ) :
    draws r (fun w => ∑ b, f b w) = ∑ b, draws r (f b) := by
  induction r generalizing f with
  | zero => rfl
  | succ r ih =>
    rw [draws]
    have hd (b : B) : draws (r+1) (f b) =
        ∑ a, draws r (fun w => f b (a :: w)) := by rw [draws]
    simp_rw [ih, hd]
    exact sum_comm

def hits (f : A → Finset R) (T : Finset R) : List A → Finset R
  | [] => T
  | a :: w => hits f (T ∪ f a) w

def miss (h : ℕ) (f : A → Finset R) (T : Finset R) (w : List A) : ℕ :=
  if (hits f T w).card ≤ h then 1 else 0

theorem misses_max (h : ℕ) (f : A → Finset R) (T : Finset R) (r : ℕ) :
    draws r (miss h f T) ≤ Fintype.card A ^ r := by
  have hm := draws_mono r (miss h f T) (fun _ => 1) (by
    intro w _
    unfold miss
    split <;> decide)
  simpa [draws_const] using hm

omit [Fintype A] in
theorem hits_include (f : A → Finset R) (T : Finset R) (w : List A) :
    T ⊆ hits f T w := by
  induction w generalizing T with
  | nil => exact Subset.rfl
  | cons a w ih =>
    rw [hits]
    exact Subset.trans subset_union_left (ih _)

/-- The uniform sum of gains equals the number of currently
unhit usable sites if the labels in each residue are distinct. -/
def gain (L h : ℕ) (f : A → Finset R) : Prop :=
  ∀ T : Finset R, T.card ≤ h → L ≤ ∑ a, (f a \ T).card

theorem site_gain {L h : ℕ} {f : A → Finset R} {S : Type*}
    (sites : Finset S) (label : S → A) (residue : S → R)
    (present : ∀ i ∈ sites, residue i ∈ f (label i))
    (unique : ∀ i ∈ sites, ∀ j ∈ sites, residue i = residue j → label i = label j → i = j)
    (enough : ∀ T : Finset R, T.card ≤ h →
      L ≤ (sites.filter fun i => residue i ∉ T).card) :
    gain L h f := by
  intro T ht
  let pair : S → Σ _ : A, R := fun i => ⟨label i, residue i⟩
  refine (enough T ht).trans ?_
  rw [← card_sigma (σ := fun _ : A => R)]
  apply card_le_card_of_injOn pair
  · intro i hi
    have hm := mem_filter.mp hi
    exact mem_sigma.mpr ⟨mem_univ _, mem_sdiff.mpr ⟨present i hm.1, hm.2⟩⟩
  · intro i hi j hj e
    exact unique i (mem_filter.mp hi).1 j (mem_filter.mp hj).1
      (congrArg (fun z : Σ _ : A, R => z.2) e)
      (congrArg (fun z : Σ _ : A, R => z.1) e)

theorem gain_card {L h : ℕ} {f : A → Finset R}
    (hg : gain L h f) (T : Finset R) (ht : T.card ≤ h) :
    L + T.card * Fintype.card A ≤ ∑ a, (T ∪ f a).card := by
  have hu (a : A) : (T ∪ f a).card = (f a \ T).card + T.card := by
    rw [add_comm, ← card_union_of_disjoint disjoint_sdiff,
        union_sdiff_self_eq_union]
  simp_rw [hu]
  rw [sum_add_distrib, sum_const, card_univ, nsmul_eq_mul, Nat.mul_comm T.card]
  exact Nat.add_le_add_right (hg T ht) _

theorem misses_drift {L h : ℕ} {f : A → Finset R}
    (hg : gain L h f) (hc : ∀ a, (f a).card ≤ h)
    (r : ℕ) (T : Finset R) (ht : T.card ≤ 2*h) :
    r * L * draws r (miss h f T) + T.card * Fintype.card A ^ (r+1) ≤
      (2*h) * Fintype.card A ^ (r+1) := by
  induction r generalizing T with
  | zero =>
    simp only [zero_mul, zero_add]
    exact Nat.mul_le_mul_right _ ht
  | succ r ih =>
    by_cases hT : T.card ≤ h
    · have hi := sum_le_sum (s := (univ : Finset A)) fun a _ =>
        ih (T ∪ f a) ((card_union_le _ _).trans (by linarith [hc a]))
      rw [sum_add_distrib, ← mul_sum, ← sum_mul, sum_const, card_univ, nsmul_eq_mul] at hi
      have hm := Nat.mul_le_mul_left L (misses_max h f T (r+1))
      have hh := Nat.mul_le_mul_right (Fintype.card A ^ (r+1)) (gain_card hg T hT)
      have hw : draws (r+1) (miss h f T) = ∑ a, draws r (miss h f (T ∪ f a)) := by
        rw [draws]
        rfl
      rw [← hw] at hi
      rw [pow_succ _ (r+1)]
      linarith only [hi, hm, hh]
    · have hz : (miss h f T) = fun _ => 0 := by
        funext w
        exact ite_eq_right (fun hn => hT ((card_le_card (hits_include f T w)).trans hn))
      rw [hz, draws_const, zero_mul, mul_zero, zero_add]
      exact Nat.mul_le_mul_right _ ht

theorem misses_half {L h : ℕ} {f : A → Finset R}
    (hg : gain L h f) (hc : ∀ a, (f a).card ≤ h)
    (hh : 0 < h) {r : ℕ} (hr : 4*h*Fintype.card A ≤ r*L)
    [Nonempty A] :
    2 * draws r (miss h f ∅) ≤ Fintype.card A ^ r := by
  have hd := misses_drift hg hc r ∅ (by simp)
  rw [card_empty, zero_mul, add_zero, pow_succ] at hd
  have h1 := Nat.mul_le_mul_right (draws r (miss h f ∅)) hr
  apply Nat.le_of_mul_le_mul_right (c := 2*h*Fintype.card A)
  · linarith only [hd,h1]
  · exact Nat.mul_pos (Nat.mul_pos (by decide) hh) Fintype.card_pos

theorem sample [Nonempty A] {L h r : ℕ} (hh : 0 < h)
    (hr : 4*h*Fintype.card A ≤ r*L) (f : B → A → Finset R)
    (hc : ∀ b a, (f b a).card ≤ h) (hg : ∀ b, gain L h (f b))
    (independent : ∀ w : List A, w.length = r →
      Fintype.card B ≤ r + ∑ b, miss h (f b) ∅ w) :
    Fintype.card B ≤ 2*r := by
  have hi := draws_mono r (fun _ : List A => Fintype.card B)
    (fun w => r + ∑ b, miss h (f b) ∅ w) independent
  rw [draws_const, draws_add, draws_const, draws_sum] at hi
  have hm := sum_le_sum (s := (univ : Finset B)) fun b _ =>
    misses_half (hg b) (hc b) hh hr
  rw [← mul_sum, sum_const, card_univ, nsmul_eq_mul] at hm
  apply Nat.le_of_mul_le_mul_right (c := Fintype.card A ^ r)
  · linarith only [hi,hm]
  · exact Nat.pow_pos Fintype.card_pos

theorem rank_scaled [Nonempty A] {l L h r : ℕ} (hh : 0 < h)
    (hl : l ≤ 3*L) (hr : 4*h*Fintype.card A ≤ r*L)
    (hr' : r*L ≤ 4*h*Fintype.card A + L)
    (f : B → A → Finset R)
    (hc : ∀ b a, (f b a).card ≤ h) (hg : ∀ b, gain L h (f b))
    (independent : ∀ w : List A, w.length = r →
      Fintype.card B ≤ r + ∑ b, miss h (f b) ∅ w) :
    Fintype.card B * l ≤ 30*h*Fintype.card A := by
  by_cases hb : Nonempty B
  · obtain ⟨b⟩ := hb
    have hm := (gain_card (hg b) ∅ (by simp)).trans
      (sum_le_sum (s := (univ : Finset A)) (g := fun _ => h)
        (fun a _ => by simpa using hc b a))
    rw [card_empty, zero_mul, add_zero, sum_const, card_univ, nsmul_eq_mul,
      Nat.cast_id] at hm
    have he := Nat.mul_le_mul (sample hh hr f hc hg independent) hl
    linarith only [hm, he, hr']
  · have : IsEmpty B := not_nonempty_iff.mp hb
    simp

#print axioms draws_const
#print axioms draws_mono
#print axioms draws_add
#print axioms draws_sum
#print axioms misses_max
#print axioms hits_include
#print axioms site_gain
#print axioms gain_card
#print axioms misses_drift
#print axioms misses_half
#print axioms sample
#print axioms rank_scaled
end PeriodHits
