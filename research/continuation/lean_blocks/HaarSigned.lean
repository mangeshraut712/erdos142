import SignedOpen
namespace Signed
open Set MeasureTheory AllLengths Filter RimInput
noncomputable section
set_option maxHeartbeats 2000000

def active (C : Chart) (n : ℕ) (a : ℝ) (i : ℤ) : Set (ℝ × Torus n) :=
  {z | (a,z) ∈ entrance C n .signed ∨ (1 < z.1 ∧ z ∈ shifted C n i)}

def signedIn (C : Chart) (n : ℕ) (a : ℝ) (i : ℤ) (t : ℝ) :=
  volume.real (Prod.mk t ⁻¹' active C n a i)

theorem signedIn_free (C : Chart) (n : ℕ) (a : ℝ) (i : ℤ) (t : ℝ) (h : 1 < t) :
    signedIn C n a i t = volume.real (freeSet C n i t) := by
  have e : Prod.mk t ⁻¹' active C n a i = {x : Torus n | (t,x) ∈ shifted C n i} := by
    ext x
    simp [active,entrance,h,h.not_gt,show ¬t < 0 by linarith]
  unfold signedIn
  rw [e,preserve]

theorem signedIn_low (C : Chart) (n : ℕ) (a : ℝ) (i : ℤ) (t : ℝ) (h : t ≤ 1) :
    signedIn C n a i t = incoming C n .signed a t := by
  simp [signedIn,incoming,active,Set.preimage,h.not_gt]

def lowStart (v a : ℝ) := if cut v a < 1886/1000 then max (-41/100) (cut v a-1) else 0
def signedStart (i : ℤ) (v a : ℝ) :=
  if cut v a < 1886/1000 then max (-41/100) (cut v a-1) else bottom i v a
def stopAt (v a : ℝ) := min (cut v a) (1886/1000)
def takeIn (C : Chart) (n : ℕ) (v a : ℝ) (i : ℤ) :=
  ∫ t in signedStart i v a..stopAt v a, signedIn C n a i t

theorem signed_volume (C : Chart) (n : ℕ) (v a : ℝ)
    (hn : 2 ≤ n) (hv : -1 < v ∧ v < 1) (ha : 0 < a ∧ a < 1)
    (hnc : cut v a ≠ 1886/1000) :
    (takeIn C n v a 0 + takeIn C n v a 1)/4 ≤
      amount (n+1) (layer (tower C n).input (n+2) .signed) v a := by
  let s := atSlice (n+1) (layer (tower C n).input (n+2) .signed) v a
  let w := lowStart v a
  have h : MeasurableSet s := (slice_open _ _ _ _).measurableSet
  have comp (i : ℤ) (hi : 0 ≤ i ∧ i ≤ 1) :
      takeIn C n v a i ≤ ∫ t in (w+2*i)..(w+2+2*i), volume.real (fiber s (ang t)) := by
    let l := signedStart i v a
    let u := stopAt v a
    have ub : cut v a < 211/100 := by unfold cut; linarith [hv.1,ha.2]
    have lb : 41/100 < cut v a := by unfold cut; linarith [hv.2,ha.1]
    have bd : w ≤ l ∧ l ≤ u ∧ u ≤ w+2 := by
      unfold w l u lowStart signedStart stopAt
      by_cases small : cut v a < 1886/1000
      · rw [ite_eq_left small,ite_eq_left small,min_eq_left small.le]
        exact ⟨le_rfl,max_le (by linarith) (by linarith),by linarith [le_max_right (-41/100) (cut v a-1)]⟩
      · rw [ite_eq_right small,ite_eq_right small,min_eq_right (le_of_not_gt small)]
        unfold bottom trim
        split <;> refine ⟨?_,?_,?_⟩ <;> linarith
    have op : IsOpen (active C n a i) :=
      ((entrance_open C n .signed).preimage
        (show Continuous (fun z : ℝ × Torus n => (a,z)) by fun_prop)).union
      ((isOpen_lt continuous_const continuous_fst).inter (shifted_open C n i))
    have int : IntervalIntegrable (signedIn C n a i) volume l u :=
      slice_integrable op.measurableSet l u
    let g (t : ℝ) := volume.real (fiber s (ang t))
    have gi : IntervalIntegrable (fun t => g (t+2*i)) volume l u := by
      simpa only [add_sub_cancel_right] using
        (fiber_int h (l+2*i) (u+2*i)).comp_add_right (2*i)
    have b : ∀ t ∈ Ioo l u, signedIn C n a i t ≤ g (t+2*i) := by
      intro t ht
      have path : through i v a t ∧ -41/100 < t := by
        unfold l u signedStart stopAt at ht
        by_cases sm : cut v a < 1886/1000
        · rw [ite_eq_left sm,min_eq_left sm.le] at ht
          have p := max_lt_iff.mp ht.1
          exact ⟨Or.inl ⟨sm,p.2,ht.2⟩,p.1⟩
        · rw [ite_eq_right sm,min_eq_right (le_of_not_gt sm)] at ht
          have e := lt_of_le_of_ne (le_of_not_gt sm) (Ne.symm hnc)
          have t0 := ht.1
          unfold bottom trim at t0
          exact ⟨Or.inr ⟨e,ht.1,ht.2⟩,by split at t0 <;> linarith⟩
      apply measureReal_mono _ (measure_ne_top _ _)
      rintro x (e|⟨z,p⟩)
      · rcases path.1 with ⟨hc,cl,cu⟩|⟨hc,cl,cu⟩
        · exact lift_open i hi ⟨hv,ha,⟨by change cut v a < 2; linarith,Or.inr hc⟩,path.2,⟨cl,cu⟩,e⟩
        · exact offset_open hn (Or.inr rfl) hi ⟨hv,ha,hc,⟨cl,cu⟩,e⟩
      · exact free_lift hn hi ⟨hv,ha,z,path.1,p⟩
    have c := intervalIntegral.integral_mono_on_of_le_Ioo bd.2.1 int gi b
    rw [intervalIntegral.integral_comp_add_right g] at c
    exact c.trans (intervalIntegral.integral_mono_interval
      (add_le_add_left bd.1 _) (add_le_add_left bd.2.1 _) (add_le_add_left bd.2.2 _)
      (Eventually.of_forall fun _ => measureReal_nonneg) (fiber_int h _ _))
  have p := add_le_add (comp 0 ⟨le_rfl,by norm_num⟩) (comp 1 ⟨by norm_num,le_rfl⟩)
  norm_num at p
  rw [intervalIntegral.integral_add_adjacent_intervals (fiber_int h w (w+2))
    (fiber_int h (w+2) (w+2+2)),show w+2+2=w+4 by ring] at p
  change _ ≤ volume.real s
  rw [real_slice s h w]
  exact div_le_div_of_nonneg_right p (by norm_num)
#print axioms signed_volume
end
end Signed
