import ZKnots
namespace Signed.Flow
open MeasureTheory AllLengths RimInput Set Step Profiles Error
noncomputable section
set_option maxHeartbeats 2500000
set_option maxRecDepth 18000

def zD (a : ℝ) (i : ℕ) := stitch 1 (dA a i) (dB a i)

theorem zSupport {a : ℝ} {i : ℕ} (h : InRow a i) :
    Supports (zWin a) (zD a i) (41/100) 2 := by
  have l : Supports (zWin a) (dA a i) (41/100) 1 := by
    intro x hx y hy
    have eq (t : ℝ) (ht : t ≤ 1) : zWin a t = positiveProxy a t := by
      rw [positiveProxy,ite_eq_left (by linarith : t ≤ 1886/1000)]
      rfl
    rw [eq x hx.2,eq y hy.2]
    exact supportA h x hx y hy
  have r : Supports (zWin a) (dB a i) 1 2 := by
    intro x hx y hy
    unfold zWin
    rw [max_eq_right (sub_nonneg.mpr hx.1),max_eq_right (sub_nonneg.mpr hy.1)]
    exact midSupp h x hx y hy
  apply glue (by norm_num) (by norm_num) l r
  have p := (jumpsRow h.lo h.hi h.range).1
  unfold dB dA dens M
  rw [sub_self,yLeft,yRight]
  linarith only [p]

theorem zNear {a b : ℝ} {i : ℕ} (hi : i < 200) (e : b-a=1/1000)
    {x : ℝ} (hx : x ∈ Icc (41/100:ℝ) 2) : |zD b i x-zD a i x| ≤ 65000 := by
  have y (u : ℝ) (hu : u ∈ Icc (0:ℝ) 1) : |dens b i u-dens a i u| ≤ 130000 := by
    have h := yParam hi hu (weight a i) (weight b i)
    rw [show weight b i-weight a i = 1/10 by unfold weight; linarith only [e],
      abs_of_pos (by norm_num : (0:ℝ) < 1/10)] at h
    unfold dens
    linarith only [h]
  unfold zD stitch
  split
  · next w =>
    have q := abs_le.mp (y x ⟨by linarith [hx.1],w.le⟩)
    unfold dA
    rw [abs_le]
    constructor <;> linarith only [q.1,q.2]
  · next w =>
    have q := abs_le.mp (y (x-1) ⟨by linarith,by linarith [hx.2]⟩)
    unfold dB
    rw [abs_le]
    constructor <;> linarith only [q.1,q.2]

theorem zChord {k : ℕ} (hk : k < 1000) {t : ℝ} (ht : t ∈ Icc (0:ℝ) 1) :
    line (zWin (gridW k) (V (gridW k))) (zWin (gridW (k+1)) (V (gridW (k+1)))) t ≤
      zWin (paramA k t) (V (paramA k t)) + 260 := by
  let i := 100+k/10
  have hi : i < 200 := by unfold i; omega
  have row (s : ℝ) (hs : s ∈ Icc (0:ℝ) 1) : InRow (paramA k s) i :=
    ⟨paramOK hk hs,by unfold i; omega,hi,paramCell k hs⟩
  have range (s : ℝ) (hs : s ∈ Icc (0:ℝ) 1) : V (paramA k s) ∈ Icc (41/100:ℝ) 2 := by
    obtain ⟨l,r⟩ := paramOK hk hs
    unfold V
    constructor <;> linarith
  have o : (0:ℝ) ∈ Icc (0:ℝ) 1 := by simp
  have p : (1:ℝ) ∈ Icc (0:ℝ) 1 := by simp
  let x := V (paramA k 0)
  let y := V (paramA k 1)
  let w := V (paramA k t)
  let d := zD (paramA k 0) i w
  let f := zD (paramA k 1) i w
  have hw : w ∈ Icc (41/100:ℝ) 2 := range t ht
  have b : |f-d| ≤ 65000 := zNear hi (by unfold paramA; ring) hw
  have c : (f-d)*(y-x)+425000000*(y-x)^2 ≤ 1040 := by
    rw [show y-x=1414/1000000 by unfold y x V paramA; ring]
    linarith only [(abs_le.mp b).2]
  have j := mul_le_mul_of_nonneg_left c (mul_nonneg ht.1 (sub_nonneg.mpr ht.2))
  have eq : w = line x y t := by unfold w x y V paramA line; ring
  have aff : zWin (paramA k t) w = line (zWin (paramA k 0) w) (zWin (paramA k 1) w) t := by
    unfold zWin
    rw [alignedBand hk ht (le_max_left 0 (w-1)) (max_le (by linarith [hw.1]) (by linarith : w-1 ≤ w))]
    unfold line
    ring
  rw [show gridW k = paramA k 0 by simp [gridW,paramA],
    show gridW (k+1) = paramA k 1 by simp [gridW,paramA],aff]
  refine (line_mono ht (zSupport (row 0 o) w hw x (range 0 o))
    (zSupport (row 1 p) w hw y (range 1 p))).trans ?_
  change line (zWin (paramA k 0) w+d*(x-w)+425000000*(x-w)^2)
    (zWin (paramA k 1) w+f*(y-w)+425000000*(y-w)^2) t ≤
    line (zWin (paramA k 0) w) (zWin (paramA k 1) w) t + 260
  have q : t*(1-t) ≤ 1/4 := by nlinarith [sq_nonneg (t-1/2)]
  rw [eq]
  unfold line
  linarith only [q,j]

theorem zCompare {k : ℕ} (hk : k < 1000) {t : ℝ} (ht : t ∈ Icc (0:ℝ) 1) :
    mu * line (Scalar.Z k) (Scalar.Z (k+1)) t + 482 ≤ zWin (paramA k t) (V (paramA k t)) := by
  have h := (line_mono ht (zKnot hk.le) (zKnot hk)).trans (zChord hk ht)
  unfold line at h ⊢
  linarith only [h]

#print axioms zCompare
end
end Signed.Flow
