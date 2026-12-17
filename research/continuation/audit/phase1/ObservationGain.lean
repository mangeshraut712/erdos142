import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/-!
The maximizing-weight comparison from CHANNEL.tex.
Use the first-order inequality as an input. A direct truncation
argument is independent of the Hölder argument in the text.
The integer n below is r−1.
-/
namespace ObservationGain

theorem truncate_power (u v t : ℝ) (n : ℕ)
    (hu : 0 ≤ u) (hv : 0 ≤ v) (ht : 0 ≤ t) :
    t * v * u^n ≤ u^(n+1) + t^(n+1) * v^(n+1) := by
  by_cases h : t * v ≤ u
  · have h₁ := mul_le_mul_of_nonneg_right h (pow_nonneg hu n)
    have h₂ := mul_nonneg (pow_nonneg ht (n+1)) (pow_nonneg hv (n+1))
    rw [pow_succ u n]
    linarith
  · have h₀ := mul_nonneg ht hv
    have h₁ := mul_le_mul_of_nonneg_left
      (pow_le_pow_left₀ hu (le_of_not_ge h) n) h₀
    rw [← mul_pow]
    rw [pow_succ (t*v) n]
    linarith [pow_nonneg hu (n+1)]

theorem posterior_domination {ι : Type*} (S : Finset ι) (p u : ι → ℝ)
    (n : ℕ) (v lam : ℝ)
    (hp : ∀ i ∈ S, 0 ≤ p i) (hu : ∀ i ∈ S, 0 ≤ u i)
    (hv : 0 ≤ v) (hl : 0 ≤ lam)
    (hstat : 9999/10000 * lam * v^n ≤ ∑ i ∈ S, p i * (u i)^n)
    (hcap : (9999/10000 : ℝ)^(n+1) * (∑ i ∈ S, p i) ≤ lam/10000) :
    1999/2000 * lam * v^(n+1) ≤ ∑ i ∈ S, p i * (u i)^(n+1) := by
  let t : ℝ := 9999/10000
  have ht : 0 ≤ t := by unfold t; norm_num
  have h (i : ι) (hi : i ∈ S) :
      t * v * (p i * (u i)^n) ≤
        p i * (u i)^(n+1) + (t^(n+1)*v^(n+1)) * p i := by
    linarith only [mul_le_mul_of_nonneg_left
       (truncate_power (u i) v t n (hu i hi) hv ht) (hp i hi)]
  have H := Finset.sum_le_sum h
  simp only [Finset.sum_add_distrib, ← Finset.mul_sum] at H
  have Ha := mul_le_mul_of_nonneg_left hstat (mul_nonneg ht hv)
  have Hb := mul_le_mul_of_nonneg_right hcap (pow_nonneg hv (n+1))
  have Hc := mul_nonneg hl (pow_nonneg hv (n+1))
  unfold t at H Ha
  rw [pow_succ v n] at H Hb Hc ⊢
  linarith only [H, Ha, Hb, Hc]

theorem score_step (old next d d' c T a b : ℝ)
    (hc : 0 ≤ c) (hc' : c ≤ 1) (hp : c*T ≤ 1/10000)
    (hb : 4/100 ≤ b) (ha : a ≤ 32/10000 + 505/1000*b)
    (hd : d' ≤ d + T - a)
    (hn : old - 1/10000 - 11/10000 + b - a ≤ next) :
    old - c*d + 14/1000 ≤ next - c*d' := by
  have h₁ := mul_le_mul_of_nonneg_left hd hc
  have h₂ := mul_le_mul_of_nonneg_left ha (sub_nonneg.mpr hc')
  have h₃ := mul_nonneg hc (show 0 ≤ 32/10000 + 505/1000*b by linarith)
  linarith only [hn, h₁, h₂, h₃, hp, hb]

#print axioms truncate_power
#print axioms posterior_domination
#print axioms score_step
end ObservationGain

