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
    simp [model,gt,gt.not_gt,show ¬ t < 0 by linarith]
  rw [e,intervalIntegral.integral_const,smul_eq_mul]

#print axioms affineBand
end
end Signed.Flow
namespace Signed.Flow
open MeasureTheory AllLengths RimInput Set Step Major
noncomputable section
set_option maxHeartbeats 1800000

def loss (w : ℝ) :=
  let x := w-1772/1000
  let y := max 0 (2-w)
  (x-y)*((Profiles.freeFloor:ℝ)-1249000000)+215000000*(x^2-y^2)

def proxy (a w : ℝ) :=
  if w ≤ 1886/1000 then bandValue a (max (-41/100) (w-1)) w / 2
  else bandValue a (min 2 w-1) (min 2 w)/2 - loss w/4

theorem exchangeBound {a w : ℝ} (ha : 0 < a ∧ a < 1) (al : 85/100 ≤ a)
    (hi : w ≤ 211/100) : proxy a w ≤ ideal a w := by
  unfold proxy ideal
  split
  · exact le_rfl
  · next h =>
    have hw := lt_of_not_ge h
    have pos : 66/100 ≤ 2772/1000-w := by linarith
    unfold loss
    dsimp only
    rcases le_total w 2 with e|e
    · rw [min_eq_right e,max_eq_right (sub_nonneg.mpr e)]
      have aff := affineBand ⟨al,ha.2⟩ pos (u:=w-1) (by linarith) (by linarith)
      have a1 := bandAdd ha (2772/1000-w) (w-1) (1886/1000)
      have a2 := bandAdd ha (w-1) (1886/1000) w
      have f := freeBand a (l:=1886/1000) (u:=w) (by norm_num) hw.le
      linarith only [a1,a2,aff,f]
    · rw [min_eq_left e,max_eq_left (sub_nonpos.mpr e),show (2:ℝ)-1=1 by norm_num]
      have aff := affineBand ⟨al,ha.2⟩ pos (u:=1) le_rfl (by linarith)
      have a1 := bandAdd ha (2772/1000-w) 1 (1886/1000)
      have f := freeBand a (l:=1) (u:=1886/1000) le_rfl (by norm_num)
      have g := freeBand a (l:=w-1) (u:=1886/1000) (by linarith) (by linarith)
      have j := freeBand a (l:=1) (u:=2) le_rfl (by norm_num)
      linarith only [a1,aff,f,g,j]

theorem proxyBound {a v : ℝ} (ha : 0 < a ∧ a < 1) (hv : -1 < v ∧ v < 1) :
    proxy a (cut v a) ≤ lowReturn v a + 1 := by
  have e : proxy a (cut v a) ≤ ideal a (cut v a) := by
    by_cases h : cut v a ≤ 1886/1000
    · simp only [proxy,ideal,ite_eq_left h,le_refl]
    · apply exchangeBound ha
      · unfold cut at h
        linarith [hv.1]
      · unfold cut
        linarith [ha.2,hv.1]
  refine e.trans ((trimBound ha hv).trans ?_)
  split <;> linarith

#print axioms proxyBound
end
end Signed.Flow
namespace Signed.Flow
open MeasureTheory AllLengths RimInput Set Step
noncomputable section
set_option maxHeartbeats 1600000

theorem zeroArea (b : ℕ → ℕ) {y : ℝ} (hy : y ≤ 0) : Step.area b y = 0 := by
  have h (i : ℕ) : pos (y-edge i) = 0 := by
    unfold pos
    exact max_eq_left (sub_nonpos.mpr (hy.trans (by rw [edgeMicro]; unfold micro; positivity)))
  have g : excess y = 0 := max_eq_left (by linarith)
  simp [Step.area,tailArea,g,squareSum,square,h]

theorem negBand (a : ℝ) {l : ℝ} (hl : l ≤ 0) :
    bandValue a l 0 = 1000/(3*mu) *
      (Step.area Scalar.Gval (cut a 0) - Step.area Scalar.Gval (cut a l)) := by
  have e : bandValue a l 0 =
      ∫ t in l..0, (500/mu) * cumulative Scalar.Gval (cut a t) := by
    apply intervalIntegral.integral_congr_Ioo_of_le hl
    intro t ht
    rw [model,ite_eq_left ht.2]
    ring
  rw [e,intervalIntegral.integral_const_mul,cutIntegral]
  ring

theorem clippedNegative {a : ℝ} (ha : 0 ≤ a) (z s : ℕ) (hz : cut a 0 = micro z) :
    (Scalar.negative z s:ℝ) ≤ bandValue a (max (-41/100) (-micro s)) 0 := by
  have q : 0 ≤ micro s := by unfold micro; positivity
  have e : Step.area Scalar.Gval (cut a (max (-41/100) (-micro s))) =
      Step.area Scalar.Gval (micro z - 3*micro s/2) := by
    rw [← hz,show cut a 0 - 3*micro s/2 = cut a (-micro s) by unfold cut; ring]
    rcases le_total (-41/100:ℝ) (-micro s) with h|h
    · rw [max_eq_right h]
    · rw [max_eq_left h,zeroArea _ (by unfold cut; linarith),
        zeroArea _ (by unfold cut; linarith)]
  rw [negBand a (max_le (by norm_num) (by linarith)),e,hz]
  refine (rounded z s).trans (mul_le_mul_of_nonneg_right (by norm_num [mu]) ?_)
  exact sub_nonneg.mpr (areaMono _ (by linarith))

#print axioms clippedNegative
end
end Signed.Flow

namespace Signed.Flow
open Step Profiles
noncomputable section
set_option maxHeartbeats 1600000

theorem ceilUpper (a : ℕ) :
    (a:ℝ)/1000000 ≤ (ceilDiv a 1000000:ℝ) := by
  have h : a ≤ ceilDiv a 1000000 * 1000000 := by unfold ceilDiv; omega
  have e := (Nat.cast_le (α:=ℝ)).mpr h
  push_cast at e
  linarith

theorem roundedLoss {u : ℕ} (hu : 1886000 < u) :
    loss (micro u) ≤ (exchange u:ℝ) := by
  let l := u-1772000
  let h := 2000000-u
  have e : h ≤ l := by unfold h l; omega
  have f : h*h ≤ l*l := Nat.mul_le_mul e e
  have ex : exchange u =
      ceilDiv ((l-h)*(freeFloor-1249000000)+215*(l*l-h*h)) 1000000 := by
    simp only [exchange,ite_eq_right hu.not_ge,l,h]
  have el : micro u - 1772/1000 = (l:ℝ)/1000000 := by
    unfold l micro
    rw [Nat.cast_sub (by omega : 1772000 ≤ u)]
    push_cast
    ring
  have eh : max 0 (2-micro u) = (h:ℝ)/1000000 := by
    unfold micro h
    rcases le_total u 2000000 with g|g
    · have q : (u:ℝ) ≤ 2000000 := by exact_mod_cast g
      rw [max_eq_right (by linarith : 0 ≤ 2-(u:ℝ)/1000000),Nat.cast_sub g]
      push_cast
      ring
    · have q : (2000000:ℝ) ≤ u := by exact_mod_cast g
      rw [max_eq_left (by linarith : 2-(u:ℝ)/1000000 ≤ 0),Nat.sub_eq_zero_of_le g]
      simp
  rw [ex]
  refine le_trans (le_of_eq ?_) (ceilUpper _)
  unfold loss
  dsimp only
  rw [el,eh]
  push_cast [Nat.cast_sub e,Nat.cast_sub f,
    Nat.cast_sub (by decide : 1249000000 ≤ freeFloor)]
  ring

#print axioms roundedLoss
end
end Signed.Flow
