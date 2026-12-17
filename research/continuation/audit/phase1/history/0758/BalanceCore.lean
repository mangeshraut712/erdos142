import Mathlib.Analysis.SpecialFunctions.Pow.Asymptotics
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-!
Private check of the rebalanced interval-return argument.
This file uses Mathlib alone. BalanceOAI.lean supplies its additive-combinatorial
inputs using the public relative patch declarations.
-/

open Filter Real

noncomputable section
namespace BalancedReturn

/-- Resource before the relaxation to the next integer power. -/
def cost (p : ℝ) (C E : ℕ) : ℕ → ℝ
  | 0 => (p + 2) ^ (C + 1)
  | j + 1 => cost p C E j + (cost p C E j + 2) ^ E

def slope (E : ℕ) : ℝ := 1 / log (2 * (E : ℝ))
def beta (E : ℕ) : ℝ := slope E * log E
def nu (E : ℕ) : ℝ := slope E * log 2
def depth (E : ℕ) (p : ℝ) : ℕ := ⌊slope E * log p⌋₊
def potential (b p : ℝ) : ℝ := p ^ b * log p

theorem exponents {E : ℕ} (hE : 2 ≤ E) :
    0 < slope E ∧ 0 < beta E ∧ 0 < nu E ∧ beta E + nu E = 1 ∧
    (beta E)⁻¹ = 1 + log 2 / log E := by
  have hEr : (1 : ℝ) < E := by exact_mod_cast (show 1 < E by omega)
  have he := log_pos hEr
  have ht := log_pos (by linarith : (1 : ℝ) < 2 * E)
  have h2 := log_pos (by norm_num : (1 : ℝ) < 2)
  have hs := one_div_pos.mpr ht
  have hadd := log_mul (by norm_num : (2 : ℝ) ≠ 0) (by linarith : (E : ℝ) ≠ 0)
  unfold beta nu slope
  refine ⟨hs, mul_pos hs he, mul_pos hs h2, ?_, ?_⟩
  · rw [← mul_add, add_comm (log E), ← hadd]
    exact one_div_mul_cancel ht.ne'
  · rw [one_div, mul_inv_rev, inv_inv, hadd, inv_eq_one_div]
    field_simp
    ring

theorem cost_ge {p : ℝ} (hp : 2 ≤ p) (C E j : ℕ) : p ≤ cost p C E j := by
  induction j with
  | zero =>
    have h := pow_le_pow_right₀ (show 1 ≤ p + 2 by linarith)
      (show 1 ≤ C + 1 by omega)
    rw [pow_one] at h
    rw [cost]
    linarith
  | succ j ih =>
    rw [cost]
    exact ih.trans (le_add_of_nonneg_right (pow_nonneg (by linarith) _))

theorem cost_log {p : ℝ} {E : ℕ} (hp : 2 ≤ p) (hE : 2 ≤ E) (C j : ℕ) :
    log (cost p C E j + 2) + log 2 ≤
    (E : ℝ) ^ j * (((C : ℝ) + 3) * log (p + 2)) := by
  have h2 := log_pos (by norm_num : (1 : ℝ) < 2)
  induction j with
  | zero =>
    have hx := cost_ge hp C E 0
    rw [cost] at hx ⊢
    have h := log_le_log (by linarith : 0 < (p + 2) ^ (C + 1) + 2)
      (show (p + 2) ^ (C + 1) + 2 ≤ 2 * (p + 2) ^ (C + 1) by linarith)
    rw [log_mul (by norm_num) (by linarith), log_pow] at h
    push_cast at h
    rw [pow_zero, one_mul]
    linarith [log_le_log (by norm_num : (0 : ℝ) < 2) (by linarith : 2 ≤ p + 2)]
  | succ j ih =>
    have hx := cost_ge hp C E j
    have he := pow_le_pow_right₀ (show 1 ≤ cost p C E j + 2 by linarith)
      (show 1 ≤ E by omega)
    rw [pow_one] at he
    have h := log_le_log (by linarith : 0 < cost p C E j + (cost p C E j + 2)^E + 2)
      (show cost p C E j + (cost p C E j + 2)^E + 2 ≤ 2 * (cost p C E j + 2)^E by linarith)
    rw [log_mul (by norm_num) (by linarith), log_pow] at h
    have hEr : (2 : ℝ) ≤ E := by exact_mod_cast hE
    rw [cost, pow_succ]
    linarith only [h, mul_le_mul_of_nonneg_left ih (Nat.cast_nonneg E),
      mul_le_mul_of_nonneg_right hEr h2.le]

theorem shifted_log {p : ℝ} (hp : 2 ≤ p) : log (p + 2) ≤ 2 * log p := by
  have h := log_le_log (by linarith : 0 < p + 2)
    (show p + 2 ≤ p^2 by nlinarith)
  rw [log_pow, Nat.cast_ofNat] at h
  exact h

def overhead (C E : ℕ) : ℝ := 2 * (E : ℝ) * (C + 3)

theorem final_cost {p : ℝ} {E : ℕ} (hp : 2 ≤ p) (hE : 2 ≤ E) (C : ℕ)
    (hdepth : (E : ℝ) ^ depth E p ≤ p ^ beta E) :
    let U := (cost p C E (depth E p) + 2)^E
    1 ≤ U ∧ log U ≤ overhead C E * potential (beta E) p := by
  intro U
  have h2 := log_pos (by norm_num : (1 : ℝ) < 2)
  have hx := cost_ge hp C E (depth E p)
  refine ⟨one_le_pow₀ (by linarith), ?_⟩
  have hL := cost_log hp hE C (depth E p)
  have hpr : 0 ≤ p := by linarith
  have hbase := log_nonneg (show 1 ≤ p + 2 by linarith)
  have h : log (cost p C E (depth E p) + 2) ≤
      p ^ beta E * (((C : ℝ) + 3) * log (p + 2)) :=
    le_trans (by linarith) (mul_le_mul_of_nonneg_right hdepth (by positivity))
  unfold U overhead potential
  rw [log_pow]
  calc
    _ ≤ (E : ℝ) * (p ^ beta E * (((C : ℝ) + 3) * (2 * log p))) := by
      apply mul_le_mul_of_nonneg_left _ (Nat.cast_nonneg E)
      exact h.trans (mul_le_mul_of_nonneg_left
        (mul_le_mul_of_nonneg_left (shifted_log hp) (by positivity)) (rpow_nonneg hpr _))
    _ = _ := by ring

theorem potential_nonneg {p : ℝ} (hp : 2 ≤ p) (b : ℝ) : 0 ≤ potential b p :=
  mul_nonneg (rpow_nonneg (by linarith) _) (log_nonneg (by linarith))

theorem potential_drop {p q b c : ℝ} (hp : 2 ≤ p) (hq : 2 ≤ q) (hqp : q ≤ p)
    (hpow : b * c ≤ p ^ b - q ^ b) :
    b * c * log p ≤ potential b p - potential b q := by
  unfold potential
  have h1 := mul_le_mul_of_nonneg_right hpow (log_nonneg (show 1 ≤ p by linarith))
  have h2 := mul_le_mul_of_nonneg_left (log_le_log (by linarith : 0 < q) hqp)
    (rpow_nonneg (by linarith : 0 ≤ q) b)
  linarith only [h1, h2]

/-- Exact coefficient management for the source, return and density descent. -/
theorem budgets {b c B D L : ℝ} (m : ℕ) (hb : 0 < b) (hc : 0 < c)
    (hB : 0 ≤ B) (hD : 0 ≤ D) (hL : 0 ≤ L) :
    ∃ A : ℝ, 0 < A ∧ ∀ p : ℝ, 2 ≤ p → 1 ≤ log p →
      ((m + 1 : ℕ) * (B * log p) + D * potential b p ≤ A * potential b p) ∧
      (L + (m : ℝ) * (B * log p) ≤ A * (b * c * log p)) := by
  let A := max (1 + ((m : ℝ) + 1) * B + D) ((L + m * B) / (b * c))
  have h1 : 1 + ((m : ℝ) + 1) * B + D ≤ A := le_max_left _ _
  have h2 : L + m * B ≤ A * (b * c) := (div_le_iff₀ (mul_pos hb hc)).mp (le_max_right _ _)
  have h3 : 0 ≤ ((m : ℝ) + 1) * B := by positivity
  refine ⟨A, by linarith, ?_⟩
  intro p hp hlog
  have h4 : log p ≤ potential b p := by
    simpa only [one_mul, potential] using mul_le_mul_of_nonneg_right
      (one_le_rpow (show 1 ≤ p by linarith) hb.le) (by linarith : 0 ≤ log p)
  constructor
  · push_cast
    linarith only [mul_le_mul_of_nonneg_left h4 h3,
      mul_le_mul_of_nonneg_right (show ((m : ℝ) + 1) * B + D ≤ A by linarith)
        (potential_nonneg hp b)]
  · linarith only [mul_le_mul_of_nonneg_right h2 (by linarith : 0 ≤ log p),
      mul_le_mul_of_nonneg_left hlog hL]

def smaller (A b : ℝ) := min 1 (b / (2 * A))

theorem smaller_pos {A b : ℝ} (hA : 0 < A) (hb : 0 < b) : 0 < smaller A b :=
  lt_min (by norm_num) (by positivity)

theorem invert {p A b L C : ℝ} (hp : 2 ≤ p) (hA : 0 < A) (hb : 0 < b)
    (hL : 0 < L) (hlog : 1 ≤ log L) (hC : 2 * C ≤ L)
    (hfail : L < A * potential b p + C) :
    (smaller A b) ^ b⁻¹ * (L / log L) ^ b⁻¹ ≤ p := by
  have hs := smaller_pos hA hb
  have h0 : 0 < log L := by linarith
  have hp0 : 0 < p := by linarith
  have hpow : smaller A b * (L / log L) ≤ p ^ b := by
    rw [← mul_div_assoc, div_le_iff₀ h0]
    rcases le_total L (p ^ b) with h | h
    · have h1 := mul_le_mul_of_nonneg_right (show smaller A b ≤ 1 from min_le_left _ _) hL.le
      have h2 := mul_le_mul_of_nonneg_left hlog (rpow_nonneg hp0.le b)
      linarith
    · have hbound := log_le_log (rpow_pos_of_pos hp0 b) h
      rw [log_rpow hp0] at hbound
      have h1 := mul_le_mul_of_nonneg_right
        (show smaller A b ≤ b / (2 * A) from min_le_right _ _) hL.le
      refine h1.trans ?_
      rw [div_mul_eq_mul_div, div_le_iff₀ (by positivity : 0 < 2 * A)]
      unfold potential at hfail
      linarith only [mul_le_mul_of_nonneg_left hbound (show 0 ≤ 2 * A * p ^ b by positivity),
        mul_le_mul_of_nonneg_left (show L ≤ 2 * A * (p ^ b * log p) by linarith) hb.le]
  have h := rpow_le_rpow (by positivity) hpow (inv_nonneg.mpr hb.le)
  rwa [rpow_rpow_inv hp0.le hb.ne', mul_rpow hs.le (div_nonneg hL.le h0.le)] at h

#print axioms exponents
#print axioms cost_log
#print axioms final_cost
#print axioms potential_drop
#print axioms budgets
#print axioms invert

end BalancedReturn

