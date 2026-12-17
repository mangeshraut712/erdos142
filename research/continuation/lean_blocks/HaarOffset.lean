import OffsetOpen
namespace Signed
open MeasureTheory AllLengths Set Filter RimInput
noncomputable section
set_option maxHeartbeats 1400000
variable {d : ℕ}

theorem moved {s : Set (Torus (d+1))} (h : MeasurableSet s)
    {l u : ℝ} (ll : 0 ≤ l) (lu : l ≤ u) (uu : u ≤ 2) {f : ℝ → ℝ}
    (hf : IntervalIntegrable f volume l u) (a : ℝ)
    (b : ∀ t ∈ Ioo l u, f t ≤ volume.real (fiber s (ang (t+a)))) :
    (∫ t in l..u, f t) ≤ ∫ t in a..(2+a), volume.real (fiber s (ang t)) := by
  let g (t : ℝ) := volume.real (fiber s (ang t))
  have gi : IntervalIntegrable (fun t => g (t+a)) volume l u := by
    simpa only [add_sub_cancel_right] using (fiber_int h (l+a) (u+a)).comp_add_right a
  have c := intervalIntegral.integral_mono_on_of_le_Ioo lu hf gi b
  rw [intervalIntegral.integral_comp_add_right g] at c
  exact c.trans (intervalIntegral.integral_mono_interval (by linarith : a ≤ l+a)
    (by linarith) (by linarith : u+a ≤ 2+a)
    (Eventually.of_forall fun _ => measureReal_nonneg) (fiber_int h _ _))

theorem offset_volume (C : Chart) (n : ℕ) (k : Kind) (v a : ℝ)
    (hn : 2 ≤ n) (hk : k = .plain ∨ k = .signed)
    (hv : -1 < v ∧ v < 1) (ha : 0 < a ∧ a < 1) (hc : 1886/1000 < cut v a) :
    ((∫ t in bottom 0 v a..(1886/1000:ℝ), incoming C n k a t) +
      (∫ t in bottom 1 v a..(1886/1000:ℝ), incoming C n k a t))/4 ≤
      amount (n+1) (layer (tower C n).input (n+2) k) v a := by
  let s := atSlice (n+1) (layer (tower C n).input (n+2) k) v a
  have h : MeasurableSet s := (slice_open _ _ _ _).measurableSet
  have comp (i : ℤ) (hi : 0 ≤ i ∧ i ≤ 1) :
      (∫ t in bottom i v a..(1886/1000:ℝ), incoming C n k a t) ≤
        ∫ t in (2*i:ℝ)..(2+2*i), volume.real (fiber s (ang t)) := by
    have m : cut v a < 211/100 := by unfold cut; linarith [hv.1,ha.2]
    have b : 0 ≤ bottom i v a ∧ bottom i v a ≤ 1886/1000 := by
      unfold bottom trim
      split <;> constructor <;> linarith
    have f : IntervalIntegrable (incoming C n k a) volume (bottom i v a) (1886/1000) :=
      slice_integrable (s := (fun z : ℝ × Torus n => (a,z)) ⁻¹' entrance C n k)
        ((measurable_const.prodMk measurable_id) (entrance_open C n k).measurableSet) _ _
    apply moved h b.1 b.2 (by norm_num) f
    intro t ht
    apply measureReal_mono _ (measure_ne_top _ _)
    intro x hx
    exact offset_open hn hk hi ⟨hv,ha,hc,ht,hx⟩
  have p := add_le_add (comp 0 ⟨le_rfl,by norm_num⟩) (comp 1 ⟨by norm_num,le_rfl⟩)
  norm_num at p
  rw [intervalIntegral.integral_add_adjacent_intervals (fiber_int h 0 2)
    (fiber_int h 2 4)] at p
  change _ ≤ volume.real s
  rw [real_slice s h 0,zero_add,show (1886/1000:ℝ) = 943/500 by norm_num]
  exact div_le_div_of_nonneg_right p (by norm_num)
#print axioms offset_volume
end
end Signed
