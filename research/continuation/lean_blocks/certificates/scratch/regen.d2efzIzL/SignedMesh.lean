import ControlStep
import JumpBound
namespace Signed.Flow
open MeasureTheory AllLengths RimInput Set Step Major Profiles Error Filter
noncomputable section
set_option maxHeartbeats 2200000

def W (i k : ℕ) (s t : ℝ) := cut (((i:ℝ)+s)/100-1) (((k:ℝ)+t)/1000)
def Z (k : ℕ) (t : ℝ) := cut (((k:ℝ)+t)/1000) 0
def signedCell (i k : ℕ) (s t : ℝ) := signedWin (Z k t) (W i k s t)
def kinkCell (i k : ℕ) (s t : ℝ) := kink (W i k s t)
def smoothCell (i k : ℕ) (s t : ℝ) := signedCell i k s t - 180000000*kinkCell i k s t

theorem Wrow (i k : ℕ) (s t : ℝ) : line (W i k s 0) (W i k s 1) t = W i k s t := by
  unfold line W cut
  ring

theorem Wcol (i k : ℕ) (s t : ℝ) : line (W i k 0 t) (W i k 1 t) s = W i k s t := by
  unfold line W cut
  ring

theorem Zbound (k : ℕ) {t : ℝ} (ht : 0 ≤ t) : Z k t ≤ 51/100 := by
  unfold Z cut
  linarith [Nat.cast_nonneg (α:=ℝ) k]

theorem twice {f : ℝ → ℝ → ℝ} {s t e d : ℝ} (hs : s ∈ Icc (0:ℝ) 1)
    (a : line (f 0 0) (f 0 1) t ≤ f 0 t+e) (b : line (f 1 0) (f 1 1) t ≤ f 1 t+e)
    (c : line (f 0 t) (f 1 t) s ≤ f s t+d) :
    bilinear f s t ≤ f s t+e+d := by
  refine (line_mono hs a b).trans ?_
  unfold line at c ⊢
  linarith only [c]

theorem smoothChord (i k : ℕ) {s t : ℝ} (hs : s ∈ Icc (0:ℝ) 1) (ht : t ∈ Icc (0:ℝ) 1) :
    bilinear (smoothCell i k) s t ≤ smoothCell i k s t+1+1 := by
  have row (a : ℝ) : line (smoothCell i k a 0) (smoothCell i k a 1) t ≤ smoothCell i k a t+1 := by
    have h := signedChord (Zbound k le_rfl) (Zbound k zero_le_one) ht
      (by unfold Z cut; rw [abs_le]; constructor <;> linarith) (W i k a 0) (W i k a 1)
    unfold costJump at h
    rw [Wrow,show line (Z k 0) (Z k 1) t = Z k t by unfold line Z cut; ring] at h
    unfold smoothCell signedCell kinkCell
    unfold line at h ⊢
    linarith only [h]
  refine twice hs (row 0) (row 1) ?_
  have h := signedChord (Zbound k ht.1) (Zbound k ht.1) hs (by norm_num) (W i k 0 t) (W i k 1 t)
  unfold costJump at h
  rw [Wcol,show line (Z k t) (Z k t) s = Z k t by unfold line; ring] at h
  unfold smoothCell signedCell kinkCell
  unfold line at h ⊢
  linarith only [h]

theorem kinkChord (i k : ℕ) {s t : ℝ} (hs : s ∈ Icc (0:ℝ) 1) (ht : t ∈ Icc (0:ℝ) 1) :
    bilinear (kinkCell i k) s t ≤ kinkCell i k s t+(15/10000)/4+(1/1000)/4 := by
  have row (a : ℝ) : line (kinkCell i k a 0) (kinkCell i k a 1) t ≤
      kinkCell i k a t+(15/10000)/4 := by
    have h := kinkBound (W i k a 0) (W i k a 1) ht
    unfold costJump at h
    rw [Wrow,show W i k a 1 - W i k a 0 = 15/10000 by unfold W cut; ring,
      abs_of_pos (by norm_num : (0:ℝ) < 15/10000)] at h
    unfold kinkCell
    linarith only [h]
  refine twice hs (row 0) (row 1) ?_
  have h := kinkBound (W i k 0 t) (W i k 1 t) hs
  unfold costJump at h
  rw [Wcol,show W i k 1 t - W i k 0 t = -(1/1000) by unfold W cut; ring,
    abs_neg,abs_of_pos (by norm_num : (0:ℝ) < 1/1000)] at h
  unfold kinkCell
  linarith only [h]

theorem noCross {i k : ℕ} (n : ¬ Hits i k) :
    W i k 0 1 ≤ 1 ∨ 1 ≤ W i k 1 0 := by
  by_contra! h
  apply n
  let t := 400*(1-W i k 1 0)
  have e : W i k 0 1 = W i k 1 0 + 1/400 := by unfold W cut; ring
  have l : 0 ≤ t := by unfold t; linarith [h.2]
  have u : t ≤ 1 := by unfold t; linarith [h.1]
  refine ⟨1-t,⟨by linarith,by linarith⟩,t,⟨l,u⟩,?_⟩
  unfold cutReal t W cut
  ring

theorem kinkExact {i k : ℕ} (n : ¬ Hits i k) {s t : ℝ}
    (hs : s ∈ Icc (0:ℝ) 1) (ht : t ∈ Icc (0:ℝ) 1) :
    bilinear (kinkCell i k) s t = kinkCell i k s t := by
  have o : (0:ℝ) ∈ Icc (0:ℝ) 1 := by simp
  have p : (1:ℝ) ∈ Icc (0:ℝ) 1 := by simp
  unfold bilinear
  rcases noCross n with e|e
  · have a (x y : ℝ) (hx : x ∈ Icc (0:ℝ) 1) (hy : y ∈ Icc (0:ℝ) 1) :
        kinkCell i k x y = 1-W i k x y := by
      apply max_eq_right
      unfold W cut at e ⊢
      linarith [hx.1,hy.2]
    rw [a 0 0 o o,a 0 1 o p,a 1 0 p o,a 1 1 p p,a s t hs ht]
    unfold line W cut
    ring
  · have a (x y : ℝ) (hx : x ∈ Icc (0:ℝ) 1) (hy : y ∈ Icc (0:ℝ) 1) :
        kinkCell i k x y = 0 := by
      unfold kinkCell kink
      apply max_eq_left
      unfold W cut at e ⊢
      linarith [hx.2,hy.1]
    rw [a 0 0 o o,a 0 1 o p,a 1 0 p o,a 1 1 p p,a s t hs ht]
    simp [line]

theorem signedPaid {i k : ℕ} (hi : i < 200) (hk : k < 1000)
    {s t : ℝ} (hs : s ∈ Icc (0:ℝ) 1) (ht : t ∈ Icc (0:ℝ) 1) :
    bilinear (signedCell i k) s t ≤ signedCell i k s t+2+interp payment i (i+1) k s t := by
  have p : 180000000*(bilinear (kinkCell i k) s t-kinkCell i k s t) ≤
      interp payment i (i+1) k s t := by
    by_cases n : Hits i k
    · obtain ⟨x,hx,y,hy,q⟩ := n
      rw [crossingPrice hi hk hx hy q]
      linarith only [kinkChord i k hs ht]
    · rw [kinkExact n hs ht,sub_self,mul_zero]
      have f (j b : ℕ) : 0 ≤ payment j b := by unfold payment; split <;> norm_num
      have g (j : ℕ) : 0 ≤ line (payment j k) (payment j (k+1)) t := by
        simpa only [line,mul_zero,add_zero] using line_mono ht (f j k) (f j (k+1))
      simpa only [interp,line,mul_zero,add_zero] using line_mono hs (g i) (g (i+1))
  have e : bilinear (smoothCell i k) s t =
      bilinear (signedCell i k) s t-180000000*bilinear (kinkCell i k) s t := by
    unfold bilinear smoothCell line
    ring
  have h := smoothChord i k hs ht
  rw [e] at h
  unfold smoothCell at h
  linarith only [p,h]

def regularCell (i k : ℕ) (s t : ℝ) := cellProxy i k s t - signedCell i k s t

def RegularEstimate : Prop :=
  ∀ i k : ℕ, i < 200 → k < 1000 → ∀ s ∈ Icc (0:ℝ) 1, ∀ t ∈ Icc (0:ℝ) 1,
    bilinear (regularCell i k) s t ≤ regularCell i k s t + 739

theorem fromRegular (p : RegularEstimate) : LowComparison := by
  intro i k hi hk s hs t ht v a vl vr al ar
  have e : bilinear (regularCell i k) s t =
      bilinear (cellProxy i k) s t - bilinear (signedCell i k) s t := by
    unfold bilinear regularCell line
    ring
  have r := p i k hi hk s hs t ht
  rw [e] at r
  unfold regularCell at r
  have j := signedPaid hi hk hs ht
  have q := nodes hi hk
  have c (x y : ℕ) (hx : x ≤ 200) (hy : y ≤ 1000) :=
    atKnot (Profiles.knots x y (by omega) (by omega))
  have b := line_add hs
    (line_add ht ((c i k hi.le hk.le).trans q.a)
      ((c i (k+1) hi.le (by omega)).trans q.b))
    (line_add ht ((c (i+1) k (by omega) hk.le).trans q.c)
      ((c (i+1) (k+1) (by omega) (by omega)).trans q.d))
  change interp goal i (i+1) k s t + 742 + interp payment i (i+1) k s t ≤
    bilinear (cellProxy i k) s t at b
  rw [scaledGoal hi] at b
  have g : cellProxy i k s t ≤ lowReturn v a + 1 := proxyBound ⟨al,ar⟩ ⟨vl,vr⟩
  linarith only [b,r,j,g]

theorem rateFromRegular (p : RegularEstimate) (step : TerminalStep) (m : ℕ) (hm : 2 ≤ m) :
    ∀ᶠ n : ℕ in atTop, ∃ A : Finset (Fin n → ZMod m), Good A ∧
      ((562123/1000000:ℝ) * m)^n ≤ A.card :=
  conditionalRate (fromRegular p) step m hm

#check rateFromRegular
#print axioms signedPaid
#print axioms fromRegular
#print axioms rateFromRegular
end
end Signed.Flow

namespace Signed.Flow
open MeasureTheory Step Set AllLengths RimInput
noncomputable section
set_option maxHeartbeats 1800000

theorem closedInt {a : ℝ} (ha : a ∈ Icc (0:ℝ) 1) (l u : ℝ) :
    IntervalIntegrable (model a) volume l u := by
  rcases ha.1.eq_or_lt with e|l'
  · rw [← e,show (0:ℝ) = gridA 1000 by norm_num [gridA]]
    exact gridInt (by decide) l u
  rcases ha.2.eq_or_lt with e|r'
  · rw [e,show (1:ℝ) = gridA 2000 by norm_num [gridA]]
    exact gridInt (by decide) l u
  exact modelInt ⟨l',r'⟩ l u

def positiveProxy (a w : ℝ) :=
  if w ≤ 1886/1000 then bandValue a (max 0 (w-1)) w / 2
  else bandValue a (min 2 w-1) (min 2 w)/2 - loss w/4

theorem splitProxy {a : ℝ} (ha : a ∈ Icc (0:ℝ) 1) (w : ℝ) :
    proxy a w - signedWin (cut a 0) w = positiveProxy a w := by
  rcases le_total 1 w with h|h
  · have e : startY (cut a 0) w = cut a 0 := by
      simp [startY,max_eq_left (sub_nonpos.mpr h)]
    simp only [proxy,positiveProxy,signedWin,e,sub_self,mul_zero,sub_zero,
      max_eq_right (sub_nonneg.mpr h),max_eq_right (by linarith : -41/100 ≤ w-1)]
  · let l := max (-41/100) (w-1)
    have e : Step.area Scalar.Gval (cut a l) = ar (startY (cut a 0) w) := by
      unfold ar startY
      rw [max_eq_right (sub_nonneg.mpr h),show cut a 0-3/2*(1-w)=cut a (w-1) by unfold cut; ring]
      unfold l
      rcases le_total (-41/100:ℝ) (w-1) with r|r
      · rw [max_eq_right r]
      · rw [max_eq_left r,zeroArea _ (by unfold cut; linarith [ha.1]),
          zeroArea _ (by unfold cut; linarith [ha.1])]
    have z := negBand a (show l ≤ 0 by unfold l; apply max_le <;> linarith)
    rw [e] at z
    have g : bandValue a l 0 + bandValue a 0 w = bandValue a l w :=
      intervalIntegral.integral_add_adjacent_intervals (closedInt ha l 0) (closedInt ha 0 w)
    unfold proxy positiveProxy
    rw [ite_eq_left (by linarith : w ≤ 1886/1000),ite_eq_left (by linarith : w ≤ 1886/1000),
      max_eq_left (sub_nonpos.mpr h)]
    change bandValue a l w / 2 - _ = _
    rw [← g,z]
    unfold signedWin ar
    ring

theorem removeSigned (i k : ℕ) (hk : k < 1000) (s : ℝ) {t : ℝ} (ht : t ∈ Icc (0:ℝ) 1) :
    regularCell i k s t = positiveProxy (((k:ℝ)+t)/1000) (W i k s t) := by
  have h : (k:ℝ)+1 ≤ 1000 := by exact_mod_cast (show k+1 ≤ 1000 by omega)
  exact splitProxy ⟨by linarith [ht.1,Nat.cast_nonneg (α:=ℝ) k],by linarith [ht.2]⟩ _

#print axioms removeSigned
end
end Signed.Flow
