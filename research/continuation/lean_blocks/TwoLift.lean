import HaarHigh
namespace Signed
open MeasureTheory AllLengths Filter Set
noncomputable section
set_option maxHeartbeats 1400000
variable {d : ℕ}

theorem half_mass {s : Set (Torus (d+1))} (h : MeasurableSet s)
    {l u : ℝ} (lu : l ≤ u) (len : u ≤ l+2) {f : ℝ → ℝ}
    (hf : IntervalIntegrable f volume l u) (a : ℝ)
    (b : ∀ t ∈ Ioo l u, f t ≤ volume.real (fiber s (ang (t+a)))) :
    (∫ t in l..u, f t) ≤ ∫ t in (l+a)..((l+2)+a), volume.real (fiber s (ang t)) := by
  let g (t : ℝ) := volume.real (fiber s (ang t))
  have gi : IntervalIntegrable (fun t => g (t+a)) volume l u := by
    have m := fiber_int h (l+a) (u+a)
    simpa only [add_sub_cancel_right] using m.comp_add_right a
  have c := intervalIntegral.integral_mono_on_of_le_Ioo lu hf gi b
  rw [intervalIntegral.integral_comp_add_right g] at c
  exact c.trans (intervalIntegral.integral_mono_interval le_rfl (by linarith) (by linarith)
    (Eventually.of_forall fun _ => measureReal_nonneg) (fiber_int h _ _))

theorem both {s : Set (Torus (d+1))} (h : MeasurableSet s)
    {l u : ℝ} (lu : l ≤ u) (len : u ≤ l+2) {f : ℝ → ℝ}
    (hf : IntervalIntegrable f volume l u)
    (b : ∀ i : ℤ, 0 ≤ i → i ≤ 1 → ∀ t ∈ Ioo l u,
      f t ≤ volume.real (fiber s (ang (t+2*i)))) :
    (∫ t in l..u, f t)/2 ≤ volume.real s := by
  have left := half_mass h lu len hf _ (b 0 le_rfl (by decide))
  have right := half_mass h lu len hf _ (b 1 (by decide) le_rfl)
  norm_num at left right
  have p := add_le_add left right
  rw [intervalIntegral.integral_add_adjacent_intervals (fiber_int h l (l+2))
    (fiber_int h (l+2) (l+2+2)),show l+2+2=l+4 by ring] at p
  rw [real_slice s h l]
  linarith only [p]
#print axioms both
end
end Signed
