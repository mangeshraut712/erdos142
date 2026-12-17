import TableProof
import LowWindow
import StrongStart
import Final
namespace Signed.Flow
open AllLengths RimInput MeasureTheory Set Step Filter Major
noncomputable section
set_option maxHeartbeats 1800000

/-- A single inequality involving only fixed real functions and the stored data. -/
def LowComparison : Prop :=
  ∀ i k : ℕ, i < 200 → k < 1000 → ∀ s ∈ Icc (0:ℝ) 1, ∀ t ∈ Icc (0:ℝ) 1,
    let v := (i+s)/100 - 1
    let w := (k+t)/1000
    (-1 < v) → v < 1 → 0 < w → w < 1 →
    mu * 10^9 * Major.blend tab i k s t ≤ lowReturn v w

variable {C : Chart} {n : ℕ}

theorem pInput (h : Earlier C n) {a : ℝ} (ha : -1 < a ∧ a < 1) :
    SectionLower C n Scalar.Gval a :=
  fun _ hw => negativeSection h.start (fromEarlier h.ordinary h.free₀ h.free₁)
    h.preceding Fast.tableLower ha hw

theorem extendedCredit (C : Chart) (n : ℕ) (hn : 4 ≤ n) (hu : n ≤ 47)
    {v : ℝ} (hv : -1 < v ∧ v < 1) (z s : ℕ) (hz : cut v 0 = micro z) :
    unit (n+5) * (Scalar.negative z s:ℝ) ≤ ∫ w in -micro s..0, PSlice C n v w :=
  Fast.signedCredit ⟨hn,strongStart C n (by omega),strongStart C (n+3) (by omega),
    massStart C n (by omega) (by omega),massStart C (n+1) (by omega) (by omega)⟩ hv z s hz

theorem advanceLow (q : LowComparison) (h : Earlier C n) (px : LowX C (n+4))
    (p : volumeOK C (n+4)) : LowX C (n+5) := by
  intro i k hi hk s hs t ht v w vl vr wl wr
  have b := q i k hi hk s hs t ht vl vr wl wr
  have e := lowRecurrence ⟨vl,vr⟩ ⟨wl,wr⟩ (pInput h ⟨by linarith,wr⟩) px p
  refine le_trans ?_ e
  have m : unit (n+5+1) = unit (n+5)*mu := by
    unfold unit
    rw [pow_succ mu (n+5),mul_assoc]
  rw [m,mul_assoc (unit (n+5)),mul_assoc (unit (n+5))]
  exact mul_le_mul_of_nonneg_left b (unitPos _).le

theorem lowThrough (q : LowComparison) (d : ℕ)
    (h : ∀ k, 1 ≤ k → k < d → volumeOK C k) : LowX C d := by
  induction d using Nat.strong_induction_on with
  | h d ih =>
    by_cases b : d ≤ 50
    · exact strongStart C d b
    obtain ⟨m,rfl⟩ : ∃ m, d=m+5 := ⟨d-5,by omega⟩
    have prev (k : ℕ) (hk : k < m+5) : LowX C k :=
      ih k hk fun i l r => h i l (by omega)
    exact advanceLow q ⟨by omega,prev m (by omega),prev (m+3) (by omega),
      h m (by omega) (by omega),h (m+1) (by omega) (by omega)⟩
      (prev (m+4) (by omega)) (h (m+4) (by omega) (by omega))

/-- This step remains open. The hypotheses refer only to smaller dimensions. -/
def TerminalStep : Prop :=
  ∀ j : ℕ, 76 ≤ j →
    (∀ k, 1 ≤ k → k ≤ j+1 → volumeOK concrete k) →
    (∀ k, k ≤ j+1 → LowX concrete k) →
    (∀ n, 4 ≤ n → n+4 ≤ j+1 → ∀ a : ℝ, -1 < a ∧ a < 1 →
      SectionLower concrete n Scalar.Gval a) →
    Nonempty (Assembly.SliceBounds j)

theorem allMass (q : LowComparison) (step : TerminalStep) (d : ℕ) (hd : 1 ≤ d) :
    volumeOK concrete d := by
  induction d using Nat.strong_induction_on with
  | h d ih =>
    by_cases b : d ≤ 77
    · exact massStart concrete d hd b
    obtain ⟨j,rfl⟩ : ∃ j, d=j+2 := ⟨d-2,by omega⟩
    have prev (k : ℕ) (hk : 1 ≤ k) (h : k ≤ j+1) := ih k (by omega) hk
    have low (k : ℕ) (hk : k ≤ j+1) : LowX concrete k :=
      lowThrough q k fun i l r => prev i l (by omega)
    obtain ⟨proof⟩ := step j (by omega) prev low (by
      intro n hn h a ha
      exact pInput ⟨hn,low n (by omega),low (n+3) (by omega),
        prev n (by omega) (by omega),prev (n+1) (by omega) (by omega)⟩ ha)
    exact Assembly.sufficient (by omega) proof

theorem conditionalRate (q : LowComparison) (step : TerminalStep) (m : ℕ) (hm : 2 ≤ m) :
    ∀ᶠ n : ℕ in atTop, ∃ A : Finset (Fin n → ZMod m), Good A ∧
      ((562123/1000000:ℝ) * m)^n ≤ A.card :=
  Signed.conditional (allMass q step blockDim (by decide)) m hm

#check extendedCredit
#print axioms extendedCredit
#check conditionalRate
#print axioms pInput
#print axioms lowThrough
#print axioms conditionalRate
end
end Signed.Flow
