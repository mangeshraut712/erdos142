import Survivors
import HighPanel
namespace Signed.Flow
open AllLengths RimInput MeasureTheory Set Filter
noncomputable section
set_option maxHeartbeats 2100000

def restrictedFeed (C : Chart) (j : ℕ) (t : ℝ) :=
  feed C j ∩ {z | z.1 < 1-rim t ∧ level t+3*z.1/2 < z.2.1}

theorem restrictedOpen (C : Chart) (j : ℕ) (t : ℝ) : IsOpen (restrictedFeed C j t) := by
  have c : Continuous (fun z : ℝ × ℝ × Torus j => level t + 3*z.1/2) := by fun_prop
  exact (feedOpen _ _).inter ((isOpen_lt continuous_fst continuous_const).inter
    (isOpen_lt c continuous_snd.fst))

theorem restrictedSub (C : Chart) (j : ℕ) (hj : 2 ≤ j) (t : ℝ) :
    pairIn j '' restrictedFeed C j t ⊆ kept C j t := by
  refine interior_maximal ?_ (pairOpen j _ (restrictedOpen C j t))
  rintro _ ⟨⟨b,v,x⟩,⟨h,edge,plane⟩,rfl⟩
  simp only [feed,mem_ofPred_eq] at h
  obtain ⟨hb,⟨u,g⟩,h⟩ := h
  have hx : pad x ∈ (tower C j).Z b v := by have h0 := interior_subset h; exact h0
  have he : (tower C j).Z = layer (tower C (j-1)).input (j+1) .terminal := by
    cases j with
    | zero => omega
    | succ n =>
      rw [tower]
      simp only [advance,ite_eq_right (by omega : n+2 ≠ 2),Nat.add_sub_cancel]
  have z := hx
  rw [he] at z
  obtain ⟨_,_,_,r,⟨l,_⟩|⟨_,s,p,e,hp,sl,sr,_⟩⟩ := z
  · linarith
  refine Or.inr ?_
  change pad (insert (j+1) (ang (b+2),insert j (ang v,x))) ∈ keptHigh C j t
  rw [pad_insert,pad_insert,add_comm b,e]
  rw [e] at hx
  change V (v-2) ≤ s at sl
  refine ⟨b,v,s,0,p,by simp [lpush],hb,⟨u.le,r⟩,by simpa [lpush] using hx,
    fun l => (g.not_gt l).elim,fun _ => ⟨rfl,?_,sr,sl⟩,edge,plane.le⟩
  change p ∈ (tower C (j-1)).P (v-2) s at hp
  obtain ⟨k,ek⟩ : ∃ k, j-1=k+1 := ⟨j-2,by omega⟩
  rw [ek,tower] at hp
  exact hp.2.2.1

theorem keptColumn (C : Chart) {n : ℕ} (hn : 2 ≤ n) {u : ℝ} (hu : u ≤ 1886/1000)
    {w : ℝ} (hw : w ∈ Ioo (1:ℝ) 2) :
    (13/10)*amp n/4 ≤ volume.real (fiber (kept C (n+1) u) (ang w)) := by
  have m : MeasurableSet (fiber (kept C (n+1) u) (ang w)) :=
    (insert (n+2)).measurable.comp (measurable_const.prodMk measurable_id)
      (show IsOpen (kept C (n+1) u) from isOpen_interior).measurableSet
  have p : (∫ _ in (6/5:ℝ)..5/2, amp n)/4 ≤ volume.real (fiber (kept C (n+1) u) (ang w)) := by
    apply sector m (by norm_num) (by norm_num) (by norm_num) intervalIntegrable_const
    intro v hv
    have hb : -1 < w-2 ∧ w-2 < 1 := ⟨by linarith [hw.1],by linarith [hw.2]⟩
    have h := allZ C n (w-2) v hb ⟨by linarith [hv.1],by linarith [hv.2]⟩
    rw [state,ite_eq_left hv.2.le] at h
    refine h.trans (measureReal_mono ?_ (measure_ne_top _ _))
    intro x hx
    have r : rim u ≤ 27/100 := by unfold rim shear; apply max_le <;> linarith
    have e : (w-2,v,x) ∈ restrictedFeed C (n+1) u := by
      refine ⟨⟨hb,⟨?_,?_⟩,hx⟩,?_,?_⟩
      · change U (w-2) < v
        unfold U
        linarith [hw.2,hv.1]
      · change 1 < v
        linarith [hv.1]
      · change w-2 < 1-rim u
        linarith [hw.2]
      · change level u+3*(w-2)/2 < v
        unfold level
        linarith [hw.2,hv.1]
    have t := restrictedSub C (n+1) (by omega) u (mem_image_of_mem _ e)
    change insert (n+2) (ang (w-2+2),insert (n+1) (ang v,x)) ∈ kept C (n+1) u at t
    rw [sub_add_cancel] at t
    exact t
  rw [intervalIntegral.integral_const,smul_eq_mul] at p
  linarith only [p]

theorem keptFloor (C : Chart) {n : ℕ} (hn : 2 ≤ n) {u : ℝ} (hu : u ≤ 1886/1000) :
    13/10*amp n/16 ≤ volume.real (kept C (n+1) u) := by
  have p := sector (show IsOpen (kept C (n+1) u) from isOpen_interior).measurableSet
    (by norm_num : (-1:ℝ) ≤ 1) (by norm_num : (1:ℝ) ≤ 2) (by norm_num)
    (intervalIntegrable_const (c:=13/10*amp n/4)) (fun _ h => keptColumn C hn hu h)
  rw [intervalIntegral.integral_const,smul_eq_mul] at p
  linarith only [p]

theorem keptLimit {n : ℕ} (hn : n ≤ 75) : scale*mu^(n+3) ≤ 13/10*amp n/16 := by
  have r : 1 ≤ mu*(100/33) := by norm_num [mu]
  have e : scale * mu^3 * (mu*(100/33))^75 ≤ (13/10:ℝ)*(1/20)/16 := by norm_num [mu,scale]
  have m := (mul_le_mul_of_nonneg_left (pow_le_pow_right₀ r hn)
    (by norm_num [scale,mu] : 0 ≤ scale*mu^3)).trans e
  rw [mul_pow] at m
  apply le_of_mul_le_mul_right _ (show (0:ℝ)<(100/33)^n by positivity)
  unfold amp
  have w : (33/100:ℝ)^n*(100/33)^n = 1 := by
    rw [← mul_pow,show (33/100:ℝ)*(100/33)=1 by norm_num,one_pow]
  rw [pow_add]
  linarith only [m,w]

theorem keptInitial (C : Chart) {j i : ℕ} (hj : 3 ≤ j) (hu : j ≤ 76)
    (hi : i < 443) : KeptEstimate C j i := by
  obtain ⟨n,rfl⟩ : ∃ n, j=n+1 := ⟨j-1,by omega⟩
  have e : rightTime i ≤ 1886/1000 := by
    have w : (i:ℝ)+1 ≤ 443 := by exact_mod_cast (show i+1 ≤ 443 by omega)
    unfold rightTime
    linarith
  have nn (x y : ℕ) : (0:ℝ) ≤ 1200000+180*(x:ℝ)+(y:ℝ)/16000000000 := by positivity
  have d : 0 ≤ stripLoss i := nn _ _
  exact (sub_le_self _ (mul_nonneg (unitPos _).le d)).trans
    ((keptLimit (n:=n) (by omega)).trans (keptFloor C (by omega) e))

theorem mass78 (C : Chart) : volumeOK C 78 := by
  have sub : freeSet C 78 0 0 ⊆ massRegion C 78 := by
    intro x hx
    have m : (0,x) ∈ limitSet C 78 0 := hx
    have k : limitSet C 78 0 ⊆ Prod.snd ⁻¹' massRegion C 78 := by
      unfold massRegion
      rw [isOpenMap_snd.preimage_interior_eq_interior_preimage continuous_snd]
      exact interior_mono (fun _ h => h.1)
    exact k m
  exact (keptLimit (n:=75) le_rfl).trans ((keptFloor C (n:=75) (by decide) (by norm_num : (1:ℝ) ≤ 1886/1000)).trans
    (measureReal_mono ((keptFree (j:=76) (by decide) (by norm_num : (0:ℝ) < 1)).trans sub) (measure_ne_top _ _)))

#print axioms restrictedSub
#print axioms keptFloor
#print axioms keptInitial
#print axioms mass78
end
end Signed.Flow

namespace Signed.Flow
open AllLengths RimInput MeasureTheory Set Filter
noncomputable section
set_option maxHeartbeats 1900000

theorem zSeedLimit {n : ℕ} (hn : n ≤ 76) :
    unit (n+2)*1440000000 ≤ 11/25*amp n := by
  have r : 1 ≤ mu*(100/33) := by norm_num [mu]
  have e : (1/10^28:ℝ)*mu^2*1440000000*(mu*(100/33))^76 ≤ (11/25:ℝ)*(1/20) := by
    norm_num [mu]
  have m := (mul_le_mul_of_nonneg_left (pow_le_pow_right₀ r hn)
    (by norm_num [mu] : 0 ≤ (1/10^28:ℝ)*mu^2*1440000000)).trans e
  rw [mul_pow] at m
  apply le_of_mul_le_mul_right _ (show (0:ℝ)<(100/33)^n by positivity)
  have w : (33/100:ℝ)^n*(100/33)^n = 1 := by
    rw [← mul_pow,show (33/100:ℝ)*(100/33)=1 by norm_num,one_pow]
  unfold unit amp
  rw [pow_add]
  linarith only [m,w]

theorem highZInitial (C : Chart) {j : ℕ} (l : 1 ≤ j) (u : j ≤ 77) : HighZ C j := by
  obtain ⟨n,rfl⟩ : ∃ n, j=n+1 := ⟨j-1,by omega⟩
  intro b v hb _ hv
  refine le_trans (mul_le_mul_of_nonneg_left (zBound v).2 (unitPos _).le) ?_
  refine (zSeedLimit (n:=n) (by omega)).trans (le_trans ?_ (allZ C n b v hb hv))
  unfold state
  split
  · linarith only [ampPos n]
  · exact le_rfl

theorem topInitial {n : ℕ} (hn : 4 ≤ n) (hu : n ≤ 72) :
    area hPanel 2000/16000 + Scalar.signedHigh - GateCost.integralCost ≤
      Assembly.highMass (n+5) :=
  topBound hn (fun _ l r => massStart concrete _ l (by omega))
    (highZInitial concrete (by omega) (by omega))

def Outstanding : Prop :=
  (∀ n : ℕ, 72 ≤ n → priorMass n → Nonempty (Bottom n)) ∧
  (∀ n : ℕ, 73 ≤ n → priorMass n → PositiveInput n)

theorem beyondStart (h : Outstanding) (d : ℕ) (hd : 1 ≤ d) : volumeOK concrete d := by
  induction d using Nat.strong_induction_on with
  | h d ih =>
    by_cases l : d ≤ 77
    · exact massStart concrete d hd l
    by_cases e : d = 78
    · subst d
      exact mass78 concrete
    obtain ⟨n,rfl⟩ : ∃ n, d = n+7 := ⟨d-7,by omega⟩
    have p : priorMass n := fun k hl hu => ih k (by omega) hl
    obtain ⟨g⟩ := h.1 n (by omega) p
    have z : HighZ concrete (n+5) := by
      by_cases b : n ≤ 72
      · exact highZInitial concrete (by omega) (by omega)
      · exact posToZ (by omega) p (h.2 n (by omega) p)
    have u := topBound (by omega) (fun k hl hu => p k hl (by omega)) z
    exact Assembly.sufficient (j:=n+5) (by omega)
      ⟨g.l,g.r,hPanel,g.left,g.right,panelShape,13,0,by norm_num,by rw [sub_zero]; exact u,g.bound⟩

theorem rateFromOutstanding (h : Outstanding) (m : ℕ) (hm : 2 ≤ m) :
    ∀ᶠ d : ℕ in atTop, ∃ A : Finset (Fin d → ZMod m), Good A ∧
      ((562123/1000000:ℝ)*m)^d ≤ A.card :=
  Signed.conditional (beyondStart h blockDim (by decide)) m hm

#print axioms highZInitial
#print axioms topInitial
#print axioms beyondStart
#check rateFromOutstanding
#print axioms rateFromOutstanding
end
end Signed.Flow
