import ConcreteP
namespace Signed.Lower
open AllLengths RimInput MeasureTheory Set Flow Error Filter
noncomputable section
set_option maxHeartbeats 1800000
set_option maxRecDepth 6000

/-- The smallest area consistent with the prescribed endpoints and curvature bound. -/
def leastArea (g : ℕ → ℕ) (K : ℝ) (n : ℕ) := (Scalar.trap g n:ℝ)/2 - n*K/12
def arc (x y K t : ℝ) := x + (y-x-K/2)*t + K/2*t^2
def supportPanel (g : ℕ → ℕ) (K : ℝ) (i : ℕ) := arc (g i) (g (i+1)) K

theorem arcBound (g : ℕ → ℕ) (K : ℝ) (n : ℕ) :
    PanelBound (supportPanel g K) g K n := by
  constructor
  · intro i _
    simp [supportPanel,arc]
  · intro i _
    apply le_of_eq
    unfold supportPanel arc
    ring
  · intro i _
    refine ⟨convex_Icc _ _,?_⟩
    intro x _ y _ u v _ _ w
    simp only [supportPanel,arc,smul_eq_mul]
    apply le_of_eq
    have eq (b d t : ℝ) : u*(b+d*x+t/2*x^2-t*x^2/2) + v*(b+d*y+t/2*y^2-t*y^2/2) =
        b+d*(u*x+v*y)+t/2*(u*x+v*y)^2-t*(u*x+v*y)^2/2 := by
      calc
        _ = (u+v)*b+d*(u*x+v*y) := by ring
        _ = _ := by rw [w]; ring
    exact eq _ _ _
  · intro i _
    exact (show Continuous (supportPanel g K i) by unfold supportPanel arc; fun_prop).intervalIntegrable _ _

theorem arcIntegral (x y K : ℝ) : (∫ t in (0:ℝ)..1, arc x y K t) = (x+y)/2-K/12 := by
  have c : Continuous (fun _ : ℝ => x) := continuous_const
  have l : Continuous (fun t : ℝ => (y-x-K/2)*t) := by fun_prop
  have q : Continuous (fun t : ℝ => K/2*t^2) := by fun_prop
  have b : Continuous (fun t : ℝ => x+(y-x-K/2)*t) := c.add l
  unfold arc
  rw [intervalIntegral.integral_add (b.intervalIntegrable _ _) (q.intervalIntegrable _ _),
    intervalIntegral.integral_add (c.intervalIntegrable _ _) (l.intervalIntegrable _ _),
    intervalIntegral.integral_const,intervalIntegral.integral_const_mul,
    intervalIntegral.integral_const_mul,integral_id,integral_pow,smul_eq_mul]
  norm_num
  ring

theorem leastExact (g : ℕ → ℕ) (K : ℝ) (n : ℕ) :
    Signed.area (supportPanel g K) n = leastArea g K n := by
  induction n with
  | zero => simp [Signed.area,leastArea,Scalar.trap]
  | succ n ih =>
    unfold Signed.area leastArea Scalar.trap at ih ⊢
    rw [Finset.sum_range_succ,ih,supportPanel,arcIntegral,List.range_succ,List.map_append,List.sum_append]
    simp only [List.map_singleton,List.sum_singleton,Nat.cast_add,Nat.cast_succ]
    ring

end
end Signed.Lower
