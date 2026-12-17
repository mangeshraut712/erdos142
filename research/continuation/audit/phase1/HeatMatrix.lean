import Mathlib.Analysis.MeanInequalities
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Finite eigenbasis estimate for the Gaussian matrix interpolation in HEAT_TRANSFER.tex.
The inputs on the rows and columns are the two Bessel bounds after conjugation.
-/
namespace HeatMatrix

theorem power_interpolation (i k : ℕ) :
    ∃ a b : ℝ, 0 ≤ a ∧ 0 ≤ b ∧ a+b=1 ∧
      ∀ x y : ℝ, 0 ≤ x → 0 ≤ y →
      x^i*y^k ≤ a*x^(i+k)+b*y^(i+k) := by
  by_cases h : i+k=0
  · have hi : i=0 := by omega
    have hk : k=0 := by omega
    refine ⟨1,0,zero_le_one,le_rfl,add_zero _,?_⟩
    intro x y _ _
    simp [hi,hk]
  let n := i+k
  have hn : 0 < (n : ℝ) := Nat.cast_pos.mpr (Nat.pos_of_ne_zero h)
  let a := (i : ℝ)/(n : ℝ)
  let b := (k : ℝ)/(n : ℝ)
  have ha : 0 ≤ a := div_nonneg (Nat.cast_nonneg _) hn.le
  have hb : 0 ≤ b := div_nonneg (Nat.cast_nonneg _) hn.le
  have hab : a+b=1 := by
    unfold a b
    rw [← add_div, ← Nat.cast_add, div_self hn.ne']
  refine ⟨a,b,ha,hb,hab,?_⟩
  intro x y hx hy
  have p (z : ℝ) (hz : 0 ≤ z) (l : ℕ) :
      (z^n)^((l : ℝ)/(n : ℝ)) = z^l := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul hz, mul_div_cancel₀ _ hn.ne',
      Real.rpow_natCast]
  have gt := Real.geom_mean_le_arith_mean2_weighted ha hb
    (pow_nonneg hx n) (pow_nonneg hy n) hab
  unfold a b at *
  rw [p x hx i, p y hy k] at gt
  exact gt

theorem term (r s x y a b : ℝ) (i k : ℕ)
    (hm : |x|^i*|y|^k ≤ a*|x|^(i+k)+b*|y|^(i+k)) :
    r*s*x^i*y^k ≤ a*(|x|^(i+k)*((r^2+s^2)/2)) + b*(|y|^(i+k)*((r^2+s^2)/2)) := by
  have hrs : |r| * |s| ≤ (r^2+s^2)/2 := by
    nlinarith [sq_nonneg (|r| - |s|), sq_abs r, sq_abs s]
  calc
    r*s*x^i*y^k ≤ |r*s*x^i*y^k| := le_abs_self _
    _ = |r| * |s| * (|x|^i*|y|^k) := by simp only [abs_mul,abs_pow]; ring
    _ ≤ ((r^2+s^2)/2)*(a*|x|^(i+k)+b*|y|^(i+k)) :=
      mul_le_mul hrs hm (by positivity) (by positivity)
    _ = _ := by ring

variable {ι κ : Type*} (I : Finset ι) (J : Finset κ)

theorem rows (x : ι → ℝ) (U : ι → ι → κ → ℝ) (c : ℝ) (n : ℕ)
    (h : ∀ p ∈ I, (∑ q ∈ I, ∑ j ∈ J, U p q j) ≤ c) :
    (∑ p ∈ I, ∑ q ∈ I, ∑ j ∈ J, |x p|^n * U p q j) ≤
      c*(∑ p ∈ I, |x p|^n) := by
  rw [mul_comm,Finset.sum_mul]
  refine Finset.sum_le_sum (fun p hp => ?_)
  have he : (∑ q ∈ I, ∑ j ∈ J, |x p|^n * U p q j) =
      |x p|^n * (∑ q ∈ I, ∑ j ∈ J, U p q j) := by simp only [Finset.mul_sum]
  exact he.le.trans (mul_le_mul_of_nonneg_left (h p hp) (by positivity))

theorem trace_derivative (x : ι → ℝ) (R S : κ → ι → ι → ℝ) (c : ℝ)
    (i k : ℕ)
    (hr : ∀ p ∈ I, (∑ q ∈ I, ∑ j ∈ J, ((R j p q)^2+(S j q p)^2)/2) ≤ c)
    (hc : ∀ q ∈ I, (∑ p ∈ I, ∑ j ∈ J, ((R j p q)^2+(S j q p)^2)/2) ≤ c) :
    (∑ p ∈ I, ∑ q ∈ I, ∑ j ∈ J, R j p q * S j q p * x p ^ i * x q ^ k)
      ≤ c*(∑ p ∈ I, |x p|^(i+k)) := by
  obtain ⟨a,b,ha,hb,hab,hm⟩ := power_interpolation i k
  let U (p q : ι) (j : κ) := ((R j p q)^2+(S j q p)^2)/2
  have r := rows I J x U c (i+k) hr
  have s := rows I J x (fun q p j => U p q j) c (i+k) hc
  rw [Finset.sum_comm] at s
  calc
    _ ≤ ∑ p ∈ I, ∑ q ∈ I, ∑ j ∈ J,
          (a*(|x p|^(i+k)*U p q j) + b*(|x q|^(i+k)*U p q j)) := by
      apply Finset.sum_le_sum
      intro p _
      apply Finset.sum_le_sum
      intro q _
      apply Finset.sum_le_sum
      intro j _
      exact term (R j p q) (S j q p) (x p) (x q) a b i k
        (hm _ _ (abs_nonneg _) (abs_nonneg _))
    _ = a*(∑ p ∈ I, ∑ q ∈ I, ∑ j ∈ J, |x p|^(i+k)*U p q j)
      + b*(∑ p ∈ I, ∑ q ∈ I, ∑ j ∈ J, |x q|^(i+k)*U p q j) := by
      simp only [Finset.sum_add_distrib,Finset.mul_sum]
    _ ≤ a*(c*(∑ p ∈ I, |x p|^(i+k))) + b*(c*(∑ p ∈ I, |x p|^(i+k))) :=
      add_le_add (mul_le_mul_of_nonneg_left r ha) (mul_le_mul_of_nonneg_left s hb)
    _ = _ := by rw [← add_mul, hab, one_mul]

#print axioms power_interpolation
#print axioms term
#print axioms rows
#print axioms trace_derivative
end HeatMatrix

