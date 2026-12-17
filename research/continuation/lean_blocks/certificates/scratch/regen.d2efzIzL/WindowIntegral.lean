import WindowData
namespace Signed.Flow
open Set MeasureTheory Step
noncomputable section
set_option maxHeartbeats 2200000

def tangent (x c d t : ℝ) := c-d*x+d*t
theorem tangentInt (x c d u v : ℝ) :
    IntervalIntegrable (tangent x c d) volume u v :=
  (show Continuous (tangent x c d) by unfold tangent; fun_prop).intervalIntegrable _ _

theorem tangentArea (x c d u v : ℝ) :
    (∫ t in u..v, tangent x c d t) = (c-d*x)*(v-u)+d*(v^2-u^2)/2 := by
  unfold tangent
  rw [intervalIntegral.integral_add (intervalIntegrable_const (c:=c-d*x))
    ((show Continuous (fun t : ℝ => d*t) by fun_prop).intervalIntegrable _ _),
    intervalIntegral.integral_const,intervalIntegral.integral_const_mul,integral_id,smul_eq_mul]
  ring

structure InRow (a : ℝ) (i : ℕ) : Prop where
  unit : a ∈ Icc (0:ℝ) 1
  lo : 100 ≤ i
  hi : i < 200
  cell : 100*(a+1) ∈ Icc (i:ℝ) (i+1)

def weight (a : ℝ) (i : ℕ) := 100*(a+1)-i
def dens (a : ℝ) (i : ℕ) := Y i (weight a i)
variable {a : ℝ} {i : ℕ}

theorem InRow.range (h : InRow a i) : weight a i ∈ Icc (0:ℝ) 1 :=
  ⟨sub_nonneg.mpr h.cell.1,by unfold weight; linarith [h.cell.2]⟩

theorem InRow.lip (h : InRow a i) {x y : ℝ} (hx : x ∈ Icc (0:ℝ) 1) (hy : y ∈ Icc (0:ℝ) 1)
    (e : x ≤ y) : |dens a i y - dens a i x| ≤ 1700000000*(y-x) :=
  yOrdered h.hi h.range hx hy e

theorem intervalFwd (h : InRow a i) {x y : ℝ} (hx : x ∈ Icc (0:ℝ) 1) (hy : y ∈ Icc (0:ℝ) 1)
    (e : x ≤ y) :
    |bandValue a x y - dens a i x*(y-x)| ≤ 850000000*(y-x)^2 := by
  have g (t : ℝ) (ht : t ∈ Ioo x y) :
      tangent x (dens a i x) (-1700000000) t ≤ model a t ∧
      model a t ≤ tangent x (dens a i x) 1700000000 t := by
    have p : t ∈ Ioo (0:ℝ) 1 := ⟨hx.1.trans_lt ht.1,ht.2.trans_le hy.2⟩
    have q := abs_le.mp (h.lip hx ⟨p.1.le,p.2.le⟩ ht.1.le)
    rw [show model a t = dens a i t from yModel h.cell p]
    unfold tangent
    constructor <;> linarith only [q.1,q.2]
  have l := intervalIntegral.integral_mono_on_of_le_Ioo e (tangentInt _ _ _ _ _)
    (closedInt h.unit x y) (fun t ht => (g t ht).1)
  have r := intervalIntegral.integral_mono_on_of_le_Ioo e (closedInt h.unit x y)
    (tangentInt _ _ _ _ _) (fun t ht => (g t ht).2)
  rw [tangentArea] at l r
  unfold bandValue
  rw [abs_le]
  constructor <;> linarith only [l,r]

theorem intervalTaylor (h : InRow a i) {x y : ℝ} (hx : x ∈ Icc (0:ℝ) 1)
    (hy : y ∈ Icc (0:ℝ) 1) :
    |bandValue a x y - dens a i x*(y-x)| ≤ 850000000*(y-x)^2 := by
  rcases le_total x y with e|e
  · exact intervalFwd h hx hy e
  have g (t : ℝ) (ht : t ∈ Ioo y x) :
      tangent x (dens a i x) 1700000000 t ≤ model a t ∧
      model a t ≤ tangent x (dens a i x) (-1700000000) t := by
    have p : t ∈ Ioo (0:ℝ) 1 := ⟨hy.1.trans_lt ht.1,ht.2.trans_le hx.2⟩
    have q := abs_le.mp (h.lip ⟨p.1.le,p.2.le⟩ hx ht.2.le)
    rw [show model a t = dens a i t from yModel h.cell p]
    unfold tangent
    constructor <;> linarith only [q.1,q.2]
  have l := intervalIntegral.integral_mono_on_of_le_Ioo e (tangentInt _ _ _ _ _)
    (closedInt h.unit y x) (fun t ht => (g t ht).1)
  have r := intervalIntegral.integral_mono_on_of_le_Ioo e (closedInt h.unit y x)
    (tangentInt _ _ _ _ _) (fun t ht => (g t ht).2)
  rw [tangentArea] at l r
  unfold bandValue
  rw [intervalIntegral.integral_symm,abs_le]
  constructor <;> linarith only [l,r]

#print axioms intervalTaylor
end
end Signed.Flow
