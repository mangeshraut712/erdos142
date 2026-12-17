import Mathlib.Combinatorics.Additive.CauchyDavenport
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/- A discrete proof of the functional sumset inequality, using a potential and
   the addition theorem on the integers. Supports are finite and explicit. -/

open Finset
open scoped Pointwise

namespace DiscretePL
noncomputable section

def tail (S : Finset ℤ) (c : ℤ → ℝ) (C t : ℝ) : ℝ :=
  (∑ s ∈ S, max (c s - t) 0) + max (C - t) 0

def load (A : Finset ℤ) (p f : ℤ → ℝ) : ℝ :=
  ∑ i ∈ A, p i * (f i ^ 2)⁻¹

def good (A : Finset ℤ) (p f : ℤ → ℝ) : Prop :=
  ∀ i ∈ A, 0 < p i ∧ p i ≤ f i ^ 2 ∧ 0 < f i

def cut (p : ℤ → ℝ) (i : ℤ) (u : ℝ) (x : ℤ) : ℝ :=
  p x - if x = i then u else 0

def trim (A : Finset ℤ) (p : ℤ → ℝ) (i : ℤ) (u : ℝ) : Finset ℤ :=
  A.filter (fun x => 0 < cut p i u x)

lemma trim_sub (A : Finset ℤ) (p : ℤ → ℝ) (i : ℤ) (u : ℝ) :
    trim A p i u ⊆ A := filter_subset _ _

lemma trim_lt {A : Finset ℤ} {p : ℤ → ℝ} {i : ℤ} {u : ℝ}
    (hi : i ∈ A) (hu : u = p i) :
    (trim A p i u).card < A.card := by
  apply card_lt_card
  rw [ssubset_iff_of_subset (trim_sub A p i u)]
  exact ⟨i, hi, by simp [trim,cut,hu]⟩

lemma trim_good {A : Finset ℤ} {p f : ℤ → ℝ} {i : ℤ} {u : ℝ}
    (hg : good A p f) (hu : 0 ≤ u) :
    good (trim A p i u) (cut p i u) f := by
  intro x hx
  obtain ⟨hx', hpos⟩ := mem_filter.mp hx
  refine ⟨hpos, le_trans ?_ (hg x hx').2.1, (hg x hx').2.2⟩
  simp only [cut]
  split <;> linarith

lemma trim_sum {A : Finset ℤ} {p f : ℤ → ℝ} {i : ℤ} {u : ℝ}
    (hg : good A p f) (hi : i ∈ A) (hu : u ≤ p i)
    (w : ℤ → ℝ) :
    (∑ x ∈ trim A p i u, cut p i u x * w x) =
      (∑ x ∈ A, p x * w x) - u * w i := by
  have hz : ∀ x ∈ A, x ∉ trim A p i u → cut p i u x * w x = 0 := by
    intro x hx hn
    have h0 : 0 ≤ cut p i u x := by
      by_cases h : x = i
      · simpa [cut,h] using sub_nonneg.mpr hu
      · simpa [cut,h] using (hg x hx).1.le
    have h1 : ¬ 0 < cut p i u x :=
      fun h => hn (mem_filter.mpr ⟨hx,h⟩)
    rw [le_antisymm (not_lt.mp h1) h0, zero_mul]
  rw [sum_subset (trim_sub A p i u) hz]
  simp only [cut, sub_mul, ite_mul, zero_mul, sum_sub_distrib,
    sum_ite_eq', hi, ↓reduceIte]

lemma trim_mass {A : Finset ℤ} {p f : ℤ → ℝ} {i : ℤ} {u : ℝ}
    (hg : good A p f) (hi : i ∈ A) (hu : u ≤ p i) :
    (∑ x ∈ trim A p i u, cut p i u x) = (∑ x ∈ A, p x) - u := by
  simpa only [mul_one] using trim_sum hg hi hu (fun _ => 1)

lemma load_le {A : Finset ℤ} {p f : ℤ → ℝ} (hg : good A p f) :
    load A p f ≤ (A.card : ℝ) := by
  calc
    load A p f ≤ ∑ _i ∈ A, (1:ℝ) := by
      exact sum_le_sum fun i hi =>
        mul_inv_le_one_of_le₀ (hg i hi).2.1 (sq_nonneg _)
    _ = _ := by simp


/-- Raising the cutoff on a residual pair of sets cannot increase the
potential, since the old sumset has at least as many sites as the load
after including the one extra maximum. -/
lemma raise_cutoff {S A B : Finset ℤ} {p q f g c : ℤ → ℝ} {C t z : ℝ}
    (ha : A.Nonempty) (hb : B.Nonempty)
    (hp : good A p f) (hq : good B q g)
    (hsub : A + B ⊆ S)
    (hc : ∀ s ∈ A + B, z ≤ c s)
    (htz : t ≤ z) (hz : z ≤ C) :
    tail S c C z + z * (load A p f + load B q g)
      ≤ tail S c C t + t * (load A p f + load B q g) := by
  have hcard := cauchy_davenport_add_of_linearOrder_isCancelAdd ha hb
  have hbnd : A.card + B.card ≤ (A+B).card + 1 := by omega
  have hr : load A p f + load B q g ≤ ((A+B).card : ℝ) + 1 := by
    apply le_trans (add_le_add (load_le hp) (load_le hq))
    simpa only [Nat.cast_add, Nat.cast_one] using (Nat.cast_le (α:=ℝ)).mpr hbnd
  let d := fun s => max (c s - t) 0 - max (c s - z) 0
  have hd : ∀ s, 0 ≤ d s := by
    intro s
    exact sub_nonneg.mpr (max_le_max (sub_le_sub_left htz _) le_rfl)
  have hw : (z - t) * ((A + B).card : ℝ) ≤ ∑ s ∈ S, d s := by
    calc
      _ = ∑ _s ∈ A+B, (z - t) := by simp [mul_comm]; ring
      _ = ∑ s ∈ A+B, d s := by
        apply sum_congr rfl
        intro s hs
        dsimp [d]
        rw [max_eq_left (sub_nonneg.mpr (htz.trans (hc s hs))),
          max_eq_left (sub_nonneg.mpr (hc s hs))]
        ring
      _ ≤ _ := sum_le_sum_of_subset_of_nonneg hsub fun s _ _ => hd s
  dsimp [d] at hw
  rw [sum_sub_distrib] at hw
  unfold tail
  rw [max_eq_left (sub_nonneg.mpr hz),
    max_eq_left (sub_nonneg.mpr (htz.trans hz))]
  linarith only [hw, mul_le_mul_of_nonneg_left hr (sub_nonneg.mpr htz)]

lemma consume {x y u : ℝ} (hx : 0 < x) (hy : 0 < y) (hu : 0 ≤ u) :
    2 * u ≤ x * y * (u * (x ^ 2)⁻¹ + u * (y ^ 2)⁻¹) := by
  field_simp
  nlinarith [mul_nonneg (sq_nonneg (x-y)) hu]


/-- Potential lower bound at any remaining stage of the consumption. -/
theorem residual (S : Finset ℤ) (c f g : ℤ → ℝ) (C : ℝ)
    (m : ℕ) (A B : Finset ℤ) (p q : ℤ → ℝ) (t : ℝ)
    (hsize : A.card + B.card ≤ m)
    (hp : good A p f) (hq : good B q g)
    (ht : 0 ≤ t)
    (hbal : (∑ i ∈ A, p i) = ∑ j ∈ B, q j)
    (hsub : A + B ⊆ S)
    (hbnd : ∀ i ∈ A, ∀ j ∈ B,
       t ≤ f i * g j ∧ f i * g j ≤ c (i+j) ∧ f i * g j ≤ C) :
    2 * (∑ i ∈ A, p i) ≤ tail S c C t + t * (load A p f + load B q g) := by
  induction m using Nat.strong_induction_on generalizing A B p q t with
  | h m ih =>
    have h0 : 0 ≤ tail S c C t + t * (load A p f + load B q g) := by
      have hp0 : 0 ≤ load A p f := by
        exact sum_nonneg fun i hi =>
          mul_nonneg (hp i hi).1.le (inv_nonneg.mpr (sq_nonneg _))
      have hq0 : 0 ≤ load B q g := by
        exact sum_nonneg fun j hj =>
          mul_nonneg (hq j hj).1.le (inv_nonneg.mpr (sq_nonneg _))
      exact add_nonneg (add_nonneg (sum_nonneg fun _ _ => le_max_right _ _)
        (le_max_right _ _)) (mul_nonneg ht (add_nonneg hp0 hq0))
    by_cases ha : A.Nonempty
    · by_cases hb : B.Nonempty
      · obtain ⟨i,hi,hfi⟩ := exists_min_image A f ha
        obtain ⟨j,hj,hgj⟩ := exists_min_image B g hb
        let z := f i * g j
        let u := min (p i) (q j)
        have hup : u ≤ p i := min_le_left _ _
        have huq : u ≤ q j := min_le_right _ _
        have hu0 : 0 ≤ u := le_min (hp i hi).1.le (hq j hj).1.le
        have hz : t ≤ z := (hbnd i hi j hj).1
        have hmin : ∀ a ∈ A, ∀ b ∈ B, z ≤ f a * g b := by
          intro a ha' b hb'
          exact mul_le_mul (hfi a ha') (hgj b hb') (hq j hj).2.2.le (hp a ha').2.2.le
        have hz' : ∀ s ∈ A+B, z ≤ c s := by
          intro s hs
          obtain ⟨a,ha',b,hb',rfl⟩ := mem_add.mp hs
          exact (hmin a ha' b hb').trans (hbnd a ha' b hb').2.1
        have hr := raise_cutoff ha hb hp hq hsub hz' hz (hbnd i hi j hj).2.2


        let A' := trim A p i u
        let B' := trim B q j u
        have hA : A' ⊆ A := trim_sub _ _ _ _
        have hB : B' ⊆ B := trim_sub _ _ _ _
        have hsize' : A'.card + B'.card < m := by
          have hl := card_le_card hA
          have hk := card_le_card hB
          rcases le_total (p i) (q j) with h | h
          · have hlt : A'.card < A.card := trim_lt hi (min_eq_left h)
            omega
          · have hlt : B'.card < B.card := trim_lt hj (min_eq_right h)
            omega
        have hmass := trim_mass hp hi hup
        have hmass' := trim_mass hq hj huq
        have hbal' : (∑ a ∈ A', cut p i u a) = ∑ b ∈ B', cut q j u b := by
          rw [hmass, hmass', hbal]
        have hsub' : A' + B' ⊆ S := by
          intro s hs
          obtain ⟨a,ha',b,hb',rfl⟩ := mem_add.mp hs
          exact hsub (mem_add.mpr ⟨a,hA ha',b,hB hb',rfl⟩)
        have hstep := ih _ hsize' A' B' (cut p i u) (cut q j u) z le_rfl
          (trim_good hp hu0) (trim_good hq hu0) (ht.trans hz) hbal' hsub'
          (fun a ha' b hb' => ⟨hmin a (hA ha') b (hB hb'), (hbnd a (hA ha') b (hB hb')).2⟩)
        have hleft : load A' (cut p i u) f = load A p f - u * (f i ^ 2)⁻¹ :=
          trim_sum hp hi hup (fun a => (f a ^ 2)⁻¹)
        have hright : load B' (cut q j u) g = load B q g - u * (g j ^ 2)⁻¹ :=
          trim_sum hq hj huq (fun b => (g b ^ 2)⁻¹)
        have hpaid : 2 * u ≤ z * (u * (f i ^ 2)⁻¹ + u * (g j ^ 2)⁻¹) :=
          consume (hp i hi).2.2 (hq j hj).2.2 hu0
        rw [hmass, hleft, hright] at hstep
        exact le_trans (by linarith only [hstep, hpaid]) hr
      · rw [hbal, not_nonempty_iff_eq_empty.mp hb, sum_empty, mul_zero]
        simpa only [not_nonempty_iff_eq_empty.mp hb] using h0
    · rw [not_nonempty_iff_eq_empty.mp ha, sum_empty, mul_zero]
      simpa only [not_nonempty_iff_eq_empty.mp ha] using h0


/-- The finite functional sumset inequality for sequences of unit norm. -/
theorem normalized (S A B : Finset ℤ) (c f g : ℤ → ℝ) (C : ℝ)
    (hC : 0 ≤ C) (hc : ∀ s ∈ S, 0 ≤ c s)
    (hf : ∀ i ∈ A, 0 < f i) (hg : ∀ j ∈ B, 0 < g j)
    (hf1 : (∑ i ∈ A, f i ^ 2) = 1) (hg1 : (∑ j ∈ B, g j ^ 2) = 1)
    (hsub : A+B ⊆ S)
    (hbnd : ∀ i ∈ A, ∀ j ∈ B, f i * g j ≤ c (i+j) ∧ f i * g j ≤ C) :
    2 ≤ (∑ s ∈ S, c s) + C := by
  have h := residual S c f g C _ A B (fun i => f i ^ 2) (fun j => g j ^ 2) 0
    le_rfl (fun i hi => ⟨pow_pos (hf i hi) _,le_rfl,hf i hi⟩)
    (fun j hj => ⟨pow_pos (hg j hj) _,le_rfl,hg j hj⟩) le_rfl
    (hf1.trans hg1.symm) hsub
    (fun i hi j hj => ⟨(mul_pos (hf i hi) (hg j hj)).le,hbnd i hi j hj⟩)
  have hc' : (∑ s ∈ S, max (c s) 0) = ∑ s ∈ S, c s :=
    sum_congr rfl fun s hs => max_eq_left (hc s hs)
  simpa only [hf1,mul_one,tail,sub_zero,max_eq_left hC,hc',zero_mul,add_zero] using h


/-- For positive weights on finite integer supports, any two nonnegative
majorants of the products, one indexed by the sum and one constant, obey
the sharp leading factor two. The scale parameters are the two norms. -/
theorem functional_sumset (S A B : Finset ℤ) (c f g : ℤ → ℝ) (C x y : ℝ)
    (hx : 0 < x) (hy : 0 < y)
    (hC : 0 ≤ C) (hc : ∀ s ∈ S, 0 ≤ c s)
    (hf : ∀ i ∈ A, 0 < f i) (hg : ∀ j ∈ B, 0 < g j)
    (hX : (∑ i ∈ A, f i ^ 2) = x^2) (hY : (∑ j ∈ B, g j ^ 2) = y^2)
    (hsub : A+B ⊆ S)
    (hbnd : ∀ i ∈ A, ∀ j ∈ B, f i * g j ≤ c (i+j) ∧ f i * g j ≤ C) :
    2*x*y ≤ (∑ s ∈ S, c s) + C := by
  have hxy := mul_pos hx hy
  have h := normalized S A B (fun s => c s/(x*y)) (fun i => f i/x) (fun j => g j/y)
    (C/(x*y)) (div_nonneg hC hxy.le) (fun s hs => div_nonneg (hc s hs) hxy.le)
    (fun i hi => div_pos (hf i hi) hx) (fun j hj => div_pos (hg j hj) hy)
    (by simp only [div_pow, ← sum_div, hX, div_self (pow_ne_zero 2 hx.ne')])
    (by simp only [div_pow, ← sum_div, hY, div_self (pow_ne_zero 2 hy.ne')])
    hsub (by
      intro i hi j hj
      rw [div_mul_div_comm]
      exact ⟨div_le_div_of_nonneg_right (hbnd i hi j hj).1 hxy.le,
        div_le_div_of_nonneg_right (hbnd i hi j hj).2 hxy.le⟩)
  rw [← sum_div, ← add_div, le_div_iff₀ hxy, ← mul_assoc] at h
  exact h

end
end DiscretePL

#print axioms DiscretePL.trim_sum
#print axioms DiscretePL.raise_cutoff
#print axioms DiscretePL.consume
#print axioms DiscretePL.residual
#print axioms DiscretePL.normalized
#print axioms DiscretePL.functional_sumset

