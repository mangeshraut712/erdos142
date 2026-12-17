import PowerSelect

/-! Thresholding the unused capacity. Retaining the full row cost
here makes the strict inequality at some occupied site explicit. -/
namespace PowerPaths
open Finset Smoothing
noncomputable section
variable {G : Type*} [Fintype G] [AddCommGroup G]
set_option maxHeartbeats 1000000

theorem row_pos {f g w : G → ℝ} {c y : G}
    (cap : ∀ x, w x ≤ f x * |g (x+c)|) (hy : 0 < w y) :
    0 < row g w y := by
  apply sum_pos' (fun _ _ => div_nonneg (sq_nonneg _) (omega_nn ..))
  exact ⟨y, mem_univ _, div_pos (sq_pos_of_pos hy) (cap_pos cap hy hy)⟩

theorem cost_pos {f g w : G → ℝ} {c y : G}
    (hw : ∀ i, 0 ≤ w i) (hf : ∀ i, w i ≤ f i)
    (cap : ∀ x, w x ≤ f x * |g (x+c)|) (hy : 0 < w y) :
    0 < VCost f g w :=
  sum_pos' (fun i _ => mul_nonneg
      (div_nonneg (sq_nonneg _) ((hw i).trans (hf i))) (row_nn ..))
    ⟨y, mem_univ _, mul_pos (div_pos (sq_pos_of_pos hy) (hy.trans_le (hf y)))
      (row_pos cap hy)⟩

def keepRatio (f w h : G → ℝ) (B V : ℝ) (R : G → ℝ) (i : G) : ℝ :=
  if B * (w i - h i) * R i ≤ 4 * V * f i then (w i - h i) / f i else 0

omit [Fintype G] [AddCommGroup G] in
theorem keepBounds {f w h : G → ℝ} (B V : ℝ) (R : G → ℝ) {i : G}
    (hn : 0 ≤ h i) (hu : h i ≤ w i) (hf : w i ≤ f i) :
    keepRatio f w h B V R i ∈ Set.Icc (0:ℝ) 1 := by
  unfold keepRatio
  split
  · rcases (hn.trans (hu.trans hf)).eq_or_lt with he|he
    · simp [← he]
    exact ⟨div_nonneg (sub_nonneg.mpr hu) he.le, (div_le_iff₀ he).mpr (by linarith)⟩
  · exact ⟨le_rfl,zero_le_one⟩

omit [Fintype G] [AddCommGroup G] in
theorem keepTest {f w h : G → ℝ} {B V : ℝ} {R : G → ℝ} {i : G}
    (hn : 0 ≤ h i) (hu : h i ≤ w i) (hf : w i ≤ f i)
    (ha : 0 < keepRatio f w h B V R i) :
    h i < w i ∧ B * keepRatio f w h B V R i * R i ≤ 4 * V := by
  have gap : h i < w i := by
    apply lt_of_le_of_ne hu
    intro eq
    simp [keepRatio, eq] at ha
  have pos := (hn.trans_lt gap).trans_le hf
  refine ⟨gap, ?_⟩
  unfold keepRatio at *
  split at ha
  · rename_i e
    rw [ite_eq_left e]
    apply (mul_le_mul_iff_left₀ pos).mp
    rw [show B * ((w i - h i) / f i) * R i * f i =
        B * (w i - h i) * R i by
      rw [mul_right_comm, mul_assoc B, div_mul_cancel₀ _ pos.ne']]
    exact e
  · exact False.elim (lt_irrefl _ ha)

omit [Fintype G] [AddCommGroup G] in
theorem keepStrict {f w h : G → ℝ} {B V : ℝ} {R : G → ℝ} {i : G}
    (hb : 0 < B) (hv : 0 < V) (hn : 0 ≤ h i) (hu : h i ≤ w i)
    (hf : w i ≤ f i) (hw : 0 < w i) (hr : 0 < R i) :
    (w i - h i - keepRatio f w h B V R i * f i) * (4*V)
          < B * (w i^2 / f i * R i) := by
  have pos := hw.trans_le hf
  unfold keepRatio
  split
  · rw [div_mul_cancel₀ _ pos.ne', sub_self, zero_mul]
    exact mul_pos hb (mul_pos (div_pos (sq_pos_of_pos hw) pos) hr)
  · rename_i test
    rw [zero_mul, sub_zero]
    have lt := lt_of_not_ge test
    have pu : 0 < w i - h i := by
      apply lt_of_le_of_ne (sub_nonneg.mpr hu)
      intro eq
      rw [← eq, mul_zero, zero_mul] at lt
      exact not_lt.mpr (by positivity) lt
    apply (mul_lt_mul_iff_left₀ pos).mp
    have e : B * (w i^2 / f i * R i) * f i = B * w i^2 * R i := by
      rw [mul_assoc B, mul_right_comm, div_mul_cancel₀ _ pos.ne', mul_assoc]
    rw [e]
    have le := pow_le_pow_left₀ pu.le (show w i - h i ≤ w i by linarith) 2
    have t := mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left le hb.le) hr.le
    nlinarith only [mul_lt_mul_of_pos_left lt pu,t]

theorem residual {f g w h : G → ℝ} {B V : ℝ} {c : G}
    (hb : 0 < B) (hv : V = VCost f g w) (mass : ∑ x, w x = 2*B)
    (hf : ∀ x, w x ≤ f x) (cap : ∀ x, w x ≤ f x * |g (x+c)|)
    (hs : h ∈ feasible w B) :
    0 < V ∧ 3*B/4 < ∑ i, keepRatio f w h B V (row g w) i * f i := by
  obtain ⟨hn,hu,hb'⟩ := constraints hs
  have hw (i : G) := (hn i).trans (hu i)
  obtain ⟨y,hy⟩ : ∃ i, 0 < w i := by
    by_contra! hh
    have h0 (i : G) : w i = 0 := le_antisymm (hh i) (hw i)
    simp only [h0,sum_const_zero] at mass
    linarith
  have hV : 0 < V := hv.symm ▸ cost_pos hw hf cap hy
  let a := keepRatio f w h B V (row g w)
  have small (i : G) (hi : 0 < w i) :
      (w i - h i - a i * f i) * (4*V) < B * (w i^2 / f i * row g w i) :=
    keepStrict hb hV (hn i) (hu i) (hf i) hi (row_pos cap hi)
  have hc : (∑ i, (w i - h i - a i * f i) * (4*V)) <
      ∑ i, B * (w i^2 / f i * row g w i) := by
    refine sum_lt_sum ?_ ⟨y,mem_univ _,small y hy⟩
    intro i _
    rcases (hw i).eq_or_lt with hi|hi
    · have low : h i = 0 := by linarith [hn i,hu i]
      simp [a, keepRatio, ← hi, low]
    · exact (small i hi).le
  rw [← sum_mul, ← mul_sum, sum_sub_distrib, sum_sub_distrib, mass,hb'] at hc
  change (2*B-B-∑ i,a i * f i)*(4*V) < B * VCost f g w at hc
  rw [← hv] at hc
  refine ⟨hV, ?_⟩
  apply (mul_lt_mul_iff_left₀ hV).mp
  change 3*B/4*V < (∑ i, a i*f i)*V
  nlinarith only [hc]

#print axioms row_pos
#print axioms cost_pos
#print axioms keepBounds
#print axioms keepTest
#print axioms keepStrict
#print axioms residual
end
end PowerPaths
