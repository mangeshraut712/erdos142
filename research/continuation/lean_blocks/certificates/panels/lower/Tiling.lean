import Pixel
namespace Signed.Lower
open Set MeasureTheory
noncomputable section
set_option maxHeartbeats 1200000

def tiled (m : ℕ) (f : ℕ → ℝ → ℝ) (x : ℝ) :=
  ∑ i ∈ Finset.range m, (tile i).indicator (f i) x

variable {i j m : ℕ} {x b : ℝ} {f : ℕ → ℝ → ℝ}

theorem tileUnique (h : x ∈ tile i) (g : x ∈ tile j) : i = j := by
  have small {a c : ℕ} (p : x ∈ tile a) (q : x ∈ tile c) : a ≤ c := by
    by_contra! t
    exact (edges p).1.not_ge (tileUpper q t).le
  exact le_antisymm (small h g) (small g h)

theorem tiledAt (hi : i < m) (hx : x ∈ tile i) (g : ℕ → ℝ → ℝ) :
    tiled m g x = g i x := by
  unfold tiled
  rw [Finset.sum_eq_single_of_mem i (Finset.mem_range.mpr hi),indicator_of_mem hx]
  intro j _ n
  exact indicator_of_notMem (fun h => n (tileUnique h hx)) _

theorem tiledElse (g : ℕ → ℝ → ℝ) (h : ¬ ∃ i < m, x ∈ tile i) :
    tiled m g x = 0 :=
  Finset.sum_eq_zero fun i hi =>
    indicator_of_notMem (fun t => h ⟨i,Finset.mem_range.mp hi,t⟩) _

theorem tileSub (hi : i < m) (hm : lo m ≤ b) : tile i ⊆ Ioc 0 b := by
  intro x hx
  have a := tileUpper hx hi
  unfold lo at hm
  exact ⟨tilePos hx,by linarith⟩

theorem tiledInt (hm : lo m ≤ b)
    (h : ∀ i < m, IntervalIntegrable (f i) volume (lo i) (lo (i+1))) :
    IntervalIntegrable (tiled m f) volume 0 b ∧
    (∫ x in (0:ℝ)..b, tiled m f x) =
      ∑ i ∈ Finset.range m, ∫ x in lo i..lo (i+1), f i x := by
  have hb : 0 ≤ b := le_trans (by unfold lo; positivity : 0 ≤ lo m) hm
  have ints : ∀ i ∈ Finset.range m,
      IntervalIntegrable ((tile i).indicator (f i)) volume 0 b := by
    intro i hi
    have p := Finset.mem_range.mp hi
    have q := (intervalIntegrable_iff_integrableOn_Ioo_of_le (order i).le).mp (h i p)
    rw [intervalIntegrable_iff_integrableOn_Ioc_of_le hb]
    exact (q.integrable_indicator measurableSet_Ioo).integrableOn
  constructor
  · have eq : tiled m f = ∑ i ∈ Finset.range m, (tile i).indicator (f i) := by
      funext x
      simp only [tiled,Finset.sum_apply]
    rw [eq]
    exact
      IntervalIntegrable.sum (Finset.range m) ints
  · unfold tiled
    rw [intervalIntegral.integral_finsetSum ints]
    refine Finset.sum_congr rfl ?_
    intro i hi
    rw [intervalIntegral.integral_of_le hb,setIntegral_indicator (show MeasurableSet (tile i) from measurableSet_Ioo),
      inter_eq_self_of_subset_right (tileSub (Finset.mem_range.mp hi) hm),
      intervalIntegral.integral_of_le (order i).le,integral_Ioc_eq_integral_Ioo]
    rfl

theorem tileInt {g h : ℝ → ℝ} (c : Continuous h) (e : ∀ x ∈ tile i, g x = h x) :
    IntervalIntegrable g volume (lo i) (lo (i+1)) := by
  rw [intervalIntegrable_iff_integrableOn_Ioo_of_le (order i).le]
  exact ((intervalIntegrable_iff_integrableOn_Ioo_of_le (order i).le).mp
    (c.intervalIntegrable _ _)).congr_fun (fun x h => (e x h).symm) measurableSet_Ioo

#print axioms tiledAt
#print axioms tiledInt
#print axioms tileInt
end
end Signed.Lower
