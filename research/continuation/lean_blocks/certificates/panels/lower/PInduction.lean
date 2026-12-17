import PReturn
import OrdinaryComplete
namespace Signed.Lower
open AllLengths RimInput MeasureTheory Set Flow Step Filter
noncomputable section
set_option maxHeartbeats 1700000
set_option maxRecDepth 6500

variable {H : Shape} {n : ℕ}

theorem pStart (e : Envelope H) : HighPaid 72 H := by
  intro v a hv ha
  refine (mul_le_mul_of_nonneg_left (e.seed v a hv ha) (unitPos _).le).trans ?_
  have first : unit 77*2000000000 ≤ 11/25*amp 75 := by
    have w := zSeedLimit (n:=76) (by decide)
    have q : amp 76 = amp 75 * (33/100) := by unfold amp; rw [pow_succ _ 75,mul_assoc]
    rw [q,unitStep 77] at w
    unfold mu at w
    linarith only [w,unitPos 77]
  refine first.trans (le_trans ?_ (allP concrete 75 v a hv ha))
  unfold state
  split
  · linarith only [ampPos 75]
  · exact le_rfl

theorem pNext (ret : RetainedTo n) (e : Envelope H) (hn : 72 ≤ n) (p : priorMass n)
    (b : HighPaid n H) : HighPaid (n+1) H := by
  intro v a hv ha
  have hw : -1 < a-2 ∧ a-2 < 1 := by constructor <;> linarith [ha.1,ha.2]
  have bound : max (-1) (cut v (a-2)) ≤ 3 :=
    max_le (by norm_num) (by unfold cut; linarith [hv.1,ha.2])
  have c := (mul_le_mul_of_nonneg_left (e.closes v a hv ha) (unitPos (n+5)).le).trans
    (responseIntegral ret (by omega) p b hw bound)
  unfold PSlice
  rw [signedFrame]
  refine le_trans ?_ (high_volume concrete (n+4) .signed v a hv ha)
  change unit (n+5+1)*H v a ≤ (∫ t in max (-1) (cut v (a-2))..3, PSlice concrete n (a-2) t)/4
  rw [unitStep]
  linarith only [c]

theorem allHighPaid (ret : RetainedTo n) (e : Envelope H) (hn : 72 ≤ n) (p : priorMass n) :
    HighPaid n H := by
  induction n, hn using Nat.le_induction with
  | base => exact pStart e
  | succ n hn ih =>
    have q : priorMass n := fun j l u => p j l (by omega)
    have prev : RetainedTo n := fun j l => ret j (by omega)
    exact pNext prev e hn q (ih prev q)

theorem positiveFromEnvelope (ret : RetainedTo n) (e : Envelope H)
    (hn : 72 ≤ n) (p : priorMass n) : PositiveInput n := by
  intro v hv
  have vu : max 0 (V v) ≤ 3 := max_le (by norm_num) (by unfold V; linarith [hv.2])
  have q := responseIntegral ret (by omega) p (allHighPaid ret e hn p) hv vu
  have c := mul_le_mul_of_nonneg_left (e.terminal v hv) (unitPos (n+5)).le
  have neg : negativeInput n v =
      unit (n+5)*(1000/(3*mu)*(Step.area Scalar.Gval (cut v 0) -
      Step.area Scalar.Gval (cut v (min 0 (V v))))) := by
    unfold negativeInput factor
    rw [unitStep (n+4)]
    unfold mu
    ring
  rw [neg,unitStep (n+5)]
  linarith only [q,c]

theorem rateFromBounds (panel : PanelTarget) (cash : CellTarget) (ret : Retained)
    (e : Envelope H) (m : ℕ) (hm : 2 ≤ m) :
    ∀ᶠ d : ℕ in atTop, ∃ A : Finset (Fin d → ZMod m), Good A ∧
      ((562123/1000000:ℝ)*m)^d ≤ A.card :=
  rateFromStatic panel cash (fun _ hn p => positiveFromEnvelope (fun j _ => ret j) e (by omega) p) m hm

#print axioms allHighPaid
#print axioms positiveFromEnvelope
#check rateFromBounds
#print axioms rateFromBounds
end
end Signed.Lower
