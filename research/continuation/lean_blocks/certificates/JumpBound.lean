import Exchange
namespace Signed.Flow
open MeasureTheory Step Set AllLengths RimInput
noncomputable section
set_option maxRecDepth 12000
set_option maxHeartbeats 2400000

theorem sharpG : (List.range 886).all (fun i => decide (Scalar.Gval i ≤ 762455)) = true := by
  decide +kernel

theorem gBound (i : ℕ) (hi : i < 886) : (Scalar.Gval i:ℝ) ≤ 762455 := by
  exact_mod_cast (of_decide_eq_true (List.all_eq_true.mp sharpG i (List.mem_range.mpr hi)) :
    Scalar.Gval i ≤ 762455)

theorem smallBound (y : ℝ) : smallMass Scalar.Gval y ≤ 762455*(443/1000) := by
  have s : ∑ i ∈ Finset.range 886, (clipped y (i+1) - clipped y i) =
      clipped y 886 - clipped y 0 := Finset.sum_range_sub (clipped y) 886
  have t : clipped y 886 - clipped y 0 ≤ 443/1000 := by
    rw [show clipped y 886 = min y (443/1000) by norm_num [clipped,edge],
      show clipped y 0 = min y 0 by norm_num [clipped,edge]]
    rcases le_total 0 y with h|h
    · rw [min_eq_right h,sub_zero]
      exact min_le_right _ _
    · rw [min_eq_left h,min_eq_left (by linarith : y ≤ 443/1000)]
      norm_num
  refine le_trans ?_ (mul_le_mul_of_nonneg_left t (by norm_num : (0:ℝ) ≤ 762455))
  rw [← s,Finset.mul_sum]
  exact Finset.sum_le_sum fun i hi =>
    mul_le_mul_of_nonneg_right (gBound _ (Finset.mem_range.mp hi)) (sub_nonneg.mpr (clipMono _ _))

theorem lowJump {a : ℝ} (ha : 0 ≤ a) :
    (250/mu) * cumulative Scalar.Gval (cut a 0) ≤ 180000000 := by
  have e : excess (cut a 0) ≤ 67/1000 := by
    unfold excess cut
    apply max_le <;> linarith
  have h : 0 ≤ excess (cut a 0) := le_max_left _ _
  have t : tailMass (cut a 0) ≤ 965700*(67/1000)+450000*(67/1000)^2 := by
    unfold tailMass
    gcongr
  exact (mul_le_mul_of_nonneg_left (add_le_add (smallBound (cut a 0)) t)
    (show 0 ≤ 250/mu by norm_num [mu])).trans (by norm_num [mu])

theorem stepMono (x y : ℝ) (h : x ≤ y) (i : ℕ) :
    clipped x (i+1) - clipped x i ≤ clipped y (i+1) - clipped y i := by
  unfold clipped
  rcases le_total x (edge i) with l|l
  · have e : edge i ≤ edge (i+1) := by unfold edge; gcongr; omega
    rw [min_eq_left l,min_eq_left (l.trans e),sub_self]
    exact sub_nonneg.mpr (clipMono y i)
  · rw [min_eq_right l,min_eq_right (l.trans h)]
    gcongr

theorem smallSlopes {x y : ℝ} (h : x ≤ y) :
    0 ≤ smallMass Scalar.Gval y - smallMass Scalar.Gval x ∧
    smallMass Scalar.Gval y - smallMass Scalar.Gval x ≤ 762455*(y-x) := by
  let d (i : ℕ) := clipped y i - clipped x i
  have s : ∑ i ∈ Finset.range 886, (d (i+1)-d i) = d 886 - d 0 := Finset.sum_range_sub d 886
  have g : d 886 - d 0 ≤ y-x := by
    have a : 0 ≤ d 0 := sub_nonneg.mpr (min_le_min h le_rfl)
    have b : d 886 ≤ y-x := by
      unfold d clipped
      rcases le_total x (edge 886) with l|l
      · rw [min_eq_left l]
        exact sub_le_sub (min_le_left _ _) le_rfl
      · rw [min_eq_right l,min_eq_right (l.trans h)]
        linarith
    linarith
  have e : smallMass Scalar.Gval y - smallMass Scalar.Gval x =
      ∑ i ∈ Finset.range 886, (Scalar.Gval i:ℝ)*(d (i+1)-d i) := by
    unfold smallMass
    rw [← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun i _ => ?_
    unfold d
    ring
  have nn (i : ℕ) : 0 ≤ d (i+1)-d i := by unfold d; linarith only [stepMono x y h i]
  rw [e]
  constructor
  · exact Finset.sum_nonneg fun i _ => mul_nonneg (Nat.cast_nonneg _) (nn i)
  · refine le_trans ?_ (mul_le_mul_of_nonneg_left g (by norm_num : (0:ℝ) ≤ 762455))
    rw [← s,Finset.mul_sum]
    exact Finset.sum_le_sum fun i hi =>
      mul_le_mul_of_nonneg_right (gBound _ (Finset.mem_range.mp hi)) (nn i)

#print axioms lowJump
#print axioms smallSlopes
end
end Signed.Flow
namespace Signed.Flow
open MeasureTheory Step Set AllLengths RimInput
noncomputable section
set_option maxHeartbeats 1800000

def cum := cumulative Scalar.Gval
def ar := Step.area Scalar.Gval

theorem slopes {x y : ℝ} (h : x ≤ y) (hy : y ≤ 51/100) :
    0 ≤ cum y - cum x ∧ cum y - cum x ≤ 1030000*(y-x) := by
  have a : 0 ≤ excess x := le_max_left _ _
  have b : excess x ≤ excess y := max_le_max le_rfl (sub_le_sub h le_rfl)
  have c : excess y ≤ 67/1000 := by unfold excess; apply max_le <;> linarith
  have de : excess y - excess x ≤ y-x := by
    have t : x-443/1000 ≤ excess x := le_max_right _ _
    rw [sub_le_iff_le_add]
    exact max_le (by linarith) (by linarith)
  have f : 0 ≤ tailMass y-tailMass x := by
    apply sub_nonneg.mpr
    unfold tailMass
    gcongr
  have g : tailMass y-tailMass x ≤ 1026000*(excess y-excess x) := by
    have p := mul_nonneg (sub_nonneg.mpr b) (by linarith : 0 ≤ 134/1000-excess x-excess y)
    unfold tailMass
    linarith only [p, b]
  have l := (smallSlopes h).1
  have z : smallMass Scalar.Gval y - smallMass Scalar.Gval x ≤
      762455*((y-x)-(excess y-excess x)) := by
    have q (t : ℝ) : smallMass Scalar.Gval (min t (443/1000)) = smallMass Scalar.Gval t := by
      unfold smallMass
      refine Finset.sum_congr rfl fun i hi => ?_
      have p := Finset.mem_range.mp hi
      have eq (j : ℕ) (hj : j ≤ 886) : clipped (min t (443/1000)) j = clipped t j := by
        have l' : (j:ℝ) ≤ 886 := by exact_mod_cast hj
        unfold clipped edge
        rw [min_assoc,min_eq_right (by linarith : (j:ℝ)/2000 ≤ 443/1000)]
      rw [eq _ (by omega),eq _ (by omega)]
    have e := (smallSlopes (min_le_min h (le_refl (443/1000:ℝ)))).2
    rw [q,q] at e
    have w (t : ℝ) : min t (443/1000) = t-excess t := by
      unfold excess
      rcases le_total t (443/1000) with u|u
      · rw [min_eq_left u,max_eq_left (sub_nonpos.mpr u),sub_zero]
      · rw [min_eq_right u,max_eq_right (sub_nonneg.mpr u)]
        ring
    rw [w,w] at e
    linarith only [e]
  unfold cum cumulative
  constructor <;> linarith only [l,f,g,z,de,h]

theorem cumIntegral (x y : ℝ) : (∫ t in x..y, cum t) = ar y-ar x := by
  unfold cum cumulative ar Step.area
  rw [intervalIntegral.integral_add ((smallContinuous _).intervalIntegrable _ _)
    (tailContinuous.intervalIntegrable _ _),smallInt,largeInt]
  ring

theorem arBetween {x y : ℝ} (h : x ≤ y) (hy : y ≤ 51/100) :
    (y-x)*cum x ≤ ar y-ar x ∧ ar y-ar x ≤ (y-x)*cum y := by
  have c : Continuous cum := (smallContinuous _).add tailContinuous
  have f := intervalIntegral.integral_mono_on_of_le_Ioo h (intervalIntegrable_const (μ:=volume) (c:=cum x))
    (c.intervalIntegrable _ _) (fun t p => sub_nonneg.mp (slopes p.1.le (p.2.le.trans hy)).1)
  have g := intervalIntegral.integral_mono_on_of_le_Ioo h (show IntervalIntegrable cum volume x y from c.intervalIntegrable _ _)
    (intervalIntegrable_const (μ:=volume) (c:=cum y)) (fun t p => sub_nonneg.mp (slopes p.2.le hy).1)
  rw [intervalIntegral.integral_const,smul_eq_mul,cumIntegral] at f g
  exact ⟨f,g⟩

theorem arTangent {x y : ℝ} (hx : x ≤ 51/100) (hy : y ≤ 51/100) :
    0 ≤ ar y-ar x-(y-x)*cum x ∧
      ar y-ar x-(y-x)*cum x ≤ 1030000*(y-x)^2 := by
  rcases le_total x y with h|h
  · obtain ⟨a,b⟩ := arBetween h hy
    have q := mul_le_mul_of_nonneg_left (slopes h hy).2 (sub_nonneg.mpr h)
    constructor <;> linarith only [a,b,q]
  · obtain ⟨a,b⟩ := arBetween h hx
    have q := mul_le_mul_of_nonneg_left (slopes h hx).2 (sub_nonneg.mpr h)
    constructor <;> linarith only [a,b,q]

#print axioms arTangent
end
end Signed.Flow
namespace Signed.Flow
open MeasureTheory Step Set AllLengths RimInput Error
noncomputable section
set_option maxHeartbeats 2500000

def startY (z w : ℝ) := z-3/2*max 0 (1-w)
def signedWin (z w : ℝ) := 1000/(6*mu)*(ar z-ar (startY z w))

theorem yLimit (z w : ℝ) : startY z w ≤ z := by
  unfold startY
  linarith only [le_max_left (0:ℝ) (1-w)]

theorem lineCeil {x y s : ℝ} (hx : x ≤ 51/100) (hy : y ≤ 51/100)
    (hs : s ∈ Icc (0:ℝ) 1) : line x y s ≤ 51/100 := by
  refine (line_mono hs hx hy).trans (le_of_eq ?_)
  unfold line
  ring

theorem upperAr {x y s : ℝ} (hx : x ≤ 51/100) (hy : y ≤ 51/100)
    (hs : s ∈ Icc (0:ℝ) 1) (hd : |y-x| ≤ 1/10000) :
    line (ar x) (ar y) s ≤ ar (line x y s) + 103/40000 := by
  let z := line x y s
  have hz : z ≤ 51/100 := lineCeil hx hy hs
  have u := line_mono hs (arTangent hz hx).2 (arTangent hz hy).2
  have q : s*(1-s) ≤ 1/4 := by nlinarith only [sq_nonneg (s-1/2)]
  have r : (y-x)^2 ≤ (1/10000:ℝ)^2 := by
    rw [← sq_abs (y-x)]
    gcongr
  have p := mul_le_mul q r (sq_nonneg _) (by norm_num)
  have f : line (ar x-ar z-(x-z)*cum z) (ar y-ar z-(y-z)*cum z) s =
      line (ar x) (ar y) s - ar z := by unfold z line; ring
  have e : line (1030000*(x-z)^2) (1030000*(y-z)^2) s =
      1030000*(s*(1-s)*(y-x)^2) := by unfold z line; ring
  rw [f,e] at u
  change _ ≤ ar z + _
  linarith only [u,p]

theorem lowerAr {x y z s : ℝ} (hx : x ≤ 51/100) (hy : y ≤ 51/100) (hz : z ≤ 51/100)
    (hs : s ∈ Icc (0:ℝ) 1) :
    ar z + (line x y s-z)*cum z ≤ line (ar x) (ar y) s := by
  have u := line_mono hs (arTangent hz hx).1 (arTangent hz hy).1
  unfold line at u ⊢
  linarith only [u]

def kink (w : ℝ) := max 0 (1-w)
def costJump (v w s : ℝ) := line (kink v) (kink w) s - kink (line v w s)

theorem kinkNonneg (v w : ℝ) {s : ℝ} (hs : s ∈ Icc (0:ℝ) 1) : 0 ≤ costJump v w s := by
  unfold costJump kink
  apply sub_nonneg.mpr
  apply max_le
  · simpa only [line,mul_zero,add_zero] using
      line_mono hs (le_max_left 0 (1-v)) (le_max_left 0 (1-w))
  · have e := line_mono hs (le_max_right 0 (1-v)) (le_max_right 0 (1-w))
    unfold line at e ⊢
    linarith only [e]

theorem kinkBound (v w : ℝ) {s : ℝ} (hs : s ∈ Icc (0:ℝ) 1) :
    costJump v w s ≤ |w-v|/4 := by
  have e := Error.excess (1-v) (1-w) s hs
  unfold hinge at e
  rw [show line (1-v) (1-w) s = 1-line v w s by unfold line; ring,
    show 1-w-(1-v) = -(w-v) by ring,abs_neg] at e
  unfold costJump kink
  linarith only [e]

theorem signedChord {x y s : ℝ} (hx : x ≤ 51/100) (hy : y ≤ 51/100)
    (hs : s ∈ Icc (0:ℝ) 1) (hd : |y-x| ≤ 1/10000) (v w : ℝ) :
    line (signedWin x v) (signedWin y w) s ≤
      signedWin (line x y s) (line v w s) + 1 + 180000000*costJump v w s := by
  let z := startY (line x y s) (line v w s)
  have hz : z ≤ 51/100 := (yLimit _ _).trans (lineCeil hx hy hs)
  have l := lowerAr ((yLimit x v).trans hx) ((yLimit y w).trans hy) hz hs
  have eq : line (startY x v) (startY y w) s - z = -(3/2)*costJump v w s := by
    unfold z startY costJump kink line
    ring
  rw [eq] at l
  have top := lowJump (a:=0) le_rfl
  rw [show cut 0 0 = 51/100 by norm_num [cut]] at top
  have g := (mul_le_mul_of_nonneg_left (sub_nonneg.mp (slopes hz le_rfl).1)
    (show 0 ≤ 250/mu by norm_num [mu])).trans top
  have j := mul_le_mul_of_nonneg_right g (kinkNonneg v w hs)
  have u := upperAr hx hy hs hd
  unfold signedWin
  change _ ≤ 1000/(6*mu)*(ar (line x y s)-ar z)+1+180000000*costJump v w s
  unfold line at u l ⊢
  unfold mu at j ⊢
  linarith only [u,l,j]

#print axioms signedChord
end
end Signed.Flow
