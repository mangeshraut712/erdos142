import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace SpectralGainAudit

theorem lower (u v : ℝ) (hu : -1 ≤ u) (hv : -1 ≤ v) :
    10000 + 2000*u + 2000*v + 400*u*v + 81*u^2 ≤ (10+u)^2 * (10+v)^2 := by
  have eq : (10+u)^2 * (10+v)^2 - (10000 + 2000*u + 2000*v + 400*u*v + 81*u^2) =
      (100+20*u)*v^2 + (u^2*(v+1))*(v+19) := by ring
  have h₀ : 0 ≤ (100+20*u)*v^2 := mul_nonneg (by linarith) (sq_nonneg _)
  have h₁ : 0 ≤ (u^2*(v+1))*(v+19) :=
    mul_nonneg (mul_nonneg (sq_nonneg _) (by linarith)) (by linarith)
  linarith only [eq, h₀, h₁]

theorem averaged {ι : Type*} (S : Finset ι) (p u v : ι → ℝ)
    (hp : ∀ i ∈ S, 0 ≤ p i) (h₀ : ∑ i ∈ S, p i = 1)
    (hu : ∀ i ∈ S, -1 ≤ u i) (hv : ∀ i ∈ S, -1 ≤ v i)
    (h₁ : ∑ i ∈ S, p i * u i = 0)
    (h₂ : ∑ i ∈ S, p i * v i = 0)
    (h₃ : 1/500 < ∑ i ∈ S, p i * (u i)^2)
    (h₄ : 25 * (∑ i ∈ S, p i * (v i)^2) ≤ ∑ i ∈ S, p i * (u i)^2) :
    10000 + 1/500 < ∑ i ∈ S, p i * ((10 + u i)^2 * (10 + v i)^2) := by
  have h (i : ι) (hi : i ∈ S) :
      10000 * p i + 2000 * (p i * u i) + 2000 * (p i * v i)
        - 1000 * (p i * (v i)^2) + 41 * (p i * (u i)^2) ≤
      p i * ((10 + u i)^2 * (10 + v i)^2) := by
    have hl := lower _ _ (hu i hi) (hv i hi)
    calc
      _ = p i * (10000 + 2000*u i + 2000*v i - 1000*(v i)^2 + 41*(u i)^2) := by ring
      _ ≤ _ := mul_le_mul_of_nonneg_left
        (by linarith only [hl, sq_nonneg (u i+5*v i)]) (hp i hi)
  have H := Finset.sum_le_sum h
  simp only [Finset.sum_sub_distrib, Finset.sum_add_distrib, ← Finset.mul_sum] at H
  linarith only [H, h₀, h₁, h₂, h₃, h₄]

#print axioms lower
#print axioms averaged

end SpectralGainAudit
