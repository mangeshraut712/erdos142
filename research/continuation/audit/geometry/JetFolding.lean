import Mathlib.Algebra.Polynomial.Taylor
import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Algebra.Polynomial.AlgebraMap
import Mathlib.Tactic.Linarith

/- Local algebra and the partition comparison in jet_folding.tex.
   The p-adic averaging, counting and asymptotics remain written proofs. -/
namespace JetFolding
open Polynomial

variable {K : Type*} [CommRing K]

theorem critical_hasse (P : K[X]) (m : ℕ) :
    hasseDeriv m (derivative P) = (m+1) • hasseDeriv (m+1) P := by
  have h := LinearMap.congr_fun (hasseDeriv_comp (R := K) m 1) P
  simpa only [LinearMap.comp_apply, LinearMap.smul_apply,
    hasseDeriv_one', Nat.choose_succ_self_right] using h

theorem unit_order (F : K[X]) (hF : F ≠ 0) (c : K) :
    (hasseDeriv (rootMultiplicity c F) F).eval c ≠ 0 := by
  intro h
  have hdiv := pow_rootMultiplicity_dvd F c
  rw [X_sub_C_pow_dvd_iff, X_pow_dvd_iff] at hdiv
  have hbad : rootMultiplicity c F + 1 ≤ rootMultiplicity c F := by
    rw [le_rootMultiplicity_iff hF, X_sub_C_pow_dvd_iff, X_pow_dvd_iff]
    intro i hi
    rcases Nat.lt_succ_iff.mp hi |>.eq_or_lt with he | hl
    · subst i
      rw [← taylor_apply, taylor_coeff]
      exact h
    exact hdiv i hl
  omega

theorem derivative_identity (P F : ℤ[X]) (a c : ℤ) (m : ℕ)
    (h : derivative P = a • F) :
    ((m+1 : ℕ) : ℤ) * (hasseDeriv (m+1) P).eval c =
      a * (hasseDeriv m F).eval c := by
  have he := critical_hasse P m
  rw [h, map_smul] at he
  simpa only [eval_smul, nsmul_eq_mul, smul_eq_mul, eval_mul, eval_natCast] using
    (congrArg (fun B : ℤ[X] => B.eval c) he).symm

theorem first_ball_term (P F : ℤ[X]) (p c : ℤ) (hp : p ≠ 0)
    (a m : ℕ) (h : derivative P = p^a • F)
    (hunit : ¬p ∣ (hasseDeriv m F).eval c) :
    ¬p^(a+1) ∣ (hasseDeriv (m+1) P).eval c := by
  intro hdiv
  have hh := dvd_mul_of_dvd_right hdiv ((m+1 : ℕ) : ℤ)
  rw [derivative_identity P F _ c m h, pow_succ] at hh
  exact hunit ((mul_dvd_mul_iff_left (pow_ne_zero a hp)).mp hh)

/-- At each child the valuation and reduced degree are bounded by the
    index of any unit Taylor coefficient before the rescaling. -/
theorem child_bounds (w : ℕ → ℕ) (m i : ℕ) (hunit : w m = 0)
    (hmin : ∀ j, w i + i ≤ w j + j) :
    w i + i ≤ m ∧ i ≤ m := by
  have h := hmin m
  omega

theorem terminal_degree (w : ℕ → ℕ) (i : ℕ)
    (hmin : ∀ j, w i ≤ w j) (hlinear : w 1 < w 0) : 1 ≤ i := by
  have h := hmin 1
  by_contra! g
  have eq : i = 0 := by omega
  rw [eq] at h
  omega

theorem repeated_step (f : ℕ → ℕ) (b : ℕ)
    (h : ∀ i < b, 2 * f (i+1) < f i) :
    2^b * f b ≤ f 0 := by
  induction b with
  | zero => simp
  | succ n ih =>
    specialize ih (fun i hi => h i (by omega))
    rw [pow_succ, mul_assoc]
    exact (Nat.mul_le_mul_left _ (h n (by omega)).le).trans ih

theorem partition_step (f : ℕ → ℕ) (b : ℕ) (h : f 0 < 2^b * f b) :
    ∃ i < b, f i ≤ 2 * f (i+1) := by
  by_contra! g
  exact (not_le_of_gt h) (repeated_step f b g)

#print axioms critical_hasse
#print axioms unit_order
#print axioms derivative_identity
#print axioms first_ball_term
#print axioms child_bounds
#print axioms terminal_degree
#print axioms repeated_step
#print axioms partition_step
end JetFolding
