import ZComparison
namespace Signed.Flow
open Set MeasureTheory AllLengths Step RimInput Error
noncomputable section
set_option maxHeartbeats 2200000

variable {C : Chart} {n : ℕ} {a : ℝ}

theorem zFeed (hn : 0 < n) (px : LowX C n) (p : volumeOK C n)
    (ha : 0 < a ∧ a < 1) {t : ℝ} (ht : 0 < t) :
    unit (n+1) * model a t ≤ incoming C n .terminal a t := by
  simp only [model,ite_eq_right ht.not_gt]
  split
  · next h =>
    refine (lowPoint px ⟨by linarith [ha.1],ha.2⟩ h).trans
      (measureReal_mono ?_ (measure_ne_top _ _))
    exact fun _ m => Or.inr (Or.inl ⟨h,m⟩)
  · split
    · next gt =>
      refine (freeBill p).trans (measureReal_mono ?_ (measure_ne_top _ _))
      intro x m
      have eq : (tower C n).prev = (tower C (n-1)).F := by
        cases n with
        | zero => omega
        | succ k => rfl
      refine Or.inr (Or.inr ⟨gt,by decide,?_⟩)
      rw [eq]
      exact m
    · rw [mul_zero]
      exact measureReal_nonneg

theorem zRecurrence (hn : 0 < n) (px : LowX C n) (p : volumeOK C n)
    {v : ℝ} (hv : -1 < v ∧ v < 1) (ha : 0 < a ∧ a < 1) :
    unit (n+1) * zWin a (V a) ≤ amount (n+1) (tower C (n+1)).Z v a := by
  let l := max 0 (V a-1)
  have b : 0 ≤ l := le_max_left _ _
  have u : l ≤ V a := max_le (by unfold V; linarith [ha.1]) (by linarith)
  have fi : IntervalIntegrable (incoming C n .terminal a) volume l (V a) :=
    slice_integrable (s := (fun z : ℝ × Torus n => (a,z)) ⁻¹' entrance C n .terminal)
      ((measurable_const.prodMk measurable_id) (entrance_open C n .terminal).measurableSet) _ _
  have g := intervalIntegral.integral_mono_on_of_le_Ioo u
    ((modelInt ha l (V a)).const_mul (unit (n+1))) fi
    (fun t ht => zFeed hn px p ha (b.trans_lt ht.1))
  rw [intervalIntegral.integral_const_mul] at g
  have m := low_volume C n .terminal v a l (V a) hv ha
    ⟨by change V a < 2; unfold V; linarith [ha.2],Or.inl ⟨by decide,by decide⟩⟩
    (by linarith) (le_max_right _ _) le_rfl u
  have e : (tower C (n+1)).Z = layer (tower C n).input (n+2) .terminal := by
    rw [tower]
    simp only [advance,ite_eq_right (by omega : n+2 ≠ 2)]
  rw [e,zWin,← mul_div_assoc]
  exact (div_le_div_of_nonneg_right g (by norm_num : (0:ℝ) ≤ 2)).trans m

def LowZ (C : Chart) (j : ℕ) : Prop :=
  ∀ v : ℝ, -1 < v ∧ v < 1 → ∀ k : ℕ, k < 1000 → ∀ t ∈ Icc (0:ℝ) 1,
    0 < paramA k t → paramA k t < 1 →
    unit (j+1)*line (Scalar.Z k) (Scalar.Z (k+1)) t ≤
      amount j (tower C j).Z v (paramA k t)

theorem zLowStep (hn : 0 < n) (px : LowX C n) (p : volumeOK C n) : LowZ C (n+1) := by
  intro v hv k hk t ht l r
  have g := zRecurrence hn px p hv ⟨l,r⟩
  have e := zCompare hk ht
  have m : unit (n+1+1) = unit (n+1)*mu := by
    unfold unit
    rw [pow_succ mu (n+1),mul_assoc]
  rw [m,mul_assoc]
  exact le_trans (mul_le_mul_of_nonneg_left (by linarith only [e] :
    mu * line (Scalar.Z k) (Scalar.Z (k+1)) t ≤ zWin (paramA k t) (V (paramA k t)))
    (unitPos _).le) g

theorem zLowPropagation (C : Chart) (j : ℕ) (hj : 2 ≤ j)
    (p : ∀ k, 1 ≤ k → k < j → volumeOK C k) : LowZ C j := by
  obtain ⟨n,rfl⟩ : ∃ n, j = n+1 := ⟨j-1,by omega⟩
  exact zLowStep (by omega) (lowPropagation n (fun k l r => p k l (by omega)))
    (p n (by omega) (by omega))

theorem zInitial (C : Chart) (j : ℕ) (hl : 2 ≤ j) (hu : j ≤ 78) : LowZ C j :=
  zLowPropagation C j hl fun k l r => massStart C k l (by omega)

#check zLowPropagation
#print axioms zLowPropagation
#print axioms zInitial
end
end Signed.Flow
