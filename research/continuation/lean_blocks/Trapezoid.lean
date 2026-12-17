import Continuum
import Mathlib.Analysis.SpecialFunctions.Integrals.Basic
namespace Signed.Error
open Set MeasureTheory
noncomputable section
set_option maxHeartbeats 1100000

/-- Subtract the curvature allowance before checking concavity.
This formulation also admits downward slope jumps. -/
def Curvature (f : ℝ → ℝ) (K : ℝ) :=
  ConcaveOn ℝ (Icc 0 1) (fun t => f t-K*t^2/2)

theorem curved {f : ℝ → ℝ} {K : ℝ} (h : Curvature f K)
    {t : ℝ} (ht : t ∈ Icc (0:ℝ) 1) :
    f 0 + ((f 1-f 0)-K/2)*t + K/2*t^2 ≤ f t := by
  have p := h.2 (show (0:ℝ) ∈ Icc (0:ℝ) 1 by simp)
    (show (1:ℝ) ∈ Icc (0:ℝ) 1 by simp) (sub_nonneg.mpr ht.2)
    ht.1 (by ring : 1-t+t=1)
  simp only [smul_eq_mul,mul_zero,mul_one,zero_add] at p
  linarith

theorem trapezoid {f : ℝ → ℝ} {K : ℝ} (h : Curvature f K)
    (hf : IntervalIntegrable f volume 0 1) :
    (f 0+f 1)/2 - K/12 ≤ ∫ t in (0:ℝ)..1, f t := by
  let b := f 1-f 0-K/2
  have c : Continuous (fun _ : ℝ => f 0) := continuous_const
  have l : Continuous (fun t : ℝ => b*t) := continuous_const.mul continuous_id
  have q : Continuous (fun t : ℝ => K/2*t^2) :=
    continuous_const.mul (continuous_id.pow 2)
  have g := intervalIntegral.integral_mono_on (by norm_num : (0:ℝ) ≤ 1)
    (((c.add l).add q).intervalIntegrable 0 1) hf (fun _ ht => curved h ht)
  simp only [Pi.add_apply] at g
  have h1 : Continuous (fun t : ℝ => f 0 + b*t) := c.add l
  rw [intervalIntegral.integral_add (h1.intervalIntegrable _ _) (q.intervalIntegrable _ _),
    intervalIntegral.integral_add (c.intervalIntegrable _ _) (l.intervalIntegrable _ _),
    intervalIntegral.integral_const,intervalIntegral.integral_const_mul,
    intervalIntegral.integral_const_mul,integral_id,integral_pow] at g
  simp only [smul_eq_mul] at g
  unfold b at g
  norm_num at g
  linarith

/-- Endpoints are one-sided. The caller can split at jump points and sum
the pieces without ever integrating across an artificial connecting segment. -/
theorem quadrature {ι : Type} (s : Finset ι) (f : ι → ℝ → ℝ) (K : ι → ℝ)
    (h : ∀ i ∈ s, Curvature (f i) (K i))
    (hf : ∀ i ∈ s, IntervalIntegrable (f i) volume 0 1) :
    (∑ i ∈ s, (f i 0 + f i 1)/2) - (∑ i ∈ s, K i)/12 ≤
      ∑ i ∈ s, ∫ t in (0:ℝ)..1, f i t := by
  rw [Finset.sum_div,← Finset.sum_sub_distrib]
  exact Finset.sum_le_sum fun i hi => trapezoid (h i hi) (hf i hi)

theorem scalar_allowance :
    (3*(21075/10000:ℝ)/4+53/32)*10^9/(12*1000^2) = 25895/96 ∧
    (25895:ℝ)/96 < 270 := by norm_num

theorem gap_allowance :
    224000001*(2/10^22:ℝ)<1/10^12 ∧ 1/mu^3<6 ∧
    100*(2/10^12:ℝ)*(2*10^9)*32 < 13 ∧
    (2:ℝ)*10^6*(1/10^9+1/10^12)<1 ∧
    (2:ℝ)*10^9*(1/10^9)/4=1/2 := by norm_num [mu]

#print axioms quadrature
#print axioms gap_allowance
end
end Signed.Error
