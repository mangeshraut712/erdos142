import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Algebraic checks for MATRIX_ENTROPY.tex. All matrix and dyadic
arguments here have arbitrary finite size. The probabilistic
identities used in the scan are assumptions of these certificates.
-/
namespace MatrixScan

theorem geometric_weighted (J : ℕ) (d : ℕ → ℝ) :
    (∑ j ∈ Finset.range (J+1), (2:ℝ)^j * d j) + d 0 =
      2 * ((∑ j ∈ Finset.range J, (2:ℝ)^j * (d j - d (j+1))) + 2^J * d J) := by
  induction J with
  | zero => simp; ring
  | succ J ih =>
    rw [Finset.sum_range_succ]
    conv_rhs =>
      rw [Finset.sum_range_succ]
    rw [pow_succ]
    linarith only [ih]

theorem nested_err (J : ℕ) (z : ℕ → ℝ) :
    (∑ j ∈ Finset.range J, (z j - z (j+2))) + z J =
      z 0 + z 1 - z (J+1) := by
  induction J with
  | zero => simp
  | succ J ih =>
    rw [Finset.sum_range_succ]
    linarith only [ih]

theorem diagonal_test (d D ε : ℝ)
    (h : (d / 16)*d - 8*(d / 16)^2 ≤ D + ε) : d^2 ≤ 32*(D+ε) := by
  linarith only [h]

theorem spectral (x a : ℝ) (hx : 1/2 ≤ x) (ha : 8/9 ≤ a) :
    1 ≤ 16*(x-1+a)^2 := by
  have h : 0 ≤ (x-1+a-1/4)*(x-1+a+1/4) :=
    mul_nonneg (by linarith) (by linarith)
  linarith only [h]

theorem per_step (p d2 cross2 ε D G m before after : ℝ)
    (hp : p ≤ 16*(d2+cross2)+ε)
    (hd : d2 ≤ 32*D+ε) (hc : cross2 ≤ 2*G)
    (hG : after-before=G-m) (hm : m ≤ 4*D+ε) :
    p ≤ 640*D + 32*(after-before) + 49*ε := by
  linarith only [hp,hd,hc,hG,hm]

theorem scan (J : ℕ) (p D φ : ℕ → ℝ) (ε : ℝ)
    (h : ∀ j, p j ≤ 640 * D j + 32 * (φ (j+1) - φ j) + 49*ε) :
    (∑ j ∈ Finset.range J, p j) ≤
      640 * (∑ j ∈ Finset.range J, D j) + 32 * (φ J - φ 0) + 49 * J * ε := by
  induction J with
  | zero => simp
  | succ J ih =>
    rw [Finset.sum_range_succ, Finset.sum_range_succ, Nat.cast_succ]
    linarith only [ih, h J]

variable {ι : Type*}
noncomputable def pairing (s : Finset ι) (T : ι → ι → ℝ) (v w : ι → ℝ) : ℝ :=
  ∑ i ∈ s, ∑ j ∈ s, v i * T i j * w j

theorem perspective (s : Finset ι) (T : ι → ι → ℝ) (v w : ι → ℝ)
    (hT : ∀ i j, T i j = T j i)
    (h : 0 ≤ pairing s T (fun i => w i - v i) (fun j => w j - v j)) :
    2 * pairing s T v w - pairing s T v v ≤ pairing s T w w := by
  have hs : pairing s T w v = pairing s T v w := by
    unfold pairing
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
    rw [hT j i]
    ring
  have he :
      pairing s T (fun i => w i - v i) (fun j => w j - v j) =
      pairing s T w w - pairing s T w v - pairing s T v w + pairing s T v v := by
    unfold pairing
    simp only [← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
    ring
  linarith only [h,he,hs]

end MatrixScan

#print axioms MatrixScan.geometric_weighted
#print axioms MatrixScan.nested_err
#print axioms MatrixScan.diagonal_test
#print axioms MatrixScan.spectral
#print axioms MatrixScan.per_step
#print axioms MatrixScan.scan
#print axioms MatrixScan.perspective
