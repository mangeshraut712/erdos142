import Base
import SignedCells
import Mathlib.Analysis.Convex.Deriv
namespace Signed.Error
open Set
noncomputable section
set_option maxHeartbeats 1400000

def line (a b t : ℝ) := (1-t)*a+t*b
def hinge (a b t : ℝ) := max 0 (line a b t)

theorem line_mono {t a b c d : ℝ} (ht : t ∈ Icc (0:ℝ) 1) (l : a ≤ c) (r : b ≤ d) :
    line a b t ≤ line c d t :=
  add_le_add (mul_le_mul_of_nonneg_left l (sub_nonneg.mpr ht.2))
    (mul_le_mul_of_nonneg_left r ht.1)

theorem excess (a b t : ℝ) (ht : t ∈ Icc (0:ℝ) 1) :
    line (max 0 a) (max 0 b) t ≤ hinge a b t + |b-a|/4 := by
  have q : t*(1-t) ≤ 1/4 := by nlinarith [sq_nonneg (t-1/2)]
  have n := ht.1
  have m := sub_nonneg.mpr ht.2
  have l : max 0 a ≤ hinge a b t + t*max 0 (a-b) := by
    apply max_le
    · exact add_nonneg (le_max_left _ _) (mul_nonneg n (le_max_left _ _))
    · have p := mul_le_mul_of_nonneg_left (le_max_right 0 (a-b)) n
      unfold hinge line
      linarith only [p,le_max_right 0 ((1-t)*a+t*b)]
  have r : max 0 b ≤ hinge a b t + (1-t)*max 0 (b-a) := by
    apply max_le
    · exact add_nonneg (le_max_left _ _) (mul_nonneg m (le_max_left _ _))
    · have p := mul_le_mul_of_nonneg_left (le_max_right 0 (b-a)) m
      unfold hinge line
      linarith only [p,le_max_right 0 ((1-t)*a+t*b)]
  have eq : max 0 (a-b)+max 0 (b-a) = |b-a| := by
    rcases le_total a b with h|h
    · rw [max_eq_left (sub_nonpos.mpr h),max_eq_right (sub_nonneg.mpr h),
        abs_of_nonneg (sub_nonneg.mpr h),zero_add]
    · rw [max_eq_left (sub_nonpos.mpr h),max_eq_right (sub_nonneg.mpr h),
        abs_of_nonpos (sub_nonpos.mpr h)]; ring
  refine (line_mono ht l r).trans ?_
  have q' := mul_le_mul_of_nonneg_right q (abs_nonneg (b-a))
  rw [← eq] at q' ⊢
  unfold line
  linarith only [q']

def Control (f : ℝ → ℝ) (K J : ℝ) :=
  ∃ a b : ℝ, |b-a| ≤ J ∧
    ConcaveOn ℝ (Icc 0 1) (fun t => f t-K*t^2/2-hinge a b t)

theorem chord {f : ℝ → ℝ} {K J t : ℝ} (ctrl : Control f K J)
    (pos : 0 ≤ K) (ht : t ∈ Icc (0:ℝ) 1) :
    line (f 0) (f 1) t ≤ f t + K/8 + J/4 := by
  obtain ⟨a,b,dist,cv⟩ := ctrl
  have h := cv.2 (show (0:ℝ) ∈ Icc (0:ℝ) 1 by simp)
    (show (1:ℝ) ∈ Icc (0:ℝ) 1 by simp)
    (sub_nonneg.mpr ht.2) ht.1 (by ring : 1-t+t=1)
  simp only [smul_eq_mul,mul_zero,mul_one,zero_add] at h
  rw [show hinge a b 0 = max 0 a by simp [hinge,line],
      show hinge a b 1 = max 0 b by simp [hinge,line]] at h
  have hq := mul_nonneg pos (sq_nonneg (t-1/2))
  have ex := excess a b t ht
  unfold line at ex ⊢
  linarith only [h,hq,ex,dist]

def bilinear (f : ℝ → ℝ → ℝ) (s t : ℝ) :=
  line (line (f 0 0) (f 0 1) t) (line (f 1 0) (f 1 1) t) s

/-- Coordinates s,t are normalized to the unit square. The two curvature
bounds already include the squared mesh widths. -/
theorem cell {f : ℝ → ℝ → ℝ} {s t Js Jt : ℝ}
    (hs : s ∈ Icc (0:ℝ) 1) (ht : t ∈ Icc (0:ℝ) 1)
    (row0 : Control (f 0) (4595/2) Jt)
    (row1 : Control (f 1) (4595/2) Jt)
    (col : Control (fun x => f x t) 940 Js) :
    bilinear f s t ≤ f s t + 6475/16 + (Js+Jt)/4 := by
  have l := chord row0 (by norm_num) ht
  have r := chord row1 (by norm_num) ht
  have c := chord col (by norm_num) hs
  apply (line_mono hs l r).trans
  unfold line at c ⊢
  linarith only [c]

theorem reserve {v target step jump : ℝ}
    (sample : target + 742 + jump ≤ step)
    (ch : step ≤ v + 6475/16 + jump)
    {actual : ℝ} (gaps : v ≤ actual+13+1/2) :
    target + 5181/16 ≤ actual := by linarith

theorem crossing : (180000000:ℝ)*(15/10000+1/1000)/4 ≤ 460000/4 := by norm_num

theorem scalar_reserve :
    (802533767:ℝ)*mu + 618 ≤ (Scalar.total : ℝ) - 270 - 13 := by
  rw [Scalar.exactTotal]
  norm_num [mu]

#print axioms cell
#print axioms scalar_reserve
end
end Signed.Error
