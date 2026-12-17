import GridJets
import Mathlib.Algebra.Group.ForwardDiff

namespace GridJets
noncomputable section
open Finset

theorem restrict_degree (f : ℝ → ℝ) (r : ℕ)
    (h : (fwdDiff (1:ℝ))^[r+1] f = 0) :
    deg r (fun i => f i) := by
  induction r generalizing f with
  | zero =>
    intro i
    have hh := congrFun h (i:ℝ)
    simpa [diff, fwdDiff] using hh
  | succ r ih =>
    have h₁ : (fwdDiff (1:ℝ))^[r+1] (fwdDiff 1 f) = 0 := by
      rw [← Function.iterate_succ_apply]
      exact h
    have he : diff (fun i => f i) = fun (i:ℕ) => fwdDiff 1 f (i:ℝ) := by
      ext
      simp [fwdDiff,diff]
    rw [deg,he]
    exact ih _ h₁

theorem polynomial_energy (P : Polynomial ℝ) (M r : ℕ) (hr : P.natDegree < r+1) :
    (∑ i ∈ range M, (i+1 : ℝ) * ((M:ℝ)-i) * (P.eval (i+1 : ℝ) - P.eval (i:ℝ))^2)
      ≤ (r:ℝ)*(r+1:ℝ) * ∑ i ∈ range (M+1), (P.eval (i:ℝ))^2 := by
  have dg := restrict_degree P.eval r (Polynomial.fwdDiff_iter_eq_zero_of_degree_lt hr)
  have h := main M 0 r (fun i => P.eval (i:ℝ)) dg
  have he : ∀ a b : ℝ, a*b*b = a*b^2 := by intros; ring
  unfold B at h
  rw [sum_range_succ] at h
  simp only [diff, wt, edge, Nat.cast_succ, Nat.cast_zero, mul_one, he, sub_self,
    mul_zero, zero_mul, add_zero, one_mul] at h
  simpa only [pow_two] using h

#print axioms restrict_degree
#print axioms polynomial_energy
end
end GridJets
