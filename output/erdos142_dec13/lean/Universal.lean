import FromReciprocal

/-!
An elementary weighted equivalence for each length. The same set witnesses
all failures of uniform tail convergence for decreasing weights. No OpenAI
conclusion declaration is imported in this file. The separate application
uses the published solution only to instantiate the reciprocal case.
-/
open OAI.Erdos3 Filter
open scoped BigOperators
namespace PrivateAudit

def UniformTail (k : ℕ) (w : ℕ → ℝ) : Prop :=
  ∀ ε > (0 : ℝ), ∃ M : ℕ, ∀ S : Finset ℕ,
    APFree (S : Set ℕ) k → (∀ n ∈ S, M ≤ n) → ∑ n ∈ S, w n < ε

def Down (w : ℕ → ℝ) : Prop := ∀ n m : ℕ, 1 ≤ n → n ≤ m → w m ≤ w n

noncomputable def ternaryWeight (k : ℕ) (w : ℕ → ℝ) (j : ℕ) : ℝ :=
  extremalNumber k (3^j) * w (3^j)

/-- Exact covering estimate for an arbitrary finite set above the cutoff.
A power 3^j belongs to the block beginning at that power. -/
theorem ternary_cover {k : ℕ} (hk : 0 < k) {w : ℕ → ℝ}
    (hp : ∀ i, 0 ≤ w i) (hw : Down w) (S : Finset ℕ)
    (hf : APFree (S : Set ℕ) k) (hS : ∀ i ∈ S, 0 < i) :
    ∑ i ∈ S, w i ≤ 2 * ∑ j ∈ S.image (Nat.log 3), ternaryWeight k w j := by
  have h := Finset.sum_fiberwise_of_maps_to
    (s:=S) (g:=Nat.log 3) (t:=S.image (Nat.log 3))
    (fun i hi => Finset.mem_image_of_mem _ hi) w
  rw [← h, Finset.mul_sum]
  apply Finset.sum_le_sum
  intro j _
  let F := S.filter (fun i => Nat.log 3 i = j)
  have bounds : ∀ i ∈ F, 3^j ≤ i ∧ i < 3^(j+1) := by
    intro i hi
    obtain ⟨hi,hij⟩ := Finset.mem_filter.mp hi
    rw [← hij]
    exact ⟨Nat.pow_log_le_self 3 (hS i hi).ne',Nat.lt_pow_succ_log_self (by decide) i⟩
  have hc : F.card ≤ extremalNumber k (3^j+3^j) := by
    apply card_le_extremalNumber_of_interval (t:=3^j-1)
    · intro i hi
      have h' := bounds i hi
      rw [pow_succ] at h'
      have p : 0 < 3^j := by positivity
      apply Finset.mem_Icc.mpr
      omega
    · apply hf.mono
      exact fun i hi => (Finset.mem_filter.mp hi).1
  have hc' : (F.card : ℝ) ≤ 2 * (extremalNumber k (3^j) : ℝ) := by
    have hh := hc.trans (extremal_subadd hk _ _)
    rw [← two_mul] at hh
    exact_mod_cast hh
  calc
    _ ≤ ∑ _i ∈ F, w (3^j) :=
      Finset.sum_le_sum fun i hi => hw _ _ (by exact Nat.one_le_pow _ _ (by decide))
        (bounds i hi).1
    _ = (F.card:ℝ) * w (3^j) := by rw [Finset.sum_const,nsmul_eq_mul]
    _ ≤ _ := by
      unfold ternaryWeight
      rw [← mul_assoc]
      exact mul_le_mul_of_nonneg_right hc' (hp _)

theorem uniform_of_series {k : ℕ} (hk : 0 < k) {w : ℕ → ℝ}
    (hp : ∀ i, 0 ≤ w i) (hw : Down w)
    (hs : Summable (ternaryWeight k w)) : UniformTail k w := by
  intro ε hε
  obtain ⟨U,hU⟩ := summable_iff_vanishing_norm.mp hs (ε/2) (by positivity)
  let m := U.sup id + 1
  refine ⟨3^m,?_⟩
  intro S hf hS
  have hd : Disjoint (S.image (Nat.log 3)) U := by
    apply Finset.disjoint_left.mpr
    intro j hj h'j
    obtain ⟨i,hi,rfl⟩ := Finset.mem_image.mp hj
    have ht := Finset.le_sup (f:=id) h'j
    have hi' := hS i hi
    have h0 : 0 < 3^m := by positivity
    have hlog := (Nat.le_log_iff_pow_le (by decide : 1 < 3)
      (show i ≠ 0 by omega)).mpr hi'
    change Nat.log 3 i ≤ U.sup id at ht
    unfold m at hlog
    omega
  have h0 : ∀ i ∈ S, 0 < i :=
    fun i hi => lt_of_lt_of_le (by positivity) (hS i hi)
  have he := hU _ hd
  rw [Real.norm_eq_abs] at he
  have hh := lt_of_le_of_lt (le_abs_self _) he
  exact lt_of_le_of_lt (ternary_cover hk hp hw S hf h0) (by linarith only [hh])

theorem summable_of_uniform {k : ℕ} {w : ℕ → ℝ} (hp : ∀ i, 0 ≤ w i)
    (hu : UniformTail k w) (A : Set ℕ) (hf : APFree A k) :
    Summable (A.indicator w) := by
  classical
  rw [summable_iff_vanishing_norm]
  intro ε hε
  obtain ⟨M,hM⟩ := hu ε hε
  refine ⟨Finset.range M,?_⟩
  intro S hd
  let T := S.filter (· ∈ A)
  have ht : APFree (T : Set ℕ) k := by
    apply hf.mono
    exact fun i hi => (Finset.mem_filter.mp hi).2
  have hlo : ∀ i ∈ T, M ≤ i := by
    intro i hi
    by_contra! h
    exact Finset.disjoint_left.mp hd (Finset.mem_filter.mp hi).1 (Finset.mem_range.mpr h)
  have he : ∑ i ∈ S, A.indicator w i = ∑ i ∈ T, w i := by
    unfold T
    rw [Finset.sum_filter]
    simp [Set.indicator]
  rw [he,Real.norm_of_nonneg (Finset.sum_nonneg fun i _ => hp i)]
  exact hM T ht hlo

namespace Witness

/- Block construction repeated locally because the earlier helpers are private. -/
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


theorem witness_blocks {k : ℕ} (hk : 3 ≤ k) :
    ∃ (A : Set ℕ) (B : ℕ → Finset ℕ), APFree A k ∧
      (∀ j, B j ⊆ Finset.Icc (2*3^j+1) (3*3^j)) ∧
      (∀ j, (B j : Set ℕ) ⊆ A) ∧
      (∀ j, (B j).card = extremalNumber k (3^j)) := by
  obtain ⟨B,hB,hf,hc⟩ := exists_blocks hk
  exact ⟨ternaryUnion B, B, union_free hk hB hf, hB, fun j _ hi => ⟨j,hi⟩, hc⟩

private theorem disjoint_blocks {B : ℕ → Finset ℕ}
    (hB : ∀ j, B j ⊆ Finset.Icc (2*3^j+1) (3*3^j)) {m n : ℕ} (h : m ≠ n) :
    Disjoint (B m) (B n) := by
  apply Finset.disjoint_left.mpr
  intro i hm hn
  rcases h.lt_or_gt with h | h
  · have := earlier hB h hm
    have := Finset.mem_Icc.mp (hB n hn)
    omega
  · have := earlier hB h hn
    have := Finset.mem_Icc.mp (hB m hm)
    omega

private theorem cover_one {k : ℕ} (hk : 3 ≤ k) {B : ℕ → Finset ℕ}
    (hB : ∀ j, B j ⊆ Finset.Icc (2*3^j+1) (3*3^j))
    (hc : ∀ j, (B j).card = extremalNumber k (3^j))
    {w : ℕ → ℝ} (hp : ∀ i, 0 ≤ w i) (hw : Down w) (j : ℕ) :
    ternaryWeight k w (j+1) ≤ 3 * ∑ i ∈ B j, w i := by
  have hm : extremalNumber k (3^(j+1)) ≤ 3 * extremalNumber k (3^j) := by
    have h₁ := extremal_subadd (k:=k) (by omega) (3^j+3^j) (3^j)
    have h₂ := extremal_subadd (k:=k) (by omega) (3^j) (3^j)
    rw [pow_succ, show 3^j*3 = 3^j+3^j+3^j by omega]
    omega
  have hr : (extremalNumber k (3^(j+1)) : ℝ) ≤ 3 * (B j).card := by
    rw [hc]
    exact_mod_cast hm
  unfold ternaryWeight
  calc
    _ ≤ 3 * (B j).card * w (3^(j+1)) := mul_le_mul_of_nonneg_right hr (hp _)
    _ = 3 * ∑ _i ∈ B j, w (3^(j+1)) := by
      rw [Finset.sum_const,nsmul_eq_mul,mul_assoc]
    _ ≤ _ := by
      apply mul_le_mul_of_nonneg_left _ (by norm_num)
      apply Finset.sum_le_sum
      intro i hi
      have hi' := Finset.mem_Icc.mp (hB j hi)
      apply hw _ _ (by omega)
      rw [pow_succ,mul_comm]
      exact hi'.2

/-- One free set A dominates every late finite free set, including those
which are far from maximal. The embedded comparison set T is independent
of all the weights. Its upper endpoint never increases. -/
theorem finite_universal (k : ℕ) (hk : 3 ≤ k) :
    ∃ A : Set ℕ, APFree A k ∧
    ∀ (S : Finset ℕ) (M N : ℕ), APFree (S : Set ℕ) k →
     (∀ i ∈ S, 3^(M+1) ≤ i ∧ i ≤ N) →
     ∃ T : Finset ℕ, (T : Set ℕ) ⊆ A ∧ (∀ i ∈ T, 2 * 3^M < i ∧ i ≤ N) ∧
       ∀ w : ℕ → ℝ, (∀ i, 0 ≤ w i) → Down w → ∑ i ∈ S, w i ≤ 6 * ∑ i ∈ T, w i := by
  obtain ⟨A,B,hf,hB,hA,hc⟩ := witness_blocks hk
  refine ⟨A,hf,?_⟩
  intro S M N hfree hbounds
  let J := S.image (Nat.log 3)
  have hj : ∀ j ∈ J, M+1 ≤ j ∧ 3^j ≤ N := by
    intro j hj
    obtain ⟨i,hi,rfl⟩ := Finset.mem_image.mp hj
    have b := hbounds i hi
    have hz : i ≠ 0 := (lt_of_lt_of_le (by positivity) b.1).ne'
    exact ⟨(Nat.le_log_iff_pow_le (by decide) hz).mpr b.1, (Nat.pow_log_le_self 3 hz).trans b.2⟩
  let C := fun j => B (j-1)
  have hd : (J : Set ℕ).PairwiseDisjoint C := by
    intro m hm n hn hne
    apply disjoint_blocks hB
    have := hj m hm
    have := hj n hn
    omega
  refine ⟨J.biUnion C,?_,?_,?_⟩
  · intro i hi
    obtain ⟨j,_,hij⟩ := Finset.mem_biUnion.mp hi
    exact hA (j-1) hij
  · intro i hi
    obtain ⟨j,h',hij⟩ := Finset.mem_biUnion.mp hi
    have d := Finset.mem_Icc.mp (hB (j-1) hij)
    have e := hj j h'
    have l : 3^M ≤ 3^(j-1) := Nat.pow_le_pow_right (by decide) (by omega)
    have r : 3*3^(j-1) = 3^j := by
      rw [mul_comm,← pow_succ, Nat.sub_add_cancel (by omega : 1 ≤ j)]
    omega
  · intro w hp hw
    rw [Finset.sum_biUnion hd]
    have hS : ∀ i ∈ S, 0 < i := fun i hi => lt_of_lt_of_le (by positivity) (hbounds i hi).1
    apply (ternary_cover (by omega : 0 < k) hp hw S hfree hS).trans
    have hh : ∑ j ∈ J, ternaryWeight k w j ≤ 3 * ∑ j ∈ J, ∑ i ∈ C j, w i := by
      rw [Finset.mul_sum]
      apply Finset.sum_le_sum
      intro j hj'
      have hmin := hj j hj'
      have hv := cover_one hk hB hc hp hw (j-1)
      rw [Nat.sub_add_cancel (by omega : 1 ≤ j)] at hv
      exact hv
    change 2 * ∑ j ∈ J, ternaryWeight k w j ≤ _
    linarith only [hh]

theorem series_of_pointwise {k : ℕ} (hk : 3 ≤ k) {w : ℕ → ℝ}
    (hp : ∀ i, 0 ≤ w i) (hw : Down w)
    (hs : ∀ A : Set ℕ, APFree A k → Summable (A.indicator w)) :
    Summable (ternaryWeight k w) := by
  obtain ⟨A,B,hf,hB,hA,hc⟩ := witness_blocks hk
  have ha := hs A hf
  apply (summable_nat_add_iff (f:=ternaryWeight k w) 1).mp
  have hpos : ∀ i, 0 ≤ A.indicator w i := by
    intro i
    by_cases hi : i ∈ A <;> simp [hi,hp]
  apply summable_of_sum_le _ (c := 3 * ∑' i, A.indicator w i)
  · intro S
    have hd : (S : Set ℕ).PairwiseDisjoint B :=
      fun _ _ _ _ h => disjoint_blocks hB h
    calc
      _ ≤ ∑ j ∈ S, 3 * ∑ i ∈ B j, A.indicator w i := by
        apply Finset.sum_le_sum
        intro j _
        apply (cover_one hk hB hc hp hw j).trans
        apply mul_le_mul_of_nonneg_left _ (by norm_num)
        apply Finset.sum_le_sum
        intro i hi
        exact le_of_eq (Set.indicator_of_mem (hA j hi) w).symm
      _ = 3 * ∑ i ∈ S.biUnion B, A.indicator w i := by
        rw [Finset.sum_biUnion hd, Finset.mul_sum]
      _ ≤ _ := mul_le_mul_of_nonneg_left (ha.sum_le_tsum _ (fun i _ => hpos i)) (by norm_num)
  · intro i
    exact mul_nonneg (by positivity) (hp _)

end Witness

theorem weighted_criterion {k : ℕ} (hk : 3 ≤ k) {w : ℕ → ℝ}
    (hp : ∀ i, 0 ≤ w i) (hw : Down w) :
    ((∀ A : Set ℕ, APFree A k → Summable (A.indicator w)) ↔
       Summable (ternaryWeight k w)) ∧
    (Summable (ternaryWeight k w) ↔ UniformTail k w) := by
  have f := uniform_of_series (by omega : 0 < k) hp hw
  have g : UniformTail k w → ∀ A : Set ℕ, APFree A k → Summable (A.indicator w) :=
    fun hu A hf => summable_of_uniform hp hu A hf
  have h := Witness.series_of_pointwise hk hp hw
  exact ⟨⟨h,g ∘ f⟩,⟨f,h ∘ g⟩⟩

theorem qualitative_uniform_iff : ReciprocalProgressionTheorem ↔
    ∀ k : ℕ, 3 ≤ k → UniformTail k (fun n => (n:ℝ)⁻¹) := by
  have hp : ∀ i : ℕ, (0:ℝ) ≤ (i:ℝ)⁻¹ := fun i => by positivity
  have hw : Down (fun i => (i:ℝ)⁻¹) := by
    intro i j hi hj
    apply inv_anti₀
    · exact_mod_cast (show 0 < i by omega)
    · exact_mod_cast hj
  constructor
  · intro h k hk
    apply uniform_of_series (by omega : 0 < k) hp hw
    change Summable (fun n => (extremalNumber k (3^n) : ℝ) * ((3^n : ℕ) : ℝ)⁻¹)
    simpa only [Nat.cast_pow,Nat.cast_ofNat,div_eq_mul_inv] using
      (ternary_summable h k hk)
  · intro h A ha k
    by_contra hf
    let j := max 3 k
    have hfj : APFree A j := fun ap => hf (ap.of_le (le_max_right _ _))
    apply ha
    have hs := summable_of_uniform hp (h j (le_max_left _ _)) A hfj
    convert hs using 1
    funext i
    by_cases hi : i ∈ A <;> simp [reciprocalTerm,hi]

#print axioms Witness.finite_universal
#print axioms weighted_criterion
#print axioms qualitative_uniform_iff

end PrivateAudit
