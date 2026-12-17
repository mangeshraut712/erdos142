import OpenSlices
namespace Signed
open AllLengths RimInput Set MeasureTheory Filter
noncomputable section
set_option maxHeartbeats 1200000

local instance circleProb : IsProbabilityMeasure (volume : Measure UnitAddCircle) :=
  ⟨UnitAddCircle.measure_univ⟩

variable {d : ℕ}

theorem ang_cont : Continuous ang :=
  (show Continuous ((↑) : ℝ → UnitAddCircle) by fun_prop).comp
    (continuous_id.div_const 4)

theorem slice_integrable {s : Set (ℝ × Torus d)} (m : MeasurableSet s) (l u : ℝ) :
    IntervalIntegrable (fun t => volume.real (Prod.mk t ⁻¹' s)) volume l u := by
  apply (intervalIntegrable_const (c := (1:ℝ))).mono_fun
  · exact (measurable_measure_prodMk_left (ν := (volume : Measure (Torus d))) m).ennreal_toReal
      |>.aestronglyMeasurable
  · apply Eventually.of_forall
    intro t
    simp only [Real.norm_eq_abs,abs_of_nonneg measureReal_nonneg,abs_one]
    exact (measureReal_mono (subset_univ _) (measure_ne_top _ _)).trans_eq probReal_univ

theorem fiber_int {s : Set (Torus (d+1))} (h : MeasurableSet s) (l u : ℝ) :
    IntervalIntegrable (fun t => volume.real (fiber s (ang t))) volume l u :=
  slice_integrable (s := (fun z : ℝ × Torus d => insert d (ang z.1,z.2)) ⁻¹' s)
    ((insert d).measurable.comp ((ang_cont.measurable.comp measurable_fst).prodMk
      measurable_snd) h) l u

def amount (n : ℕ) (f : Fam) (v t : ℝ) := volume.real (atSlice n f v t)

theorem amount_int (n : ℕ) (f : Fam) (v l u : ℝ) :
    IntervalIntegrable (amount n f v) volume l u :=
  slice_integrable (s := (fun z : ℝ × Torus n => (v,z)) ⁻¹' openFamily n f)
    ((measurable_const.prodMk measurable_id) isOpen_interior.measurableSet) l u

theorem sector {s : Set (Torus (d+1))} (h : MeasurableSet s)
    {l u : ℝ} (ll : -1 ≤ l) (lu : l ≤ u) (uu : u ≤ 3)
    {f : ℝ → ℝ} (hf : IntervalIntegrable f volume l u)
    (b : ∀ t ∈ Ioo l u, f t ≤ volume.real (fiber s (ang t))) :
    (∫ t in l..u, f t)/4 ≤ volume.real s := by
  have q := intervalIntegral.integral_mono_on_of_le_Ioo lu hf (fiber_int h l u) b
  have r := intervalIntegral.integral_mono_interval ll lu uu
    (Eventually.of_forall (fun _ => measureReal_nonneg)) (fiber_int h (-1) 3)
  rw [real_slice s h (-1),show (-1:ℝ)+4=3 by norm_num]
  exact div_le_div_of_nonneg_right (q.trans r) (by norm_num)

/-- High recursion with the full preceding P input on the open cut.
There is no integrability, regularity, path or profile hypothesis. -/
theorem high_volume (C : Chart) (n : ℕ) (k : Kind) (v a : ℝ)
    (hv : -1 < v ∧ v < 1) (ha : 1 < a ∧ a < 3) :
    (∫ t in max (-1) (raw k v (a-2))..3, amount n (tower C n).P (a-2) t)/4 ≤
      amount (n+1) (layer (tower C n).input (n+2) k) v a := by
  have hi : max (-1) (raw k v (a-2)) ≤ 3 := by
    apply max_le (by norm_num)
    cases k <;> simp only [raw,cut,V] <;> linarith [hv.1,ha.2]
  refine sector (slice_open _ _ _ _).measurableSet (le_max_left _ _) hi le_rfl
    (amount_int _ _ _ _ _) ?_
  intro t ht
  exact measureReal_mono (fun _ hx => high_open k hv ha
    ⟨(le_max_right _ _).trans_lt ht.1,ht.2⟩ hx) (measure_ne_top _ _)

#print axioms high_volume
end
end Signed
