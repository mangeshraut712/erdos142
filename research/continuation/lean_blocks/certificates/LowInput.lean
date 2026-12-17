import FirstCredits
namespace Signed.Flow
open Step AllLengths RimInput MeasureTheory Set Major
noncomputable section
set_option maxHeartbeats 1800000

def value (a t : ℝ) :=
  let i := ⌊100*(a+1)⌋₊
  let k := ⌊1000*t⌋₊
  10^9 * Major.blend tab i k (100*(a+1)-i) (1000*t-k)

def model (a t : ℝ) :=
  if t < 0 then 500 * cumulative Scalar.Gval (cut a t) / mu
  else if 0 < t ∧ t < 1 then value a t
  else if 1 < t then (Profiles.freeFloor:ℝ) else 0

def volumeOK (C : Chart) (n : ℕ) := scale * mu^n ≤ volume.real (massRegion C n)
variable {C : Chart} {n : ℕ} {a t : ℝ}

theorem lowPoint (h : LowX C n) (ha : -1 < a ∧ a < 1) (ht : 0 < t ∧ t < 1) :
    unit (n+1) * value a t ≤ amount n (tower C n).T a t := by
  let i := ⌊100*(a+1)⌋₊
  let k := ⌊1000*t⌋₊
  have il : (i:ℝ) ≤ 100*(a+1) := Nat.floor_le (by linarith [ha.1])
  have kl : (k:ℝ) ≤ 1000*t := Nat.floor_le (by linarith [ht.1])
  have hi : i < 200 := by exact_mod_cast (by linarith [ha.2] : (i:ℝ) < 200)
  have hk : k < 1000 := by exact_mod_cast (by linarith [ht.2] : (k:ℝ) < 1000)
  have ir : 100*(a+1) < (i:ℝ)+1 := Nat.lt_floor_add_one _
  have kr : 1000*t < (k:ℝ)+1 := Nat.lt_floor_add_one _
  have b := h i k hi hk (100*(a+1)-i) ⟨by linarith,by linarith⟩
    (1000*t-k) ⟨by linarith,by linarith⟩
  dsimp only at b
  rw [show ((i:ℝ)+(100*(a+1)-i))/100-1=a by ring,
    show ((k:ℝ)+(1000*t-k))/1000=t by ring,mul_assoc] at b
  exact b ha.1 ha.2 ht.1 ht.2

theorem freeBill (p : volumeOK C n) :
    unit (n+1) * (Profiles.freeFloor:ℝ) ≤ volume.real (massRegion C n) := by
  have e : (1/10^28:ℝ)*mu*(Profiles.freeFloor:ℝ) ≤ scale := by norm_num [mu,Profiles.freeFloor,scale]
  refine le_trans ?_ p
  unfold unit
  rw [pow_succ mu n]
  linarith only [mul_le_mul_of_nonneg_right e (show 0 ≤ mu^n by unfold mu; positivity)]

theorem lowFeed (sec : SectionLower C n Scalar.Gval a) (px : LowX C (n+4))
    (p : volumeOK C (n+4)) (ha : 0 < a ∧ a < 1) (t : ℝ) :
    unit (n+5) * model a t ≤ incoming C (n+4) .plain a t := by
  unfold model
  split
  · next neg =>
    refine le_trans ?_ ((sec t neg).trans (measureReal_mono ?_ (measure_ne_top _ _)))
    · have e : unit (n+5) = unit (n+4)*mu := by
        unfold unit
        rw [pow_succ mu (n+4),mul_assoc]
      rw [e]
      unfold factor
      have p0 : 0 < mu := by norm_num [mu]
      apply le_of_eq
      field_simp
      ring
    · exact fun _ h => Or.inl ⟨neg,h⟩
  · split
    · next h =>
      refine (lowPoint px ⟨by linarith [ha.1],ha.2⟩ h).trans
        (measureReal_mono ?_ (measure_ne_top _ _))
      exact fun _ m => Or.inr (Or.inl ⟨h,m⟩)
    · split
      · next gt =>
        refine (freeBill p).trans (measureReal_mono ?_ (measure_ne_top _ _))
        exact fun _ m => freeEntrance (by omega) gt m
      · rw [mul_zero]
        exact measureReal_nonneg

def bandValue (a l u : ℝ) := ∫ t in l..u, model a t

theorem integrateFeed (sec : SectionLower C n Scalar.Gval a) (px : LowX C (n+4))
    (p : volumeOK C (n+4)) (ha : 0 < a ∧ a < 1) {l u : ℝ} (lu : l ≤ u) :
    unit (n+5) * bandValue a l u ≤ ∫ t in l..u, incoming C (n+4) .plain a t := by
  have fi : IntervalIntegrable (incoming C (n+4) .plain a) volume l u :=
    slice_integrable (s := (fun z : ℝ × Torus (n+4) => (a,z)) ⁻¹' entrance C (n+4) .plain)
      ((measurable_const.prodMk measurable_id) (entrance_open C (n+4) .plain).measurableSet) _ _
  unfold bandValue
  by_cases fm : IntervalIntegrable (model a) volume l u
  · rw [← intervalIntegral.integral_const_mul]
    exact intervalIntegral.integral_mono_on_of_le_Ioo lu (fm.const_mul _) fi
      (fun t _ => lowFeed sec px p ha t)
  · rw [intervalIntegral.integral_undef fm,mul_zero]
    exact intervalIntegral.integral_nonneg lu fun _ _ => measureReal_nonneg

#print axioms integrateFeed
end
end Signed.Flow
