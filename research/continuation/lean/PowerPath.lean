import PowerResidual

/-! From a translated cap to a subset with a bound on the number
of its sums per unit mass. The ambient kernel may be signed. -/
namespace PowerPaths
open Finset Smoothing
noncomputable section
variable {G : Type*} [Fintype G] [AddCommGroup G]
set_option maxHeartbeats 1100000

theorem mass_dom {f g w h : G → ℝ} {B V : ℝ} {c : G}
    (hb : 0 < B) (hf : ∀ x, w x ≤ f x) (cap : ∀ x, w x ≤ f x * |g (x+c)|)
    (hs : h ∈ feasible w B) (opt : IsMinOn fourth (feasible w B) h)
    (hQ : 0 < fourth h) (hV : 0 < V)
    (x y : G) :
    min (keepRatio f w h B V (row g w) x) (keepRatio f w h B V (row g w) y)
    ≤ 4 * B * V * pathMass g h (x+y) / fourth h ^ 2 := by
  obtain ⟨hn,hu,_⟩ := constraints hs
  let a := keepRatio f w h B V (row g w)
  have pp := path_nn g h (x+y)
  rcases le_or_gt (min (a x) (a y)) 0 with small|lg
  · exact small.trans (by positivity)
  have hx := lt_of_lt_of_le lg (min_le_left ..)
  have hy := lt_of_lt_of_le lg (min_le_right ..)
  have sx := (keepTest (hn x) (hu x) (hf x) hx).1
  have sy := keepTest (hn y) (hu y) (hf y) hy
  have low := score_lower hs opt sx
  have cs : score h x ^ 2 ≤ row g w y * pathMass g h (x+y) := by
    apply (pathCauchy ?_).trans (mul_le_mul_of_nonneg_right (row_le hn hu y) pp)
    intro z hz
    exact cap_pos cap ((lt_of_le_of_ne (hn z) (Ne.symm hz)).trans_le (hu z))
       ((hn y).trans_lt sy.1)
  apply le_trans (min_le_right ..)
  rw [le_div_iff₀ (sq_pos_of_pos hQ)]
  calc
    _ ≤ a y * (B * score h x)^2 :=
      mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hQ.le low 2) hy.le
    _ ≤ a y * (B^2 * (row g w y * pathMass g h (x+y))) := by
      rw [mul_pow]
      exact mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left cs (sq_nonneg B)) hy.le
    _ = B * a y * row g w y * (B * pathMass g h (x+y)) := by ring
    _ ≤ 4 * V * (B * pathMass g h (x+y)) :=
      mul_le_mul_of_nonneg_right sy.2 (mul_nonneg hb.le pp)
    _ = _ := by ring

variable [DecidableEq G]

theorem fromCap {f g w h : G → ℝ} {B V : ℝ} {c : G}
    (hb : 0 < B) (hv : V = VCost f g w) (mass : ∑ x, w x = 2*B)
    (hf : ∀ x, w x ≤ f x) (cap : ∀ x, w x ≤ f x * |g (x+c)|)
    (hs : h ∈ feasible w B) (opt : IsMinOn fourth (feasible w B) h)
    (hQ : 0 < fourth h) :
    ∃ S : Finset G, B/2 ≤ ∑ x ∈ S, f x ∧
      (doubled S).card ≤ (16 * V * energy g ^ 2 / fourth h) * (∑ x ∈ S, f x) := by
  obtain ⟨hV,hA⟩ := residual hb hv mass hf cap hs
  obtain ⟨hn,hu,_⟩ := constraints hs
  have eg : 0 < energy g := by
    obtain ⟨x,hx⟩ : ∃ x, 0 < w x := by
      by_contra! no
      have le := sum_nonpos (s := univ) (fun i _ => no i)
      linarith
    have nz : g (x+c) ≠ 0 := by
      intro h0
      have t := cap x
      rw [h0, abs_zero, mul_zero] at t
      exact not_lt.mpr t hx
    exact sum_pos' (fun _ _ => sq_nonneg _) ⟨_,mem_univ _,sq_pos_of_ne_zero nz⟩
  refine level_choice f (keepRatio f w h B V (row g w))
      (fun i => 4 * B * V * pathMass g h i / fourth h ^ 2)
      (by positivity) (by positivity)
      (fun i => keepBounds _ _ _ (hn i) (hu i) (hf i))
      (fun i => div_nonneg (mul_nonneg (by positivity) (path_nn ..)) (sq_nonneg _))
      (mass_dom hb hf cap hs opt hQ hV) ?_
  rw [← sum_div, ← mul_sum, all_paths]
  apply lt_of_eq_of_lt _ hA
  field_simp
  ring

#print axioms mass_dom
#print axioms fromCap
end
end PowerPaths
