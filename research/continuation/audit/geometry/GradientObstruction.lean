import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith

/- Arithmetic used in gradient_obstruction.tex. This file checks local
   inequalities, including the rank test with equal endpoints. Measure,
   differentiability, packing and the asymptotic argument are on paper. -/
namespace GradientObstruction
set_option maxHeartbeats 1500000

/-- Minimize a convex function plus M/2 times squared distance to x+p/M.
    Here a is p dot (z-x), and d is the squared distance between z and x. -/
theorem near_site (M R d a fz fx : ℝ) (hM : 0<M)
    (plane : fz ≥ fx + a - 2*M*R)
    (opt : fz + M*d/2 - a ≤ fx) : d ≤ 4*R := by
  by_contra! h
  nlinarith [mul_pos hM (sub_pos.mpr h)]

/-- Residual component bounds after taking the two Jacobian blocks. -/
theorem residual (x y z B : ℝ) (h : |x+y-2*z|≤B) (k : |y-x|≤B) :
    |x-z|≤B ∧ |y-z|≤B := by
  rw [abs_le] at h k
  rw [abs_le,abs_le]
  exact ⟨⟨by linarith,by linarith⟩,⟨by linarith,by linarith⟩⟩

/-- The two coordinates are a chord component and the common direction.
    This condition is imposed separately for each endpoint vs the center. -/
def Separated (t s c B : ℝ) : Prop :=
  ∃ p q a b : ℝ, c≤p ∧ q≤ -c ∧ c≤a ∧ c≤b ∧
      |t*p-s*q|≤B ∧ |t*a-s*b|≤B

theorem two_components (t s c B : ℝ) (hc : 0<c) (h : Separated t s c B) :
    c*|t|≤B ∧ c*|s|≤B := by
  obtain ⟨p,q,a,b,hp,hq,ha,hb,hu,hv⟩ := h
  rw [abs_le] at hu hv
  rcases le_total 0 t with ht | ht <;> rcases le_total 0 s with hs | hs
  · rw [abs_of_nonneg ht,abs_of_nonneg hs]
    have h₁ := mul_le_mul_of_nonneg_left hp ht
    have h₂ := mul_le_mul_of_nonneg_left hq hs
    constructor <;> nlinarith [mul_nonneg hc.le ht,mul_nonneg hc.le hs]
  · rw [abs_of_nonneg ht,abs_of_nonpos hs]
    have h₁ := mul_le_mul_of_nonneg_left ha ht
    have h₂ := mul_le_mul_of_nonpos_left hb hs
    constructor <;> nlinarith [mul_nonneg hc.le ht,mul_nonpos_of_nonneg_of_nonpos hc.le hs]
  · rw [abs_of_nonpos ht,abs_of_nonneg hs]
    have h₁ := mul_le_mul_of_nonpos_left ha ht
    have h₂ := mul_le_mul_of_nonneg_left hb hs
    constructor <;> nlinarith [mul_nonpos_of_nonneg_of_nonpos hc.le ht,mul_nonneg hc.le hs]
  · rw [abs_of_nonpos ht,abs_of_nonpos hs]
    have h₁ := mul_le_mul_of_nonpos_left hp ht
    have h₂ := mul_le_mul_of_nonpos_left hq hs
    constructor <;>
      nlinarith [mul_nonpos_of_nonneg_of_nonpos hc.le ht,mul_nonpos_of_nonneg_of_nonpos hc.le hs]

theorem small_square (t c B : ℝ) (hc : 0<c) (h : c*|t| ≤ B) (hb : B<c/4) :
    t^2<1/16 := by
  have ht : |t|<1/4 := by
    by_contra! k
    nlinarith [mul_le_mul_of_nonneg_left k hc.le]
  rw [abs_lt] at ht
  nlinarith [mul_pos (sub_pos.mpr ht.2) (sub_pos.mpr ht.1)]

theorem rank (x y z c B : ℝ) (hc : 0<c) (unit : x^2+4*y^2+z^2=1)
    (hx : Separated x y c B) (hz : Separated z y c B) :
    c/4 ≤ B := by
  by_contra! hb
  obtain ⟨h₀,h₁⟩ := two_components x y c B hc hx
  obtain ⟨h₂,_⟩ := two_components z y c B hc hz
  linarith [small_square x c B hc h₀ hb,small_square y c B hc h₁ hb,
     small_square z c B hc h₂ hb]

/-- First-moment lower coefficient by completing the square.
    B is the coefficient with B² = 8b and T² = L. -/
theorem coefficient (b B T d : ℝ) (hd : 0<d) (h : B^2=8*b) :
    B*T ≤ b*d + 2*T^2/d := by
  have h₁ : B*T - b*d ≤ 2*T^2/d := by
    rw [le_div_iff₀ hd]
    nlinarith [sq_nonneg (B*d-4*T),congrArg (fun z : ℝ => z*d^2) h]
  linarith

/-- In a single half-cube all modular midpoint sums are real. -/
theorem half_cube (x y z : ℝ) (i : ℤ)
    (hx : 0≤x ∧ x<1/2) (hy : 0≤y ∧ y<1/2) (hz : 0≤z ∧ z<1/2)
    (h : x+z=2*y+i) : x+z=2*y := by
  have lo : -1<(i : ℝ) := by linarith
  have hi : (i : ℝ)<1 := by linarith
  have k : -1<i := by exact_mod_cast lo
  have l : i<1 := by exact_mod_cast hi
  have e : i=0 := by omega
  subst i
  simpa using h

theorem annulus (x y z : ℝ) (h : x+z=2*y) :
    x^2+z^2-2*y^2=2*(x-y)^2 := by
  have e : z=2*y-x := by linarith
  rw [e]
  nlinarith

#print axioms near_site
#print axioms residual
#print axioms two_components
#print axioms small_square
#print axioms rank
#print axioms coefficient
#print axioms half_cube
#print axioms annulus
end GradientObstruction
