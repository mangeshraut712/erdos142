import FlatBridge
import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Order.Filter.AtTopBot.Basic
import Mathlib.Order.Filter.Finite

/-! A liminf over each FIXED real excess implies a uniform asymptotic
bound on the entire uncapped quadratic optimization. The proof uses a
fixed finite mesh, the exact ceiling condition, and the degree sum.
The profile hypothesis itself is not proved here. -/
namespace FlatBridge
open LocalCuts FractionalRounding Finset Filter
variable {α : Type*} [DecidableEq α]
noncomputable section

def induced (E : Finset (Finset α)) (B : Finset α) :=
  E.filter (fun e => e ⊆ B)

def degree (E : Finset (Finset α)) (B : Finset α) (x : α) :=
  ((induced E B).filter (fun e => x ∈ e)).card

theorem remove_edge (E : Finset (Finset α)) (B : Finset α) (x : α) :
    degree E B x + edges E (B.erase x) = edges E B := by
  have eq : E.filter (fun e => e ⊆ B.erase x) =
      (induced E B).filter (fun e => x ∉ e) := by
    ext e
    simp only [induced, mem_filter]
    constructor
    · rintro ⟨h,h'⟩
      exact ⟨⟨h,h'.trans (erase_subset _ _)⟩, fun hx =>
        notMem_erase x B (h' hx)⟩
    · rintro ⟨⟨h,h'⟩,hx⟩
      refine ⟨h, ?_⟩
      intro a ha
      refine mem_erase.mpr ⟨?_, h' ha⟩
      exact fun hax => hx (hax ▸ ha)
  unfold degree edges
  rw [eq]
  exact card_filter_add_card_filter_not (s := induced E B) (fun e => x ∈ e)

theorem sum_degrees {E : Finset (Finset α)} {k : ℕ}
    (size : ∀ e ∈ E, e.card = k) (B : Finset α) :
    (∑ x ∈ B, degree E B x) = k * edges E B := by
  have eq (x : α) : degree E B x = ∑ e ∈ induced E B, if x ∈ e then 1 else 0 :=
    (sum_boole (R := ℕ) (fun e => x ∈ e) (induced E B)).symm
  simp_rw [eq]
  rw [sum_comm]
  have eq' (e : Finset α) (he : e ∈ induced E B) :
      (∑ x ∈ B, if x ∈ e then 1 else 0) = k := by
    obtain ⟨h,sub⟩ := mem_filter.mp he
    rw [sum_boole, filter_mem_eq_inter, inter_eq_right.mpr sub, size e h]
    simp
  rw [sum_congr rfl eq', sum_const, smul_eq_mul, mul_comm]
  rfl

theorem score_prune (E : Finset (Finset α)) (H : ℝ) (B : Finset α) :
    ∃ T ⊆ B, (∀ x ∈ T, (degree E T x : ℝ) < H) ∧
      H*B.card - edges E B ≤ H*T.card - edges E T := by
  induction B using Finset.strongInductionOn with
  | _ B ih =>
    by_cases h : ∀ x ∈ B, (degree E B x : ℝ) < H
    · exact ⟨B, Subset.rfl, h, le_rfl⟩
    push Not at h
    obtain ⟨x,hx,hd⟩ := h
    obtain ⟨T,sub,ht,score⟩ := ih (B.erase x) (erase_ssubset hx)
    refine ⟨T,sub.trans (erase_subset _ _),ht,le_trans ?_ score⟩
    have h1 : ((B.erase x).card : ℝ) + 1 = B.card := by
      exact_mod_cast card_erase_add_one hx
    have h2 : (degree E B x : ℝ) + edges E (B.erase x) = edges E B := by
      exact_mod_cast remove_edge E B x
    rw [← h1, ← h2]
    linarith

theorem stable_upper {E : Finset (Finset α)} {k : ℕ} {H : ℝ}
    (size : ∀ e ∈ E, e.card = k) {T : Finset α}
    (st : ∀ x ∈ T, (degree E T x : ℝ) < H)
    {B : Finset α} (sub : B ⊆ T) :
    (k : ℝ)*edges E B ≤ H*B.card := by
  have eq : (∑ x ∈ B, (degree E B x : ℝ)) = (k : ℝ)*edges E B := by
    exact_mod_cast sum_degrees size B
  have ed (x : α) (hx : x ∈ B) : (degree E B x : ℝ) ≤ H := by
    have le : degree E B x ≤ degree E T x := by
      refine card_le_card ?_
      intro e he
      obtain ⟨h, hi⟩ := mem_filter.mp he
      obtain ⟨h, hs⟩ := mem_filter.mp h
      exact mem_filter.mpr ⟨mem_filter.mpr ⟨h,hs.trans sub⟩,hi⟩
    exact le_trans (by exact_mod_cast le) (st x (sub hx)).le
  rw [← eq, mul_comm, ← nsmul_eq_mul, ← sum_const]
  exact sum_le_sum ed

def Layer (E : Finset (Finset α)) (V : Finset α) (r : ℕ) (H η u : ℝ) : Prop :=
  ∀ B ⊆ V, B.card = ⌈(1+η)*(r : ℝ)⌉₊ →
            H*((η-u)*r) ≤ (edges E B : ℝ)

theorem layer_bigger {E : Finset (Finset α)} {V B : Finset α} {H η u : ℝ}
    {r : ℕ} (test : Layer E V r H η u) (sub : B ⊆ V)
    (large : (1+η)*(r : ℝ) ≤ B.card) :
    H*((η-u)*r) ≤ (edges E B : ℝ) := by
  obtain ⟨S,hs,hsize⟩ := exists_subset_card_eq (Nat.ceil_le.mpr large)
  have le : edges E S ≤ edges E B := by
    refine card_le_card ?_
    intro e he
    obtain ⟨h,h'⟩ := mem_filter.mp he
    exact mem_filter.mpr ⟨h,h'.trans hs⟩
  exact (test S (hs.trans sub) hsize).trans (by exact_mod_cast le)

theorem mesh {r m : ℕ} {u : ℝ} (hr : 0 < r) (hm : r ≤ m) (h2 : m ≤ 2*r)
    (hu : 0 < u) :
    ∃ j ∈ Finset.range (⌊1/u⌋₊ + 1),
      (1+(j:ℝ)*u)*r ≤ (m:ℝ) ∧ (m:ℝ) < (1+(j:ℝ)*u+u)*r := by
  have hr' : (0:ℝ)<r := by exact_mod_cast hr
  have hm' : (r:ℝ) ≤ m := by exact_mod_cast hm
  have h2' : (m:ℝ) ≤ 2*r := by exact_mod_cast h2
  let v := ((m:ℝ)/r-1)/u
  have h0 : 0 ≤ v := div_nonneg (sub_nonneg.mpr ((one_le_div hr').mpr hm')) hu.le
  have h1 : v ≤ 1/u := by
    apply div_le_div_of_nonneg_right _ hu.le
    linarith [(div_le_iff₀ hr').mpr h2']
  refine ⟨⌊v⌋₊, mem_range.mpr (Nat.lt_succ_of_le (Nat.floor_mono h1)), ?_, ?_⟩
  · apply (le_div_iff₀ hr').mp
    linarith [(le_div_iff₀ hu).mp (Nat.floor_le h0)]
  · apply (div_lt_iff₀ hr').mp
    linarith [(div_lt_iff₀ hu).mp (Nat.lt_floor_add_one v)]


theorem finite_mesh {E : Finset (Finset α)} {V : Finset α} {k r : ℕ} {u H : ℝ}
    (size : ∀ e ∈ E, e.card = k) (hk : 3 ≤ k)
    (hr : 0 < r) (hh : 0 < H) (hu : 0 < u) (hu' : u < 1/6)
    (tests : ∀ j ∈ Finset.range (⌊1/u⌋₊+1), Layer E V r H (j*u) u)
    (B : Finset α) (hb : B ⊆ V) :
    H*B.card - edges E B ≤ H*((1+2*u)*r) := by
  have hr' : (0:ℝ) < r := by exact_mod_cast hr
  have sm (S : Finset α) (sub : S ⊆ V) (cap : S.card ≤ 2*r) :
      H*S.card - edges E S ≤ H*((1+2*u)*r) := by
    rcases le_total S.card r with low|hi
    · have e0 : 0 ≤ (edges E S : ℝ) := Nat.cast_nonneg _
      have sc : (S.card : ℝ) ≤ r := by exact_mod_cast low
      apply le_trans (sub_le_self _ e0)
      apply mul_le_mul_of_nonneg_left _ hh.le
      nlinarith
    obtain ⟨j,hj,left,right⟩ := mesh hr hi cap hu
    have use := layer_bigger (tests _ hj) sub left
    have big := mul_le_mul_of_nonneg_left right.le hh.le
    linarith
  obtain ⟨T, ht, st, le⟩ := score_prune E H B
  refine le.trans (sm T (ht.trans hb) ?_)
  by_contra! tooBig
  obtain ⟨A, ha, ac⟩ := exists_subset_card_eq tooBig.le
  have h1 := sm A (ha.trans (ht.trans hb)) ac.le
  have h2 := stable_upper size st ha
  have k3 : (3 : ℝ) ≤ k := by exact_mod_cast hk
  have le3 := mul_le_mul_of_nonneg_right k3 (Nat.cast_nonneg (edges E A) (α := ℝ))
  have eq : (A.card : ℝ) = 2*r := by exact_mod_cast ac
  rw [eq] at h1 h2
  linarith [mul_lt_mul_of_pos_right hu' (mul_pos hh hr')]

/-- Equivalent fixed-excess form of the liminf assumption, with H the
whole denominator including the required linear coefficient. -/
def Profile (E : ℕ → Finset (Finset α)) (V : ℕ → Finset α)
    (r : ℕ → ℕ) (H : ℕ → ℝ) : Prop :=
  ∀ η : ℝ, 0 < η → η ≤ 1 → ∀ u : ℝ, 0 < u →
    ∀ᶠ n in atTop, Layer (E n) (V n) (r n) (H n) η u

theorem uniform_score {E : ℕ → Finset (Finset α)} {V : ℕ → Finset α}
    {r : ℕ → ℕ} {H : ℕ → ℝ} {k : ℕ} (hk : 3 ≤ k)
    (size : ∀ n, ∀ e ∈ E n, e.card = k)
    (hr : ∀ᶠ n in atTop, 0 < r n) (hh : ∀ᶠ n in atTop, 0 < H n)
    (profile : Profile E V r H) {ε : ℝ} (he : 0 < ε) :
    ∀ᶠ n in atTop, ∀ B ⊆ V n,
        H n*B.card - edges (E n) B ≤ H n*((1+ε)*r n) := by
  let u := min (ε/2) (1/7)
  have hu : 0 < u := lt_min (by linarith) (by norm_num)
  have hu' : u < 1/6 := lt_of_le_of_lt (min_le_right _ _) (by norm_num)
  have heu : 2*u ≤ ε := by linarith [show u ≤ ε/2 from min_le_left _ _]
  have checks : ∀ᶠ n in atTop, ∀ j ∈ Finset.range (⌊1/u⌋₊+1),
      Layer (E n) (V n) (r n) (H n) (j*u) u := by
    apply (eventually_all_finset _).mpr
    intro j hj
    have bound := Nat.le_of_lt_succ (mem_range.mp hj)
    have realbound : (j:ℝ) ≤ (⌊1/u⌋₊ : ℝ) := by exact_mod_cast bound
    have hju := (le_div_iff₀ hu).mp
      (realbound.trans (Nat.floor_le (div_nonneg zero_le_one hu.le)))
    rcases (show (0:ℝ) ≤ j by positivity).eq_or_lt with hj0|jp
    · apply hh.mono
      intro n hn B hb hB
      rw [← hj0, zero_mul]
      apply le_trans _ (Nat.cast_nonneg _)
      exact mul_nonpos_of_nonneg_of_nonpos hn.le
        (mul_nonpos_of_nonpos_of_nonneg (by linarith) (Nat.cast_nonneg _))
    exact profile _ (mul_pos jp hu) hju u hu
  apply (hr.and (hh.and checks)).mono
  rintro n ⟨hrn, hhn, tests⟩ B hb
  apply (finite_mesh (size n) hk hrn hhn hu hu' tests B hb).trans
  exact mul_le_mul_of_nonneg_left
    (mul_le_mul_of_nonneg_right (by linarith) (Nat.cast_nonneg _)) hhn.le

theorem profile_of_score {E : ℕ → Finset (Finset α)} {V : ℕ → Finset α}
    {r : ℕ → ℕ} {H : ℕ → ℝ} (hh : ∀ᶠ n in atTop, 0 < H n)
    (score : ∀ ε : ℝ, 0 < ε → ∀ᶠ n in atTop, ∀ B ⊆ V n,
        H n*B.card - edges (E n) B ≤ H n*((1+ε)*r n)) :
    Profile E V r H := by
  intro η _ _ u hu
  apply (hh.and (score u hu)).mono
  rintro n ⟨hp, bound⟩ B sub eq
  have h : (1+η)*(r n : ℝ) ≤ B.card := Nat.ceil_le.mp eq.ge
  linarith [bound B sub, mul_le_mul_of_nonneg_left h hp.le]

theorem profile_quadratic {E : ℕ → Finset (Finset α)} {V : ℕ → Finset α}
    {r : ℕ → ℕ} {G : ℕ → ℝ} {k : ℕ} (hk : 3 ≤ k)
    (size : ∀ n, ∀ e ∈ E n, e.card = k) (inc : ∀ n, ∀ e ∈ E n, e ⊆ V n)
    (hr : ∀ᶠ n in atTop, 0 < r n) (hg : ∀ᶠ n in atTop, 0 < G n)
    (profile : Profile E V r (fun n => (2:ℝ)^k*G n)) {ε : ℝ} (he : 0 < ε) :
    ∀ᶠ n in atTop, LargeUpper (E n) (V n) (G n) ((1+ε)*r n) := by
  have hh : ∀ᶠ n in atTop, 0 < (2:ℝ)^k*G n :=
    hg.mono (fun _ hn => mul_pos (by positivity) hn)
  apply (hg.and (uniform_score hk size hr hh profile he)).mono
  rintro n ⟨gn, sn⟩
  exact flat_bridge (size n) (inc n) gn sn

#print axioms remove_edge
#print axioms sum_degrees
#print axioms score_prune
#print axioms layer_bigger
#print axioms mesh
#print axioms finite_mesh
#print axioms uniform_score
#print axioms profile_of_score
#print axioms profile_quadratic
end
end FlatBridge

