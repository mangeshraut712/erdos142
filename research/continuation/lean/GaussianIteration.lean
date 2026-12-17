import Smoothing
import Mathlib.Tactic.NormNum

/-! Finite accounting steps in the Gaussian lattice proof.
All logarithms, estimates for the heat equation, and measures of shells
are inputs. No analytic convergence statement is an axiom of the file. -/
namespace GaussianIteration
open Finset

/-- The dyadic increase of a smoothing covariance. The quantities c j
are the products of the negative directional derivatives and the noise scales.
Convexity supplies the first hypothesis. -/
theorem dyadic (J : ℕ) (b c : ℕ → ℝ) (A e : ℝ)
    (hA : 0 ≤ A + 1) (h : ∀ j, b j - b (j+1) ≤ (A+1)*c j)
    (bound : ∀ j, c j ≤ e) :
    b 0 - b J ≤ J * ((A+1)*e) := by
  induction J with
  | zero => simp
  | succ J ih =>
    rw [Nat.cast_succ]
    have hc := mul_le_mul_of_nonneg_left (bound J) hA
    linarith only [h J, hc, ih]

/-- Prices on distinct scales are additive upper bounds. A direction
tested on just one scale costs at least a on the sum of all scales. -/
theorem nested_scan (I J : ℕ) (p : ℕ → ℕ → ℝ) (a K : ℝ)
    (charges : ∀ i ∈ range I, a ≤ ∑ j ∈ range J, p i j)
    (caps : ∀ j ∈ range J, ∑ i ∈ range I, p i j ≤ K) :
    I * a ≤ J * K := by
  have hp := sum_le_sum charges
  have hk := sum_le_sum caps
  rw [sum_comm] at hp
  simpa using hp.trans hk

/-- Rank that persists is priced on each later step. A removed
dimension is charged the single factor c. -/
theorem volume (I : ℕ) (rank cost keep add scale gain : ℕ → ℝ)
    (D C c : ℝ)
    (small : ∀ i, rank i ≤ D) (size : ∀ i, 0 ≤ scale i)
    (localcost : ∀ i, cost (i+1) - cost i ≤
       rank i * scale i + (rank i + add i - rank (i+1))*c + C*gain i + keep i) :
    cost I - cost 0 ≤ D*(∑ i ∈ range I, scale i) +
       (rank 0 + (∑ i ∈ range I, add i) - rank I)*c +
       C*(∑ i ∈ range I, gain i) + ∑ i ∈ range I, keep i := by
  induction I with
  | zero => simp
  | succ I ih =>
    simp only [sum_range_succ]
    linarith only [ih, localcost I, mul_le_mul_of_nonneg_right (small I) (size I)]

/-- Spacing of the possible shell means. -/
theorem one_radius (j k : ℕ) (s b w : ℝ) (hw : 0 < w)
    (hj : |s + j * (2*w) - b| < w/2)
    (hk : |s + k * (2*w) - b| < w/2) : j = k := by
  rw [abs_lt] at hj hk
  rcases lt_trichotomy j k with h | h | h
  · have h' : (j : ℝ) + 1 ≤ k := by exact_mod_cast h
    linarith [mul_le_mul_of_nonneg_right h' hw.le]
  · exact h
  · have h' : (k : ℝ) + 1 ≤ j := by exact_mod_cast h
    linarith [mul_le_mul_of_nonneg_right h' hw.le]

#print axioms dyadic
#print axioms nested_scan
#print axioms volume
#print axioms one_radius
end GaussianIteration
