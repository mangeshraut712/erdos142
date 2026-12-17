import SeedLift
namespace Signed.Step
open AllLengths RimInput MeasureTheory Set
noncomputable section
set_option maxHeartbeats 1500000

variable {C : Chart} {v a : ℝ}

theorem seedZero (C : Chart) (v a : ℝ) (ha : 0 < a ∧ a < 1) :
    seedBound 0 ≤ amount 0 (tower C 0).T v a := by
  let U : Set (Domain 0) := {z | (0 < z.2.1 ∧ z.2.1 < 1) ∧ z.2.2 ∈ seedRect 0}
  have op : IsOpen U := ((isOpen_lt continuous_const continuous_snd.fst).inter
    (isOpen_lt continuous_snd.fst continuous_const)).inter
    ((seedRectOpen 0).preimage continuous_snd.snd)
  have sub : U ⊆ openFamily 0 (tower C 0).T := by
    refine interior_maximal ?_ op
    rintro ⟨w,b,x⟩ ⟨⟨l,r⟩,p⟩
    change 0 < b at l
    change b < 1 at r
    exact ⟨⟨l.le,by change b < 2; linarith⟩,seedIn 0 p⟩
  exact (seedMeasure 0).trans (measureReal_mono (fun _ p => sub ⟨ha,p⟩) (measure_ne_top _ _))

theorem seedFirst (C : Chart) (h : admissible v a) :
    seedBound 1 ≤ amount 1 (tower C 1).T v a := by
  let l := a/2
  have al := h.2.1
  have ar := h.2.2
  change seedBound (0+1) ≤ amount 1 (layer (tower C 0).input 2 .first) v a
  apply seedIntegral (slice_open _ _ _ _) l
  intro i il ir t ht
  have tl : a/2 < t := ht.1
  have tu : t < a/2+2/5 := ht.2
  have c : 0 < t ∧ t < 1 := ⟨by linarith,by linarith⟩
  refine (seedZero C a t c).trans (measureReal_mono ?_ (measure_ne_top _ _))
  intro x p
  refine lift_open i ⟨il,ir⟩ ⟨h.1,h.2,?_,by linarith,?_,
    Or.inr (Or.inl ⟨c,p⟩)⟩
  · exact ⟨by change 1/2+a < 2; linarith,Or.inl ⟨by decide,by decide⟩⟩
  · change 1/2+a-1 < t ∧ t < 1/2+a
    constructor <;> linarith

theorem seedLow (C : Chart) (n : ℕ) (h : admissible v a) :
    seedBound n ≤ amount n (tower C n).T v a := by
  induction n generalizing a v with
  | zero => exact seedZero _ _ _ h.2
  | succ n ih =>
    rcases Nat.eq_zero_or_pos n with rfl|hn
    · exact seedFirst C h
    · apply seedAdvance hn h
      exact fun r rl ru => ih ⟨⟨by linarith [h.2.1],h.2.2⟩,rl,ru⟩

theorem seedEnough (n : ℕ) (hn : n ≤ 41) :
    unit (n+1)*10^9*2 ≤ seedBound n := by
  have b : 1 ≤ 5*mu := by norm_num [mu]
  have c : (1/10^28:ℝ)*mu*10^9*2*(5*mu)^41 ≤ 1/2 := by norm_num [mu]
  have p := (mul_le_mul_of_nonneg_left (pow_le_pow_right₀ b hn)
    (show 0 ≤ (1/10^28:ℝ)*mu*10^9*2 by unfold mu; positivity)).trans c
  rw [mul_pow] at p
  apply le_of_mul_le_mul_right _ (show 0 < (5:ℝ)^n by positivity)
  unfold seedBound unit
  rw [pow_succ mu n,mul_assoc (1/2:ℝ),← mul_pow,show (1/5:ℝ)*5=1 by norm_num,one_pow]
  linarith only [p]

#print axioms seedLow
#print axioms seedEnough
end
end Signed.Step
