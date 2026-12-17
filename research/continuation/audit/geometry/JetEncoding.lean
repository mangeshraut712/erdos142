import Mathlib.Algebra.Polynomial.Taylor
import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Algebra.Polynomial.AlgebraMap
import Mathlib.Tactic.Linarith

/- Algebraic components of jet_encoding.tex. The norm estimates, random
   selection and asymptotic iteration are written arguments. -/
namespace JetEncoding
open Polynomial

variable {K : Type*} [CommRing K]

theorem compose (P : K[X]) (a b : ℕ) :
    hasseDeriv a (hasseDeriv b P) =
    (a+b).choose a • hasseDeriv (a+b) P := by
  have h := LinearMap.congr_fun (hasseDeriv_comp (R := K) a b) P
  simpa only [LinearMap.comp_apply, LinearMap.smul_apply] using h

theorem recover (P : K[X]) (t : K) (a : ℕ) :
    (hasseDeriv a (taylor t P)).eval (-t) = P.coeff a := by
  rw [← taylor_coeff, taylor_taylor, neg_add_cancel, taylor_zero]

theorem multiplicity (P : K[X]) (hp : P ≠ 0) (t : K) (r : ℕ)
    (h : ∀ i < r, (hasseDeriv i P).eval t = 0) :
    r ≤ rootMultiplicity t P := by
  rw [le_rootMultiplicity_iff hp, X_sub_C_pow_dvd_iff, X_pow_dvd_iff]
  intro i hi
  rw [← taylor_apply, taylor_coeff]
  exact h i hi

variable [IsDomain K]

theorem sum_multiplicity (P : K[X]) (hp : P ≠ 0)
    (T : Finset K) (m : K → ℕ)
    (h : ∀ t ∈ T, ∀ i < m t, (hasseDeriv i P).eval t = 0) :
    (∑ t ∈ T, m t) ≤ P.natDegree := by
  classical
  calc
    _ ≤ ∑ t ∈ T, P.roots.count t := by
      refine Finset.sum_le_sum ?_
      intro t ht
      rw [count_roots]
      exact multiplicity P hp t (m t) (h t ht)
    _ ≤ ∑ t ∈ T ∪ P.roots.toFinset, P.roots.count t :=
      Finset.sum_le_sum_of_subset Finset.subset_union_left
    _ = P.roots.card := Multiset.sum_count_eq_card (by simp_all)
    _ ≤ P.natDegree := card_roots' P

/-- Distinct sites with jets of the correct total length define an injective
    interpolation map, over any integral domain. -/
theorem injective_jets (P Q : K[X]) (T : Finset K) (m : K → ℕ)
    (hP : P.natDegree < ∑ t ∈ T, m t)
    (hQ : Q.natDegree < ∑ t ∈ T, m t)
    (h : ∀ t ∈ T, ∀ i < m t,
          (hasseDeriv i P).eval t = (hasseDeriv i Q).eval t) :
    P = Q := by
  by_contra hne
  have hzero : ∀ t ∈ T, ∀ i < m t, (hasseDeriv i (P-Q)).eval t = 0 := by
    intro t ht i hi
    rw [map_sub, eval_sub, h t ht i hi, sub_self]
  exact (not_lt_of_ge (sum_multiplicity (P-Q) (sub_ne_zero.mpr hne) T m hzero))
    ((natDegree_sub_le P Q).trans_lt (max_lt hP hQ))

/-- The count of reduced residues at any prime admitting a denominator. -/
theorem uniform_jets (P : K[X]) (hp : P ≠ 0) (T : Finset K) (j L : ℕ)
    (hdeg : P.natDegree < L)
    (h : ∀ t ∈ T, ∀ i < j, (hasseDeriv i P).eval t = 0) :
    T.card * j < L := by
  have ht := sum_multiplicity P hp T (fun _ => j) h
  simpa using ht.trans_lt hdeg

/-- The gaps used for random coefficients, transfer and inversion, expressed
    as inequalities between exponents to base k. -/
theorem exponent_gaps (R D : ℕ) (hR : 0 < R) (hD : 10*R ≤ D) :
    1000200*R ≤ 501000*(2*R) ∧
    1000200*R+5 < 20000*(200*R-128*R) ∧
    1000200*R + 41000*R + 10 < 2000000*D ∧
    2*(41000*R) < 501000*R ∧
    5*(41000*R) + 10 < 2000000*D ∧
    2000000*D+20000*(201*R) < 3000000*D := by
  omega

#print axioms compose
#print axioms recover
#print axioms multiplicity
#print axioms sum_multiplicity
#print axioms injective_jets
#print axioms uniform_jets
#print axioms exponent_gaps
end JetEncoding
