import NegativeSection
namespace Signed.Step
open AllLengths RimInput Set MeasureTheory
noncomputable section
set_option maxHeartbeats 2100000

def pos (y : ℝ) := max 0 y
theorem posRange (y : ℝ) (n : ℕ) :
    (∫ t in (0:ℝ)..y, pos t^(n+1)) = pos y^(n+2) / ((n:ℝ)+2) := by
  rcases le_total 0 y with hy|hy
  · have e : (∫ t in (0:ℝ)..y, pos t^(n+1)) = ∫ t in (0:ℝ)..y, t^(n+1) := by
      apply intervalIntegral.integral_congr_Ioo_of_le hy
      intro t ht
      simp [pos,ht.1.le]
    rw [e,integral_pow]
    simp [pos,hy,show (n:ℝ)+1+1=n+2 by ring]
  · rw [intervalIntegral.integral_symm]
    have e : (∫ t in y..(0:ℝ), pos t^(n+1)) = ∫ _ in y..(0:ℝ), (0:ℝ) := by
      apply intervalIntegral.integral_congr_Ioo_of_le hy
      intro t ht
      simp [pos,ht.2.le]
    rw [e]
    simp [pos,hy]

theorem rampInt (l u a : ℝ) (n : ℕ) :
    (∫ t in l..u, pos (t-a)^(n+1)) =
      (pos (u-a)^(n+2) - pos (l-a)^(n+2)) / ((n:ℝ)+2) := by
  have c : Continuous (fun t => pos t^(n+1)) := by unfold pos; fun_prop
  rw [intervalIntegral.integral_comp_sub_right (fun t => pos t^(n+1)),
    ← intervalIntegral.integral_add_adjacent_intervals
      (c.intervalIntegrable (l-a) 0) (c.intervalIntegrable 0 (u-a)),
    intervalIntegral.integral_symm (a:=0) (b:=l-a),posRange,posRange]
  ring

theorem linearInt (l u a : ℝ) :
    (∫ t in l..u, pos (t-a)) = (pos (u-a)^2 - pos (l-a)^2)/2 := by
  simpa using rampInt l u a 0

def square (y : ℝ) (i : ℕ) := pos (y-edge i)^2 - pos (y-edge (i+1))^2
def squareSum (b : ℕ → ℕ) (y : ℝ) := ∑ i ∈ Finset.range 886, (b i:ℝ) * square y i
def tailArea (y : ℝ) := 482850*excess y^2 + 150000*excess y^3
def area (b : ℕ → ℕ) (y : ℝ) := squareSum b y / 2 + tailArea y

theorem clippedEq (y : ℝ) (i : ℕ) : clipped y i = y - pos (y-edge i) := by
  unfold clipped pos
  rcases le_total y (edge i) with h|h
  · rw [min_eq_left h,max_eq_left (sub_nonpos.mpr h),sub_zero]
  · rw [min_eq_right h,max_eq_right (sub_nonneg.mpr h)]
    ring

theorem stripInt (l u : ℝ) (i : ℕ) :
    (∫ t in l..u, clipped t (i+1) - clipped t i) = (square u i - square l i)/2 := by
  have h (t : ℝ) : clipped t (i+1) - clipped t i =
      pos (t-edge i) - pos (t-edge (i+1)) := by rw [clippedEq,clippedEq]; ring
  have c (a : ℝ) : Continuous (fun t => pos (t-a)) := by unfold pos; fun_prop
  simp_rw [h]
  rw [intervalIntegral.integral_sub ((c _).intervalIntegrable _ _)
    ((c _).intervalIntegrable _ _),linearInt,linearInt]
  unfold square
  ring

theorem smallInt (b : ℕ → ℕ) (l u : ℝ) :
    (∫ t in l..u, smallMass b t) = (squareSum b u - squareSum b l)/2 := by
  let f (i : ℕ) (t : ℝ) := (b i:ℝ) * (clipped t (i+1) - clipped t i)
  have c (i : ℕ) : Continuous (f i) := by unfold f clipped; fun_prop
  unfold smallMass squareSum
  rw [intervalIntegral.integral_finsetSum (f:=f) (fun i _ => (c i).intervalIntegrable l u),
    ← Finset.sum_sub_distrib,Finset.sum_div]
  refine Finset.sum_congr rfl fun i _ => ?_
  unfold f
  rw [intervalIntegral.integral_const_mul,stripInt]
  ring

theorem largeInt (l u : ℝ) :
    (∫ t in l..u, tailMass t) = tailArea u - tailArea l := by
  have c : Continuous (fun t => 965700 * excess t) := by unfold excess; fun_prop
  have d : Continuous (fun t => 450000 * excess t^2) := by unfold excess; fun_prop
  have q : (∫ t in l..u, excess t^2) = (excess u^3 - excess l^3)/3 := by
    simpa [pos,excess,show (1:ℝ)+2=3 by norm_num] using rampInt l u (443/1000) 1
  have p : (∫ t in l..u, excess t) = (excess u^2 - excess l^2)/2 :=
    linearInt l u (443/1000)
  unfold tailMass tailArea
  rw [intervalIntegral.integral_add (c.intervalIntegrable _ _) (d.intervalIntegrable _ _),
    intervalIntegral.integral_const_mul,intervalIntegral.integral_const_mul,p,q]
  ring

theorem smallContinuous (b : ℕ → ℕ) : Continuous (smallMass b) := by
  unfold smallMass clipped
  fun_prop

theorem tailContinuous : Continuous tailMass := by unfold tailMass excess; fun_prop

theorem cutIntegral (b : ℕ → ℕ) (v l u : ℝ) :
    (∫ w in l..u, cumulative b (cut v w)) = 2/3 * (area b (cut v u) - area b (cut v l)) := by
  have e (x : ℝ) : cut v x = 3/2*x+(51-10*v)/100 := by unfold cut; ring
  simp_rw [e]
  rw [intervalIntegral.integral_comp_mul_add (cumulative b) (by norm_num : (3/2:ℝ) ≠ 0),
    smul_eq_mul]
  unfold cumulative area
  rw [intervalIntegral.integral_add ((smallContinuous b).intervalIntegrable _ _)
    (tailContinuous.intervalIntegrable _ _),smallInt,largeInt]
  ring

#print axioms cutIntegral
end
end Signed.Step
