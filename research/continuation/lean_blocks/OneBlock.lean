import Route
namespace Signed
open MeasureTheory AllLengths Filter
noncomputable section
set_option maxHeartbeats 1000000
local instance circleProb : IsProbabilityMeasure (volume : Measure UnitAddCircle) :=
  ⟨UnitAddCircle.measure_univ⟩

def blockDim : ℕ := 562123000*64

theorem stepPower (n : ℕ) : 1+(n:ℝ)/562123000 ≤ (mu/rate)^n := by
  have e : mu/rate = 1 + (1:ℝ)/562123000 := by norm_num [mu,rate]
  induction n with
  | zero => norm_num
  | succ n ih =>
    rw [pow_succ,Nat.cast_succ]
    refine le_trans ?_ (mul_le_mul_of_nonneg_right ih (by rw [e]; norm_num))
    rw [e]
    linarith only [Nat.cast_nonneg (α := ℝ) n]

theorem dominates {n : ℕ} (h : 2 ≤ (mu/rate)^n) :
    rate^(n*64) < scale*mu^(n*64) := by
  have hr : 0 < rate := by norm_num [rate]
  have c : 1 < scale*2^64 := by norm_num [scale]
  have p := c.trans_le (mul_le_mul_of_nonneg_left
    (pow_le_pow_left₀ (by norm_num) h 64) (by norm_num [scale]))
  rw [← pow_mul,div_pow,← mul_div_assoc,lt_div_iff₀ (pow_pos hr _),one_mul] at p
  exact p

theorem blockPower : rate^blockDim < scale*mu^blockDim := by
  apply dominates (n := 562123000)
  exact le_trans (by norm_num) (stepPower 562123000)

theorem one_block (mass : scale*mu^blockDim ≤ volume.real (massRegion concrete blockDim))
    (m : ℕ) (hm : 2 ≤ m) :
    ∀ᶠ n : ℕ in atTop, ∃ A : Finset (Fin n → ZMod m), Good A ∧ (rate*m)^n ≤ A.card := by
  have : NeZero m := ⟨by omega⟩
  have sc : Scorable (massRegion concrete blockDim) :=
    fun P h => score concrete _ P fun x hx => interior_subset (h x hx)
  have hr : 1 ≤ rate*m := by
    unfold rate
    have g : (2:ℝ) ≤ m := by exact_mod_cast hm
    linarith
  exact fromTorus volume _ isOpen_interior.measurableSet sc
    (by decide : 0 < blockDim) rate hr (blockPower.trans_le mass)

#print axioms one_block
end
end Signed
