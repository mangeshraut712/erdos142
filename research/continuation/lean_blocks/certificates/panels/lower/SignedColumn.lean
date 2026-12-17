import Geometry
import SignedRows
namespace Signed.Lower
open AllLengths RimInput MeasureTheory Set Flow Step Filter
noncomputable section
set_option maxHeartbeats 2200000
set_option maxRecDepth 8000

def negDomain : Set (ℝ × ℝ) := {z | z.2 ∈ Ioo 0 endA ∧ z.1 ∈ Ioo 0 (widthR z.2)}
def negPlane (r a : ℝ) := negDomain.indicator (fun z => negZ z.2) (r,a)
theorem negMeas : MeasurableSet negDomain :=
  (measurable_snd measurableSet_Ioo).inter ((isOpen_lt continuous_const continuous_fst).inter
    (isOpen_lt continuous_fst
      (show Continuous (fun z : ℝ × ℝ => widthR z.2) by unfold widthR; fun_prop))).measurableSet

theorem negBox :
    IntegrableOn (Function.uncurry negPlane) (uIoc (0:ℝ) 1 ×ˢ uIoc (0:ℝ) 2) := by
  rw [uIoc_of_le zero_le_one,uIoc_of_le (by norm_num : (0:ℝ) ≤ 2)]
  have i : IntegrableOn (fun z : ℝ × ℝ => negZ z.2) (Icc (0:ℝ) 1 ×ˢ Icc (0:ℝ) 2) :=
    (negCont.comp continuous_snd).continuousOn.integrableOn_compact (isCompact_Icc.prod isCompact_Icc)
  exact (i.mono_set (prod_mono Ioc_subset_Icc_self Ioc_subset_Icc_self)).indicator negMeas

theorem negInt (r : ℝ) : IntervalIntegrable (negPlane r) volume 0 2 := by
  rw [intervalIntegrable_iff_integrableOn_Ioc_of_le (by norm_num : (0:ℝ) ≤ 2)]
  have e : negPlane r = (Prod.mk r ⁻¹' negDomain).indicator negZ := by
    funext a
    by_cases h : (r,a) ∈ negDomain
    · rw [negPlane,indicator_of_mem h,indicator_of_mem (show a ∈ Prod.mk r ⁻¹' negDomain from h)]
    · rw [negPlane,indicator_of_notMem h,indicator_of_notMem (show a ∉ Prod.mk r ⁻¹' negDomain from h)]
  rw [e]
  exact (negCont.intervalIntegrable _ _).1.indicator ((measurable_const.prodMk measurable_id) negMeas)

theorem negOutsideInt : IntervalIntegrable (fun r => ∫ a in (0:ℝ)..2, negPlane r a) volume 0 1 := by
  have h := negBox
  have u : (0:ℝ) ≤ 2 := by norm_num
  simp only [intervalIntegral.integral_of_le u,intervalIntegrable_iff_integrableOn_Ioc_of_le zero_le_one]
  change Integrable (Function.uncurry negPlane)
    (((volume : Measure ℝ).prod volume).restrict (uIoc (0:ℝ) 1 ×ˢ uIoc (0:ℝ) 2)) at h
  rw [uIoc_of_le zero_le_one,uIoc_of_le u,← Measure.prod_restrict] at h
  exact h.integral_prod_left

theorem negHorizontal (a : ℝ) :
    (∫ r in (0:ℝ)..1, negPlane r a) = (Ioo 0 endA).indicator negRow a := by
  by_cases h : a ∈ Ioo 0 endA
  · have l : 0 ≤ widthR a := le_min (by norm_num) (by linarith [h.1])
    have u : widthR a ≤ 1 := (min_le_left _ _).trans (by norm_num)
    have e : (fun r => negPlane r a) = (Ioo (0:ℝ) (widthR a)).indicator (fun _ => negZ a) := by
      funext r
      simp only [negPlane,indicator,negDomain,mem_ofPred_eq,h,true_and]
    have sub : Ioo (0:ℝ) (widthR a) ⊆ Ioc (0:ℝ) 1 := fun _ p => ⟨p.1,p.2.le.trans u⟩
    rw [e,intervalIntegral.integral_of_le zero_le_one,setIntegral_indicator measurableSet_Ioo,
      inter_eq_self_of_subset_right sub,← integral_Ioc_eq_integral_Ioo,← intervalIntegral.integral_of_le l,
      intervalIntegral.integral_const,smul_eq_mul,sub_zero,indicator_of_mem h]
    rfl
  · have e : (fun r => negPlane r a) = fun _ => 0 := by
      funext r
      exact indicator_of_notMem (fun g => h g.1) _
    rw [e,indicator_of_notMem h]
    simp

theorem negTotal : (Scalar.signedLow:ℝ)*mu*64 ≤ ∫ r in (0:ℝ)..1, ∫ a in (0:ℝ)..2, negPlane r a := by
  have sub : Ioo 0 endA ⊆ Ioc (0:ℝ) 2 := fun _ h => ⟨h.1,h.2.le.trans (by norm_num [endA])⟩
  rw [intervalIntegral_intervalIntegral_swap negBox]
  simp_rw [negHorizontal]
  rw [intervalIntegral.integral_of_le (by norm_num : (0:ℝ) ≤ 2),setIntegral_indicator measurableSet_Ioo,
    inter_eq_self_of_subset_right sub,← integral_Ioc_eq_integral_Ioo,
    ← intervalIntegral.integral_of_le (by norm_num [endA] : 0 ≤ endA)]
  exact signedAreaLower

theorem signedInside {r a s : ℝ} (h : (r,a) ∈ negDomain) (p : s ∈ Ioo (floorS a) 0) :
    (r,a,s) ∈ smallSet := by
  obtain ⟨⟨l,u⟩,b,d⟩ := h
  change 0 < a at l
  change a < endA at u
  change 0 < r at b
  change r < widthR a at d
  unfold endA at u
  obtain ⟨x,y⟩ := lt_min_iff.mp d
  obtain ⟨w,v⟩ := max_lt_iff.mp p.1
  exact ⟨b,x,l,by linarith,by change U r-1 < a; unfold U; linarith,
    w,v,by change s < V a; unfold V; linarith [p.2]⟩

variable {n : ℕ} {k : Bit} {r a : ℝ}

theorem depthInt (n : ℕ) (k : Bit) (r a l u : ℝ) : IntervalIntegrable (depth n k r a) volume l u :=
  shiftInt (midMeas _ _ _ _) _ _ _

theorem columnPay (hk : k ∈ Assembly.bits) (hn : 4 ≤ n) (m : priorMass n)
    (h : (r,a) ∈ negDomain) :
    unit (n+5)*negZ a ≤ ∫ s in floorS a..0, depth (n+4) k r a s := by
  have al : 0 < a := h.1.1
  have au : a < endA := h.1.2
  have h0 := (negLimit au.le).le
  have low (d : ℕ) (hd : d ≤ n+6) : LowX concrete d :=
    lowPropagation d (fun j l u => m j l (by omega))
  have sec : SectionLower concrete n Scalar.Gval a :=
    pInput ⟨hn,low n (by omega),low (n+3) (by omega),
      m n (by omega) (by omega),m (n+1) (by omega) (by omega)⟩
      ⟨by linarith,by unfold endA at au; linarith⟩
  have b := integrateSection sec h0 le_rfl
  have p := intervalIntegral.integral_mono_on_of_le_Ioo h0
    (show IntervalIntegrable (PSlice concrete n a) volume (floorS a) 0 from amount_int _ _ _ _ _)
    (depthInt (n+4) k r a _ _) (by
      intro s hs
      refine le_trans ?_ (entranceBound (by omega) hk (signedOpen hk (signedInside h hs) hs.2))
      exact measureReal_mono (fun _ t => Or.inl ⟨hs.2,t⟩) (measure_ne_top _ _))
  refine le_trans (le_of_eq ?_) (b.trans p)
  have e : unit (n+5) = unit (n+4)*mu := by unfold unit; rw [pow_succ mu (n+4),mul_assoc]
  rw [e]
  unfold factor negZ ar mu
  ring

theorem columnSplit (hk : k ∈ Assembly.bits) (hn : 4 ≤ n) (m : priorMass n) (r a : ℝ) :
    unit (n+5)*negPlane r a + (∫ s in (0:ℝ)..2, depth (n+4) k r a s) ≤
      4*volume.real (middle (n+5) k r a) := by
  by_cases h : (r,a) ∈ negDomain
  · rw [negPlane,indicator_of_mem h]
    have p := add_le_add (columnPay hk hn m h)
      (le_refl (∫ s in (0:ℝ)..2, depth (n+4) k r a s))
    rw [intervalIntegral.integral_add_adjacent_intervals (depthInt _ _ _ _ _ _) (depthInt _ _ _ _ _ _)] at p
    have l := negLimit (show a ≤ endA from h.1.2.le)
    have u : -218/1000 ≤ floorS a := le_max_left _ _
    exact p.trans (shiftMass (midMeas _ _ _ _) _ (by linarith) (by linarith))
  · rw [negPlane,indicator_of_notMem h,mul_zero,zero_add]
    exact shiftMass (midMeas _ _ _ _) _ (by norm_num) (by norm_num)

#print axioms negTotal
#print axioms columnPay
#print axioms columnSplit
end
end Signed.Lower
