import Trapezoid
namespace Signed
open Scalar Error MeasureTheory AllLengths Filter
noncomputable section
set_option maxHeartbeats 1200000

/-- One row on a unit parameter, corresponding to a real interval of length 1/1000.
Never use this lemma across a jump. -/
structure PanelBound (f : ℕ → ℝ → ℝ) (g : ℕ → ℕ) (K : ℝ) (n : ℕ) : Prop where
  endpoints : ∀ i ≤ n, (g i : ℝ) ≤ f i 0
  ends : ∀ i < n, (g (i+1) : ℝ) ≤ f i 1
  control : ∀ i < n, Curvature (f i) K
  integrable : ∀ i < n, IntervalIntegrable (f i) volume 0 1

def area (f : ℕ → ℝ → ℝ) (n : ℕ) :=
  ∑ i ∈ Finset.range n, ∫ t in (0:ℝ)..1, f i t

theorem row_bound {f : ℕ → ℝ → ℝ} {g : ℕ → ℕ} {K : ℝ} {n : ℕ}
    (h : PanelBound f g K n) :
    (trap g n : ℝ)/2 - n*K/12 ≤ area f n := by
  have e : (trap g n : ℝ) = ∑ i ∈ Finset.range n, ((g i:ℝ)+g (i+1)) := by
    clear h
    induction n with
    | zero => simp [trap]
    | succ n ih =>
      unfold trap at ih ⊢
      rw [List.range_succ,List.map_append,List.sum_append,Finset.sum_range_succ]
      simp only [List.map_cons,List.map_nil,List.sum_cons,List.sum_nil,add_zero,
        Nat.cast_add,ih]
  have p := quadrature (Finset.range n) f (fun _ => K)
    (fun i hi => h.control i (Finset.mem_range.mp hi))
    (fun i hi => h.integrable i (Finset.mem_range.mp hi))
  simp only [Finset.sum_const,Finset.card_range,nsmul_eq_mul] at p
  rw [e,Finset.sum_div]
  refine le_trans (sub_le_sub ?_ le_rfl) p
  apply Finset.sum_le_sum
  intro i hi
  have lt := Finset.mem_range.mp hi
  exact div_le_div_of_nonneg_right (add_le_add (h.endpoints i lt.le) (h.ends i lt))
    (by norm_num)

def ordinaryArea (l r h : ℕ → ℝ → ℝ) :=
  (area l 500 + area r 500 + area h 2000)/16000

theorem whole_ordinary {l r h : ℕ → ℝ → ℝ}
    (L : PanelBound l left 61430 500) (R : PanelBound r right 8430 500)
    (H : PanelBound h high 8430 2000) :
    (Scalar.ordinary : ℝ) - 25895/96 ≤ ordinaryArea l r h := by
  have b : 32000*Scalar.ordinary ≤ trap left 500 + trap right 500 + trap high 2000 :=
    by unfold Scalar.ordinary; exact Nat.mul_div_le (trap left 500 + trap right 500 + trap high 2000) 32000
  have br : 32000*(Scalar.ordinary:ℝ) ≤ (trap left 500:ℝ)+trap right 500+trap high 2000 :=
    by exact_mod_cast b
  unfold ordinaryArea
  have x := row_bound L
  have y := row_bound R
  have z := row_bound H
  push_cast at x y z
  linarith only [x,y,z,br]

#print axioms whole_ordinary
end
end Signed
