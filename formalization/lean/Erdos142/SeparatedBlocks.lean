import Lean

/-!
The intervals `(3 * 4 ^ j, 4 * 4 ^ j]` separate arithmetic progressions of
length at least three. This file uses the Lean standard distribution only.
-/

namespace Erdos142.SeparatedBlocks

/-- The integer support of the translate `3 * 4 ^ j + [1, 4 ^ j]`. -/
def InBlock (j x : Nat) : Prop := 3 * 4 ^ j < x ∧ x ≤ 4 * 4 ^ j

private theorem fourPowMono {i j : Nat} (h : i ≤ j) : 4 ^ i ≤ 4 ^ j := by
  exact Nat.pow_le_pow_of_le (by decide) h

private theorem earlierPoint {i j x : Nat} (hi : i < j) (hx : InBlock i x) :
    x ≤ 4 ^ j := by
  have hpow := fourPowMono (i := i + 1) (j := j) hi
  rw [Nat.pow_succ] at hpow
  have := hx.2
  omega

private theorem blockUnique {i j x : Nat} (hi : InBlock i x) (hj : InBlock j x) :
    i = j := by
  by_cases h : i < j
  · have := earlierPoint h hi
    have := hj.1
    omega
  · by_cases h' : j < i
    · have := earlierPoint h' hj
      have := hi.1
      omega
    · omega

private theorem earlierOrSame {i j x : Nat} (hx : InBlock i x) (hle : x ≤ 4 * 4 ^ j) :
    x ≤ 4 ^ j ∨ InBlock j x := by
  by_cases h : i < j
  · exact Or.inl (earlierPoint h hx)
  · by_cases h' : i = j
    · exact Or.inr (h' ▸ hx)
    · have hpow := fourPowMono (i := j + 1) (j := i) (by omega)
      rw [Nat.pow_succ] at hpow
      have := hx.1
      omega

/-- A triple from the union whose largest point belongs to block `j` is
contained in that block, including when the common difference is zero. -/
theorem tripleInTopBlock {j x d : Nat}
    (hx : ∃ i, InBlock i x) (hy : ∃ i, InBlock i (x + d))
    (hz : InBlock j (x + d + d)) : InBlock j x ∧ InBlock j (x + d) := by
  obtain ⟨i, hx⟩ := hx
  obtain ⟨k, hy⟩ := hy
  have hlo := hz.1
  have hhi := hz.2
  rcases earlierOrSame (j := j) hy (by omega) with h | hy'
  · omega
  · rcases earlierOrSame (j := j) hx (by omega) with h | hx'
    · have := hy'.1
      omega
    · exact ⟨hx', hy'⟩

/-- All terms of a progression of length `n + 3` in the union belong to
its final term's block. The induction strips off that final term. -/
theorem progressionInTopBlock {j d : Nat} {f : Nat → Nat}
    (hstep : ∀ i, f (i + 1) = f i + d) (n : Nat)
    (hall : ∀ i, i ≤ n + 2 → ∃ k, InBlock k (f i))
    (htop : InBlock j (f (n + 2))) : ∀ i, i ≤ n + 2 → InBlock j (f i) := by
  have lastThree (m : Nat) (hx : ∃ k, InBlock k (f m))
      (hy : ∃ k, InBlock k (f (m + 1))) (hz : InBlock j (f (m + 2))) :
      InBlock j (f m) ∧ InBlock j (f (m + 1)) := by
    rw [hstep m] at hy ⊢
    rw [hstep (m + 1), hstep m] at hz
    exact tripleInTopBlock hx hy hz
  induction n with
  | zero =>
    have h := lastThree 0 (hall 0 (by decide)) (hall 1 (by decide)) htop
    intro i hi
    have : i = 0 ∨ i = 1 ∨ i = 2 := by omega
    rcases this with rfl | rfl | rfl
    · exact h.1
    · exact h.2
    · exact htop
  | succ n ih =>
    have h := lastThree (n + 1) (hall _ (by omega)) (hall _ (by omega)) htop
    have hprefix := ih (fun i hi => hall i (by omega)) h.2
    intro i hi
    by_cases hin : i ≤ n + 2
    · exact hprefix i hin
    · have heq : i = n + 1 + 2 := by omega
      simpa only [heq] using htop

/-- `P` excludes every nonconstant increasing `k`-term progression in `Nat`. -/
def APFree (k : Nat) (P : Nat → Prop) : Prop :=
  ∀ start d : Nat, 0 < d → ¬ (∀ i, i < k → P (start + i * d))

/-- Arbitrary `k`-AP-free subsets of the separated blocks have a
`k`-AP-free infinite union. -/
theorem unionAPFree {k : Nat} (hk : 3 ≤ k) (selected : Nat → Nat → Prop)
    (support : ∀ j x, selected j x → InBlock j x)
    (free : ∀ j, APFree k (selected j)) :
    APFree k (fun x => ∃ j, selected j x) := by
  intro start d hd hprog
  let f := fun i => start + i * d
  have hstep (i : Nat) : f (i + 1) = f i + d := by simp [f, Nat.add_mul, Nat.add_assoc]
  let n := k - 3
  have hn : n + 3 = k := by
    dsimp [n]
    omega
  obtain ⟨top, htop⟩ := hprog (n + 2) (by omega)
  have hall (i : Nat) (hi : i ≤ n + 2) : ∃ j, InBlock j (f i) := by
    obtain ⟨j, hx⟩ := hprog i (by omega)
    exact ⟨j, support j _ hx⟩
  have same := progressionInTopBlock hstep n hall (support top _ htop)
  apply free top start d hd
  intro i hi
  obtain ⟨j, hj⟩ := hprog i hi
  have heq := blockUnique (support j _ hj) (same i (by omega))
  exact heq ▸ hj

/-- Translating each `A j ⊆ [1,4 ^ j]` by `3 * 4 ^ j` gives the concrete
union used to glue the finite extremizers in the reciprocal-sum argument. -/
theorem translatedUnionAPFree {k : Nat} (hk : 3 ≤ k) (A : Nat → Nat → Prop)
    (bounded : ∀ j y, A j y → 0 < y ∧ y ≤ 4 ^ j)
    (free : ∀ j, APFree k (A j)) :
    APFree k (fun x => ∃ j y, A j y ∧ x = 3 * 4 ^ j + y) := by
  apply unionAPFree hk (fun j x => ∃ y, A j y ∧ x = 3 * 4 ^ j + y)
  · intro j x hx
    obtain ⟨y, hy, rfl⟩ := hx
    obtain ⟨hpos, hle⟩ := bounded j y hy
    unfold InBlock
    omega
  · intro j start d hd hprog
    obtain ⟨y, _, heq⟩ := hprog 0 (by omega)
    simp only [Nat.zero_mul, Nat.add_zero] at heq
    apply free j y d hd
    intro i hi
    obtain ⟨z, hz, hzi⟩ := hprog i hi
    have heqz : z = y + i * d := by omega
    exact heqz ▸ hz

/-- The finite sum of `r(4^i)/4^i` from `i = s` through `i = s+t`,
multiplied by its common denominator `4^(s+t)`. -/
def tailNumerator (r : Nat → Nat) (s : Nat) : Nat → Nat
  | 0 => r (4 ^ s)
  | t+1 => 4 * tailNumerator r s t + r (4 ^ (s + (t + 1)))

/-- Each normalized density on the given tail dominates its final density.
The hypothesis comes from splitting an interval of length `4L` into four. -/
theorem tailDominatesLast (r : Nat → Nat) (split : ∀ L, r (4 * L) ≤ 4 * r L)
    (s t : Nat) : (t + 1) * r (4 ^ (s + t)) ≤ tailNumerator r s t := by
  induction t with
  | zero => simp [tailNumerator]
  | succ t ih =>
    let last := r (4 ^ (s + (t + 1)))
    have hlast : last ≤ 4 * r (4 ^ (s + t)) := by
      simpa only [last, ← Nat.add_assoc, Nat.pow_succ'] using split (4 ^ (s + t))
    change (t + 1 + 1) * last ≤ 4 * tailNumerator r s t + last
    rw [Nat.succ_mul]
    apply Nat.add_le_add_right
    calc (t + 1) * last ≤ (t + 1) * (4 * r (4 ^ (s + t))) := Nat.mul_le_mul_left _ hlast
      _ = 4 * ((t + 1) * r (4 ^ (s + t))) := by ac_rfl
      _ ≤ 4 * tailNumerator r s t := Nat.mul_le_mul_left _ ih

/-- A finite all-scale estimate. If the normalized tail from `s` through
`j+1` has sum at most `E/D`, and contains at least half of those scales,
then `(j+1) r(N)/N ≤ 8 E/D` throughout `[4^j, 4^(j+1))` (for `D>0`). -/
theorem boundFromHalfTail (r : Nat → Nat) (mono : ∀ {x y : Nat}, x ≤ y → r x ≤ r y)
    (split : ∀ L, r (4 * L) ≤ 4 * r L) (j N s t E D : Nat)
    (hlo : 4 ^ j ≤ N) (hhi : N < 4 ^ (j + 1))
    (hend : s + t = j + 1) (hlength : j + 1 ≤ 2 * (t + 1))
    (htail : D * tailNumerator r s t ≤ E * 4 ^ (s + t)) :
    D * ((j + 1) * r N) ≤ 8 * (E * N) := by
  have hcount : (t + 1) * r N ≤ tailNumerator r s t := by
    apply Nat.le_trans (Nat.mul_le_mul_left _ (mono (Nat.le_of_lt hhi)))
    simpa only [hend] using tailDominatesLast r split s t
  have hhalf : (j + 1) * r N ≤ 2 * tailNumerator r s t := by
    calc (j + 1) * r N ≤ (2 * (t + 1)) * r N := Nat.mul_le_mul_right _ hlength
      _ = 2 * ((t + 1) * r N) := Nat.mul_assoc _ _ _
      _ ≤ 2 * tailNumerator r s t := Nat.mul_le_mul_left _ hcount
  have hpow : 4 ^ (s + t) ≤ 4 * N := by
    rw [hend, Nat.pow_succ']
    exact Nat.mul_le_mul_left _ hlo
  calc D * ((j + 1) * r N) ≤ D * (2 * tailNumerator r s t) := Nat.mul_le_mul_left _ hhalf
    _ = 2 * (D * tailNumerator r s t) := by ac_rfl
    _ ≤ 2 * (E * 4 ^ (s + t)) := Nat.mul_le_mul_left _ htail
    _ ≤ 2 * (E * (4 * N)) := Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ hpow)
    _ = 8 * (E * N) := by change _ = (2 * 4) * (E * N); ac_rfl

/-- The integer epsilon criterion for `(j+1) r(N)/N → 0` over all scales.
The only analytic assumption is the Cauchy tail bound on the geometric
series of normalized extremal counts, expressed with cleared denominators. -/
theorem allScalesLittleO (r : Nat → Nat) (mono : ∀ {x y : Nat}, x ≤ y → r x ≤ r y)
    (split : ∀ L, r (4 * L) ≤ 4 * r L)
    (tails : ∀ D : Nat, ∃ J : Nat, ∀ s t : Nat, J ≤ s →
      D * tailNumerator r s t ≤ 4 ^ (s + t)) :
    ∀ q : Nat, ∃ J : Nat, ∀ j N : Nat, J ≤ j → 4 ^ j ≤ N → N < 4 ^ (j + 1) →
      q * ((j + 1) * r N) ≤ N := by
  intro q
  obtain ⟨J, hJ⟩ := tails (8 * q)
  refine ⟨2 * J, ?_⟩
  intro j N hj hlo hhi
  let s := (j + 1) / 2
  let t := j + 1 - s
  have hs : J ≤ s := by dsimp [s]; omega
  have hend : s + t = j + 1 := by dsimp [t, s]; omega
  have hlength : j + 1 ≤ 2 * (t + 1) := by dsimp [t, s]; omega
  have htail := hJ s t hs
  have h := boundFromHalfTail r mono split j N s t 1 (8 * q) hlo hhi hend hlength
    (by simpa only [Nat.one_mul] using htail)
  apply Nat.le_of_mul_le_mul_left (c := 8) _ (by decide)
  simpa only [Nat.one_mul, Nat.mul_assoc] using h

end Erdos142.SeparatedBlocks
