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

end
end Signed.Lower
