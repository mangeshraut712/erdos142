import Families
namespace Signed.Lower
open AllLengths RimInput MeasureTheory Set Flow Step
noncomputable section
set_option maxHeartbeats 2300000
set_option maxRecDepth 14000

def floorS (a : ℝ) := max (-218/1000) (V a-1)
def widthR (a : ℝ) := min (1/2) ((a+324/1000)/(1169/1000))
def negZ (a : ℝ) := 1000/(3*mu)*(ar (cut a 0) - ar (cut a (floorS a)))
def negRow (a : ℝ) := widthR a*negZ a
def endA : ℝ := 308/1000

theorem negCont : Continuous negZ := by
  have h := arCont
  unfold negZ floorS cut V
  fun_prop

theorem negRowCont : Continuous negRow := by
  have h := negCont
  unfold negRow widthR
  fun_prop

theorem negLimit {a : ℝ} (h : a ≤ endA) : floorS a < 0 := by
  unfold endA at h
  unfold floorS V
  exact max_lt (by norm_num) (by linarith)

theorem negNonneg {a : ℝ} (h : a ≤ endA) : 0 ≤ negZ a := by
  have q := negLimit h
  exact mul_nonneg (by norm_num [mu]) (sub_nonneg.mpr
    (areaMono _ (show cut a (floorS a) ≤ cut a 0 by unfold cut; linarith)))

theorem negDecreases {a b : ℝ} (l : 0 ≤ a) (h : a ≤ b) (u : b ≤ endA) :
    negZ b ≤ negZ a := by
  have e : floorS a ≤ floorS b := max_le_max le_rfl (by unfold V; linarith)
  have m : cut b (floorS b) ≤ cut b 0 := by unfold cut; linarith [negLimit u]
  let d := (b-a)/10
  have dn : 0 ≤ d := by unfold d; linarith
  have p := intervalIntegral.integral_mono_on_of_le_Ioo m
    ((show Continuous cum by
       unfold cum cumulative
       exact (smallContinuous _).add tailContinuous).intervalIntegrable (μ:=volume) _ _)
    ((show Continuous (fun t => cum (t+d)) by
       have c : Continuous cum := (smallContinuous _).add tailContinuous
       fun_prop).intervalIntegrable _ _) (by
      intro t ht
      apply sub_nonneg.mp
      exact (slopes (by linarith : t ≤ t+d)
        (by unfold d; unfold cut at ht; linarith [ht.2])).1)
  rw [intervalIntegral.integral_comp_add_right cum,cumIntegral,cumIntegral,
    show cut b 0+d = cut a 0 by unfold d cut; ring,
    show cut b (floorS b)+d = cut a (floorS b) by unfold d cut; ring] at p
  have q : ar (cut a (floorS a)) ≤ ar (cut a (floorS b)) :=
    areaMono _ (by unfold cut; linarith)
  exact mul_le_mul_of_nonneg_left (by linarith only [p,q]) (by norm_num [mu])

theorem price {i : ℕ} (hi : i < 308) :
    (Scalar.nDiff i:ℝ) ≤ negZ (gridW (i+1)) := by
  let j := i+1
  let z := 510000-100*j
  let s := min 218000 (435998-1414*j)
  have ju : j ≤ 308 := hi
  have e : micro z = cut (gridW j) 0 := by
    unfold z micro gridW cut
    rw [Nat.cast_sub (by omega : 100*j ≤ 510000)]
    push_cast
    ring
  have p : floorS (gridW j) ≤ -micro s := by
    have q : (s:ℝ) ≤ 218000 := by exact_mod_cast (show s ≤ 218000 from min_le_left _ _)
    have w : (s:ℝ)+1414*j ≤ 435998 := by
      exact_mod_cast (show s+1414*j ≤ 435998 by unfold s; omega)
    unfold floorS V micro gridW
    exact max_le (by linarith) (by linarith)
  have t : Scalar.nDiff i ≤ Scalar.negative z s := Nat.sub_le _ _
    |>.trans (Nat.sub_le _ _)
  have b := (Nat.cast_le (α:=ℝ)).mpr t
  have g := rounded z s
  rw [e] at g
  let a := gridW j
  have l : ar (cut a (floorS a)) ≤ ar (cut a 0 - 3*micro s/2) :=
    areaMono _ (by unfold cut; change floorS a ≤ -micro s at p; linarith)
  have u : ar (cut a 0 - 3*micro s/2) ≤ ar (cut a 0) :=
    areaMono _ (sub_le_self _ (by unfold micro; positivity))
  change _ ≤ 1000/(3*(563/1000))*(ar (cut a 0)-ar (cut a 0 - 3*micro s/2)) at g
  change _ ≤ negZ a
  unfold negZ mu
  linarith only [b,g,l,u]

theorem nPoint {i : ℕ} (hi : i < 308) {a : ℝ} (ha : a ∈ Icc (gridW i) (gridW (i+1))) :
    (Scalar.nLow i:ℝ)*mu ≤ (8*1169)*(mu/4*negRow a) := by
  let m := min 1169 (2*(i+324))
  have z : 0 ≤ a := le_trans (by unfold gridW; positivity) ha.1
  have g : gridW (i+1) ≤ endA := by
    have p : (i:ℝ)+1 ≤ 308 := by exact_mod_cast (by omega : i+1 ≤ 308)
    unfold gridW endA
    push_cast
    linarith
  have q := (price hi).trans (negDecreases z ha.2 g)
  have w : (m:ℝ) ≤ 2*1169*widthR a := by
    have l : (m:ℝ) ≤ 1169 := by exact_mod_cast (show m ≤ 1169 from min_le_left _ _)
    have r : (m:ℝ) ≤ 2*((i:ℝ)+324) := by exact_mod_cast (show m ≤ 2*(i+324) from min_le_right _ _)
    have t := ha.1
    unfold gridW at t
    unfold widthR
    rcases le_total (1/2:ℝ) ((a+324/1000)/(1169/1000)) with e|e
    · rw [min_eq_left e]; linarith
    · rw [min_eq_right e]; linarith
  have b := mul_le_mul w q (by positivity) (by linarith [Nat.cast_nonneg (α:=ℝ) m])
  change ((m*Scalar.nDiff i:ℕ):ℝ)*mu ≤ _
  rw [Nat.cast_mul]
  unfold negRow
  linarith only [mul_le_mul_of_nonneg_right b (show 0 ≤ mu by norm_num [mu])]

theorem signedAreaLower : (Scalar.signedLow:ℝ)*mu*64 ≤ ∫ a in (0:ℝ)..endA, negRow a := by
  have p := partialHigh Scalar.nLow (fun a => mu/4*negRow a)
    (continuous_const.mul negRowCont) (fun {i} h {v} hv => nPoint (i:=i) (a:=v) h hv) 308 le_rfl
  rw [intervalIntegral.integral_const_mul,show gridW 308=endA by norm_num [gridW,endA]] at p
  let A := ((List.range 308).map Scalar.nLow).sum
  have t : (128*1169*563:ℕ)*Scalar.signedLow ≤ A := Nat.mul_div_le _ _
  have g := (Nat.cast_le (α:=ℝ)).mpr t
  push_cast at g
  change (A:ℝ)*mu ≤ _ at p
  unfold mu at p ⊢
  linarith only [p,g,Nat.cast_nonneg (α:=ℝ) Scalar.signedLow]

#print axioms negDecreases
#print axioms price
#print axioms signedAreaLower
end
end Signed.Lower
