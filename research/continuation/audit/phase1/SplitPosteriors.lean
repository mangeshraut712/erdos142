import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-! Finite scalar and recurrence certificates for SPLIT_POSTERIORS.tex.
Entropy identities, Hilbert space estimates and sampling remain written arguments. -/
namespace SplitPosteriors

theorem reveal_pair (D A Q T C : ℝ) (hc : 1 ≤ C)
    (hl : D - 2*A ≤ Q) (hu : D ≤ Q + T - C*Q) :
    C*D ≤ T + 2*(C-1)*A := by
  linarith only [hu,mul_le_mul_of_nonneg_left hl (sub_nonneg.mpr hc)]

theorem row_sum (c : ℝ) (hc : 1 ≤ c) :
    (c + c + 2*(c-1))/c = 4-2/c ∧ 1 < 4-2/c := by
  have hp : 0 < c := by linarith
  constructor
  · field_simp
    ring
  · field_simp
    linarith

theorem central_cost (H J T Y g f h u v b : ℝ)
    (h₁ : H ≤ J + T - Y)
    (h₂ : J ≤ u + f) (h₃ : T ≤ v + h) (h₄ : u+v-b+g ≤ Y) :
    H ≤ f+h-g+b := by
  linarith only [h₁,h₂,h₃,h₄]

theorem reveal_single (d m x e Q T C b : ℝ) (hc : 1 ≤ C)
    (hl : d-m-(x+e-m+b) ≤ Q)
    (hu : d-m ≤ Q+T+C*(-2*m+2*b-Q)) :
    (2*C-1)*m ≤ (C-1)*(x+e)-C*d+(3*C-1)*b+T := by
  linarith only [hu,mul_le_mul_of_nonneg_left hl (sub_nonneg.mpr hc)]

set_option maxHeartbeats 2000000 in
theorem eighteen (d b o0 o1 o2 o3 o4 o5 o6 o7 o8 e1 e2 e3 e4 e5 e6 e7 e8 e9 : ℝ)
    (hd : 0 ≤ d) (hb : 0 ≤ b) (hp : 0 ≤ e9)
    (h1 : e1 ≤ 2*o0+2*o0-d+2*b)
    (h2 : e2 ≤ 2*o0+2*o1-d+2*b)
    (h3 : e3 ≤ 2*o0+2*o2-d+2*b)
    (h4 : e4 ≤ 2*o0+2*o3-d+2*b)
    (h5 : e5 ≤ 2*o0+2*o4-d+2*b)
    (h6 : e6 ≤ 2*o0+2*o5-d+2*b)
    (h7 : e7 ≤ 2*o0+2*o6-d+2*b)
    (h8 : e8 ≤ 2*o0+2*o7-d+2*b)
    (h9 : e9 ≤ 2*o0+2*o8-d+2*b)
    (k1 : 2*o1 ≤ 3*o0 + 3*e1 - d + 3*b)
    (k2 : 7*o2 ≤ 7*(o0+e2) + 4*(o1+e1) - 4*d + 11*b)
    (k3 : 12*o3 ≤ 10*(o0+e3) + 4*(o1+e2) + 5*(o2+e1) - 7*d + 19*b)
    (k4 : 41*o4 ≤ 32*(o0+e4) + 9*(o1+e3) + 9*(o2+e2) + 15*(o3+e1) - 24*d + 65*b)
    (k5 : 140*o5 ≤ 107*(o0+e5) + 24*(o1+e4) + 18*(o2+e3) +
          24*(o3+e2) + 49*(o4+e1) - 82*d + 222*b)
    (k6 : 478*o6 ≤ 363*(o0+e6) + 73*(o1+e5) + 42*(o2+e4) +
          42*(o3+e3) + 73*(o4+e2) + 165*(o5+e1) - 280*d + 758*b)
    (k7 : 1632*o7 ≤ 1237*(o0+e7) + 238*(o1+e6) + 115*(o2+e5) +
          84*(o3+e4) + 115*(o4+e3) + 238*(o5+e2) + 561*(o6+e1) - 956*d + 2588*b)
    (k8 : 5572*o8 ≤ 4221*(o0+e8) + 799*(o1+e7) + 353*(o2+e6) +
          199*(o3+e5) + 199*(o4+e4) + 353*(o5+e3) + 799*(o6+e2) +
          1913*(o7+e1) - 3264*d + 8836*b) :
    61909/100000*d ≤ 2*o0+2*b := by
  linarith only [hd,hb,hp,h1,h2,h3,h4,h5,h6,h7,h8,h9,k1,k2,k3,k4,k5,k6,k7,k8]

theorem coefficients :
    (13:ℝ)/21 < 61909/100000 ∧ (50:ℝ)/21 < 2381/1000 ∧
    (3:ℝ)-13/21 = 50/21 ∧ ((42:ℝ)/13)*(13/21)=2 := by
  norm_num

theorem improvement (a b τ : ℝ) (hl : τ^2/4 ≤ b^2) :
    a^2+τ^2/64 ≤ ((a+b/4)^2+(a-b/4)^2)/2 := by
  linarith only [hl]

theorem cutoff (u τ : ℝ) (h : u = 64*τ) (hp : 0 ≤ τ) (hu : τ ≤ 1) :
    u/8 ≤ u/4-(2*τ+τ^2)-τ := by
  nlinarith

theorem weighted (h K L : ℝ) (hp : 0 < h)
    (hl : h^4 ≤ K*L) (hK : 0 ≤ K) (hL : L ≤ h^2) :
    h^2 ≤ K := by
  apply le_of_mul_le_mul_right _ (sq_pos_of_pos hp)
  linarith only [hl,mul_le_mul_of_nonneg_left hL hK]

theorem operator (d s r b z : ℝ) (hi : 13/21*d ≤ s+b)
    (hr : 2*r ≤ -s) (hz : z=d+42/13*r) :
    z ≤ 21/13*b := by linarith only [hi,hr,hz]

end SplitPosteriors

#print axioms SplitPosteriors.reveal_pair
#print axioms SplitPosteriors.row_sum
#print axioms SplitPosteriors.central_cost
#print axioms SplitPosteriors.reveal_single
#print axioms SplitPosteriors.eighteen
#print axioms SplitPosteriors.coefficients
#print axioms SplitPosteriors.improvement
#print axioms SplitPosteriors.cutoff
#print axioms SplitPosteriors.weighted
#print axioms SplitPosteriors.operator

