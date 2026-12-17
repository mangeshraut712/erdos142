import Mathlib.MeasureTheory.Integral.IntervalIntegral.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! A finite level argument that preserves the factor of the mass of
the chosen level. The hypothesis on W is pointwise in each sum. -/
namespace PowerPaths
open Finset MeasureTheory
noncomputable section
variable {G : Type*} [Fintype G]

def threshold (f a : G → ℝ) (z : ℝ) : ℝ := ∑ x, if z ≤ a x then f x else 0

theorem interval_single (t b : ℝ) :
    IntervalIntegrable (fun z => if z ≤ t then b else 0) volume 0 1 := by
  rw [intervalIntegrable_iff]
  let I := Set.uIoc (0:ℝ) 1
  have h : IntegrableOn (fun _ : ℝ => b) I volume :=
    integrableOn_const measure_Ioc_lt_top.ne
  have e : (fun z : ℝ => if z ≤ t then b else 0) =
      (Set.Iic t).indicator (fun _ => b) := by
    funext z
    simp [Set.indicator]
  rw [e]
  exact h.indicator measurableSet_Iic

theorem threshold_integrable (f a : G → ℝ) :
    IntervalIntegrable (threshold f a) volume 0 1 := by
  have h (i : G) (_ : i ∈ (univ : Finset G)) :
      IntervalIntegrable (fun z => if z ≤ a i then f i else 0) volume 0 1 :=
    interval_single _ _
  have e : threshold f a = ∑ i, (fun z => if z ≤ a i then f i else 0) := by
    funext z
    simp [threshold]
  rw [e]
  exact IntervalIntegrable.sum _ h

theorem threshold_mass (f a : G → ℝ) (ha : ∀ i, a i ∈ Set.Icc (0:ℝ) 1) :
    ∫ z in (0:ℝ)..1, threshold f a z = ∑ i, a i * f i := by
  unfold threshold
  rw [intervalIntegral.integral_finsetSum (f := fun i z => if z ≤ a i then f i else 0)
    (fun i _ => interval_single _ _)]
  apply sum_congr rfl
  intro i _
  have h := intervalIntegral.integral_indicator (μ := volume)
    (f := fun _ => f i) (ha i)
  simpa [Set.indicator, intervalIntegral.integral_const, smul_eq_mul] using h

variable [AddCommGroup G] [DecidableEq G]

def doubled (S : Finset G) : Finset G := (S ×ˢ S).image fun v => v.1 + v.2

/-- First application of the integrated bound with an arbitrary level budget. -/
theorem level_choice (f a W : G → ℝ) {K b : ℝ} (hK : 0 < K) (hb : 0 < b)
    (ha : ∀ i, a i ∈ Set.Icc (0:ℝ) 1)
    (hW : ∀ i, 0 ≤ W i)
    (dom : ∀ x y, min (a x) (a y) ≤ W (x+y))
    (budget : (∑ i, W i) / K + b < ∑ i, a i * f i) :
    ∃ S : Finset G, b ≤ ∑ x ∈ S, f x ∧
      (doubled S).card ≤ K * (∑ x ∈ S, f x) := by
  let w := fun i => min (W i) 1
  let g := fun _ : G => 1 / K
  have hw (i) : w i ∈ Set.Icc (0:ℝ) 1 :=
    ⟨le_min (hW i) zero_le_one, min_le_right ..⟩
  by_contra! no
  have compare (z : ℝ) (hz : z ∈ Set.Ioo (0:ℝ) 1) :
      threshold f a z ≤ threshold g w z + b := by
    let S := univ.filter (fun i => z ≤ a i)
    let T := univ.filter (fun i => z ≤ w i)
    have haS : threshold f a z = ∑ i ∈ S, f i := by
      simp [threshold, S, sum_filter]
    have hgT : threshold g w z = (T.card : ℝ) / K := by
      unfold threshold
      rw [← sum_filter, sum_const, nsmul_eq_mul]
      change (T.card : ℝ) * (1 / K) = _
      ring
    rw [haS, hgT]
    rcases le_total b (∑ i ∈ S, f i) with h|h
    · have sub : doubled S ⊆ T := by
        intro x hx
        obtain ⟨⟨i,j⟩, hij, rfl⟩ := mem_image.mp hx
        obtain ⟨hi,hj⟩ := mem_product.mp hij
        apply mem_filter.mpr
        refine ⟨mem_univ _, le_min ?_ hz.2.le⟩
        exact (le_min (mem_filter.mp hi).2 (mem_filter.mp hj).2).trans (dom i j)
      have hcard : ((doubled S).card : ℝ) ≤ T.card := by
        exact_mod_cast card_le_card sub
      have hless : (∑ i ∈ S, f i) < (T.card : ℝ) / K := by
        rw [lt_div_iff₀ hK, mul_comm]
        exact (no S h).trans_le hcard
      linarith
    · exact h.trans (le_add_of_nonneg_left (div_nonneg (Nat.cast_nonneg _) hK.le))
  have hi := threshold_integrable g w
  have h := intervalIntegral.integral_mono_on_of_le_Ioo zero_le_one
    (threshold_integrable f a) (hi.add (intervalIntegrable_const (c := b))) compare
  rw [threshold_mass _ _ ha, intervalIntegral.integral_add hi intervalIntegrable_const,
    threshold_mass _ _ hw, intervalIntegral.integral_const] at h
  have hh : (∑ i, w i * g i) ≤ (∑ i, W i) / K := by
    rw [sum_div]
    apply sum_le_sum
    intro i _
    dsimp [w,g]
    rw [← mul_div_assoc, mul_one]
    exact div_le_div_of_nonneg_right (min_le_left ..) hK.le
  simp only [sub_zero, one_smul] at h
  linarith

#print axioms threshold_mass
#print axioms level_choice
end
end PowerPaths
