import Mathlib.Tactic.Ring
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
open Finset

namespace Charges
variable {ι : Type*}

theorem exposure (s : Finset ι) (w hit density : ι → ℝ)
    (nonneg : ∀ i ∈ s, 0 ≤ w i)
    (a : ℝ) (ha : 0 ≤ a)
    (h : ∀ i ∈ s, a * density i ≤ hit i)
    (hc : 1 ≤ ∑ i ∈ s, w i * density i) :
    a ≤ ∑ i ∈ s, w i * hit i := by
  calc
    a ≤ a * ∑ i ∈ s, w i * density i := by
      simpa using mul_le_mul_of_nonneg_left hc ha
    _ ≤ _ := by
      rw [mul_sum]
      apply sum_le_sum
      intro i hi
      rw [mul_left_comm]
      exact mul_le_mul_of_nonneg_left (h i hi) (nonneg i hi)

theorem sieve (s : Finset ι) (w ranks edges low : ι → ℝ)
    (nonneg : ∀ i ∈ s, 0 ≤ w i)
    (m b X e : ℝ) (hb : 0 ≤ b)
    (del : ∀ i ∈ s, m ≤ ranks i + b * edges i + low i)
    (budget : ∑ i ∈ s, w i * edges i ≤ X * e) :
    (∑ i ∈ s, w i) * m ≤ (∑ i ∈ s, w i * ranks i) +
      b * (X * e) + ∑ i ∈ s, w i * low i := by
  calc
    _ ≤ ∑ i ∈ s, w i * (ranks i + b * edges i + low i) := by
      rw [sum_mul]
      exact sum_le_sum (fun i hi => mul_le_mul_of_nonneg_left (del i hi) (nonneg i hi))
    _ ≤ _ := by
      simp only [mul_add,sum_add_distrib]
      have heq : (∑ i ∈ s, w i * (b * edges i)) = b * ∑ i ∈ s, w i * edges i := by
        rw [mul_sum]
        exact sum_congr rfl (fun i _ => mul_left_comm _ _ _)
      rw [heq]
      linarith only [mul_le_mul_of_nonneg_left budget hb]

theorem columns (a b c : ℤ) (M : ℤ)
    (lo : -M < a + c - 2*b) (hi : a + c - 2*b < M)
    (d : M ∣ a + c - 2*b) : a + c = 2*b := by
  obtain ⟨q,hq⟩ := d
  rcases lt_trichotomy q 0 with neg | eq | pos
  · have := mul_le_mul_of_nonneg_left (show q ≤ -1 by omega) (show 0 ≤ M by omega)
    rw [mul_neg_one] at this
    omega
  · rw [eq,mul_zero] at hq
    omega
  · have := mul_le_mul_of_nonneg_left (show 1 ≤ q by omega) (show 0 ≤ M by omega)
    rw [mul_one] at this
    omega

end Charges
#print axioms Charges.exposure
#print axioms Charges.sieve
#print axioms Charges.columns

namespace Charges
theorem low_mass {ι : Type*} (s : Finset ι) (w r e l : ι → ℝ)
    (nonneg : ∀ i ∈ s, 0 ≤ w i)
    (m X E b u v T : ℝ) (hb : 0 ≤ b) (hu : 0 ≤ u)
    (del : ∀ i ∈ s, u * (m - b * e i) - v * l i ≤ r i)
    (budget : ∑ i ∈ s, w i * e i ≤ X * E)
    (mean : ∑ i ∈ s, w i * r i ≤ (∑ i ∈ s, w i) * (u * (m - T))) :
    u * ((∑ i ∈ s, w i) * T - b * (X * E)) ≤ v * ∑ i ∈ s, w i * l i := by
  have h := sieve s w r e (fun i => v*l i) nonneg (u*m) (u*b) X E
    (mul_nonneg hu hb) (fun i hi => by linarith only [del i hi]) budget
  have heq : (∑ i ∈ s, w i * (v * l i)) = v * ∑ i ∈ s, w i * l i := by
    rw [mul_sum]
    exact sum_congr rfl (fun i _ => mul_left_comm _ _ _)
  rw [heq] at h
  linarith only [mean,h]
end Charges
#print axioms Charges.low_mass
