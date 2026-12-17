import LowInput
namespace Signed.Flow
open AllLengths RimInput MeasureTheory Set Step
noncomputable section
set_option maxHeartbeats 2000000

def ordinaryStart (v a : ℝ) := max (-41/100) (cut v a - 1)
def lowReturn (v a : ℝ) :=
  if cut v a < 1886/1000 then bandValue a (ordinaryStart v a) (cut v a)/2
  else if cut v a = 1886/1000 then bandValue a (cut v a-1+trim) (cut v a)/2
  else (bandValue a (bottom 0 v a) (1886/1000) + bandValue a (bottom 1 v a) (1886/1000))/4

theorem equalCut (C : Chart) (m : ℕ) (hm : 2 ≤ m) {v a : ℝ} (hv : -1 < v ∧ v < 1)
    (ha : 0 < a ∧ a < 1) (hc : cut v a = 1886/1000) :
    (∫ t in cut v a-1+trim..cut v a, incoming C m .plain a t)/2 ≤
      amount (m+1) (tower C (m+1)).T v a := by
  have fi : IntervalIntegrable (incoming C m .plain a) volume (cut v a-1+trim) (cut v a) :=
    slice_integrable (s := (fun z : ℝ × Torus m => (a,z)) ⁻¹' entrance C m .plain)
      ((measurable_const.prodMk measurable_id) (entrance_open C m .plain).measurableSet) _ _
  apply both (slice_open _ _ _ _).measurableSet (by unfold trim; linarith) (by unfold trim; linarith) fi
  intro i il ir t ht
  have e : common v a t := ⟨hv,ha,by have := ht.1; unfold trim at this; linarith,ht.1,ht.2,
    ht.2.trans_eq hc⟩
  refine measureReal_mono ?_ (measure_ne_top _ _)
  exact fun x p => seedSub (by omega : 0 < m) ⟨t,i,x,⟨il,ir⟩,⟨e,p⟩,rfl⟩

theorem lowRecurrence {C : Chart} {n : ℕ} {v a : ℝ} (hv : -1 < v ∧ v < 1)
    (ha : 0 < a ∧ a < 1) (sec : SectionLower C n Scalar.Gval a)
    (px : LowX C (n+4)) (p : volumeOK C (n+4)) :
    unit (n+5) * lowReturn v a ≤ amount (n+5) (tower C (n+5)).T v a := by
  have m {l u : ℝ} (hu : l ≤ u) := integrateFeed sec px p ha hu
  have hi : cut v a < 211/100 := by unfold cut; linarith [ha.2,hv.1]
  have lo : 41/100 < cut v a := by unfold cut; linarith [ha.1,hv.2]
  have e : (tower C (n+5)).T = layer (tower C (n+4)).input (n+4+2) .plain := by
    rw [tower]
    simp only [advance,ite_eq_right (by omega : n+4+2 ≠ 2)]
  unfold lowReturn
  split
  · next hc =>
    have lu : ordinaryStart v a ≤ cut v a := max_le (by linarith) (by linarith)
    rw [e,← mul_div_assoc]
    exact (div_le_div_of_nonneg_right (m lu) (by norm_num : (0:ℝ) ≤ 2)).trans
      (low_volume C (n+4) .plain v a _ _ hv ha
        ⟨by change cut v a < 2; linarith,Or.inr hc⟩ (le_max_left _ _) (le_max_right _ _) le_rfl lu)
  · next nb =>
    split
    · next hc =>
      have lu : cut v a-1+trim ≤ cut v a := by unfold trim; linarith
      rw [← mul_div_assoc]
      exact (div_le_div_of_nonneg_right (m lu) (by norm_num : (0:ℝ) ≤ 2)).trans
        (equalCut C (n+4) (by omega) hv ha hc)
    · next ne =>
      have hc : 1886/1000 < cut v a := lt_of_le_of_ne (le_of_not_gt nb) (Ne.symm ne)
      have b (i : ℤ) : bottom i v a ≤ 1886/1000 := by
        unfold bottom trim
        split <;> linarith
      rw [e,← mul_div_assoc,mul_add]
      exact (div_le_div_of_nonneg_right (add_le_add (m (b 0)) (m (b 1)))
        (by norm_num : (0:ℝ) ≤ 4)).trans
        (offset_volume C (n+4) .plain v a (by omega) (Or.inl rfl) hv ha hc)
#print axioms lowRecurrence
end
end Signed.Flow
