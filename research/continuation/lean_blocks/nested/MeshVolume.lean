import PathLift
import NestedCheck
import Route
namespace Signed.Step
open AllLengths Set MeasureTheory RimInput Filter
noncomputable section
set_option maxHeartbeats 1600000

def edge (i : ℕ) := (i:ℝ)/2000
def cell (i : ℕ) := Ioo (edge i) (edge (i+1))
def core (i : ℕ) := Ioo (edge i + trim) (edge (i+1))
def pay (d b : ℕ) := unit d * 1000 * (b:ℝ)
def total (l u : ℕ) (b : ℕ → ℕ) := NestedCheck.weight (∑ j ∈ Finset.Ico l u, b j)

theorem oneCell {f : ℝ → ℝ} (fi : ∀ l u, IntervalIntegrable f volume l u)
    (nn : ∀ t, 0 ≤ f t) {j : ℕ} {a : ℝ} (lo : ∀ t ∈ core j, a ≤ f t) :
    a * (1/2000-trim) ≤ ∫ t in edge j..edge (j+1), f t := by
  have e : edge (j+1) = edge j + 1/2000 := by unfold edge; push_cast; ring
  have h : edge j + trim ≤ edge (j+1) := by rw [e]; unfold trim; linarith
  have l : edge j ≤ edge j + trim := by unfold trim; linarith
  have b := intervalIntegral.integral_mono_on_of_le_Ioo h
    (intervalIntegrable_const (c:=a)) (fi _ _) lo
  rw [intervalIntegral.integral_const,smul_eq_mul,e,add_sub_add_left_eq_sub,mul_comm] at b
  rw [← e] at b
  exact b.trans (intervalIntegral.integral_mono_interval l h le_rfl
    (Eventually.of_forall nn) (fi _ _))

theorem allCells {f : ℝ → ℝ} (fi : ∀ l u, IntervalIntegrable f volume l u)
    (nn : ∀ t, 0 ≤ f t) {l u d : ℕ} {b : ℕ → ℕ} (hu : u ≤ 4000)
    (lo : ∀ j ∈ Finset.Ico l u, ∀ t ∈ core j, pay d (b j) ≤ f t) :
    pay d (∑ j ∈ Finset.Ico l u, b j) * (1/2000-trim) ≤ ∫ t in (0:ℝ)..2, f t := by
  by_cases h : l ≤ u
  · have z : (0:ℝ) ≤ edge l := by unfold edge; positivity
    have a : edge l ≤ edge u := by unfold edge; gcongr
    have c : edge u ≤ 2 := by
      unfold edge
      have : (u:ℝ) ≤ 4000 := by exact_mod_cast hu
      linarith
    refine le_trans ?_ (intervalIntegral.integral_mono_interval z a c
      (Eventually.of_forall nn) (fi _ _))
    rw [← intervalIntegral.sum_integral_adjacent_intervals_Ico (a:=edge) h
      (fun _ _ => fi _ _)]
    unfold pay
    rw [Nat.cast_sum,Finset.mul_sum,Finset.sum_mul]
    exact Finset.sum_le_sum fun j hj => oneCell fi nn (lo j hj)
  · rw [Finset.Ico_eq_empty_of_le (by omega : u ≤ l),Finset.sum_empty]
    simp only [pay,Nat.cast_zero,mul_zero,zero_mul]
    exact intervalIntegral.integral_nonneg (by norm_num) (fun t _ => nn t)

theorem discount (d b : ℕ) :
    pay (d+1) (NestedCheck.weight b) ≤ pay d b * (1/2000-trim)/2 := by
  have w : 1126000 * NestedCheck.weight b ≤ 500*b := by
    unfold NestedCheck.weight
    omega
  have r := (Nat.cast_le (α:=ℝ)).mpr w
  push_cast at r
  have u : unit (d+1) = unit d * mu := by unfold unit; rw [pow_succ mu d,mul_assoc]
  unfold pay
  rw [u]
  have bound : mu * (NestedCheck.weight b:ℝ) ≤ (b:ℝ) * (1/2000-trim)/2 := by
    unfold trim mu
    linarith [Nat.cast_nonneg (α:=ℝ) b]
  convert mul_le_mul_of_nonneg_left bound (show 0 ≤ unit d * 1000 by
    have := unitPos d
    positivity) using 1 <;> ring

variable {n : ℕ}
def fee (U : Set (Domain n)) (v a : ℝ) := volume.real {x : Torus n | (v,a,x) ∈ U}

theorem growBound {U : Set (Site n)} (op : IsOpen U)
    {v a : ℝ} {l u d : ℕ} {b : ℕ → ℕ} (hu : u ≤ 4000)
    (lo : ∀ j ∈ Finset.Ico l u, ∀ t ∈ core j,
      pay d (b j) ≤ volume.real {x : Torus n | (v,a,t,x) ∈ U}) :
    pay (d+1) (total l u b) ≤ fee (grow U) v a := by
  let f (t : ℝ) := volume.real {x : Torus n | (v,a,t,x) ∈ U}
  have fi (l u : ℝ) : IntervalIntegrable f volume l u :=
    slice_integrable (s := (fun z : ℝ × Torus n => (v,a,z)) ⁻¹' U)
      ((measurable_const.prodMk (measurable_const.prodMk measurable_id)) op.measurableSet) l u
  refine (discount d _).trans ((div_le_div_of_nonneg_right (allCells fi
    (fun _ => measureReal_nonneg) hu lo) (by norm_num : (0:ℝ) ≤ 2)).trans ?_)
  have o : IsOpen {x : Torus (n+1) | (v,a,x) ∈ grow U} :=
    (growOpen op).preimage (show Continuous (fun x : Torus (n+1) => (v,a,x)) by fun_prop)
  apply both o.measurableSet (by norm_num) (by norm_num) (fi 0 2)
  intro i il ir t _
  apply measureReal_mono _ (measure_ne_top _ _)
  exact fun x p => ⟨t,i,x,⟨il,ir⟩,p,rfl⟩

#print axioms growBound
end
end Signed.Step
