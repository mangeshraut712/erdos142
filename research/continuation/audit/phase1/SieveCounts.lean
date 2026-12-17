import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-!
The simultaneous selection argument of SIEVE_COUNTS.tex under its
finite supply hypothesis. The proof of supply, including previously
established inverse estimates, remains a written argument.
-/
namespace SieveCounts
open Finset

theorem saturated {α β : Type*} [DecidableEq β]
    (f : α → β) (T R : Finset α) (B : Finset β)
    (hRT : R ⊆ T) (c : ℕ)
    (hB : ∀ b ∈ B, c ≤ (R.filter fun x => f x = b).card) :
    B.card * c ≤ T.card := by
  calc
    _ = ∑ _ ∈ B, c := by simp
    _ ≤ ∑ b ∈ B, (R.filter fun x => f x = b).card :=
      sum_le_sum hB
    _ = (R.filter fun x => f x ∈ B).card :=
      sum_card_fiberwise_eq_card_filter R B f
    _ ≤ R.card := card_filter_le _ _
    _ ≤ _ := card_le_card hRT

theorem select {α ι : Type*} {β : ι → Type*}
    [∀ i, DecidableEq (β i)]
    (f : ∀ i, α → β i) (S : Finset α) (J : ℕ) (cap : ι → ℕ)
    (hcap : ∀ i, 0 < cap i)
    (supply : ∀ B : ∀ i, Finset (β i), (∀ i, (B i).card * cap i < J) →
      ∃ U : Finset α, U ⊆ S ∧ J ≤ U.card ∧ ∀ x ∈ U, ∀ i, f i x ∉ B i) :
    ∃ T : Finset α, T ⊆ S ∧ T.card = J ∧
      ∀ i b, (T.filter fun x => f i x = b).card ≤ cap i := by
  classical
  suffices ∀ n : ℕ, n ≤ J → ∃ T : Finset α, T ⊆ S ∧ T.card = n ∧
      ∀ i b, (T.filter fun x => f i x = b).card ≤ cap i from this J le_rfl
  intro n
  induction n with
  | zero =>
    intro _
    exact ⟨∅,by simp⟩
  | succ n ih =>
    intro hn
    obtain ⟨T,hT,hc,hcnt⟩ := ih (by omega)
    let B : ∀ i, Finset (β i) := fun i =>
      (T.image (f i)).filter fun b =>
        cap i ≤ (T.filter fun x => f i x = b).card
    have hb : ∀ i, (B i).card * cap i < J := by
      intro i
      have hs : (B i).card * cap i ≤ T.card :=
        saturated (f i) T T (B i) (Subset.refl _) (cap i)
          (fun _ h => (mem_filter.mp h).2)
      omega
    obtain ⟨U,hU,hcu,hgood⟩ := supply B hb
    have hx : ∃ x ∈ U, x ∉ T := by
      by_contra! h
      have hh : U ⊆ T := fun x hx => h x hx
      have := card_le_card hh
      omega
    obtain ⟨x,hx,hxt⟩ := hx
    refine ⟨insert x T,insert_subset (hU hx) hT,by rw [card_insert_of_notMem hxt,hc],?_⟩
    intro i b
    rw [filter_insert]
    split
    · rename_i he
      have hc' : (T.filter fun x => f i x = b).card < cap i := by
        by_contra! h
        obtain ⟨y,hy⟩ := card_pos.mp (lt_of_lt_of_le (hcap i) h)
        obtain ⟨hy,he'⟩ := mem_filter.mp hy
        have hbad : b ∈ B i :=
          mem_filter.mpr ⟨mem_image.mpr ⟨y,hy,he'⟩,h⟩
        exact hgood x hx i (he.symm ▸ hbad)
      rw [card_insert_of_notMem (fun h => hxt (mem_filter.mp h).1)]
      omega
    · exact hcnt i b

theorem budget (x J c a : ℝ) (hc : 0 < c)
    (h : x*c < J) (h' : J ≤ a*c) : x < a :=
  lt_of_mul_lt_mul_right (h.trans_le h') hc.le

theorem ratio (x J c a : ℝ)
    (ha : 0 < a) (hJ : a ≤ J)
    (h : x ≤ c) (h' : c*a ≤ J+a) :
    x/J ≤ 2/a := by
  apply (div_le_div_iff₀ (ha.trans_le hJ) ha).2
  linarith only [mul_le_mul_of_nonneg_right h ha.le,h',hJ]

theorem slack (δ : ℝ) (h : 0 < δ) :
    1-δ/4 ≤ (1-δ/10)^2 ∧
    (1-δ/4)-(1-δ) = 3*δ/4 := by
  constructor <;> nlinarith only [h,sq_nonneg δ]

end SieveCounts

#print axioms SieveCounts.saturated
#print axioms SieveCounts.select
#print axioms SieveCounts.budget
#print axioms SieveCounts.ratio
#print axioms SieveCounts.slack
