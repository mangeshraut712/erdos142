import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Finite Gram positivity at all integer powers and the final variance estimate
in ODD.tex. The weight on each label can include the restriction to good rows.
-/
namespace OddPosterior

variable {ι κ : Type*}
variable (I : Finset ι) (S : Finset κ) (q : κ → ℝ) (f : ι → κ → ℝ)

noncomputable def gram (i j : ι) : ℝ := ∑ x ∈ S, q x * f i x * f j x

noncomputable def form (p : ι → ℝ) (n : ℕ) : ℝ :=
  ∑ i ∈ I, ∑ j ∈ I, p i * p j * (gram S q f i j)^n

theorem peel (p : ι → ℝ) (n : ℕ) :
    form I S q f p (n+1) =
      ∑ x ∈ S, q x * form I S q f (fun i => p i * f i x) n := by
  let U (i j : ι) (x : κ) :=
    q x * (p i * f i x * (p j * f j x) * (gram S q f i j)^n)
  calc
    form I S q f p (n+1) = ∑ i ∈ I, ∑ j ∈ I, ∑ x ∈ S, U i j x := by
      unfold form
      refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
      rw [pow_succ, show gram S q f i j = ∑ x ∈ S, q x * f i x * f j x by rfl,
        Finset.mul_sum, Finset.mul_sum]
      refine Finset.sum_congr rfl fun x _ => ?_
      unfold U gram
      ring
    _ = ∑ i ∈ I, ∑ x ∈ S, ∑ j ∈ I, U i j x := by
      exact Finset.sum_congr rfl fun _ _ => Finset.sum_comm
    _ = ∑ x ∈ S, q x * form I S q f (fun i => p i * f i x) n := by
      rw [Finset.sum_comm]
      unfold U form
      simp only [Finset.mul_sum]

theorem positive_moment (hq : ∀ x ∈ S, 0 ≤ q x) (p : ι → ℝ) (n : ℕ) :
    0 ≤ form I S q f p n := by
  induction n generalizing p with
  | zero =>
    unfold form
    simp only [pow_zero, mul_one, ← Finset.mul_sum, ← Finset.sum_mul]
    exact mul_self_nonneg _
  | succ n ih =>
    rw [peel]
    exact Finset.sum_nonneg fun x hx => mul_nonneg (hq x hx) (ih _)

theorem odd_parts (n : ℕ) (hn : Odd n) (a : ℝ) :
    a^n = (max a 0)^n - (max (-a) 0)^n := by
  have hn0 : n ≠ 0 := by
    obtain ⟨k,hk⟩ := hn
    rw [hk]
    exact Nat.succ_ne_zero _
  by_cases h : 0 ≤ a
  · rw [max_eq_left h, max_eq_right (neg_nonpos.mpr h), zero_pow hn0, sub_zero]
  · have h0 := le_of_not_ge h
    rw [max_eq_right h0, max_eq_left (neg_nonneg.mpr h0), zero_pow hn0,
      hn.neg_pow, sub_neg_eq_add, zero_add]

theorem negative_tail (hq : ∀ x ∈ S, 0 ≤ q x) (p : ι → ℝ) (n : ℕ) (hn : Odd n) :
    (∑ i ∈ I, ∑ j ∈ I, p i*p j * (max (-(gram S q f i j)) 0)^n) ≤
    (∑ i ∈ I, ∑ j ∈ I, p i*p j * (max (gram S q f i j) 0)^n) := by
  rw [← sub_nonneg]
  refine le_trans (positive_moment I S q f hq p n) (le_of_eq ?_)
  rw [← Finset.sum_sub_distrib]
  unfold form
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [← Finset.sum_sub_distrib]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [odd_parts n hn (gram S q f i j), mul_sub]

theorem variance_certificate (w x y a : ι → ℝ) (b z : ℝ)
    (hw : ∀ i ∈ I, 0 ≤ w i)
    (hx : ∑ i ∈ I, w i * (x i)^2 = b)
    (hxy : ∑ i ∈ I, w i * (x i * y i) = b)
    (hy : ∑ i ∈ I, w i * (y i)^2 ≤ (1+14*z)*b)
    (hya : (∑ i ∈ I, w i * (y i * a i)) = ∑ i ∈ I, w i * (a i)^2)
    (ha : (1-4*z)*b ≤ ∑ i ∈ I, w i * (a i)^2) :
    ∑ i ∈ I, w i * (x i - a i)^2 ≤ 64*z*b := by
  have step (i : ι) (hi : i ∈ I) :
      w i * (x i-a i)^2 ≤ 2*(w i*x i^2)-4*(w i*(x i*y i))
        +4*(w i*y i^2)-4*(w i*(y i*a i))+2*(w i*a i^2) := by
    linarith only [mul_nonneg (hw i hi) (sq_nonneg (x i-2*y i+a i))]
  have H := Finset.sum_le_sum step
  simp only [Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum] at H
  linarith only [H,hx,hxy,hy,hya,ha]

#print axioms peel
#print axioms positive_moment
#print axioms odd_parts
#print axioms negative_tail
#print axioms variance_certificate
end OddPosterior

