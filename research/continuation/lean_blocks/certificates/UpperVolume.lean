import HighPiece
namespace Signed.Flow
open AllLengths RimInput MeasureTheory Set Filter
noncomputable section
set_option maxHeartbeats 1600000

def outerMass (C : Chart) (j : ℕ) (b : ℝ) :=
  volume.real (fiber (HighRegion C j) (ang (b+2)))

theorem outerInt (C : Chart) (j : ℕ) (l u : ℝ) :
    IntervalIntegrable (outerMass C j) volume l u := by
  have p := fiber_int (s:=HighRegion C j) isOpen_interior.measurableSet (l+2) (u+2)
  unfold outerMass
  simpa only [add_sub_cancel_right] using p.comp_add_right 2

theorem highIntegral (C : Chart) (j : ℕ) :
    (∫ b in (-1:ℝ)..1, outerMass C j b) / 4 ≤ volume.real (HighRegion C j) := by
  let s := HighRegion C j
  let f (x : ℝ) := volume.real (fiber s (ang x))
  change (∫ b in (-1:ℝ)..1, f (b+2)) / 4 ≤ volume.real s
  rw [intervalIntegral.integral_comp_add_right f,show (-1:ℝ)+2=1 by norm_num,
    show (1:ℝ)+2=3 by norm_num]
  have p : IsOpen s := isOpen_interior
  exact sector p.measurableSet (by norm_num) (by norm_num) le_rfl
    (fiber_int p.measurableSet _ _) (fun _ _ => le_rfl)

theorem upperSlice (C : Chart) (j : ℕ) (hj : 2 ≤ j) {b l : ℝ}
    (hb : -1 < b ∧ b < 1) (h : 1 ≤ l) (hl : U b ≤ l) (hu : l ≤ 3) :
    (∫ v in l..3, amount j (tower C j).Z b v)/4 ≤ outerMass C j b := by
  let s := fiber (HighRegion C j) (ang (b+2))
  have m : MeasurableSet s :=
    (insert (j+1)).measurable.comp (measurable_const.prodMk measurable_id)
      (show IsOpen (HighRegion C j) from isOpen_interior).measurableSet
  apply sector m (by linarith) hu le_rfl (amount_int _ _ _ _ _)
  intro v hv
  refine measureReal_mono ?_ (measure_ne_top _ _)
  intro x hx
  exact feedSub C j hj ⟨(b,v,x),⟨hb,⟨hl.trans_lt hv.1,h.trans_lt hv.1⟩,hx⟩,rfl⟩

theorem highMassLower (j : ℕ) (hj : 2 ≤ j) {f : ℝ → ℝ}
    (fi : IntervalIntegrable f volume (-1) 1)
    (h : ∀ b ∈ Ioo (-1:ℝ) 1, f b * unit (j+1) ≤
      ∫ v in max 1 (U b)..3, amount j (tower concrete j).Z b v) :
    (∫ b in (-1:ℝ)..1, f b)/16 ≤ Assembly.highMass j := by
  have bnd (b : ℝ) (hb : b ∈ Ioo (-1:ℝ) 1) :
      f b * unit (j+1) ≤ 4 * outerMass concrete j b := by
    have p := upperSlice concrete j hj hb (le_max_left 1 (U b)) (le_max_right _ _)
      (max_le (by norm_num) (by unfold U; linarith [hb.2]))
    linarith only [p,h b hb]
  have e := intervalIntegral.integral_mono_on_of_le_Ioo (by norm_num : (-1:ℝ) ≤ 1)
    (fi.mul_const (unit (j+1))) ((outerInt concrete j _ _).const_mul 4) bnd
  rw [intervalIntegral.integral_mul_const,intervalIntegral.integral_const_mul] at e
  change _ ≤ volume.real (HighRegion concrete j) / unit (j+1)
  rw [le_div_iff₀ (unitPos _)]
  linarith only [e,highIntegral concrete j]

#print axioms highMassLower
end
end Signed.Flow
