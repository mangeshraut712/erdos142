import Erdos142.SeparatedBlocks

/-!
Conditional reduction of the all-scale estimate to reciprocal convergence
for each individual progression-free set. We use only natural numbers.
The reciprocal theorem itself is a hypothesis, not proved here.
-/

namespace Erdos142.ReciprocalBridge

open Erdos142.SeparatedBlocks
open Classical

/-- Sum over the positive integers in the interval `(a, a + n]`. -/
def intervalSum (w : Nat → Nat) (a : Nat) : Nat → Nat
  | 0 => 0
  | n + 1 => intervalSum w a n + w (a + (n + 1))

private theorem sumAdd (w : Nat → Nat) (a m n : Nat) :
    intervalSum w a (m + n) = intervalSum w a m + intervalSum w (a + m) n := by
  induction n with
  | zero => simp [intervalSum]
  | succ n ih =>
    rw [← Nat.add_assoc, intervalSum, intervalSum, ih]
    simp only [Nat.add_assoc]

private theorem sumMono (w : Nat → Nat) (a : Nat) {m n : Nat} (h : m ≤ n) :
    intervalSum w a m ≤ intervalSum w a n := by
  conv => rhs; rw [← Nat.add_sub_of_le h, sumAdd]
  exact Nat.le_add_right _ _

noncomputable def indicator (P : Nat → Prop) (x : Nat) : Nat := if P x then 1 else 0

/-- Cardinality of the restriction of `P` to `[1,N]`. -/
noncomputable def count (P : Nat → Prop) (N : Nat) : Nat :=
  intervalSum (indicator P) 0 N

private theorem countLe (P : Nat → Prop) (N : Nat) : count P N ≤ N := by
  unfold count
  induction N with
  | zero => exact Nat.le_refl _
  | succ N ih =>
    rw [intervalSum]
    exact Nat.add_le_add ih (by unfold indicator; split <;> decide)

private theorem maximumExists {f : (Nat → Prop) → Nat}
    {S : (Nat → Prop) → Prop} (hne : ∃ P, S P) (N : Nat)
    (hb : ∀ P, S P → f P ≤ N) : ∃ P, S P ∧ ∀ Q, S Q → f Q ≤ f P := by
  induction N with
  | zero =>
    obtain ⟨P, hp⟩ := hne
    exact ⟨P, hp, fun Q hq => Nat.le_trans (hb Q hq) (Nat.zero_le _)⟩
  | succ N ih =>
    by_cases h : ∃ P, S P ∧ f P = N + 1
    · obtain ⟨P, hp, he⟩ := h
      exact ⟨P, hp, fun Q hq => he.symm ▸ hb Q hq⟩
    · apply ih
      intro P hp
      have hlt : f P ≠ N + 1 := fun he => h ⟨P, hp, he⟩
      have := hb P hp
      omega

private theorem existsExtremizer (k N : Nat) :
    ∃ P, 3 ≤ k → APFree k P ∧ ∀ Q, APFree k Q → count Q N ≤ count P N := by
  by_cases hk : 3 ≤ k
  · have hne : ∃ P, APFree k P := by
      refine ⟨fun _ => False, ?_⟩
      intro _ _ _ h
      exact h 0 (by omega)
    obtain ⟨P, hp⟩ := maximumExists (f := fun Q => count Q N) hne N (fun Q _ => countLe Q N)
    exact ⟨P, fun _ => hp⟩
  · exact ⟨fun _ => False, fun h => False.elim (hk h)⟩

private noncomputable def extremizer (k N : Nat) := choose (existsExtremizer k N)

/-- For `3 ≤ k`, the maximum number of elements of a `k`-AP-free set in
`[1,N]`. Restricting the maximizing predicate to this interval preserves
AP-freeness and the count. -/
noncomputable def r (k N : Nat) := count (extremizer k N) N

theorem extremalSpec {k : Nat} (hk : 3 ≤ k) (N : Nat) :
    APFree k (extremizer k N) ∧ ∀ Q, APFree k Q → count Q N ≤ r k N :=
  choose_spec (existsExtremizer k N) hk

theorem rMono {k x y : Nat} (hk : 3 ≤ k) (h : x ≤ y) : r k x ≤ r k y :=
  Nat.le_trans (sumMono _ 0 h) ((extremalSpec hk y).2 _ (extremalSpec hk x).1)

theorem intervalBound {k : Nat} (hk : 3 ≤ k) {P : Nat → Prop} (hp : APFree k P)
    (a n : Nat) : intervalSum (indicator P) a n ≤ r k n := by
  let Q := fun y => P (a + y)
  have hq : APFree k Q := by
    intro start d hd h
    apply hp (a + start) d hd
    intro i hi
    rw [Nat.add_assoc]
    exact h i hi
  have he : intervalSum (indicator P) a n = count Q n := by
    unfold count
    induction n with
    | zero => rfl
    | succ n ih => rw [intervalSum, intervalSum, ih, Nat.zero_add]; rfl
  exact he.symm ▸ (extremalSpec hk n).2 _ hq

theorem rSplit {k : Nat} (hk : 3 ≤ k) (L : Nat) : r k (4 * L) ≤ 4 * r k L := by
  let P := extremizer k (4 * L)
  have hp : APFree k P := (extremalSpec hk _).1
  have bound (m : Nat) : intervalSum (indicator P) 0 (m * L) ≤ m * r k L := by
    induction m with
    | zero => simp [intervalSum]
    | succ m ih =>
      rw [Nat.succ_mul, Nat.succ_mul, sumAdd]
      exact Nat.add_le_add ih (intervalBound hk hp _ _)
  exact bound 4

/-- One fixed union of translated finite extremizers, independent of all
tail cutoffs and precision parameters. -/
noncomputable def glued (k x : Nat) : Prop :=
  ∃ j y, (extremizer k (4 ^ j) y ∧ 0 < y ∧ y ≤ 4 ^ j) ∧ x = 3 * 4 ^ j + y

theorem gluedAPFree {k : Nat} (hk : 3 ≤ k) : APFree k (glued k) := by
  apply translatedUnionAPFree hk
    (fun j y => extremizer k (4 ^ j) y ∧ 0 < y ∧ y ≤ 4 ^ j)
  · exact fun _ _ h => h.2
  · intro j start d hd h
    exact (extremalSpec hk (4 ^ j)).1 start d hd (fun i hi => (h i hi).1)

theorem gluedPositive {k x : Nat} (h : glued k x) : 0 < x := by
  obtain ⟨_, y, ⟨_, hy, _⟩, rfl⟩ := h
  omega

/-- Integer lower weight for the reciprocal of a point in `P`, using
common denominator `B`. Only positive arguments occur in the sums. -/
noncomputable def weight (P : Nat → Prop) (B x : Nat) : Nat :=
  if P x then B / x else 0

/-- The reciprocal Cauchy criterion in integer form. For each precision
`D`, sufficiently late finite intervals satisfy
`D * ∑_{x ∈ P ∩ (a,a+n]} ⌊B/x⌋ ≤ B` for every common scale `B`.
The usual reciprocal tail bound implies this by rounding down. Conversely,
on any one finite interval one can take a positive common multiple of
its points for `B`, so the rounding loses nothing. -/
def ReciprocalCauchy (P : Nat → Prop) : Prop :=
  ∀ D : Nat, ∃ J : Nat, ∀ a n B : Nat, J ≤ a → D * intervalSum (weight P B) a n ≤ B

private theorem blockLower (k j c : Nat) :
    c * r k (4 ^ j) ≤
      intervalSum (weight (glued k) (c * (4 * 4 ^ j))) (3 * 4 ^ j) (4 ^ j) := by
  let L := 4 ^ j
  let P := extremizer k L
  let w := weight (glued k) (c * (4 * L))
  have term (y : Nat) (hy : 0 < y) (hle : y ≤ L) :
      c * indicator P y ≤ w (3 * L + y) := by
    by_cases hp : P y
    · have hx : glued k (3 * L + y) := ⟨j, y, ⟨hp, hy, hle⟩, rfl⟩
      simp only [indicator, hp, if_true, w, weight, hx, Nat.mul_one]
      exact (Nat.le_div_iff_mul_le (by omega)).2 (Nat.mul_le_mul_left c (by omega))
    · simp [indicator, hp]
  have partialBound (n : Nat) (hle : n ≤ L) :
      c * count P n ≤ intervalSum w (3 * L) n := by
    unfold count
    induction n with
    | zero => simp [intervalSum]
    | succ n ih =>
      rw [intervalSum, intervalSum, Nat.zero_add, Nat.mul_add]
      exact Nat.add_le_add (ih (by omega)) (term _ (by omega) hle)
  exact partialBound L (Nat.le_refl _)

private theorem splitAtBlock (w : Nat → Nat) {a L : Nat} (ha : a ≤ L) :
    intervalSum w a (4 * L - a) =
      intervalSum w a (3 * L - a) + intervalSum w (3 * L) L := by
  have len : 4 * L - a = (3 * L - a) + L := by omega
  have start : a + (3 * L - a) = 3 * L := by omega
  rw [len, sumAdd, start]

/-- With denominator `c * 4^(s+t+1)` the glued set contributes at least
`c * tailNumerator (r k) s t` over `(4^s, 4^(s+t+1)]`. The factor `c`
allows the induction to rescale all earlier blocks simultaneously. -/
theorem gluedTailLower (k s t c : Nat) :
    c * tailNumerator (r k) s t ≤
      intervalSum (weight (glued k) (c * (4 * 4 ^ (s + t)))) (4 ^ s)
        (4 * 4 ^ (s + t) - 4 ^ s) := by
  induction t generalizing c with
  | zero =>
    rw [Nat.add_zero, tailNumerator, splitAtBlock _ (Nat.le_refl _)]
    exact Nat.le_trans (blockLower k s c) (Nat.le_add_left _ _)
  | succ t ih =>
    let L := 4 ^ (s + (t + 1))
    have hL : L = 4 * 4 ^ (s + t) := by
      dsimp only [L]
      rw [← Nat.add_assoc, Nat.pow_succ']
    have hlo : 4 ^ s ≤ L := Nat.pow_le_pow_of_le (by decide) (Nat.le_add_right _ _)
    rw [tailNumerator, Nat.mul_add, splitAtBlock _ hlo]
    apply Nat.add_le_add _ (blockLower k (s + (t + 1)) c)
    let w := weight (glued k) (c * (4 * L))
    have earlier : (c * 4) * tailNumerator (r k) s t ≤
        intervalSum w (4 ^ s) (L - 4 ^ s) := by
      dsimp only [w]
      rw [← Nat.mul_assoc c 4 L, hL]
      exact ih (c * 4)
    rw [← Nat.mul_assoc]
    have hgap : L ≤ 3 * L := Nat.le_mul_of_pos_left L (by decide)
    exact Nat.le_trans earlier (sumMono w _ (Nat.sub_le_sub_right hgap _))

private theorem scaleLower (s : Nat) : s ≤ 4 ^ s := by
  induction s with
  | zero => exact Nat.zero_le _
  | succ s ih =>
    have h : 0 < 4 ^ s := Nat.pow_pos (by decide)
    rw [Nat.pow_succ']
    omega

/-- The Cauchy condition on one set supplies exactly the tail hypothesis
of `SeparatedBlocks.allScalesLittleO`. No uniformity across sets is used. -/
theorem tailsOfGlued {k : Nat} (hc : ReciprocalCauchy (glued k)) :
    ∀ D : Nat, ∃ J : Nat, ∀ s t : Nat, J ≤ s →
      D * tailNumerator (r k) s t ≤ 4 ^ (s + t) := by
  intro D
  obtain ⟨J, hJ⟩ := hc (4 * D)
  refine ⟨J, ?_⟩
  intro s t hs
  have lower := gluedTailLower k s t 1
  simp only [Nat.one_mul] at lower
  have h := hJ (4 ^ s) (4 * 4 ^ (s + t) - 4 ^ s) (4 * 4 ^ (s + t))
    (Nat.le_trans hs (scaleLower s))
  apply Nat.le_of_mul_le_mul_left (c := 4) _ (by decide)
  rw [← Nat.mul_assoc]
  exact Nat.le_trans (Nat.mul_le_mul_left _ lower) h

/-- The conditional logarithmic little-o estimate for the actual extremal
function. The only external input is reciprocal convergence for every
positive `k`-AP-free set, used once on `glued k`. -/
theorem littleOOfReciprocal {k : Nat} (hk : 3 ≤ k)
    (reciprocal : ∀ P : Nat → Prop, (∀ x, P x → 0 < x) → APFree k P → ReciprocalCauchy P) :
    ∀ q : Nat, ∃ J : Nat, ∀ j N : Nat, J ≤ j → 4 ^ j ≤ N → N < 4 ^ (j + 1) →
      q * ((j + 1) * r k N) ≤ N := by
  have hc := reciprocal (glued k) (fun _ h => gluedPositive h) (gluedAPFree hk)
  exact allScalesLittleO (r k) (rMono hk) (rSplit hk) (tailsOfGlued hc)

end Erdos142.ReciprocalBridge
