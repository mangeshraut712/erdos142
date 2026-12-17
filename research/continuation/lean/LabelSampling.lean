import Smoothing
import TorsionRank
import Mathlib.Tactic.Positivity

/-! Weighted sampling of classes. The row multiplicities b can be
arbitrary reals in [0,h]. Only pairwise covariance bounds are needed.
In the application hit_count is supplied by the independent scaled
increments lying in the sampled subgroup (TorsionRank). -/
namespace LabelSampling
noncomputable section
open Finset
variable {Ω A I : Type*} [Fintype Ω] [Fintype A] [Fintype I]

def av (w f : Ω → ℝ) := ∑ o, w o * f o

theorem av_add (w f g : Ω → ℝ) :
    av w (fun o => f o + g o) = av w f + av w g := by
  simp [av, mul_add, sum_add_distrib]

theorem av_scale (w f : Ω → ℝ) (v : ℝ) :
    av w (fun o => v * f o) = v * av w f := by
  unfold av
  rw [mul_sum]
  exact sum_congr rfl fun _ _ => by ring

theorem av_sum (w : Ω → ℝ) (f : A → Ω → ℝ) :
    av w (fun o => ∑ a, f a o) = ∑ a, av w (f a) := by
  unfold av
  simp_rw [mul_sum]
  exact sum_comm

def total (X : A → Ω → ℝ) (b : A → ℝ) (o : Ω) := ∑ a, b a * X a o

def hit (h z : ℝ) : ℝ := if h < z then 1 else 0

def Cov [DecidableEq A] (w : Ω → ℝ) (X : A → Ω → ℝ) (p : ℝ) :=
  ∀ a c, av w (fun o => (X a o - p)*(X c o - p)) ≤ if a = c then p else 0

theorem second [DecidableEq A] {w : Ω → ℝ} {X : A → Ω → ℝ} {p h : ℝ}
    (hc : Cov w X p) (hp : 0 ≤ p) {b : A → ℝ}
    (hb : ∀ a, 0 ≤ b a) (hb' : ∀ a, b a ≤ h) :
    av w (fun o => (total X b o - p * ∑ a, b a)^2) ≤ h * (p * ∑ a, b a) := by
  have eq (o : Ω) : (total X b o - p * ∑ a, b a)^2 =
      ∑ a, ∑ c, (b a * b c)*((X a o - p)*(X c o - p)) := by
    have ee : total X b o - p * ∑ a, b a = ∑ a, b a * (X a o - p) := by
      simp only [total, mul_sum, mul_sub, sum_sub_distrib]
      rw [show (∑ a, b a * p) = ∑ a, p * b a by
        exact sum_congr rfl fun _ _ => mul_comm _ _]
    rw [ee, pow_two, sum_mul]
    apply sum_congr rfl
    intro a _
    rw [mul_sum]
    exact sum_congr rfl fun _ _ => by ring
  simp_rw [eq]
  rw [av_sum]
  simp_rw [av_sum, av_scale]
  rw [mul_sum, mul_sum]
  apply sum_le_sum
  intro a _
  calc
    _ ≤ ∑ c, (b a * b c)*(if a = c then p else 0) :=
      sum_le_sum fun c _ =>
        mul_le_mul_of_nonneg_left (hc a c) (mul_nonneg (hb _) (hb _))
    _ = b a * b a * p := by simp
    _ ≤ h * (p * b a) := by
      nlinarith [mul_le_mul_of_nonneg_right (hb' a) (mul_nonneg hp (hb a))]

theorem one_row {w : Ω → ℝ} {z : Ω → ℝ} {h μ : ℝ}
    (hw : ∀ o, 0 ≤ w o) (hn : (∑ o, w o) = 1)
    (hh : 0 < h) (hμ : 16*h ≤ μ)
    (hv : av w (fun o => (z o - μ)^2) ≤ h*μ) :
    1/2 ≤ av w (fun o => hit h (z o)) := by
  have hm : 0 < μ := by linarith
  have per (o : Ω) : (1 - hit h (z o))*(μ/2)^2 ≤ (z o - μ)^2 := by
    unfold hit
    split
    · simpa using sq_nonneg (z o - μ)
    next ht =>
      have e : μ/2 ≤ μ - z o := by linarith
      nlinarith [mul_self_le_mul_self (show 0 ≤ μ/2 by positivity) e]
  have k : (1 - av w (fun o => hit h (z o)))*(μ/2)^2 ≤ h*μ := by
    apply le_trans _ hv
    unfold av
    rw [← hn, ← sum_sub_distrib, sum_mul]
    apply sum_le_sum
    intro o _
    have := mul_le_mul_of_nonneg_left (per o) (hw o)
    nlinarith
  by_contra! bad
  have e := mul_lt_mul_of_pos_right bad (show 0 < (μ/2)^2 by positivity)
  nlinarith [mul_le_mul_of_nonneg_right hμ hm.le]

theorem sample [DecidableEq A] {w : Ω → ℝ} {X : A → Ω → ℝ} {p h : ℝ}
    (hw : ∀ o, 0 ≤ w o) (hn : (∑ o, w o) = 1) (hp : 0 ≤ p) (hh : 0 < h)
    (hc : Cov w X p) (mean : ∀ a, av w (X a) = p)
    {b : I → A → ℝ} (hb : ∀ i a, 0 ≤ b i a) (hb' : ∀ i a, b i a ≤ h)
    (enough : ∀ i, 16*h ≤ p * ∑ a, b i a)
    (hit_count : ∀ o, (∑ i, hit h (total X (b i) o)) ≤ ∑ a, X a o) :
    (Fintype.card I : ℝ) ≤ 2 * p * Fintype.card A := by
  have sub : (∑ i, av w (fun o => hit h (total X (b i) o))) ≤
        ∑ a, av w (X a) := by
    rw [← av_sum, ← av_sum]
    exact sum_le_sum fun o _ => mul_le_mul_of_nonneg_left (hit_count o) (hw o)
  have low : (∑ _i : I, (1/2 : ℝ)) ≤ ∑ _a : A, p := by
    simp_rw [mean] at sub
    exact (sum_le_sum fun i _ => one_row hw hn hh (enough i)
      (second hc hp (hb i) (hb' i))).trans sub
  simp only [sum_const, card_univ, nsmul_eq_mul] at low
  linarith

#print axioms av_add
#print axioms av_scale
#print axioms av_sum
#print axioms second
#print axioms one_row
#print axioms sample
end
end LabelSampling
