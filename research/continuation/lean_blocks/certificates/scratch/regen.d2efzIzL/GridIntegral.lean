import Trim
import TableIntegrals
namespace Signed.Flow
open MeasureTheory AllLengths RimInput Set Step Major Profiles Error Filter
noncomputable section
set_option maxHeartbeats 1800000

def gridA (r : ℕ) := (r:ℝ)/1000-1
def sample (r k : ℕ) := (mix data r k:ℝ)/10

theorem gridIndex (r : ℕ) :
    ⌊100*(gridA r+1)⌋₊ = r/10 ∧
    100*(gridA r+1) - ((r/10:ℕ):ℝ) = ((r%10:ℕ):ℝ)/10 := by
  have h : (r:ℝ) = 10*((r/10:ℕ):ℝ)+((r%10:ℕ):ℝ) := by exact_mod_cast (show r = 10*(r/10)+r%10 by omega)
  have e : ((r%10:ℕ):ℝ) < 10 := by exact_mod_cast (show r%10 < 10 by omega)
  have nn : (0:ℝ) ≤ ((r%10:ℕ):ℝ) := by positivity
  unfold gridA
  constructor
  · apply (Nat.floor_eq_iff (by linarith : 0 ≤ 100 * ((r:ℝ) / 1000 - 1 + 1))).mpr
    constructor <;> linarith
  · linarith

theorem sampleLine {r : ℕ} (hr : r ≤ 2000) (k : ℕ) :
    sample r k = 10^9 * line (tab (r/10) k) (tab (r/10+1) k) (((r%10:ℕ):ℝ)/10) := by
  unfold sample mix tab line
  dsimp only
  by_cases b : r < 2000
  · rw [min_eq_right (by omega : r/10+1 ≤ 200)]
    push_cast [Nat.cast_sub (by omega : r%10 ≤ 10)]
    ring
  · have e : r%10 = 0 := by omega
    rw [e]
    push_cast
    ring

theorem gridPoint {r k : ℕ} (hr : r ≤ 2000) (hk : k < 1000) {t : ℝ}
    (hl : (k:ℝ) ≤ 1000*t) (hu : 1000*t < k+1) (hp : 0 < t) :
    model (gridA r) t = line (sample r k) (sample r (k+1)) (1000*t-k) := by
  have h' : (k:ℝ)+1 ≤ 1000 := by exact_mod_cast (show k+1 ≤ 1000 by omega)
  have ht : 0 < t ∧ t < 1 := ⟨hp,by linarith⟩
  have eq : ⌊1000*t⌋₊ = k := (Nat.floor_eq_iff (by linarith)).mpr ⟨hl,hu⟩
  simp only [model,ite_eq_right hp.not_gt,ite_eq_left ht,value,eq,(gridIndex r).1,
    (gridIndex r).2,sampleLine hr]
  unfold Major.blend line
  ring

theorem sampleBound {r k : ℕ} (hr : r ≤ 2000) (hk : k ≤ 1000) :
    sample r k ≤ 2000000000 := by
  have h (i : ℕ) (hi : i ≤ 200) : data i k ≤ 2000000000 := by
    have q := tabBound hi hk
    unfold tab at q
    exact_mod_cast (by linarith only [q] : (data i k:ℝ) ≤ 2000000000)
  have e : mix data r k ≤ 20000000000 := by
    unfold mix
    dsimp only
    refine (Nat.add_le_add (Nat.mul_le_mul_left _ (h _ (by omega)))
      (Nat.mul_le_mul_left _ (h _ (by omega)))).trans ?_
    omega
  have c := (Nat.cast_le (α:=ℝ)).mpr e
  push_cast at c
  unfold sample
  linarith only [c]

theorem gridBounds {r : ℕ} (hr : r ≤ 2000) {t : ℝ} (ht : 0 < t ∧ t < 1) :
    0 ≤ model (gridA r) t ∧ model (gridA r) t ≤ 2000000000 := by
  let k := ⌊1000*t⌋₊
  have kl : (k:ℝ) ≤ 1000*t := Nat.floor_le (by linarith [ht.1])
  have hk : k < 1000 := by exact_mod_cast (by linarith [ht.2] : (k:ℝ) < 1000)
  have kr : 1000*t < (k:ℝ)+1 := Nat.lt_floor_add_one _
  have hy : 1000*t-k ∈ Icc (0:ℝ) 1 := ⟨sub_nonneg.mpr kl,by linarith⟩
  rw [gridPoint hr hk kl kr ht.1]
  constructor
  · have p := line_mono hy (show 0 ≤ sample r k by unfold sample; positivity)
      (show 0 ≤ sample r (k+1) by unfold sample; positivity)
    simpa [line] using p
  · refine (line_mono hy (sampleBound hr (by omega : k ≤ 1000))
      (sampleBound hr (by omega : k+1 ≤ 1000))).trans (le_of_eq ?_)
    unfold line
    ring

theorem gridInt {r : ℕ} (hr : r ≤ 2000) (l u : ℝ) :
    IntervalIntegrable (model (gridA r)) volume l u := by
  have c : Continuous (fun t => |negativeValue (gridA r) t| + 2000000000) :=
    (negContinuous _).abs.add continuous_const
  apply (c.intervalIntegrable l u).mono_fun
  · exact (modelMeas _).aestronglyMeasurable
  · refine Eventually.of_forall fun t => ?_
    simp only [Real.norm_eq_abs]
    have nn := abs_nonneg (negativeValue (gridA r) t)
    rw [abs_of_nonneg (show 0 ≤ |negativeValue (gridA r) t|+2000000000 by linarith)]
    by_cases h : 0 < t ∧ t < 1
    · obtain ⟨l',u'⟩ := gridBounds hr h
      rw [abs_of_nonneg l']
      linarith
    · simp only [model,ite_eq_right h]
      split
      · change |negativeValue (gridA r) t| ≤ _
        linarith
      · split <;> norm_num [Profiles.freeFloor] <;> linarith

#print axioms gridPoint
#print axioms gridInt
end
end Signed.Flow
namespace Signed.Flow
open MeasureTheory AllLengths RimInput Set Step Major Profiles Error
noncomputable section
set_option maxHeartbeats 1800000

def mesh (k : ℕ) := (k:ℝ)/1000

theorem gridPanel {r k : ℕ} (hr : r ≤ 2000) (hk : k < 1000) (u : ℝ)
    (hu : u ∈ Icc (0:ℝ) 1) :
    bandValue (gridA r) (mesh k) ((k+u)/1000) = Piece.panel (sample r) k u := by
  let x := sample r k
  let y := sample r (k+1)
  let a := x-(y-x)*k
  let b := (y-x)*1000
  have e : bandValue (gridA r) (mesh k) ((k+u)/1000) =
      ∫ t in mesh k..((k:ℝ)+u)/1000, a+b*t := by
    apply intervalIntegral.integral_congr_Ioo_of_le (by unfold mesh; linarith [hu.1])
    intro t ht
    obtain ⟨lo,hi⟩ := ht
    unfold mesh at lo
    rw [gridPoint hr hk (by linarith) (by linarith [hu.2]) (lt_of_le_of_lt (by positivity) lo)]
    unfold a b x y line
    ring
  have c : Continuous (fun t : ℝ => b*t) := continuous_const.mul continuous_id
  rw [e,intervalIntegral.integral_add (intervalIntegrable_const (c:=a)) (c.intervalIntegrable _ _),
    intervalIntegral.integral_const,intervalIntegral.integral_const_mul,integral_id,
    smul_eq_mul,Piece.panel_eq]
  simp only [Piece.idx,ite_eq_left hk]
  unfold a b x y mesh
  ring

theorem gridFull {r n : ℕ} (hr : r ≤ 2000) (hn : n ≤ 1000) :
    bandValue (gridA r) 0 (mesh n) =
      ∑ k ∈ Finset.range n, Piece.panel (sample r) k 1 := by
  have h := intervalIntegral.sum_integral_adjacent_intervals (a:=mesh) (n:=n)
    (fun _ _ => gridInt hr _ _)
  rw [show mesh 0 = 0 by norm_num [mesh]] at h
  unfold bandValue
  rw [← h]
  refine Finset.sum_congr rfl fun k hk => ?_
  rw [show mesh (k+1) = ((k:ℝ)+1)/1000 by simp [mesh]]
  exact gridPanel hr ((Finset.mem_range.mp hk).trans_le hn) 1 ⟨by norm_num,le_rfl⟩

theorem gridPhysical {r z : ℕ} (hr : r ≤ 2000) (hz : z ≤ 1000000) :
    bandValue (gridA r) 0 (micro z) = xIntegral r z := by
  have e : micro z = (((z/1000:ℕ):ℝ)+((z%1000:ℕ):ℝ)/1000)/1000 := by
    have h : (z:ℝ) = 1000*((z/1000:ℕ):ℝ)+((z%1000:ℕ):ℝ) := by
      exact_mod_cast (show z = 1000*(z/1000)+z%1000 by omega)
    unfold micro
    linarith only [h]
  have eq : bandValue (gridA r) 0 (mesh (z/1000)) +
      bandValue (gridA r) (mesh (z/1000)) (micro z) = bandValue (gridA r) 0 (micro z) :=
    intervalIntegral.integral_add_adjacent_intervals (gridInt hr _ _) (gridInt hr _ _)
  rw [← eq,gridFull hr (by omega)]
  change _ = _ + Piece.panel (sample r) (z/1000) (((z%1000:ℕ):ℝ)/1000)
  congr 1
  by_cases h : z/1000 < 1000
  · rw [e]
    have hu : ((z%1000:ℕ):ℝ) < 1000 := by exact_mod_cast (show z%1000 < 1000 by omega)
    exact gridPanel hr h _ ⟨by positivity,by linarith⟩
  · have m : z%1000 = 0 := by omega
    rw [e,m,Piece.panel_eq]
    simp [bandValue,mesh]

theorem gridRound {r z : ℕ} (hr : r ≤ 2000) (hz : z ≤ 1000000) :
    (prim r z:ℝ) ≤ bandValue (gridA r) 0 (micro z) ∧
    bandValue (gridA r) 0 (micro z) < (prim r z:ℝ)+1 := by
  rw [gridPhysical hr hz]
  exact tableEval allRows r z hr (by omega)

#print axioms gridRound
end
end Signed.Flow
