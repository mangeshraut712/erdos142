import BonusFubini
namespace Signed.Flow
open MeasureTheory Set Filter RimInput AllLengths Error Step
noncomputable section
set_option maxHeartbeats 1900000

def zSamples (i : ℕ) := (Scalar.Z i:ℝ)
def zDensity (v : ℝ) :=
  let k := ⌊1000*v⌋₊
  if 0 < v ∧ v < 3 then
    line (zSamples (Piece.idx k)) (zSamples (Piece.idx k+1)) (1000*v-k)
  else 0

theorem zMeas : Measurable zDensity := by
  let col (t : ℝ) := ⌊1000*t⌋₊
  have cm : Measurable col := (show Measurable (fun t : ℝ => 1000*t) by fun_prop).nat_floor
  have f : Measurable (fun t => zSamples (Piece.idx (col t))) :=
    (measurable_of_countable (fun k => zSamples (Piece.idx k))).comp cm
  have g : Measurable (fun t => zSamples (Piece.idx (col t)+1)) :=
    (measurable_of_countable (fun k => zSamples (Piece.idx k+1))).comp cm
  have h : Measurable (fun t : ℝ => 1000*t - (col t:ℝ)) := by fun_prop
  exact Measurable.ite (show MeasurableSet (Ioo (0:ℝ) 3) from measurableSet_Ioo)
    (((measurable_const.sub h).mul f).add (h.mul g)) measurable_const

theorem zPair {i : ℕ} (hi : i < 3001) :
    zSamples i ≤ 1440000000 ∧ zSamples (i+1) ≤ 1440000000 := by
  have h := Scalar.everyRow i hi
  simp only [Scalar.rowCheck,Bool.and_eq_true,decide_eq_true_eq] at h
  unfold zSamples
  exact ⟨by exact_mod_cast h.1.2.2.1, by exact_mod_cast h.1.2.2.2.2⟩

theorem zBound (v : ℝ) : 0 ≤ zDensity v ∧ zDensity v ≤ 1440000000 := by
  by_cases hv : 0 < v ∧ v < 3
  · let k := ⌊1000*v⌋₊
    have kl : (k:ℝ) ≤ 1000*v := Nat.floor_le (by linarith [hv.1])
    have hk : k < 3000 := by exact_mod_cast (by linarith [hv.2] : (k:ℝ) < 3000)
    have kr : 1000*v < (k:ℝ)+1 := Nat.lt_floor_add_one _
    have hy : 1000*v-k ∈ Icc (0:ℝ) 1 := ⟨sub_nonneg.mpr kl,by linarith⟩
    have hi : Piece.idx k < 3001 := by unfold Piece.idx; split <;> omega
    simp only [zDensity,ite_eq_left hv]
    constructor
    · have p := line_mono hy (show 0 ≤ zSamples (Piece.idx k) by unfold zSamples; positivity)
        (show 0 ≤ zSamples (Piece.idx k+1) by unfold zSamples; positivity)
      simpa only [line,mul_zero,add_zero] using p
    · refine (line_mono hy (zPair hi).1 (zPair hi).2).trans (le_of_eq ?_)
      unfold line
      ring
  · simp [zDensity,hv]

theorem zInt (l r : ℝ) : IntervalIntegrable zDensity volume l r := by
  apply (intervalIntegrable_const (c := (1440000000:ℝ))).mono_fun
  · exact zMeas.aestronglyMeasurable
  · refine Eventually.of_forall fun v => ?_
    simp only [Real.norm_eq_abs,abs_of_nonneg (zBound v).1,
      abs_of_nonneg (by norm_num : (0:ℝ) ≤ 1440000000)]
    exact (zBound v).2

theorem zPanel {k : ℕ} (hk : k < 3000) (u : ℝ) (hu : u ∈ Icc (0:ℝ) 1) :
    (∫ t in mesh k..((k:ℝ)+u)/1000, zDensity t) = Piece.panel zSamples k u := by
  let x := zSamples (Piece.idx k)
  let y := zSamples (Piece.idx k+1)
  let a := x-(y-x)*k
  let b := (y-x)*1000
  have e : (∫ t in mesh k..((k:ℝ)+u)/1000, zDensity t) =
      ∫ t in mesh k..((k:ℝ)+u)/1000, a+b*t := by
    apply intervalIntegral.integral_congr_Ioo_of_le (by unfold mesh; linarith [hu.1])
    intro t ht
    obtain ⟨lo,hi⟩ := ht
    unfold mesh at lo
    have bnd : (k:ℝ)+1 ≤ 3000 := by exact_mod_cast (by omega : k+1 ≤ 3000)
    have ht : 0 < t ∧ t < 3 := ⟨lt_of_le_of_lt (by positivity) lo,by linarith [hu.2]⟩
    have eq : ⌊1000*t⌋₊ = k := (Nat.floor_eq_iff (by linarith [ht.1])).mpr
      ⟨by linarith,by linarith [hu.2]⟩
    simp only [zDensity,ite_eq_left ht,eq]
    unfold a b x y line
    ring
  have c : Continuous (fun t : ℝ => b*t) := continuous_const.mul continuous_id
  rw [e,intervalIntegral.integral_add (intervalIntegrable_const (c:=a)) (c.intervalIntegrable _ _),
    intervalIntegral.integral_const,intervalIntegral.integral_const_mul,integral_id,
    smul_eq_mul,Piece.panel_eq]
  unfold a b x y mesh
  ring

theorem zFull {n : ℕ} (hn : n ≤ 3000) :
    (∫ t in (0:ℝ)..mesh n, zDensity t) =
      ∑ k ∈ Finset.range n, Piece.panel zSamples k 1 := by
  have h := intervalIntegral.sum_integral_adjacent_intervals (a:=mesh) (n:=n)
    (fun _ _ => zInt _ _)
  rw [show mesh 0 = 0 by norm_num [mesh]] at h
  rw [← h]
  refine Finset.sum_congr rfl fun k hk => ?_
  rw [show mesh (k+1) = ((k:ℝ)+1)/1000 by simp [mesh]]
  exact zPanel ((Finset.mem_range.mp hk).trans_le hn) 1 ⟨by norm_num,le_rfl⟩

theorem zPhysical {z : ℕ} (hz : z ≤ 3000000) :
    (∫ t in (0:ℝ)..micro z, zDensity t) = zIntegral z := by
  have e : micro z = (((z/1000:ℕ):ℝ)+((z%1000:ℕ):ℝ)/1000)/1000 := by
    have h : (z:ℝ) = 1000*((z/1000:ℕ):ℝ)+((z%1000:ℕ):ℝ) := by
      exact_mod_cast (show z = 1000*(z/1000)+z%1000 by omega)
    unfold micro
    linarith only [h]
  rw [← intervalIntegral.integral_add_adjacent_intervals (zInt 0 (mesh (z/1000)))
    (zInt _ (micro z)),zFull (by omega)]
  change _ = _ + Piece.panel zSamples (z/1000) (((z%1000:ℕ):ℝ)/1000)
  congr 1
  by_cases h : z/1000 < 3000
  · rw [e]
    have hu : ((z%1000:ℕ):ℝ) < 1000 := by exact_mod_cast (show z%1000 < 1000 by omega)
    exact zPanel h _ ⟨by positivity,by linarith⟩
  · have m : z%1000 = 0 := by omega
    rw [e,m,Piece.panel_eq]
    simp [mesh]

#print axioms zInt
#print axioms zPhysical
end
end Signed.Flow
