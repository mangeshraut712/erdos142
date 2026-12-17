import Trim
namespace Signed.Flow
open MeasureTheory AllLengths RimInput Set Step Major
noncomputable section
set_option maxHeartbeats 1600000

theorem tailPoint {a t : ℝ} (ha : 85/100 ≤ a ∧ a < 1) (ht : 66/100 ≤ t ∧ t < 1) :
    819000000+430000000*t ≤ model a t := by
  let i := ⌊100*(a+1)⌋₊
  let k := ⌊1000*t⌋₊
  have il : (i:ℝ) ≤ 100*(a+1) := Nat.floor_le (by linarith [ha.1])
  have kl : (k:ℝ) ≤ 1000*t := Nat.floor_le (by linarith [ht.1])
  have hi : i < 200 := by exact_mod_cast (by linarith [ha.2] : (i:ℝ) < 200)
  have hk : k < 1000 := by exact_mod_cast (by linarith [ht.2] : (k:ℝ) < 1000)
  have ir : 100*(a+1) < (i:ℝ)+1 := Nat.lt_floor_add_one _
  have kr : 1000*t < (k:ℝ)+1 := Nat.lt_floor_add_one _
  have ei : 185 ≤ i := Nat.le_floor (by push_cast; linarith [ha.1])
  have ek : 660 ≤ k := Nat.le_floor (by push_cast; linarith [ht.1])
  have q := Major.offset ei hi ek hk (s:=100*(a+1)-i) (t:=1000*t-k)
    ⟨by linarith,by linarith⟩ ⟨by linarith,by linarith⟩
  have h : 0 < t ∧ t < 1 := ⟨by linarith [ht.1],ht.2⟩
  simp only [model,ite_eq_right h.1.not_gt,ite_eq_left h]
  change _ ≤ 10^9 * Major.blend tab i k (100*(a+1)-i) (1000*t-k)
  linarith only [q]

theorem affineBand {a l u : ℝ} (ha : 85/100 ≤ a ∧ a < 1)
    (hl : 66/100 ≤ l) (hu : u ≤ 1) (lu : l ≤ u) :
    819000000*(u-l)+215000000*(u^2-l^2) ≤ bandValue a l u := by
  have f : IntervalIntegrable (fun t : ℝ => 430000000*t) volume l u :=
    (show Continuous (fun t : ℝ => 430000000*t) by fun_prop).intervalIntegrable _ _
  have c := intervalIntegrable_const (c:=(819000000:ℝ)) (a:=l) (b:=u) (μ:=volume)
  have e := intervalIntegral.integral_mono_on_of_le_Ioo lu (c.add f)
    (modelInt ⟨by linarith [ha.1],ha.2⟩ l u)
    (fun t h => tailPoint ha ⟨hl.trans h.1.le,h.2.trans_le hu⟩)
  rw [intervalIntegral.integral_add c f,intervalIntegral.integral_const,
    intervalIntegral.integral_const_mul,integral_id,smul_eq_mul] at e
  unfold bandValue
  linarith only [e]

theorem freeBand (a : ℝ) {l u : ℝ} (hl : 1 ≤ l) (lu : l ≤ u) :
    bandValue a l u = (u-l)*(Profiles.freeFloor:ℝ) := by
  have e : bandValue a l u = ∫ _ in l..u, (Profiles.freeFloor:ℝ) := by
    apply intervalIntegral.integral_congr_Ioo_of_le lu
    intro t h
    have gt := hl.trans_lt h.1
    simp [model,gt,gt.not_lt,show ¬ t < 0 by linarith]
  rw [e,intervalIntegral.integral_const,smul_eq_mul]

#print axioms affineBand
end
end Signed.Flow
