import ScalarBridge
namespace Signed.Lower
open MeasureTheory Set Error Filter
noncomputable section
set_option maxHeartbeats 350000
set_option maxRecDepth 1300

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
    let x := (g i:ℝ)
    let y := (g (i+1):ℝ)
    let d := y-x-K/2
    have f : (fun t => arc x y K t - K*t^2/2) = fun t => x+d*t := by
      funext t
      unfold arc d
      ring
    change ConcaveOn ℝ (Icc 0 1) (fun t => arc x y K t - K*t^2/2)
    rw [f]
    refine ⟨convex_Icc _ _,?_⟩
    intro a _ b _ u v _ _ w
    simp only [smul_eq_mul]
    apply le_of_eq
    calc
      _ = (u+v)*x+d*(u*a+v*b) := by ring
      _ = _ := by rw [w,one_mul]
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

theorem panelEquiv (x y : ℕ → ℕ) (cost base : ℝ) :
    (∃ l r : ℕ → ℝ → ℝ, PanelBound l x 61430 500 ∧
      PanelBound r y 8430 500 ∧
      (Signed.area l 500+Signed.area r 500)/16000-cost-13 ≤ base) ↔
    (leastArea x 61430 500 + leastArea y 8430 500)/16000-cost-13 ≤ base := by
  constructor
  · rintro ⟨l,r,b,c,h⟩
    refine le_trans ?_ h
    exact sub_le_sub (sub_le_sub (div_le_div_of_nonneg_right
      (add_le_add (row_bound b) (row_bound c)) (by norm_num)) le_rfl) le_rfl
  · intro h
    refine ⟨_,_,arcBound _ _ _,arcBound _ _ _,?_⟩
    rw [leastExact,leastExact]
    exact h

#print axioms panelEquiv
#print axioms leastExact
#print axioms arcBound
end
end Signed.Lower
