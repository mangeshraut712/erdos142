import SignedColumn
namespace Signed.Lower
open AllLengths RimInput MeasureTheory Set Flow Step Filter
noncomputable section
set_option maxHeartbeats 2100000

def projected (f : ℝ → ℝ → ℝ) := ∫ r in (0:ℝ)..1, ∫ a in (0:ℝ)..2, f r a

structure Fits (n : ℕ) (k : Bit) (f : ℝ → ℝ → ℝ) : Prop where
  inside : ∀ r ∈ Ioo (0:ℝ) 1, r ≠ 1/2 → IntervalIntegrable (f r) volume 0 2
  outside : IntervalIntegrable (fun r => ∫ a in (0:ℝ)..2, f r a) volume 0 1
  lower : ∀ r ∈ Ioo (0:ℝ) 1, r ≠ 1/2 → ∀ a ∈ Ioo (0:ℝ) 1,
    unit (n+5)*f r a ≤ ∫ s in (0:ℝ)..2, depth (n+4) k r a s
  upper : ∀ r ∈ Ioo (0:ℝ) 1, r ≠ 1/2 → ∀ a ∈ Ioo (1:ℝ) 2,
    unit (n+5)*f r a ≤ 4*volume.real (middle (n+5) k r a)

variable {n : ℕ} {k : Bit} {f : ℝ → ℝ → ℝ}

theorem outerMeas (j : ℕ) (k : Bit) (r : ℝ) : MeasurableSet (outer j k r) :=
  sliceMeas isOpen_interior.measurableSet _

theorem oneRow (hk : k ∈ Assembly.bits) (hn : 4 ≤ n) (p : priorMass n)
    (h : Fits n k f) (r : ℝ) (hr : r ∈ Ioo (0:ℝ) 1) (nr : r ≠ 1/2) :
    unit (n+5)*((∫ a in (0:ℝ)..2, negPlane r a)+(∫ a in (0:ℝ)..2, f r a)) ≤
      16*volume.real (outer (n+5) k r) := by
  have mi : IntervalIntegrable (fun a => volume.real (middle (n+5) k r a)) volume 0 2 :=
    shiftInt (outerMeas _ _ _) _ _ _
  have t := exceptOne (by norm_num : (0:ℝ) ≤ 2)
    (((negInt r).add (h.inside r hr nr)).const_mul (unit (n+5))) (mi.const_mul 4) 1 (by
      intro a ha na
      change unit (n+5)*(negPlane r a + f r a) ≤ _
      rw [mul_add]
      rcases lt_or_gt_of_ne na with l|l
      · exact (add_le_add le_rfl (h.lower r hr nr a ⟨ha.1,l⟩)).trans (columnSplit hk hn p _ _)
      · have z : (r,a) ∉ negDomain := fun g =>
          l.not_ge ((show a < endA from g.1.2).le.trans (by norm_num [endA]))
        rw [negPlane,indicator_of_notMem z,mul_zero,zero_add]
        exact h.upper r hr nr a ⟨l,ha.2⟩)
  rw [intervalIntegral.integral_const_mul,intervalIntegral.integral_const_mul,
    intervalIntegral.integral_add (negInt r) (h.inside r hr nr)] at t
  have e : (∫ a in (0:ℝ)..2, volume.real (middle (n+5) k r a)) ≤ 4*volume.real (outer (n+5) k r) :=
    shiftMass (outerMeas _ _ _) _ (by norm_num) (by norm_num)
  linarith only [t,e]

theorem onePiece (hk : k ∈ Assembly.bits) (hn : 4 ≤ n) (p : priorMass n)
    (h : Fits n k f) :
    (Scalar.signedLow:ℝ) + projected f/(64*mu) ≤
      volume.real (Assembly.lower (n+5) k) / unit (n+6) := by
  have oi : IntervalIntegrable (fun r => volume.real (outer (n+5) k r)) volume 0 1 :=
    shiftInt isOpen_interior.measurableSet _ _ _
  have t := exceptOne zero_le_one ((negOutsideInt.add h.outside).const_mul (unit (n+5)))
    (oi.const_mul 16) (1/2) (oneRow hk hn p h)
  rw [intervalIntegral.integral_const_mul,intervalIntegral.integral_const_mul,
    intervalIntegral.integral_add negOutsideInt h.outside] at t
  have e : (∫ r in (0:ℝ)..1, volume.real (outer (n+5) k r)) ≤ 4*volume.real (Assembly.lower (n+5) k) :=
    shiftMass isOpen_interior.measurableSet _ zero_le_one (by norm_num)
  have w : unit (n+6) = unit (n+5)*mu := by unfold unit; rw [pow_succ mu (n+5),mul_assoc]
  rw [le_div_iff₀ (unitPos _),w]
  have m : 0 < mu := by norm_num [mu]
  have alg (x y z : ℝ) : (x+y/(64*mu))*(z*mu) = z*(x*mu*64+y)/64 := by field_simp
  rw [alg]
  unfold projected
  linarith only [e,t,mul_le_mul_of_nonneg_left negTotal (unitPos (n+5)).le]

theorem seven (hn : 4 ≤ n) (p : priorMass n) {g : Bit → ℝ → ℝ → ℝ}
    (h : ∀ k ∈ Assembly.bits, Fits n k (g k)) :
    7*(Scalar.signedLow:ℝ)+(∑ k ∈ Assembly.bits, projected (g k))/(64*mu) ≤
      Assembly.lowMass (n+5) := by
  have q := Finset.sum_le_sum (s:=Assembly.bits)
    (fun k hk => onePiece hk hn p (h k hk))
  rw [Finset.sum_add_distrib,Finset.sum_const,Assembly.count,nsmul_eq_mul,← Finset.sum_div,
    ← Finset.sum_div] at q
  simp only [Nat.cast_ofNat] at q
  exact q

theorem blank (n : ℕ) (k : Bit) : Fits n k (fun _ _ => 0) := by
  refine ⟨fun _ _ _ => intervalIntegrable_const,?_,?_,?_⟩
  · simp only [intervalIntegral.integral_zero]
    exact intervalIntegrable_const
  · intro r _ _ a _
    rw [mul_zero]
    exact intervalIntegral.integral_nonneg (by norm_num) (fun _ _ => measureReal_nonneg)
  · intro r _ _ a _
    rw [mul_zero]
    exact mul_nonneg (by norm_num) measureReal_nonneg

theorem signedSeven (hn : 4 ≤ n) (p : priorMass n) :
    616315 ≤ Assembly.lowMass (n+5) := by
  have h := seven hn p (g:=fun _ _ _ => 0) (fun _ _ => blank _ _)
  norm_num [projected,Scalar.lowTotal] at h
  exact h

#print axioms onePiece
#print axioms seven
#print axioms signedSeven
end
end Signed.Lower
