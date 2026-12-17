import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Algebra.Polynomial.Div
import Mathlib.Algebra.Polynomial.Taylor
import Mathlib.Algebra.Polynomial.BigOperators
import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Algebraic components of cyclotomic_filters.tex. The analytic determinant
bound, choice of multiplicities and projection volume are written. -/

namespace CyclotomicFilters
open Polynomial Finset
variable {k m B : ℕ}

noncomputable def polynomial (a : Fin k → ℤ) : ℤ[X] :=
  ∑ i : Fin k, monomial i.val (a i)

theorem index (a : Fin k → ℤ) (i : Fin k) :
    (polynomial a).coeff i.val = a i := by
  simp [polynomial, coeff_monomial, Fin.val_inj]

theorem degree_below (a : Fin k → ℤ) (hk : 0 < k) :
    (polynomial a).natDegree < k := by
  suffices (polynomial a).natDegree ≤ k-1 by omega
  apply natDegree_le_iff_coeff_eq_zero.mpr
  intro n hn
  have h (i : Fin k) : i.val ≠ n := by omega
  simp [polynomial, coeff_monomial, h]

theorem height (a : Fin k → ℤ) (ha : ∀ i, |a i| ≤ (B : ℤ)) (j : ℕ) :
    |(polynomial a).coeff j| ≤ (B : ℤ) := by
  by_cases hj : j < k
  · exact (index a ⟨j,hj⟩).symm ▸ ha ⟨j,hj⟩
  · have h (i : Fin k) : i.val ≠ j := by omega
    simp [polynomial, coeff_monomial, h]

theorem subtract (a b : Fin k → ℤ) :
    polynomial (a-b) = polynomial a - polynomial b := by
  simp [polynomial, map_sub, sum_sub_distrib]

theorem collision_dvd (F : ℤ[X]) (a b : Fin k → ℤ)
    (hc : polynomial a %ₘ F = polynomial b %ₘ F) :
    F ∣ polynomial (a-b) := by
  have h := dvd_sub (dvd_modByMonic_sub (polynomial b) F)
    (dvd_modByMonic_sub (polynomial a) F)
  rw [hc] at h
  rw [subtract]
  convert h using 1
  ring

theorem moments (a : Fin k → ℤ) (h : ((X : ℤ[X]) - C 1)^m ∣ polynomial a)
    (j : ℕ) (hj : j < m) :
    ∑ i : Fin k, (i.val.choose j : ℤ) * a i = 0 := by
  rw [X_sub_C_pow_dvd_iff, X_pow_dvd_iff] at h
  have hz := h j hj
  rw [← taylor_apply, taylor_coeff] at hz
  simp [polynomial, map_sum, eval_finsetSum, hasseDeriv_monomial, eval_monomial] at hz
  exact hz

def vector (x : Fin k → Fin (B+1)) : Fin k → ℤ :=
  fun i => (x i).val

theorem collision (F : ℤ[X]) (x y : Fin k → Fin (B+1))
    (hk : 0 < k) (hxy : x ≠ y)
    (hc : polynomial (vector x) %ₘ F = polynomial (vector y) %ₘ F) :
    ∃ P : ℤ[X], P ≠ 0 ∧ P.natDegree < k ∧ F ∣ P ∧
                ∀ j, |P.coeff j| ≤ (B : ℤ) := by
  refine ⟨polynomial (vector x-vector y), ?_, degree_below _ hk,
      collision_dvd _ _ _ hc, height _ ?_⟩
  · intro hz
    apply hxy
    funext i
    have h := index (vector x-vector y) i
    rw [hz,coeff_zero] at h
    simp only [Pi.sub_apply, vector] at h
    apply Fin.ext
    omega
  · intro i
    simp only [Pi.sub_apply, vector, abs_le]
    omega

theorem size_collision (F : ℤ[X]) (hk : 0 < k)
    (T : Finset ℤ[X]) (hT : T.card < (B+1)^k)
    (inc : ∀ x : Fin k → Fin (B+1), polynomial (vector x) %ₘ F ∈ T) :
    ∃ P : ℤ[X], P ≠ 0 ∧ P.natDegree < k ∧ F ∣ P ∧
                ∀ j, |P.coeff j| ≤ (B : ℤ) := by
  classical
  have h : T.card < (univ : Finset (Fin k → Fin (B+1))).card := by
    simpa [Fintype.card_fun] using hT
  obtain ⟨x,_,y,_,hxy,hc⟩ := exists_ne_map_eq_of_card_lt_of_maps_to h
    (f := fun x => polynomial (vector x) %ₘ F) (fun x _ => inc x)
  exact collision F x y hk hxy hc

theorem binomial_orthogonal (a : Fin k → ℤ)
    (h : ((X : ℤ[X]) - C 1)^m ∣ polynomial a) (P : Fin m → ℝ) :
    (∑ i : Fin k, (a i : ℝ) * ∑ j : Fin m, P j * (i.val.choose j.val : ℝ)) = 0 := by
  simp_rw [mul_sum]
  rw [sum_comm]
  refine sum_eq_zero fun j _ => ?_
  have e := congrArg (fun z : ℤ => (z : ℝ)) (moments a h j.val j.isLt)
  simp only [Int.cast_sum, Int.cast_mul, Int.cast_natCast, Int.cast_zero] at e
  calc
    _ = P j * ∑ i, (i.val.choose j.val : ℝ) * (a i : ℝ) := by
      rw [mul_sum]
      apply sum_congr rfl
      intros
      ring
    _ = 0 := by rw [e,mul_zero]

/-- Integer relations in an arc with the required strict margin. -/
theorem arc (a : Fin k → ℤ) (h : ((X : ℤ[X]) - C 1)^m ∣ polynomial a)
    (P : Fin m → ℝ) (x : Fin k → ℝ) (z : Fin k → ℤ)
    (rep : ∀ i, x i = (z i : ℝ) + ∑ j : Fin m, P j * (i.val.choose j.val : ℝ))
    (small : ∑ i, |(a i : ℝ) * x i| < 1) :
    ∑ i, (a i : ℝ) * x i = 0 := by
  let s : ℤ := ∑ i, a i * z i
  have eq : ∑ i, (a i : ℝ) * x i = (s : ℝ) := by
    simp_rw [rep, mul_add]
    rw [sum_add_distrib, binomial_orthogonal a h, add_zero]
    simp [s]
  have hs := (abs_sum_le_sum_abs (fun i => (a i : ℝ) * x i) univ).trans_lt small
  rw [eq, ← Int.cast_abs] at hs
  have hz : |s| < 1 := by exact_mod_cast hs
  rw [eq,Int.abs_lt_one_iff.mp hz,Int.cast_zero]

section Energy
variable {I : Type*} [Fintype I]

theorem diagonal (w : I → I → ℝ) (y : I → ℝ) :
    ∑ i, ∑ j, w i j * (y i ^ 2 + y j ^ 2) =
    ∑ i, ((∑ j, w i j) + (∑ j, w j i)) * (y i)^2 := by
  simp_rw [mul_add, sum_add_distrib, add_mul, sum_mul]
  rw [sum_comm (f := fun i j => w i j * y j ^ 2), sum_add_distrib]

theorem edge_energy (w : I → I → ℝ) (d y : I → ℝ) :
    (∑ i, d i * (y i)^2) - (∑ i, ∑ j, 2*w i j*y i*y j) =
    (∑ i, (d i-((∑ j,w i j)+(∑ j,w j i))) * (y i)^2) +
    ∑ i, ∑ j, w i j*(y i-y j)^2 := by
  simp_rw [sub_mul, sum_sub_distrib]
  rw [← diagonal w y]
  suffices (∑ i, ∑ j, w i j*(y i-y j)^2) =
      (∑ i, ∑ j, w i j * (y i ^ 2 + y j ^ 2)) - (∑ i, ∑ j, 2*w i j*y i*y j) by
    linarith only [this]
  simp_rw [← sum_sub_distrib]
  apply sum_congr rfl
  intro i _
  apply sum_congr rfl
  intros
  ring
end Energy

#print axioms index
#print axioms degree_below
#print axioms height
#print axioms subtract
#print axioms collision_dvd
#print axioms moments
#print axioms collision
#print axioms size_collision
#print axioms binomial_orthogonal
#print axioms arc
#print axioms diagonal
#print axioms edge_energy
end CyclotomicFilters
