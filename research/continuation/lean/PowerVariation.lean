import Smoothing
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Slope
import Mathlib.Topology.Order.Compact

/-! The exact one-sided variational inequality for fourth moments.
Everything in this module uses finite groups with unnormalized sums. -/
namespace PowerPaths
open Finset Filter Topology Smoothing
noncomputable section
variable {G : Type*} [Fintype G] [AddCommGroup G]

def fourth (h : G → ℝ) := energy (sm h h)
def score (h : G → ℝ) (y : G) := ∑ x, h x * sm h h (y+x)
def shift (h d : G → ℝ) (t : ℝ) (z : G) := h z + t * d z

theorem sm_flip (f g : G → ℝ) (s : G) : sm f g s = sm g f s := by
  unfold sm
  apply Fintype.sum_equiv (Equiv.subLeft s)
  intro i
  change f i * g (s-i) = g (s-i) * f (s-(s-i))
  rw [sub_sub_cancel, mul_comm]

theorem gradient (h d : G → ℝ) :
    ∑ s, sm d h s * sm h h s = ∑ y, d y * score h y := by
  conv_lhs =>
    arg 2
    ext s
    rw [sm, sum_mul]
  rw [sum_comm]
  refine sum_congr rfl ?_
  intro i _
  rw [score, mul_sum]
  apply Fintype.sum_equiv (Equiv.subRight i)
  intro s
  change d i * h (s-i) * sm h h s = d i * (h (s-i) * sm h h (i+(s-i)))
  rw [add_comm i, sub_add_cancel, mul_assoc]

theorem score_sum (h : G → ℝ) : (∑ y, h y * score h y) = fourth h := by
  rw [← gradient]
  simp only [fourth, energy, pow_two]

omit [Fintype G] [AddCommGroup G] in
theorem site_deriv (h d : G → ℝ) (i : G) :
    HasDerivAt (fun t => shift h d t i) (d i) 0 := by
  have ht := ((hasDerivAt_id' (0:ℝ)).mul_const (d i)).const_add (h i)
  simpa [shift] using ht

theorem shift_deriv (h d : G → ℝ) (s : G) :
    HasDerivAt (fun t => sm (shift h d t) (shift h d t) s) (2 * sm d h s) 0 := by
  rw [two_mul, sm_flip d h]
  suffices H : HasDerivAt (fun t => sm (shift h d t) (shift h d t) s)
      (sm d h s + sm h d s) 0 by
    rw [sm_flip d h] at H
    exact H
  unfold sm
  rw [← sum_add_distrib]
  refine HasDerivAt.fun_sum (A := fun i t => shift h d t i * shift h d t (s-i)) ?_
  intro i _
  have a := (site_deriv h d i).mul (site_deriv h d (s-i))
  have hh : shift h d 0 = h := by funext z; simp [shift]
  rw [hh] at a
  exact a

theorem fourth_deriv (h d : G → ℝ) :
    HasDerivAt (fun t => fourth (shift h d t)) (4 * ∑ y, d y * score h y) 0 := by
  rw [← gradient, mul_sum]
  simp only [fourth, energy, pow_two]
  refine HasDerivAt.fun_sum (A := fun s t =>
    sm (shift h d t) (shift h d t) s * sm (shift h d t) (shift h d t) s) ?_
  intro s _
  have a := (shift_deriv h d s).mul (shift_deriv h d s)
  have hh : shift h d 0 = h := by funext z; simp [shift]
  rw [hh] at a
  convert a using 1
  ring


def feasible (w : G → ℝ) (B : ℝ) : Set (G → ℝ) :=
  Set.Icc 0 w ∩ {h | ∑ x, h x = B}

omit [AddCommGroup G] in
theorem constraints {h w : G → ℝ} {B : ℝ} (hs : h ∈ feasible w B) :
    (∀ i, 0 ≤ h i) ∧ (∀ i, h i ≤ w i) ∧ ∑ i, h i = B :=
  ⟨hs.1.1, hs.1.2, hs.2⟩

theorem fourth_cts : Continuous (fourth (G := G)) := by
  unfold fourth energy sm
  fun_prop

theorem minimum (w : G → ℝ) (hw : ∀ i, 0 ≤ w i) :
    ∃ h ∈ feasible w ((∑ i, w i)/2),
        IsMinOn fourth (feasible w ((∑ i, w i)/2)) h := by
  let B := (∑ i, w i)/2
  have c : IsCompact (feasible w B) := by
    apply isCompact_Icc.inter_right
    exact isClosed_eq (by fun_prop) continuous_const
  have a : (fun i => w i / 2) ∈ feasible w B := by
    refine ⟨⟨fun i => ?_, fun i => ?_⟩, ?_⟩
    · change 0 ≤ w i / 2
      linarith [hw i]
    · change w i / 2 ≤ w i
      linarith [hw i]
    · change ∑ i, w i / 2 = (∑ i, w i) / 2
      simp only [div_eq_mul_inv, sum_mul]
  exact c.exists_isMinOn ⟨_, a⟩ fourth_cts.continuousOn

theorem variation {h w : G → ℝ} {B : ℝ} (hs : h ∈ feasible w B)
    (opt : IsMinOn fourth (feasible w B) h) {x y : G}
    (hx : 0 < h x) (hy : h y < w y) : score h x ≤ score h y := by
  classical
  by_cases he : x = y
  · exact he ▸ le_rfl
  let d (i : G) : ℝ := (if i = y then 1 else 0) - (if i = x then 1 else 0)
  have dz : ∑ i, d i = 0 := by
    simp [d, sum_sub_distrib]
  have perturb (t : ℝ) (ht : 0 < t) (t1 : t < h x) (t2 : t < w y - h y) :
      shift h d t ∈ feasible w B := by
    obtain ⟨lb, ub, mass⟩ := constraints hs
    refine ⟨⟨fun i => ?_, fun i => ?_⟩, ?_⟩
    · change 0 ≤ h i + t * d i
      by_cases e : i = x
      · subst i
        simp [d, he]
        linarith
      · by_cases e' : i = y
        · subst i
          simp [d, e]
          linarith [lb y]
        · simpa [d,e,e'] using lb i
    · change h i + t * d i ≤ w i
      by_cases e : i = x
      · subst i
        simp [d, he]
        linarith [ub x]
      · by_cases e' : i = y
        · subst i
          simp [d, e]
          linarith
        · simpa [d,e,e'] using ub i
    · change ∑ i, (h i + t * d i) = B
      rw [sum_add_distrib, ← mul_sum, dz, mass, mul_zero, add_zero]
  have lim := (fourth_deriv h d).tendsto_slope_zero_right
  have pos : 0 ≤ 4 * ∑ i, d i * score h i := by
    apply ge_of_tendsto lim
    have a : ∀ᶠ t in 𝓝[>] (0:ℝ), t < h x :=
      (eventually_lt_nhds hx).filter_mono nhdsWithin_le_nhds
    have b : ∀ᶠ t in 𝓝[>] (0:ℝ), t < w y - h y :=
      (eventually_lt_nhds (sub_pos.mpr hy)).filter_mono nhdsWithin_le_nhds
    filter_upwards [self_mem_nhdsWithin,a,b] with t ht t1 t2
    have ht0 : 0 < t := ht
    simp only [zero_add, smul_eq_mul]
    apply mul_nonneg (inv_nonneg.mpr ht0.le)
    rw [show shift h d 0 = h by funext i; simp [shift]]
    exact sub_nonneg.mpr (opt (perturb t ht0 t1 t2))
  simp [d, sub_mul, sum_sub_distrib, ite_mul] at pos
  linarith

theorem score_lower {h w : G → ℝ} {B : ℝ} (hs : h ∈ feasible w B)
    (opt : IsMinOn fourth (feasible w B) h) {y : G} (hy : h y < w y) :
    fourth h ≤ B * score h y := by
  rw [← score_sum, ← (constraints hs).2.2, sum_mul]
  apply sum_le_sum
  intro i _
  rcases ((constraints hs).1 i).eq_or_lt with hi | hi
  · simp [← hi]
  · exact mul_le_mul_of_nonneg_left (variation hs opt hi hy) hi.le

#print axioms fourth_deriv
#print axioms minimum
#print axioms score_lower
end
end PowerPaths
