import LowComplete
namespace Signed.Flow
open Set MeasureTheory AllLengths Step RimInput
noncomputable section
set_option maxRecDepth 9000
set_option maxHeartbeats 2200000

def extraZ (v : ℝ) := signedWin (cut v 0) (V v)
def bonusWidth (v : ℝ) := min (1/2) ((v+493/1000)/(1169/1000))
def extraRow (v : ℝ) := bonusWidth v * extraZ v

theorem extraNonneg (v : ℝ) : 0 ≤ extraZ v :=
  mul_nonneg (by norm_num [mu]) (sub_nonneg.mpr (areaMono _ (yLimit _ _)))

theorem arCont : Continuous ar := by
  unfold ar Step.area squareSum square pos tailArea excess
  fun_prop

theorem extraCont : Continuous extraZ := by
  have h := arCont
  unfold extraZ signedWin startY V cut
  fun_prop

theorem rowCont : Continuous extraRow := by
  have h := extraCont
  unfold extraRow bonusWidth
  fun_prop

theorem rightLess {u v : ℝ} (l : u ≤ v) (r : v ≤ 308/1000) :
    extraZ v ≤ extraZ u := by
  unfold extraZ signedWin
  have h : cut v 0 ≤ cut u 0 := by unfold cut; linarith
  have e : startY (cut u 0) (V u) ≤ startY (cut v 0) (V v) := by
    unfold startY
    rw [max_eq_right (by unfold V; linarith : 0 ≤ 1-V u),
      max_eq_right (by unfold V; linarith : 0 ≤ 1-V v)]
    unfold V cut
    linarith
  exact mul_le_mul_of_nonneg_left (sub_le_sub (areaMono _ h) (areaMono _ e)) (by norm_num [mu])

theorem roundHigh {j : ℕ} (h : j ≤ 308) :
    (Scalar.negative (510000-100*j) (436000-1414*j):ℝ) ≤ 2*extraZ (gridW j) := by
  have b : (j:ℝ) ≤ 308 := by exact_mod_cast h
  have z : micro (510000-100*j) = cut (gridW j) 0 := by
    unfold micro gridW cut
    rw [Nat.cast_sub (by omega : 100*j ≤ 510000)]
    push_cast
    ring
  have s : micro (436000-1414*j) = 1-V (gridW j) := by
    unfold micro gridW V
    rw [Nat.cast_sub (by omega : 1414*j ≤ 436000)]
    push_cast
    ring
  have p := rounded (510000-100*j) (436000-1414*j)
  have e : 0 ≤ 1-V (gridW j) := by unfold gridW V; linarith
  rw [z,s] at p
  have m := areaMono Scalar.Gval (show cut (gridW j) 0 - 3*(1-V (gridW j))/2 ≤ cut (gridW j) 0 by linarith)
  unfold extraZ signedWin startY ar mu
  rw [max_eq_right e]
  rw [show 3/2*(1-V (gridW j)) = 3*(1-V (gridW j))/2 by ring]
  linarith only [m,p]

theorem highPoint {i : ℕ} (hi : i < 308) {v : ℝ} (hv : v ∈ Icc (gridW i) (gridW (i+1))) :
    (Scalar.nHigh i:ℝ)*mu ≤ (8*1169)*extraRow v := by
  let m := min 1169 (2*(i+1+492))
  let k := 2000*Scalar.negative (510000-100*(i+1)) (436000-1414*(i+1))/563
  have h : (i:ℝ)+1 ≤ 308 := by exact_mod_cast (show i+1 ≤ 308 by omega)
  have r := rightLess hv.2 (by unfold gridW; push_cast; linarith)
  have t := roundHigh hi
  have g : 563*k ≤ 2000*Scalar.negative (510000-100*(i+1)) (436000-1414*(i+1)) :=
    Nat.mul_div_le _ _
  have f := (Nat.cast_le (α:=ℝ)).mpr g
  push_cast at f
  have c : (m:ℝ) ≤ 2*1169*bonusWidth v := by
    have l : (m:ℝ) ≤ 1169 := by exact_mod_cast (show m ≤ 1169 from min_le_left _ _)
    have y : (m:ℝ) ≤ 2*((i:ℝ)+1+492) := by
      exact_mod_cast (show m ≤ 2*(i+1+492) from min_le_right _ _)
    have a := hv.1
    unfold gridW at a
    unfold bonusWidth
    rcases le_total (1/2:ℝ) ((v+493/1000)/(1169/1000)) with w|w
    · rw [min_eq_left w]; linarith
    · rw [min_eq_right w]; linarith
  have p : (k:ℝ)*mu ≤ 4*extraZ v := by
    unfold mu
    linarith only [t,f,r,extraNonneg v,Nat.cast_nonneg (α:=ℝ) k]
  change ((m*k:ℕ):ℝ)*mu ≤ _
  rw [Nat.cast_mul,mul_assoc]
  unfold extraRow
  have z := mul_le_mul_of_nonneg_left p (Nat.cast_nonneg (α:=ℝ) m)
  have y := mul_le_mul_of_nonneg_right c (extraNonneg v)

  linarith only [z,y]

#check highPoint
#print axioms highPoint
end
end Signed.Flow

namespace Signed.Flow
open Set MeasureTheory AllLengths Step RimInput
noncomputable section
set_option maxRecDepth 14000
set_option maxHeartbeats 2400000

theorem partialHigh (f : ℕ → ℕ) (F : ℝ → ℝ) (hc : Continuous F)
    (hp : ∀ {i : ℕ}, i < 308 → ∀ {v : ℝ}, v ∈ Icc (gridW i) (gridW (i+1)) →
      (f i:ℝ)*mu ≤ (8*1169)*F v) (n : ℕ) (h : n ≤ 308) :
    (((List.range n).map f).sum:ℝ)*mu ≤
      8000*1169*(∫ v in (0:ℝ)..gridW n, F v) := by
  induction n with
  | zero => simp [gridW]
  | succ i ih =>
    have e : gridW (i+1)-gridW i = 1/1000 := by unfold gridW; push_cast; ring
    have a := intervalIntegral.integral_mono_on_of_le_Ioo
      (by linarith : gridW i ≤ gridW (i+1))
      (intervalIntegrable_const (c:=(f i:ℝ)*mu))
      ((hc.intervalIntegrable (μ:=volume) _ _).const_mul (8*1169))
      (fun v hv => hp h ⟨hv.1.le,hv.2.le⟩)
    rw [intervalIntegral.integral_const,smul_eq_mul,e,intervalIntegral.integral_const_mul] at a
    have b := intervalIntegral.integral_add_adjacent_intervals
      (hc.intervalIntegrable (μ:=volume) 0 (gridW i))
      (hc.intervalIntegrable (μ:=volume) (gridW i) (gridW (i+1)))
    rw [List.range_succ,List.map_append,List.sum_append]
    simp only [List.map_cons,List.map_nil,List.sum_cons,List.sum_nil,add_zero,Nat.cast_add]
    linarith only [a,b,ih (by omega)]

theorem signedArea : (Scalar.signedHigh:ℝ)*mu*16 ≤ ∫ v in (0:ℝ)..1, extraRow v := by
  have p := partialHigh Scalar.nHigh extraRow rowCont (fun {i} h {v} hv => highPoint (i:=i) (v:=v) h hv) 308 le_rfl
  let A := ((List.range 308).map Scalar.nHigh).sum
  have b : (128000*1169:ℕ)*Scalar.signedHigh ≤ A := Nat.mul_div_le _ _
  have g := (Nat.cast_le (α:=ℝ)).mpr b
  push_cast at g
  have f := mul_le_mul_of_nonneg_right g (show 0 ≤ mu by norm_num [mu])
  have j : 0 ≤ ∫ v in gridW 308..1, extraRow v := by
    apply intervalIntegral.integral_nonneg (by norm_num [gridW])
    intro v hv
    have e : 0 ≤ v := le_trans (by norm_num [gridW] : 0 ≤ gridW 308) hv.1
    exact mul_nonneg (le_min (by norm_num) (by positivity)) (extraNonneg _)
  have q := intervalIntegral.integral_add_adjacent_intervals
    (rowCont.intervalIntegrable (μ:=volume) 0 (gridW 308)) (rowCont.intervalIntegrable _ 1)
  change (A:ℝ)*mu ≤ _ at p
  linarith only [f,p,q,j]

#print axioms signedArea
end
end Signed.Flow
