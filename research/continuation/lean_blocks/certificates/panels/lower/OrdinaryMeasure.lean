import OrdinaryLift
namespace Signed.Lower
open AllLengths RimInput MeasureTheory Set Flow Step Major Filter
noncomputable section
set_option maxHeartbeats 2100000
set_option maxRecDepth 7000

theorem valueJoint : Measurable (Function.uncurry value) := by
  let i (z : ℝ × ℝ) := ⌊100*(z.1+1)⌋₊
  let j (z : ℝ × ℝ) := ⌊1000*z.2⌋₊
  have im : Measurable i := (show Measurable (fun z : ℝ × ℝ => 100*(z.1+1)) by fun_prop).nat_floor
  have jm : Measurable j := (show Measurable (fun z : ℝ × ℝ => 1000*z.2) by fun_prop).nat_floor
  have pair (f : ℕ → ℕ → ℝ) : Measurable (fun z => f (i z) (j z)) :=
    (measurable_of_countable (Function.uncurry f)).comp (im.prodMk jm)
  have p : Measurable (fun z => 100*(z.1+1)-(i z:ℝ)) := by fun_prop
  have q : Measurable (fun z => 1000*z.2-(j z:ℝ)) := by fun_prop
  have row (b : ℕ → ℕ) : Measurable (fun z =>
      Error.line (tab (b (i z)) (j z)) (tab (b (i z)) (j z+1)) (1000*z.2-j z)) :=
    ((measurable_const.sub q).mul (pair (fun a s => tab (b a) s))).add
      (q.mul (pair (fun a s => tab (b a) (s+1))))
  exact measurable_const.mul (((measurable_const.sub p).mul (row id)).add
    (p.mul (row (·+1))))

theorem modelJoint : Measurable (Function.uncurry model) := by
  have c : Continuous (cumulative Scalar.Gval) := (smallContinuous _).add tailContinuous
  have d : Continuous (fun z : ℝ × ℝ => negativeValue z.1 z.2) := by
    unfold negativeValue cut
    fun_prop
  exact Measurable.ite (measurable_snd measurableSet_Iio) d.measurable
    (Measurable.ite (measurable_snd measurableSet_Ioo) valueJoint
      (Measurable.ite (measurable_snd measurableSet_Ioi) measurable_const measurable_const))

theorem sunMeas (k : Bit) : Measurable (sun k) :=
  (modelJoint.comp measurable_snd).indicator isOpen_interior.measurableSet

theorem sunSize (k : Bit) (r a s : ℝ) : ‖sun k (r,a,s)‖ ≤ 2000000000 := by
  unfold sun
  by_cases h : (r,a,s) ∈ floorRegion k
  · obtain ⟨_,ha,l,_⟩ := floorFacts h
    rw [indicator_of_mem h,Real.norm_eq_abs]
    change |model a s| ≤ _
    unfold model
    rw [ite_eq_right l.not_gt]
    split
    · rename_i e
      rw [abs_of_nonneg (valueBounds ha e).1]
      exact (valueBounds ha e).2
    · split <;> norm_num [Profiles.freeFloor]
  · rw [indicator_of_notMem h,norm_zero]
    norm_num

theorem groundMeas (k : Bit) : Measurable (Function.uncurry (ground k)) := by
  have m : Measurable (fun z : (ℝ × ℝ) × ℝ => sun k (z.1.1,z.1.2,z.2)) :=
    (sunMeas k).comp (by fun_prop : Measurable (fun z : (ℝ × ℝ) × ℝ => (z.1.1,z.1.2,z.2)))
  have h : Measurable (sky k) := measurable_const.indicator isOpen_interior.measurableSet
  change Measurable (fun z : ℝ × ℝ => ground k z.1 z.2)
  simp only [ground,intervalIntegral.integral_of_le (by norm_num : (0:ℝ) ≤ 2)]
  exact (m.stronglyMeasurable.integral_prod_right' (ν:=volume.restrict (Ioc (0:ℝ) 2))).measurable.add h

theorem groundSize (k : Bit) (r a : ℝ) : ‖ground k r a‖ ≤ 10000000000 := by
  unfold ground
  refine (norm_add_le _ _).trans ?_
  have s : ‖sky k (r,a)‖ ≤ 6000000000 := by
    unfold sky
    by_cases h : (r,a) ∈ loft k <;> norm_num [h,Profiles.freeFloor,mu]
  have l := intervalIntegral.norm_integral_le_of_norm_le_const
    (a:=(0:ℝ)) (b:=2) (f:=fun x => sun k (r,a,x)) (fun x _ => sunSize k r a x)
  norm_num at l
  rw [Real.norm_eq_abs (∫ x in (0:ℝ)..2, sun k (r,a,x))]
  linarith only [l,s]

theorem bounded {g : ℝ → ℝ} {c : ℝ} (m : Measurable g) (b : ∀ t, ‖g t‖ ≤ c) (u : ℝ) :
    IntervalIntegrable g volume 0 u := by
  apply (intervalIntegrable_const (c:=c)).mono_fun m.aestronglyMeasurable
  exact Eventually.of_forall fun t => (b t).trans (le_abs_self c)

theorem sunInt (k : Bit) (r a : ℝ) :
    IntervalIntegrable (fun s => sun k (r,a,s)) volume 0 2 :=
  bounded ((sunMeas k).comp (measurable_const.prodMk (measurable_const.prodMk measurable_id)))
    (sunSize k r a) _

theorem groundInt (k : Bit) (r : ℝ) : IntervalIntegrable (ground k r) volume 0 2 :=
  bounded ((groundMeas k).comp (measurable_const.prodMk measurable_id)) (groundSize k r) _

theorem groundOutside (k : Bit) :
    IntervalIntegrable (fun r => ∫ a in (0:ℝ)..2, ground k r a) volume 0 1 := by
  apply bounded (c:=20000000000)
  · simp only [intervalIntegral.integral_of_le (by norm_num : (0:ℝ) ≤ 2)]
    exact ((groundMeas k).stronglyMeasurable.integral_prod_right
      (ν:=volume.restrict (Ioc (0:ℝ) 2))).measurable
  · intro r
    have l := intervalIntegral.norm_integral_le_of_norm_le_const
      (a:=(0:ℝ)) (b:=2) (f:=ground k r) (fun x _ => groundSize k r x)
    norm_num at l
    exact l

#print axioms sunInt
#print axioms groundInt
#print axioms groundOutside
end
end Signed.Lower
