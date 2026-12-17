import JumpBound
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
