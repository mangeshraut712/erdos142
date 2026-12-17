import AffineReturn
namespace Signed.Flow
open AllLengths Step Major Error Set MeasureTheory
noncomputable section
set_option maxHeartbeats 2200000
set_option maxRecDepth 15000

theorem lineDist {a b c d u h : ℝ} (hu : u ∈ Icc (0:ℝ) 1)
    (ha : |a-c| ≤ h) (hb : |b-d| ≤ h) : |line a b u-line c d u| ≤ h := by
  obtain ⟨l,r⟩ := abs_le.mp ha
  obtain ⟨s,t⟩ := abs_le.mp hb
  have e := line_mono hu l s
  have f := line_mono hu r t
  unfold line at e f ⊢
  rw [abs_le]
  constructor <;> linarith only [e,f]

theorem rowSlope {i : ℕ} {s : ℝ} (hi : i < 200) (hs : s ∈ Icc (0:ℝ) 1)
    {j : ℕ} (hj : j < 1000) :
    |rowVal i s (j+1)-rowVal i s j| ≤ 1700000 :=
  lineDist hs (knotSlope hi.le hj) (knotSlope (by omega) hj)

theorem rowGap {i : ℕ} {s : ℝ} (hi : i < 200) (hs : s ∈ Icc (0:ℝ) 1)
    {l r : ℕ} (lr : l ≤ r) (hr : r ≤ 1000) :
    |rowVal i s r-rowVal i s l| ≤ 1700000*((r:ℝ)-l) := by
  induction r,lr using Nat.le_induction with
  | base => simp
  | succ j h ih =>
    have e := abs_sub_le (rowVal i s (j+1)) (rowVal i s j) (rowVal i s l)
    have b := rowSlope hi hs (show j < 1000 by omega)
    push_cast
    linarith only [e,b,ih (by omega)]

def col (x : ℝ) := min 999 ⌊1000*x⌋₊
def frac (x : ℝ) := 1000*x-col x
def Y (i : ℕ) (s x : ℝ) :=
  line (rowVal i s (col x)) (rowVal i s (col x+1)) (frac x)

theorem colLt (x : ℝ) : col x < 1000 := Nat.lt_succ_of_le (min_le_left _ _)

theorem fracOK {x : ℝ} (hx : x ∈ Icc (0:ℝ) 1) : frac x ∈ Icc (0:ℝ) 1 := by
  have a : (col x:ℝ) ≤ 1000*x :=
    (Nat.cast_le.mpr (min_le_right 999 ⌊1000*x⌋₊)).trans (Nat.floor_le (by linarith [hx.1]))
  refine ⟨sub_nonneg.mpr a,?_⟩
  unfold frac col
  rcases le_total 999 ⌊1000*x⌋₊ with e|e
  · rw [min_eq_left e]; push_cast; linarith [hx.2]
  · rw [min_eq_right e]; linarith [Nat.lt_floor_add_one (1000*x)]

theorem yLeft (i : ℕ) (s : ℝ) : Y i s 0 = rowVal i s 0 := by
  norm_num [Y,frac,col,line]
theorem yRight (i : ℕ) (s : ℝ) : Y i s 1 = rowVal i s 1000 := by
  have m : col 1 = 999 := by norm_num [col]
  rw [Y,frac,m]
  norm_num [line]

theorem yModel {i : ℕ} {a : ℝ} (ha : 100*(a+1) ∈ Icc (i:ℝ) (i+1)) {x : ℝ}
    (hx : x ∈ Ioo (0:ℝ) 1) : model a x = Y i (100*(a+1)-i) x := by
  have m : ⌊1000*x⌋₊ ≤ 999 := by
    have e := Nat.floor_le (by linarith [hx.1] : 0 ≤ 1000*x)
    have h : ⌊1000*x⌋₊ < 1000 := by exact_mod_cast (by linarith [hx.2] : (⌊1000*x⌋₊:ℝ) < 1000)
    omega
  simp only [model,ite_eq_right hx.1.not_gt,ite_eq_left (And.intro hx.1 hx.2),atParam ha,
    Y,frac,col,min_eq_right m]
  unfold Major.blend tab rowVal line
  ring

theorem yOrdered {i : ℕ} {s x y : ℝ} (hi : i < 200) (hs : s ∈ Icc (0:ℝ) 1)
    (hx : x ∈ Icc (0:ℝ) 1) (hy : y ∈ Icc (0:ℝ) 1) (le : x ≤ y) :
    |Y i s y - Y i s x| ≤ 1700000000*(y-x) := by
  have b : col x ≤ col y := min_le_min le_rfl (Nat.floor_mono (by linarith : 1000*x ≤ 1000*y))
  have d (t : ℝ) := rowSlope hi hs (colLt t)
  have e (t : ℝ) : Y i s t = rowVal i s (col t) +
      frac t * (rowVal i s (col t+1) - rowVal i s (col t)) := by unfold Y line; ring
  rcases b.eq_or_lt with h|h
  · rw [e,e,h,show frac x = 1000*x-col y by unfold frac; rw [h]]
    rw [abs_le]
    obtain ⟨a,c⟩ := abs_le.mp (d y)
    have u := mul_le_mul_of_nonneg_left a (sub_nonneg.mpr le)
    have v := mul_le_mul_of_nonneg_left c (sub_nonneg.mpr le)
    unfold frac
    constructor <;> linarith only [u,v]
  · have g := rowGap hi hs (show col x+1 ≤ col y by omega) (colLt y).le
    have u := mul_le_mul_of_nonneg_left (d y) (fracOK hy).1
    have v := mul_le_mul_of_nonneg_left (d x) (sub_nonneg.mpr (fracOK hx).2)
    rw [← abs_of_nonneg (fracOK hy).1,← abs_mul] at u
    rw [← abs_of_nonneg (sub_nonneg.mpr (fracOK hx).2),← abs_mul] at v
    rw [abs_of_nonneg (fracOK hy).1] at u
    rw [abs_of_nonneg (sub_nonneg.mpr (fracOK hx).2)] at v
    rw [abs_le] at u v g
    rw [e,e,abs_le]
    push_cast at g
    unfold frac at u v ⊢
    constructor <;> linarith only [u.1,u.2,v.1,v.2,g.1,g.2]

theorem yParam {i : ℕ} (hi : i < 200) {x : ℝ} (hx : x ∈ Icc (0:ℝ) 1) (s t : ℝ) :
    |Y i t x - Y i s x| ≤ 1300000*|t-s| := by
  have h (j : ℕ) (hj : j ≤ 1000) : |rowVal i t j-rowVal i s j| ≤ 1300000*|t-s| := by
    rw [show rowVal i t j-rowVal i s j = ((Profiles.data (i+1) j:ℝ)-Profiles.data i j)*(t-s)
      by unfold rowVal line; ring,abs_mul]
    exact mul_le_mul_of_nonneg_right (knotParam hi hj) (abs_nonneg _)
  exact lineDist (fracOK hx) (h _ (colLt x).le) (h _ (colLt x))

#print axioms yModel
#print axioms yOrdered
#print axioms yParam
end
end Signed.Flow
