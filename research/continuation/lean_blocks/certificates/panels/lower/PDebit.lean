import StartLift
namespace Signed.Lower
open AllLengths RimInput MeasureTheory Set Flow Step
noncomputable section
set_option maxHeartbeats 1800000
set_option maxRecDepth 7000

def debitIndex (t : ℝ) := ⌊500*(t-1)⌋₊
def paidModel (i : ℤ) (a t : ℝ) :=
  if 1 < t ∧ i = 0 then (Profiles.freeFloor:ℝ) - mu*(4000*Scalar.Lval (debitIndex t))
  else model a t

def Retained : Prop :=
  ∀ n : ℕ, 76 ≤ n → priorMass n → ∀ i < 443, KeptEstimate concrete (n+1) i

def RetainedTo (N : ℕ) : Prop :=
  ∀ n : ℕ, n ≤ N → 76 ≤ n → priorMass n → ∀ i < 443, KeptEstimate concrete (n+1) i

variable {n : ℕ} {v a t : ℝ} {i : ℤ}

theorem paidIndex (l : 1 < t) (u : t < 1886/1000) :
    debitIndex t < 443 ∧ t < rightTime (debitIndex t) := by
  have h : (debitIndex t:ℝ) ≤ 500*(t-1) := Nat.floor_le (by linarith)
  have g : 500*(t-1) < (debitIndex t:ℝ)+1 := Nat.lt_floor_add_one _
  unfold rightTime
  exact ⟨by exact_mod_cast (by linarith : (debitIndex t:ℝ) < 443),by linarith⟩

theorem previous {m : ℕ} (h : 4 ≤ m) (u : m ≤ n+2) (p : priorMass n) : Earlier concrete m := by
  have l (k : ℕ) (hk : k ≤ n+6) : LowX concrete k :=
    lowPropagation _ (fun j q b => p j q (by omega))
  exact ⟨h,l _ (by omega),l _ (by omega),p _ (by omega) (by omega),p _ (by omega) (by omega)⟩

theorem shortFeed (hn : 5 ≤ n) (p : priorMass n) (ha : 0 < a ∧ a < 1)
    (le : t ≤ 1) (i : ℤ) : unit (n+4)*model a t ≤ signedIn concrete (n+3) a i t := by
  obtain ⟨m,rfl⟩ : ∃ m, n=m+1 := ⟨n-1,by omega⟩
  have e := previous (m:=m) (by omega) (by omega) p
  have w := lowFeed (pInput e (a:=a) ⟨by linarith [ha.1],ha.2⟩)
    (lowPropagation _ (fun j l u => p j l (by omega))) (p _ (by omega) (by omega)) ha t
  rw [signedIn_low _ _ _ _ _ le]
  refine le_trans w (measureReal_mono ?_ (measure_ne_top _ _))
  rintro x (h|h|h)
  · exact Or.inl h
  · exact Or.inr (Or.inl h)
  · exact (le.not_gt h.1).elim

theorem paidPoint (ret : RetainedTo n) (hn : 5 ≤ n) (p : priorMass n) (ha : 0 < a ∧ a < 1)
    (ht : t < 1886/1000) (hi : i = 0 ∨ i = 1) :
    unit (n+4)*paidModel i a t ≤ signedIn concrete (n+3) a i t := by
  by_cases l : 1 < t
  · rcases hi with rfl|rfl
    · obtain ⟨b,r⟩ := paidIndex l ht
      have k : KeptEstimate concrete (n+1) (debitIndex t) := by
        by_cases j : n+1 ≤ 76
        · exact keptInitial _ (by omega) j b
        · exact ret n le_rfl (by omega) p _ b
      have h := paidLift (by omega) b l r k a
      rw [paidModel,ite_eq_left ⟨l,rfl⟩,mul_sub,← mul_assoc]
      have e : unit (n+4)*mu = unit (n+5) := by unfold unit; rw [pow_succ mu (n+4),mul_assoc]
      rw [e]
      exact h
    · rw [signedIn_free _ _ _ _ _ l,uncut _ _ (by omega)]
      have e : paidModel 1 a t = Profiles.freeFloor := by
        simp [paidModel,model,l,show ¬t < 0 by linarith,l.not_gt]
      rw [e]
      exact freeBill (p _ (by omega) (by omega))
  · rw [paidModel,ite_eq_right (fun h => l h.1)]
    exact shortFeed hn p ha (le_of_not_gt l) i

def paidBand (i : ℤ) (v a : ℝ) :=
  ∫ t in signedStart i v a..stopAt v a, paidModel i a t

theorem paidIntegral (ret : RetainedTo n) (hn : 5 ≤ n) (p : priorMass n)
    (hv : -1 < v ∧ v < 1) (ha : 0 < a ∧ a < 1) (hi : i = 0 ∨ i = 1) :
    unit (n+4)*paidBand i v a ≤ takeIn concrete (n+3) v a i := by
  have op : IsOpen (active concrete (n+3) a i) :=
    ((entrance_open concrete (n+3) .signed).preimage
      (show Continuous (fun z : ℝ × Torus (n+3) => (a,z)) by fun_prop)).union
    ((isOpen_lt continuous_const continuous_fst).inter (shifted_open _ _ _))
  have fi : IntervalIntegrable (signedIn concrete (n+3) a i) volume
      (signedStart i v a) (stopAt v a) := slice_integrable op.measurableSet _ _
  have lu : signedStart i v a ≤ stopAt v a := by
    have b : 41/100 < cut v a := by unfold cut; linarith [hv.2,ha.1]
    have c : cut v a < 211/100 := by unfold cut; linarith [hv.1,ha.2]
    unfold signedStart stopAt
    split
    · rename_i h
      rw [min_eq_left h.le]
      exact max_le (by linarith) (by linarith)
    · rename_i h
      rw [min_eq_right (le_of_not_gt h)]
      unfold Signed.bottom trim
      split <;> linarith
  unfold paidBand takeIn
  by_cases m : IntervalIntegrable (paidModel i a) volume (signedStart i v a) (stopAt v a)
  · rw [← intervalIntegral.integral_const_mul]
    exact intervalIntegral.integral_mono_on_of_le_Ioo lu (m.const_mul _) fi
      (fun _ h => paidPoint ret hn p ha (h.2.trans_le (min_le_right _ _)) hi)
  · rw [intervalIntegral.integral_undef m,mul_zero]
    exact intervalIntegral.integral_nonneg lu (fun _ _ => measureReal_nonneg)

#print axioms paidPoint
#print axioms paidIntegral
end
end Signed.Lower
