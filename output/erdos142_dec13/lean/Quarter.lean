import Universal

/-!
A comparison on every truncated tail simultaneously. From the same ternary
blocks one gets the factor four, with no additive error. The combinatorial
intermediate result compares the count with the actual extremal function
at each truncated prefix, before any weight is chosen.
-/

open OAI.Erdos3
open scoped BigOperators
namespace PrivateAudit.Quarter
noncomputable section
open Classical

def cut (A : Set ℕ) (M n : ℕ) :=
  (Finset.Icc (2 * 3^M + 1) n).filter (· ∈ A)

theorem cut_mem {A : Set ℕ} {M n i : ℕ} :
    i ∈ cut A M n ↔ 2 * 3^M < i ∧ i ≤ n ∧ i ∈ A := by
  simp only [cut, Finset.mem_filter, Finset.mem_Icc, Nat.add_one_le_iff, and_assoc]

private theorem transfer {A : Set ℕ} {k : ℕ} (hf : APFree A k)
    {B : ℕ → Finset ℕ}
    (hB : ∀ j, B j ⊆ Finset.Icc (2*3^j+1) (3*3^j))
    (hA : ∀ j, (B j : Set ℕ) ⊆ A)
    (hc : ∀ j, (B j).card = extremalNumber k (3^j))
    {M j n : ℕ} (hj : M ≤ j) (hn : 3^j ≤ n) :
    (cut A M (3^j)).card + extremalNumber k (3^j) ≤
    (cut A M n).card + extremalNumber k (3^j - (n-2*3^j)) := by
  let I := (B j).filter (fun i => i ≤ n)
  let J := (B j).filter (fun i => ¬ i ≤ n)
  have h0 : I.card + J.card = extremalNumber k (3^j) := by
    simpa only [I, J, hc] using
      (Finset.card_filter_add_card_filter_not (s:=B j) (fun i => i ≤ n))
  have hm : 3^M ≤ 3^j := Nat.pow_le_pow_right (by decide) hj
  have hd : Disjoint (cut A M (3^j)) I := by
    apply Finset.disjoint_left.mpr
    intro a ha hi
    have := (cut_mem.mp ha).2.1
    have h := Finset.mem_Icc.mp (hB j (Finset.mem_filter.mp hi).1)
    omega
  have hs : cut A M (3^j) ∪ I ⊆ cut A M n := by
    intro a ha
    apply cut_mem.mpr
    rcases Finset.mem_union.mp ha with h | h
    · obtain ⟨hl,hu,h'⟩ := cut_mem.mp h
      exact ⟨hl,hu.trans hn,h'⟩
    · obtain ⟨hi,hu⟩ := Finset.mem_filter.mp h
      have hl := Finset.mem_Icc.mp (hB j hi)
      exact ⟨by omega,hu,hA j hi⟩
  have hi := Finset.card_le_card hs
  rw [Finset.card_union_of_disjoint hd] at hi
  have hj' : J.card ≤ extremalNumber k (3^j - (n-2*3^j)) := by
    apply card_le_extremalNumber_of_interval (t:=max n (2*3^j))
    · intro a ha
      obtain ⟨hi,hu⟩ := Finset.mem_filter.mp ha
      have hl := Finset.mem_Icc.mp (hB j hi)
      apply Finset.mem_Icc.mpr
      omega
    · exact hf.mono fun a ha => hA j (Finset.mem_filter.mp ha).1
  omega

/-- Splitting an interval one power higher adds at most two blocks. -/
private theorem complementary {k : ℕ} (hk : 0 < k) {m x : ℕ} (_hm : 0 < m)
    (hx : x < 3*m) {d : ℕ}
    (h : ∀ y < m, extremalNumber k (y+1) + extremalNumber k (m-y) ≤ d) :
    extremalNumber k (x+1) + extremalNumber k (3*m-x) ≤ d+2*extremalNumber k m := by
  have two (a : ℕ) : extremalNumber k (a+2*m) ≤
      extremalNumber k a + 2*extremalNumber k m := by
    have h₁ := extremal_subadd hk (a+m) m
    have h₂ := extremal_subadd hk a m
    rw [show a+2*m=a+m+m by omega]
    omega
  by_cases ha : x < m
  · have h₀ := h x ha
    have h₁ := two (m-x)
    rw [show 3*m-x=m-x+2*m by omega]
    omega
  by_cases hb : x < 2*m
  · have h₀ := h (x-m) (by omega)
    have h₁ := extremal_subadd hk (x-m+1) m
    have h₂ := extremal_subadd hk (m-(x-m)) m
    rw [show x+1=x-m+1+m by omega, show 3*m-x=m-(x-m)+m by omega]
    omega
  have h₀ := h (x-2*m) (by omega)
  have h₁ := two (x-2*m+1)
  rw [show x+1=x-2*m+1+2*m by omega, show 3*m-x=m-(x-2*m) by omega]
  omega

private theorem invariants {k M : ℕ} (hk : 0 < k) {P : ℕ → ℕ}
    (hP : ∀ j, M ≤ j → P j + extremalNumber k (3^j) ≤ P (j+1))
    {j : ℕ} (hj : M ≤ j) :
    (∀ x < 3^j, extremalNumber k (x+1) + extremalNumber k (3^j-x) ≤
                    2*P j + 2*extremalNumber k (3^M)) ∧
    (M < j → extremalNumber k (3^j-3*3^M) + 2*extremalNumber k (3^M) ≤ 2*P j) := by
  induction j, hj using Nat.le_induction with
  | base =>
    constructor
    · intro x hx
      have h₁ := extremalNumber_mono (k:=k) (show x+1 ≤ 3^M by omega)
      have h₂ := extremalNumber_mono (k:=k) (show 3^M-x ≤ 3^M by omega)
      omega
    · omega
  | succ j hj ih =>
    have hp := hP j hj
    rw [show 3^(j+1)=3*3^j by rw [pow_succ, mul_comm]]
    constructor
    · intro x hx
      have hc := complementary hk (by positivity : 0 < 3^j) hx ih.1
      omega
    · intro _
      rcases hj.eq_or_lt with h | h
      · subst j
        rw [Nat.sub_self]
        have := extremalNumber_le k 0
        omega
      have hm : 3*3^M ≤ 3^j := by
        rw [mul_comm, ← pow_succ]
        exact Nat.pow_le_pow_right (by decide) h
      have h₀ := ih.2 h
      have h₁ := extremal_subadd hk (3^j-3*3^M) (3^j+3^j)
      have h₂ := extremal_subadd hk (3^j) (3^j)
      rw [show 3*3^j-3*3^M=3^j-3*3^M+(3^j+3^j) by omega]
      omega

theorem four_prefix (k : ℕ) (hk : 3 ≤ k) :
    ∃ A : Set ℕ, APFree A k ∧
    ∀ M n : ℕ, extremalNumber k (n+1-3^(M+1)) ≤ 4*(cut A M n).card := by
  obtain ⟨A,B,hf,hB,hA,hc⟩ := Witness.witness_blocks hk
  refine ⟨A,hf,?_⟩
  intro M n
  have hk' : 0 < k := by omega
  let P := fun j => (cut A M (3^j)).card
  have hP : ∀ j, M ≤ j → P j + extremalNumber k (3^j) ≤ P (j+1) := by
    intro j hj
    have h := transfer hf hB hA hc hj (show 3^j ≤ 3*3^j by omega)
    rw [show 3^j - (3*3^j-2*3^j) = 0 by omega] at h
    have hz := extremalNumber_le k 0
    unfold P
    rw [show 3^(j+1)=3*3^j by rw [pow_succ,mul_comm]]
    omega
  by_cases ht : n < 3^(M+1)
  · have := extremalNumber_le k (n+1-3^(M+1))
    omega
  let j := Nat.log 3 n
  have hm : M+1 ≤ j := by
    have hn : n ≠ 0 := by
      have : 0 < 3^(M+1) := by positivity
      omega
    exact (Nat.le_log_iff_pow_le (by decide) hn).mpr (by omega)
  have h₁ : 3^j ≤ n := by
    have hp : 0 < 3^(M+1) := by positivity
    exact Nat.pow_log_le_self 3 (by omega)
  have h₂ : n < 3*3^j := by
    rw [mul_comm, ← pow_succ]
    exact Nat.lt_pow_succ_log_self (by decide) n
  have h₃ : 3*3^M ≤ 3^j := by
    rw [mul_comm, ← pow_succ]
    exact Nat.pow_le_pow_right (by decide) hm
  obtain ⟨ha,hb⟩ := invariants hk' hP (show M ≤ j by omega)
  let x := n - 2*3^j
  have hx : x < 3^j := by unfold x; omega
  have h₄ := ha x hx
  have h₅ := hb hm
  have h₆ := transfer hf hB hA hc (show M ≤ j by omega) h₁
  change P j + extremalNumber k (3^j) ≤ (cut A M n).card + extremalNumber k (3^j-x) at h₆
  have ha' : 3^(M+1)=3*3^M := by rw [pow_succ,mul_comm]
  have h₇ := extremalNumber_mono (k:=k)
      (show n+1-3^(M+1) ≤ 3^j+(3^j-3*3^M)+(x+1) by unfold x; omega)
  have h₈ := extremal_subadd hk' (3^j+(3^j-3*3^M)) (x+1)
  have h₉ := extremal_subadd hk' (3^j) (3^j-3*3^M)
  have hp : P j ≤ (cut A M n).card := by
    apply Finset.card_le_card
    intro i hi
    obtain ⟨hl,hu,ha⟩ := cut_mem.mp hi
    exact cut_mem.mpr ⟨hl,hu.trans h₁,ha⟩
  omega



def dif (N : ℕ) (w : ℕ → ℝ) (j : ℕ) : ℝ :=
  (if j+1 ≤ N then w (j+1) else 0) - (if j+2 ≤ N then w (j+2) else 0)

private theorem dif_nonneg {w : ℕ → ℝ} (hw : Down w) (hp : ∀ i, 0 ≤ w i)
    (N j : ℕ) : 0 ≤ dif N w j := by
  unfold dif
  by_cases h : j+2 ≤ N
  · rw [ite_eq_left h, ite_eq_left (by omega : j+1 ≤ N)]
    exact sub_nonneg.mpr (hw (j+1) (j+2) (by omega) (by omega))
  rw [ite_eq_right h, sub_zero]
  split
  · exact hp _
  · exact le_rfl

private theorem one_sum {i N : ℕ} (hi : 0 < i) (hn : i ≤ N) (w : ℕ → ℝ) :
    w i = ∑ j ∈ Finset.range N, if i ≤ j+1 then dif N w j else 0 := by
  let f (j : ℕ) := if max i (j+1) ≤ N then w (max i (j+1)) else 0
  have h₀ : f 0 = w i := by
    unfold f
    rw [max_eq_left (by omega : 0+1 ≤ i), ite_eq_left hn]
  have h₁ : f N = 0 := by
    unfold f
    rw [ite_eq_right (by omega : ¬ max i (N+1) ≤ N)]
  have h₂ (j : ℕ) : (if i ≤ j+1 then dif N w j else 0) = f j - f (j+1) := by
    unfold f dif
    by_cases h : i ≤ j+1
    · rw [ite_eq_left h, max_eq_right h, max_eq_right (by omega : i ≤ j+1+1)]
    · rw [ite_eq_right h, max_eq_left (by omega : j+1 ≤ i), max_eq_left (by omega : j+1+1 ≤ i),
          sub_self]
  rw [Finset.sum_congr rfl (fun j _ => h₂ j), Finset.sum_range_sub', h₀, h₁, sub_zero]

theorem count_sum {S : Finset ℕ} {N : ℕ}
    (hs : ∀ i ∈ S, 0 < i ∧ i ≤ N) (w : ℕ → ℝ) :
    ∑ i ∈ S, w i = ∑ j ∈ Finset.range N,
       (((S.filter (fun i => i ≤ j+1)).card:ℕ):ℝ) * dif N w j := by
  rw [Finset.sum_congr rfl (fun i hi => one_sum (hs i hi).1 (hs i hi).2 w), Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro j _
  rw [← Finset.sum_filter, Finset.sum_const, nsmul_eq_mul]

/-- A single set A controls the weighted optimum for every window and
every nonnegative decreasing weight, even with the separate maximum
of each prefix taken before summing. -/
theorem four_weighted (k : ℕ) (hk : 3 ≤ k) :
    ∃ A : Set ℕ, APFree A k ∧
    ∀ (M N : ℕ) (w : ℕ → ℝ), (∀ i, 0 ≤ w i) → Down w →
    ∀ S : Finset ℕ, APFree (S : Set ℕ) k →
    (∀ i ∈ S, 3^(M+1) ≤ i ∧ i ≤ N) →
    (∑ i ∈ S, w i ≤ ∑ j ∈ Finset.range N,
         (extremalNumber k (j+1+1-3^(M+1)) : ℝ) * dif N w j) ∧
    (∑ j ∈ Finset.range N,
         (extremalNumber k (j+1+1-3^(M+1)) : ℝ) * dif N w j ≤
      4 * ∑ i ∈ cut A M N, w i) := by
  obtain ⟨A,ha,hu⟩ := four_prefix k hk
  refine ⟨A,ha,?_⟩
  intro M N w hp hw S hf hs
  have hm : 0 < 3^(M+1) := by positivity
  constructor
  · have hb : ∀ i ∈ S, 0 < i ∧ i ≤ N := fun i hi =>
      ⟨lt_of_lt_of_le hm (hs i hi).1, (hs i hi).2⟩
    rw [count_sum hb w]
    apply Finset.sum_le_sum
    intro j _
    apply mul_le_mul_of_nonneg_right _ (dif_nonneg hw hp N j)
    apply Nat.cast_le.mpr
    apply card_le_extremalNumber_of_interval (t:=3^(M+1)-1)
    · intro i hi
      obtain ⟨h,hi'⟩ := Finset.mem_filter.mp hi
      have := hs i h
      apply Finset.mem_Icc.mpr
      omega
    exact hf.mono fun i hi => (Finset.mem_filter.mp hi).1
  · have hb : ∀ i ∈ cut A M N, 0 < i ∧ i ≤ N := by
      intro i hi
      obtain ⟨hl,hu,_⟩ := cut_mem.mp hi
      exact ⟨by omega,hu⟩
    rw [count_sum hb w, Finset.mul_sum]
    apply Finset.sum_le_sum
    intro j hj
    have h := Finset.mem_range.mp hj
    have eq : (cut A M N).filter (fun i => i ≤ j+1) = cut A M (j+1) := by
      ext i
      simp only [Finset.mem_filter, cut_mem]
      exact ⟨fun t => ⟨t.1.1, t.2, t.1.2.2⟩,fun t => ⟨⟨t.1,by omega,t.2.2⟩,t.2.1⟩⟩
    rw [eq, ← mul_assoc]
    apply mul_le_mul_of_nonneg_right _ (dif_nonneg hw hp N j)
    exact_mod_cast hu M (j+1)

end
#print axioms four_prefix
#print axioms four_weighted
end PrivateAudit.Quarter
