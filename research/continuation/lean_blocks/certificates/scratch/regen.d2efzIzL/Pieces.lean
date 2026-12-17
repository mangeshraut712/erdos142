import WindowIntegral
import Glue
namespace Signed.Flow
open Set MeasureTheory Step
noncomputable section
set_option maxHeartbeats 2600000
set_option maxRecDepth 12000

abbrev M : ℝ := (Profiles.freeFloor:ℝ)
def dA (a : ℝ) (i : ℕ) (x : ℝ) := dens a i x/2
def dB (a : ℝ) (i : ℕ) (x : ℝ) := (M-dens a i (x-1))/2
def dC (a : ℝ) (i : ℕ) (x : ℝ) := dB a i x - (2*(M-1249000000)+430000000*(228/1000))/4
def dD (x : ℝ) := -(M-1249000000+430000000*(x-1772/1000))/4

variable {a : ℝ} {i : ℕ}

theorem closedAdd (h : InRow a i) (x y z : ℝ) :
    bandValue a x y + bandValue a y z = bandValue a x z :=
  intervalIntegral.integral_add_adjacent_intervals (closedInt h.unit x y) (closedInt h.unit y z)

theorem supportA (h : InRow a i) :
    Supports (positiveProxy a) (dA a i) (41/100) 1 := by
  have e (x : ℝ) (hx : x ∈ Icc (41/100:ℝ) 1) : positiveProxy a x = bandValue a 0 x/2 := by
    rw [positiveProxy,ite_eq_left (by linarith [hx.2] : x ≤ 1886/1000),
      max_eq_left (sub_nonpos.mpr hx.2)]
  intro x hx y hy
  have t := (abs_le.mp (intervalTaylor h (x:=x) (y:=y)
    ⟨by linarith [hx.1],hx.2⟩ ⟨by linarith [hy.1],hy.2⟩)).2
  rw [e x hx,e y hy,dA]
  linarith only [t,closedAdd h 0 x y]

def midWin (a w : ℝ) := bandValue a (w-1) w/2

theorem midSupp (h : InRow a i) : Supports (midWin a) (dB a i) 1 2 := by
  intro x hx y hy
  have t := (abs_le.mp (intervalTaylor h (x:=x-1) (y:=y-1)
    ⟨by linarith [hx.1],by linarith [hx.2]⟩ ⟨by linarith [hy.1],by linarith [hy.2]⟩)).1
  have b := closedAdd h (x-1) 1 x
  have c := closedAdd h (y-1) 1 y
  rw [freeBand a le_rfl hx.1] at b
  rw [freeBand a le_rfl hy.1] at c
  unfold midWin dB M
  linarith only [t,b,c,closedAdd h (x-1) (y-1) 1]

theorem supportB (h : InRow a i) :
    Supports (positiveProxy a) (dB a i) 1 (1886/1000) := by
  have e (x : ℝ) (hx : x ∈ Icc (1:ℝ) (1886/1000)) : positiveProxy a x = midWin a x := by
    rw [positiveProxy,ite_eq_left hx.2,max_eq_right (sub_nonneg.mpr hx.1)]
    rfl
  intro x hx y hy
  rw [e x hx,e y hy]
  exact midSupp h x ⟨hx.1,by linarith [hx.2]⟩ y ⟨hy.1,by linarith [hy.2]⟩

theorem supportC (h : InRow a i) :
    Supports (positiveProxy a) (dC a i) (1886/1000) 2 := by
  have e (x : ℝ) (hx : x ∈ Icc (1886/1000:ℝ) 2) :
      positiveProxy a x = midWin a x - loss x/4 := by
    rcases hx.1.eq_or_lt with j|j
    · rw [← j,positiveProxy,ite_eq_left le_rfl,max_eq_right (by norm_num : (0:ℝ) ≤ 1886/1000-1)]
      norm_num [loss,midWin]
    · rw [positiveProxy,ite_eq_right j.not_ge,min_eq_right hx.2]
      rfl
  intro x hx y hy
  have p := midSupp h x ⟨by linarith [hx.1],hx.2⟩ y ⟨by linarith [hy.1],hy.2⟩
  rw [e x hx,e y hy,dC]
  unfold loss M
  dsimp only
  rw [max_eq_right (sub_nonneg.mpr hx.2),max_eq_right (sub_nonneg.mpr hy.2)]
  linarith only [p]

theorem supportD (a : ℝ) :
    Supports (positiveProxy a) dD 2 (211/100) := by
  have e (x : ℝ) (hx : x ∈ Icc (2:ℝ) (211/100)) :
      positiveProxy a x = bandValue a (2-1) 2/2-loss x/4 := by
    rw [positiveProxy,ite_eq_right (by linarith [hx.1] : ¬ x ≤ 1886/1000),min_eq_left hx.1]
  intro x hx y hy
  rw [e x hx,e y hy,dD]
  unfold loss M
  dsimp only
  rw [max_eq_left (sub_nonpos.mpr hx.1),max_eq_left (sub_nonpos.mpr hy.1)]
  linarith only [sq_nonneg (y-x)]

def D (a : ℝ) (i : ℕ) := stitch 2
  (stitch (1886/1000) (stitch 1 (dA a i) (dB a i)) (dC a i)) dD

theorem globalSupport (h : InRow a i) :
    Supports (positiveProxy a) (D a i) (41/100) (211/100) := by
  obtain ⟨p,q⟩ := jumpsRow h.lo h.hi h.range
  have j : dB a i 1 ≤ dA a i 1 := by
    unfold dB dA dens M
    rw [sub_self,yLeft,yRight]
    linarith only [p]
  have g := glue (by norm_num) (by norm_num) (supportA h) (supportB h) j
  have v : dC a i (1886/1000) ≤ stitch 1 (dA a i) (dB a i) (1886/1000) := by
    rw [stitch,ite_eq_right (by norm_num : ¬ (1886:ℝ)/1000 < 1),dC]
    have e : (0:ℝ) ≤ (2*(M-1249000000)+430000000*(228/1000))/4 := by
      norm_num [M,Profiles.freeFloor]
    exact sub_le_self _ e
  refine glue (by norm_num) (by norm_num) (glue (by norm_num) (by norm_num) g (supportC h) v)
    (supportD a) ?_
  rw [stitch,ite_eq_right (by norm_num : ¬ (2:ℝ) < 1886/1000),dC,dB,dD]
  unfold dens M
  rw [show (2:ℝ)-1 = 1 by norm_num,yRight]
  linarith only [q]

#print axioms globalSupport
end
end Signed.Flow
