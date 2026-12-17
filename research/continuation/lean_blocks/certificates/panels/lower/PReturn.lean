import PCharge
namespace Signed.Lower
open AllLengths RimInput MeasureTheory Set Flow Step
noncomputable section
set_option maxHeartbeats 1900000
set_option maxRecDepth 6500

abbrev Shape := ℝ → ℝ → ℝ
def response (H : Shape) (v a : ℝ) :=
  if a < 0 then model v a else if 0 < a ∧ a < 1 then value v a - cumulativeCost (stopAt v a)
  else if 1 < a then H v a else 0

def notch (v : ℝ) := (1376+100*v)/1500
def ZEnvelope (H : Shape) : Prop :=
  ∀ v : ℝ, -1 < v ∧ v < 1 →
    4*mu*zDensity (v+2) ≤
      1000/(3*mu)*(Step.area Scalar.Gval (cut v 0) -
        Step.area Scalar.Gval (cut v (min 0 (V v)))) +
      (∫ a in max 0 (V v)..3, response H v a)

structure Envelope (H : Shape) : Prop where
  seed : ∀ v a : ℝ, -1 < v ∧ v < 1 → 1 < a ∧ a < 3 → H v a ≤ 2000000000
  closes : ∀ v a : ℝ, -1 < v ∧ v < 1 → 1 < a ∧ a < 3 →
    4*mu*H v a ≤ ∫ t in max (-1) (cut v (a-2))..3, response H (a-2) t
  terminal : ZEnvelope H

def HighPaid (n : ℕ) (H : Shape) : Prop :=
  ∀ v a : ℝ, -1 < v ∧ v < 1 → 1 < a ∧ a < 3 →
    unit (n+5)*H v a ≤ PSlice concrete n v a

variable {n : ℕ} {v a : ℝ} {H : Shape}
theorem signedFrame (n : ℕ) :
    (tower concrete (n+4)).P = layer (tower concrete (n+3)).input (n+3+2) .signed := by
  rw [tower]
  simp only [Signed.advance,ite_eq_right (by omega : n+3+2 ≠ 2),ite_eq_right (by omega : n+3+2 ≠ 3)]

theorem unitStep (j : ℕ) : unit (j+1) = unit j*mu := by
  unfold unit
  rw [pow_succ mu j,mul_assoc]

theorem lowPaid (ret : RetainedTo n) (hn : 5 ≤ n) (p : priorMass n)
    (hv : -1 < v ∧ v < 1) (ha : 0 < a ∧ a < 1) (ne : a ≠ notch v) :
    unit (n+5)*lowP v a ≤ PSlice concrete n v a := by
  have ng : cut v a ≠ 1886/1000 := by
    intro h
    apply ne
    unfold cut at h
    unfold notch
    linarith
  unfold PSlice
  rw [signedFrame]
  refine le_trans ?_ (signed_volume _ _ _ _ (by omega) hv ha ng)
  have e : unit (n+5)*lowP v a = unit (n+4)*(paidBand 0 v a + paidBand 1 v a)/4 := by
    rw [unitStep (n+4)]
    unfold lowP mu
    ring
  rw [e,mul_add]
  exact div_le_div_of_nonneg_right (add_le_add
    (paidIntegral ret hn p hv ha (Or.inl rfl))
    (paidIntegral ret hn p hv ha (Or.inr rfl))) (by norm_num)

theorem responsePoint (ret : RetainedTo n) (hn : 5 ≤ n) (p : priorMass n)
    (b : HighPaid n H) (hv : -1 < v ∧ v < 1) (u : a < 3) (ne : a ≠ notch v) :
    unit (n+5)*response H v a ≤ PSlice concrete n v a := by
  unfold response
  split
  · rename_i l
    rw [model,ite_eq_left l,unitStep (n+4)]
    refine le_trans (le_of_eq ?_) (pInput (previous (m:=n) (by omega) (by omega) p) hv _ l)
    unfold factor mu
    ring
  · split
    · rename_i h
      have miss : cut v a ≠ 1886/1000 := by
        intro q
        apply ne
        unfold cut at q
        unfold notch
        linarith
      exact (mul_le_mul_of_nonneg_left (costLower hv h miss) (unitPos _).le).trans
        (lowPaid ret hn p hv h ne)
    · split
      · rename_i l
        exact b v a hv ⟨l,u⟩
      · rw [mul_zero]
        exact measureReal_nonneg

theorem responseIntegral (ret : RetainedTo n) (hn : 5 ≤ n) (p : priorMass n)
    (b : HighPaid n H) (hv : -1 < v ∧ v < 1) {l : ℝ} (hl : l ≤ 3) :
    unit (n+5)*(∫ a in l..3, response H v a) ≤ ∫ a in l..3, PSlice concrete n v a := by
  by_cases h : IntervalIntegrable (response H v) volume l 3
  · rw [← intervalIntegral.integral_const_mul]
    have fi : IntervalIntegrable (PSlice concrete n v) volume l 3 := amount_int _ _ _ _ _
    exact exceptOne hl (h.const_mul _) fi (notch v)
      (fun _ ha ne => responsePoint ret hn p b hv ha.2 ne)
  · rw [intervalIntegral.integral_undef h,mul_zero]
    exact intervalIntegral.integral_nonneg hl (fun _ _ => measureReal_nonneg)

#print axioms lowPaid
#print axioms responseIntegral
end
end Signed.Lower
