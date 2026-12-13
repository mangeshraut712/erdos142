import Bridge

/-! # From the qualitative reciprocal theorem to the log-density estimate

A separate route using disjoint blocks. It takes only the qualitative
reciprocal assertion as input. No quantitative density theorem is used.
-/

open OAI.Erdos3 Filter Asymptotics
open scoped BigOperators

namespace PrivateAudit

theorem extremal_subadd {k : ℕ} (hk : 0 < k) (a b : ℕ) :
    extremalNumber k (a+b) ≤ extremalNumber k a + extremalNumber k b := by
  obtain ⟨S, hS, hf, hcard⟩ := exists_extremalSet hk (a+b)
  rw [← hcard, ← Finset.card_filter_add_card_filter_not (s:=S) (fun n => n ≤ a)]
  apply Nat.add_le_add
  · apply card_le_extremalNumber
    · intro n hn
      obtain ⟨hn, ha⟩ := Finset.mem_filter.mp hn
      exact Finset.mem_Icc.mpr ⟨(Finset.mem_Icc.mp (hS hn)).1, ha⟩
    · apply hf.mono
      exact fun n hn => (Finset.mem_filter.mp hn).1
  · apply card_le_extremalNumber_of_interval (t := a)
    · intro n hn
      obtain ⟨hn, ha⟩ := Finset.mem_filter.mp hn
      exact Finset.mem_Icc.mpr ⟨by omega, (Finset.mem_Icc.mp (hS hn)).2⟩
    · apply hf.mono
      exact fun n hn => (Finset.mem_filter.mp hn).1

/-- As a function of the exponent the density is antitone at powers of three. -/
theorem ternary_antitone {k : ℕ} (hk : 0 < k) :
    Antitone (fun j : ℕ => (extremalNumber k (3 ^ j) : ℝ) / 3 ^ j) := by
  apply antitone_nat_of_succ_le
  intro j
  let n : ℕ := 3^j
  have h : extremalNumber k (3^(j+1)) ≤ 3 * extremalNumber k (3^j) := by
    rw [pow_succ, show 3^j*3 = n+n+n by unfold n; omega]
    have h₁ := extremal_subadd hk (n+n) n
    have h₂ := extremal_subadd hk n n
    change _ ≤ 3 * extremalNumber k n
    omega
  have hc : (extremalNumber k (3^(j+1)) : ℝ) ≤ 3 * (extremalNumber k (3^j) : ℝ) := by
    exact_mod_cast h
  refine (div_le_div_of_nonneg_right hc (by positivity : (0:ℝ) ≤ 3 ^ (j+1))).trans ?_
  rw [pow_succ, mul_comm ((3 : ℝ)^j), mul_div_mul_left _ _ (by norm_num : (3:ℝ) ≠ 0)]

/-- All chosen blocks lie in (2·3^n, 3·3^n], leaving separating gaps. -/
private def ternaryUnion (B : ℕ → Finset ℕ) : Set ℕ :=
  {x | ∃ n, x ∈ B n}

private theorem earlier {B : ℕ → Finset ℕ}
    (hB : ∀ n, B n ⊆ Finset.Icc (2*3^n+1) (3*3^n))
    {m n i : ℕ} (hm : m < n) (hi : i ∈ B m) : i ≤ 3^n := by
  apply le_trans (Finset.mem_Icc.mp (hB m hi)).2
  rw [mul_comm, ← pow_succ]
  exact Nat.pow_le_pow_right (by decide) hm

private theorem block_or_small {B : ℕ → Finset ℕ}
    (hB : ∀ n, B n ⊆ Finset.Icc (2*3^n+1) (3*3^n))
    {i y n : ℕ} (hi : i ∈ ternaryUnion B) (hiy : i ≤ y) (hy : y ∈ B n) :
    i ≤ 3^n ∨ (i ∈ B n ∧ 2*3^n < i) := by
  obtain ⟨m, hm⟩ := hi
  rcases lt_trichotomy m n with h | rfl | h
  · exact .inl (earlier hB h hm)
  · exact .inr ⟨hm,(Finset.mem_Icc.mp (hB _ hm)).1⟩
  · have := earlier hB h hy
    have := (Finset.mem_Icc.mp (hB m hm)).1
    omega

private theorem union_free {B : ℕ → Finset ℕ} {k : ℕ} (hk : 3 ≤ k)
    (hB : ∀ n, B n ⊆ Finset.Icc (2*3^n+1) (3*3^n))
    (hf : ∀ n, APFree (B n : Set ℕ) k) : APFree (ternaryUnion B) k := by
  rintro ⟨a,d,hd,h⟩
  obtain ⟨n, hn⟩ := h (k-1) (by omega)
  have hlast := Finset.mem_Icc.mp (hB n hn)
  have hp : ∀ i < k, a+i*d ≤ 3^n ∨
      (a+i*d ∈ B n ∧ 2*3^n < a+i*d) := by
    intro i hi
    exact block_or_small hB (h i hi)
      (Nat.add_le_add_left (Nat.mul_le_mul_right d (show i ≤ k-1 by omega)) _) hn
  have hdsmall : d ≤ 3^n := by
    have step : (k-1)*d = (k-2)*d + d := by
      rw [show k-1 = k-2+1 by omega,Nat.succ_mul]
    have prev := hp (k-2) (by omega)
    have ge := Nat.mul_le_mul_right d (show 1 ≤ k-2 by omega)
    rw [one_mul] at ge
    omega
  have ha : 3^n < a := by
    by_contra! hsmall
    have all : ∀ i, i < k → a+i*d ≤ 3^n := by
      intro i
      induction i with
      | zero => simpa using fun _ : 0 < k => hsmall
      | succ i ih =>
          intro hi
          have hprev := ih (by omega)
          have hnext := hp (i+1) hi
          rw [Nat.succ_mul] at hnext ⊢
          omega
    have := all (k-1) (by omega)
    omega
  exact hf n ⟨a,d,hd,fun i hi => ((hp i hi).resolve_left (by omega)).1⟩

private theorem exists_blocks {k : ℕ} (hk : 3 ≤ k) :
    ∃ B : ℕ → Finset ℕ, (∀ n, B n ⊆ Finset.Icc (2*3^n+1) (3*3^n)) ∧
      (∀ n, APFree (B n : Set ℕ) k) ∧
      ∀ n, (B n).card = extremalNumber k (3^n) := by
  choose S hs hf hc using fun n : ℕ => exists_extremalSet (k:=k) (by omega) (3^n)
  let B := fun n => (S n).image (fun x => 2*3^n+x)
  refine ⟨B,?_,?_,?_⟩
  · intro n y hy
    obtain ⟨x,hx,rfl⟩ := Finset.mem_image.mp hy
    have := Finset.mem_Icc.mp (hs n hx)
    apply Finset.mem_Icc.mpr
    omega
  · rintro n ⟨a,d,hd,h⟩
    obtain ⟨x,hx,h0⟩ := Finset.mem_image.mp (h 0 (by omega))
    simp only [Nat.zero_mul, Nat.add_zero] at h0
    refine hf n ⟨x,d,hd,?_⟩
    intro i hi
    obtain ⟨y,hy,he⟩ := Finset.mem_image.mp (h i hi)
    have : y = x+i*d := by omega
    exact this ▸ hy
  · intro n
    unfold B
    rw [Finset.card_image_of_injective _ (fun _ _ h => Nat.add_left_cancel h)]
    exact hc n

/-- Packing extremizers into a single infinite set extracts convergence at
all powers of 3 from the qualitative reciprocal-sum assertion. -/
theorem ternary_summable (recip : ReciprocalProgressionTheorem)
    (k : ℕ) (hk : 3 ≤ k) :
    Summable (fun n : ℕ => (extremalNumber k (3^n) : ℝ) / 3^n) := by
  obtain ⟨B,hB,hf,hc⟩ := exists_blocks hk
  let A := ternaryUnion B
  have hsum : Summable (reciprocalTerm A) := by
    by_contra h
    exact union_free hk hB hf (recip A h k)
  have hpos : ∀ i, 0 ≤ reciprocalTerm A i := by
    intro i
    unfold reciprocalTerm
    split <;> positivity
  have hblock : ∀ n, (extremalNumber k (3^n) : ℝ) / 3^n ≤
      3 * (∑ i ∈ B n, reciprocalTerm A i) := by
    intro n
    have hineq : ∀ i ∈ B n, ((3:ℝ) * 3^n)⁻¹ ≤ reciprocalTerm A i := by
      intro i hi
      have hiA : i ∈ A := ⟨n,hi⟩
      have h := Finset.mem_Icc.mp (hB n hi)
      have h₁ : 0 < (i : ℝ) := by exact_mod_cast (show 0 < i by omega)
      have h₂ : (i : ℝ) ≤ 3 * 3^n := by exact_mod_cast h.2
      simp only [reciprocalTerm,hiA]
      exact inv_anti₀ h₁ h₂
    calc
      _ = 3 * ∑ _i ∈ B n, ((3:ℝ) * 3^n)⁻¹ := by
          rw [Finset.sum_const,nsmul_eq_mul,hc]
          field_simp
      _ ≤ _ := mul_le_mul_of_nonneg_left (Finset.sum_le_sum hineq) (by norm_num)
  apply summable_of_sum_le (fun n => by positivity) (c := 3 * ∑' i, reciprocalTerm A i)
  intro S
  have hd : (↑S : Set ℕ).PairwiseDisjoint B := by
    intro m _ n _ hne
    apply Finset.disjoint_left.mpr
    intro i hm hn
    rcases hne.lt_or_gt with h|h
    · have := earlier hB h hm
      have := Finset.mem_Icc.mp (hB n hn)
      omega
    · have := earlier hB h hn
      have := Finset.mem_Icc.mp (hB m hm)
      omega
  calc
    _ ≤ ∑ n ∈ S, 3 * ∑ i ∈ B n, reciprocalTerm A i :=
      Finset.sum_le_sum fun n _ => hblock n
    _ = 3 * ∑ i ∈ S.biUnion B, reciprocalTerm A i := by
      rw [Finset.sum_biUnion hd,Finset.mul_sum]
    _ ≤ _ := mul_le_mul_of_nonneg_left
      (hsum.sum_le_tsum _ fun i _ => hpos i) (by norm_num)

/-- The proof uses only summability and monotonicity along one geometric
sequence. The cutoff may depend on k and on the requested relative error. -/
theorem logarithmic_from_series {k : ℕ} (hk : 0 < k)
    (hs : Summable (fun n : ℕ => (extremalNumber k (3^n) : ℝ) / 3^n)) :
    (fun N : ℕ => (extremalNumber k N : ℝ)) =o[atTop]
    (fun N : ℕ => (N : ℝ) / (N : ℝ).log) := by
  let a := fun n : ℕ => (extremalNumber k (3^n) : ℝ) / 3^n
  have hp : ∀ n, 0 ≤ a n := fun n => by unfold a; positivity
  have h3 := Real.log_pos (show (1:ℝ)<3 by norm_num)
  apply IsLittleO.of_bound
  intro ε hε
  obtain ⟨S,hS⟩ := summable_iff_vanishing_norm.mp hs (ε/(6*Real.log 3)) (by positivity)
  let M := S.sup id + 1
  filter_upwards [eventually_ge_atTop (3^(2*M)), eventually_ge_atTop 2] with N hN hN2
  have hNp : 0 < (N:ℝ) := by exact_mod_cast (show 0 < N by omega)
  have hlog := Real.log_pos (show (1:ℝ)<N by exact_mod_cast (show 1 < N by omega))
  let j := Nat.log 3 N
  have hM : 2*M ≤ j := (Nat.le_log_iff_pow_le (by decide : 1 < 3)
      (show N ≠ 0 by omega)).mpr hN
  let T := Finset.Ico M (j+1)
  have hd : Disjoint T S := by
    apply Finset.disjoint_left.mpr
    intro i hi hiS
    have h₁ : M ≤ i := (Finset.mem_Ico.mp hi).1
    have h₂ : i ≤ S.sup id := Finset.le_sup (f:=id) hiS
    unfold M at h₁
    omega
  have hs₁ : ∑ i ∈ T, a i ≤ ε/(6*Real.log 3) := by
    refine le_trans (le_abs_self _) ?_
    rw [← Real.norm_eq_abs]
    exact (hS T hd).le
  have count : (j:ℝ)+1 ≤ 2*(T.card:ℝ) := by
    have hj : j+1 ≤ 2*T.card := by
      unfold T
      rw [Nat.card_Ico]
      omega
    exact_mod_cast hj
  have bound : ((j:ℝ)+1)*a (j+1) ≤ 2*(ε/(6*Real.log 3)) := by
    apply le_trans (mul_le_mul_of_nonneg_right count (hp _))
    rw [mul_assoc]
    apply mul_le_mul_of_nonneg_left _ (by norm_num)
    calc
      _ = ∑ _i ∈ T, a (j+1) := by rw [Finset.sum_const,nsmul_eq_mul]
      _ ≤ ∑ i ∈ T, a i := Finset.sum_le_sum fun i hi =>
            ternary_antitone hk (Finset.mem_Ico.mp hi).2.le
      _ ≤ _ := hs₁
  have lo : (3:ℝ)^j ≤ N := by
    exact_mod_cast (Nat.pow_log_le_self 3 (show N ≠ 0 by omega))
  have up : N ≤ 3^(j+1) := (Nat.lt_pow_succ_log_self (by decide : 1 < 3) N).le
  have hu : (N:ℝ) ≤ (3:ℝ)^(j+1) := by exact_mod_cast up
  have hln : Real.log N ≤ ((j:ℝ)+1)*Real.log 3 := by
    simpa only [Real.log_pow,Nat.cast_add,Nat.cast_one] using Real.log_le_log hNp hu
  have he : (extremalNumber k N:ℝ) ≤ a (j+1)*(N*3) := by
    calc
      _ ≤ (extremalNumber k (3^(j+1)):ℝ) := by
            exact_mod_cast (extremalNumber_mono (k:=k) up)
      _ = a (j+1)*((3:ℝ)^(j+1)) := by
            unfold a
            rw [div_mul_cancel₀ _ (by positivity)]
      _ ≤ _ := by
            apply mul_le_mul_of_nonneg_left _ (hp _)
            rw [pow_succ]
            exact mul_le_mul_of_nonneg_right lo (by norm_num)
  rw [Real.norm_of_nonneg (by positivity),Real.norm_of_nonneg (by positivity)]
  rw [← mul_div_assoc]
  apply (le_div_iff₀ hlog).mpr
  calc
    _ ≤ a (j+1)*(N*3)*(((j:ℝ)+1)*Real.log 3) :=
        mul_le_mul he hln hlog.le (mul_nonneg (hp _) (by positivity))
    _ = (((j:ℝ)+1)*a (j+1)) * (N*3*Real.log 3) := by ring
    _ ≤ 2*(ε/(6*Real.log 3))*(N*3*Real.log 3) :=
        mul_le_mul_of_nonneg_right bound (by positivity)
    _ = ε*N := by field_simp; ring

/-- In particular the qualitative reciprocal theorem alone implies the
logarithmic variant in the exact Formal Conjectures formulation. -/
theorem logarithmic_from_reciprocal (recip : ReciprocalProgressionTheorem)
    (k : ℕ) (hk : 1 < k) :
    (fun N => (Set.IsAPOfLengthFree.maxCard k N : ℝ)) =o[atTop]
    (fun N : ℕ => (N : ℝ) / (N : ℝ).log) := by
  let l := max 3 k
  have h : 3 ≤ l := le_max_left _ _
  have hlim := logarithmic_from_series (k:=l) (by omega) (ternary_summable recip l h)
  apply IsLittleO.of_bound
  intro ε hε
  filter_upwards [hlim.bound hε] with N hN
  refine le_trans ?_ hN
  rw [Real.norm_of_nonneg (by positivity),Real.norm_of_nonneg (by positivity)]
  exact_mod_cast maxCard_le hk (show k ≤ l from le_max_right _ _) N

#print axioms ternary_summable
#print axioms logarithmic_from_reciprocal
end PrivateAudit
