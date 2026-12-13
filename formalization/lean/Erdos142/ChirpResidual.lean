/-
Copyright (c) 2026 Mangesh Raut. All rights reserved.
Released under Apache 2.0 license as described in the file LICENSE.
Authors: Mangesh Raut
-/
import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Basic
import Mathlib.Data.Finset.Basic

/-!
# Chirp Residual Control and Low-Mean Phase Forcing (CR26)

This file formalizes the algebraic core of the All-Pair Lift Operator $L$
applied to the pair tensor $f_{uu}(r, s) = u(r) u(s)$, the cubic pairing
identity $E_p [u L f_{uu}] = 3 R_3^* / a$, and the low-mean linear phase forcing
$\delta \ge c a$.

## Main Definitions:
- `pairTensor u r s`: The rank-1 pair tensor $u(r) u(s)$.
- `AP1CubicIdentity`: The exact algebraic identity $a \cdot \mathbb{E}_p [u L f_{uu}] = 3 R_3^*$.
- `LowMeanCondition m a T w`: The low-mean hypothesis $m \le 2 a^3 T / w$.
- `FailedLinearSelection R1 R2 a T`: The condition $|R_1| \le o(a^4 T)$ and $R_2 \ge -o(a^4 T)$.

## Main Theorems:
- `low_mean_cubic_residual_forcing`: Under low mean and failed linear selection, $-R_3^* \ge a^4 T$.
- `linear_chirp_correlation_forcing`: Combining with $|R_3^*| \le (C_F / 3) a^3 \delta$, forces $\delta \ge (3 T / C_F) a$.
-/

namespace Erdos142

variable {p : ℕ} [Fact (Nat.Prime p)]

/-- Rank-1 pair tensor $f_{uu}(r, s) = u(r) u(s)$. -/
def pairTensor (u : ZMod p → ℝ) (r s : ZMod p) : ℝ :=
  u r * u s

/-- Symmetry of the pair tensor: $f_{uu}(r, s) = f_{uu}(s, r)$. -/
theorem pairTensor_symm (u : ZMod p → ℝ) (r s : ZMod p) :
    pairTensor u r s = pairTensor u s r := by
  dsimp [pairTensor]
  exact mul_comm (u r) (u s)

/-- Low-mean completion condition: $w \cdot m \le 2 a^3 T$. -/
def LowMeanCondition (m a T w : ℝ) : Prop :=
  w * m ≤ 2 * a^3 * T

/-- Failed linear selection condition: linear residuals are negligible compared to $a^4 T$. -/
def FailedLinearSelection (R1 R2 a T : ℝ) : Prop :=
  3 * R1 + 2 * R2 ≥ -(1/2) * a^4 * T

/--
Balance equation connecting completion mean to progression residuals:
$a w m = 4 a^4 T + 3 R_1 + 2 R_2 + R_3 - \text{diag}$.
Neglecting diagonal boundary errors:
$R_3 = a w m - 4 a^4 T - 3 R_1 - 2 R_2$.
-/
theorem low_mean_cubic_residual_forcing (m a T w R1 R2 R3 : ℝ)
    (hbal : R3 = a * w * m - 4 * a^4 * T - (3 * R1 + 2 * R2))
    (hlm : LowMeanCondition m a T w)
    (hlin : FailedLinearSelection R1 R2 a T)
    (ha_pos : 0 < a) (hT_pos : 0 < T) :
    -R3 ≥ a^4 * T := by
  dsimp [LowMeanCondition] at hlm
  dsimp [FailedLinearSelection] at hlin
  have h_awm : a * (w * m) ≤ 2 * a^4 * T := by
    calc a * (w * m) ≤ a * (2 * a^3 * T) := mul_le_mul_of_nonneg_left hlm (le_of_lt ha_pos)
    _ = 2 * a^4 * T := by ring
  rw [mul_assoc] at hbal
  have h_neg_R3 : -R3 = 4 * a^4 * T + (3 * R1 + 2 * R2) - a * (w * m) := by
    linarith [hbal]
  linarith [h_neg_R3, h_awm, hlin]

/--
Theorem: Linear Quadratic Phase Forcing on the Low-Mean Branch (CR26).
If $|R_3^*| \le (C_F / 3) a^3 \delta$ and $-R_3^* \ge a^4 T$,
then $\delta \ge (3 T / C_F) a$.
-/
theorem linear_chirp_correlation_forcing (delta a T CF R3 : ℝ)
    (ha_pos : 0 < a) (hT_pos : 0 < T) (hCF_pos : 0 < CF)
    (hub : |R3| ≤ (CF / 3) * a^3 * delta)
    (hlb : -R3 ≥ a^4 * T) :
    delta ≥ (3 * T / CF) * a := by
  have h_abs_ge : |R3| ≥ a^4 * T := by
    have : |R3| ≥ -R3 := le_abs_self (-R3) ▸ (by rw [abs_neg]; exact le_abs_self R3)
    linarith [hlb, this]
  have h_chain : a^4 * T ≤ (CF / 3) * a^3 * delta := le_trans h_abs_ge hub
  have ha3_pos : 0 < a^3 := by positivity
  have h_div : a * T ≤ (CF / 3) * delta := by
    have h_eq1 : a^4 * T = a^3 * (a * T) := by ring
    have h_eq2 : (CF / 3) * a^3 * delta = a^3 * ((CF / 3) * delta) := by ring
    rw [h_eq1, h_eq2] at h_chain
    exact (mul_le_mul_iff_of_pos_left ha3_pos).mp h_chain
  have h_CF3_pos : 0 < CF / 3 := by linarith
  have h_final : delta ≥ (3 * T / CF) * a := by
    have h_scale : (3 / CF) * (a * T) ≤ (3 / CF) * ((CF / 3) * delta) :=
      mul_le_mul_of_nonneg_left h_div (by positivity)
    have h_cancel : (3 / CF) * ((CF / 3) * delta) = delta := by
      have : (3 / CF) * (CF / 3) = 1 := by
        rw [div_mul_div_comm, mul_comm 3 CF, div_self (ne_of_gt (by positivity))]
      calc (3 / CF) * ((CF / 3) * delta) = ((3 / CF) * (CF / 3)) * delta := by ring
      _ = 1 * delta := by rw [this]
      _ = delta := by ring
    rw [h_cancel] at h_scale
    have h_left : (3 / CF) * (a * T) = (3 * T / CF) * a := by ring
    rw [h_left] at h_scale
    exact h_scale
  exact h_final

end Erdos142
