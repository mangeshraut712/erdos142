import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-! Arithmetic and finite-conditioning certificates for ROWS.tex. -/
namespace ManyRows
variable {ι : Type*}

theorem conditional (I : Finset ι) (w a b d : ι → ℝ) (r J : ℝ)
    (hw : ∀ i ∈ I, 0 ≤ w i) (hn : (∑ i ∈ I, w i) = 1)
    (h : ∀ i ∈ I, a i + b i ≤ d i + J) :
    (r + ∑ i ∈ I, w i * a i) + (r + ∑ i ∈ I, w i * b i) ≤
    (r + ∑ i ∈ I, w i * d i) + r + J := by
  have t : (∑ i ∈ I, w i * (a i+b i)) ≤
      ∑ i ∈ I, w i * (d i + J) :=
    Finset.sum_le_sum fun i hi => mul_le_mul_of_nonneg_left (h i hi) (hw i hi)
  simp only [mul_add, Finset.sum_add_distrib, ← Finset.sum_mul, hn, one_mul] at t
  linarith only [t]

theorem rank_step (q u v : ℝ)
    (hq : 1/4 ≤ q) (hu : 0 ≤ u) (hv : v ≤ u/2) :
    q*v + (1-q)*u ≤ (7/8)*u := by
  have hp : 0 ≤ q := by linarith only [hq]
  linarith only [mul_le_mul_of_nonneg_left hv hp, mul_le_mul_of_nonneg_right hq hu]

theorem rank_rate (s : ℕ) :
    (2:ℝ)^s * (7/8)^(16*s) ≤ (1/4:ℝ)^s := by
  rw [pow_mul, ← mul_pow]
  exact pow_le_pow_left₀ (by norm_num) (by norm_num) s

theorem complement (C Z a b c : ℤ) :
    (C+Z+a+(c-b))-(C+c)=Z+a-b := by
  ring

theorem one_block (d e w A J ρ s : ℝ) (hs : 1 ≤ s)
    (ht : (s+1)*d ≤ e+w) (hw : w ≤ 32*s*J+ρ*s*A)
    (hp : 0 ≤ J) (ha : 0 ≤ ρ*A) :
    d ≤ e/(s+1)+32*J+ρ*A := by
  apply le_of_mul_le_mul_left _ (show 0 < s+1 by linarith only [hs])
  have t : (s+1)*(e/(s+1))=e := mul_div_cancel₀ e (by linarith only [hs])
  linarith only [ht,hw,hp,ha,t]

theorem repeated (d : ℕ → ℝ) (q E : ℝ) (hp : 0 ≤ q)
    (hq : q ≤ 1/2) (he : 0 ≤ E) (h : ∀ i, d (i+1) ≤ q * d i + E) :
    ∀ i : ℕ, d i ≤ q^i * d 0 + 2*E := by
  intro i
  induction i with
  | zero => rw [pow_zero, one_mul]; linarith only [he]
  | succ i ih =>
    rw [pow_succ]
    linarith only [h i, mul_le_mul_of_nonneg_left ih hp,
      mul_le_mul_of_nonneg_right hq he]

end ManyRows
#print axioms ManyRows.conditional
#print axioms ManyRows.rank_step
#print axioms ManyRows.rank_rate
#print axioms ManyRows.complement
#print axioms ManyRows.one_block
#print axioms ManyRows.repeated
