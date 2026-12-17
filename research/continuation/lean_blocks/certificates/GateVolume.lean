import LowComplete
namespace Signed.Flow
open MeasureTheory Set RimInput AllLengths Step
noncomputable section
set_option maxHeartbeats 1900000

def gateSite (C : Chart) (n : ℕ) : Set (Site n) :=
  lowSite C n .terminal ∩ {z | U z.1 < z.2.1 ∧
    (z.1 < -1/2 ∨ gate z.1 z.2.1 < z.2.2.1)}

theorem gateOpen (C : Chart) (n : ℕ) : IsOpen (gateSite C n) := by
  have f : Continuous (fun z : Site n => U z.1) := by unfold U; fun_prop
  have g : Continuous (fun z : Site n => gate z.1 z.2.1) := by unfold gate D0 V U; fun_prop
  exact (lowSite_open _ _ _).inter ((isOpen_lt f continuous_snd.fst).inter
    ((isOpen_lt continuous_fst continuous_const).union (isOpen_lt g continuous_snd.snd.fst)))

theorem gateSub (C : Chart) (n : ℕ) (hn : 0 < n) :
    pairIn (n+1) '' grow (gateSite C n) ⊆ HighRegion C (n+1) := by
  refine interior_maximal ?_ (pairOpen _ _ (growOpen (gateOpen C n)))
  rintro _ ⟨⟨b,v,y⟩,⟨t,i,x,hi,⟨h,u,cond⟩,e⟩,rfl⟩
  change y = _ at e
  subst y
  have z : lpush t i (pad x) ∈ (tower C (n+1)).Z b v := by
    rw [tower]
    simp only [advance,ite_eq_right (by omega : n+2 ≠ 2)]
    exact low_push hi h
  change U b < v at u
  change b < -1/2 ∨ gate b v < t at cond
  change pad (insert (n+1+1) (ang (b+2),insert (n+1) (ang v,
    insert n (ang (t+2*i),x)))) ∈ HSet (tower C (n+1)).Z
  rw [pad_insert,pad_insert,pad_insert,add_comm b]
  simp only [lowSite,mem_ofPred_eq] at h
  obtain ⟨hb,hv,_,_,⟨l,r⟩,_⟩ := h
  change V v-1 < t at l
  change t < V v at r
  refine ⟨b,v,t,i,pad x,rfl,hb,⟨u.le,by linarith [hv.2]⟩,z,
    fun _ => ⟨⟨l.le,r⟩,hi,fun m => (cond.resolve_left m.not_gt).le⟩,?_⟩
  intro ht
  linarith [hv.2]

def upperFiber (C : Chart) (j : ℕ) (b : ℝ) :=
  fiber (HighRegion C j) (ang (b+2))
def upperAt (C : Chart) (j : ℕ) (b v : ℝ) :=
  volume.real (fiber (upperFiber C j b) (ang v))

theorem upperMeas (C : Chart) (j : ℕ) (b : ℝ) :
    MeasurableSet (upperFiber C j b) :=
  (insert (j+1)).measurable.comp (measurable_const.prodMk measurable_id)
    (show IsOpen (HighRegion C j) from isOpen_interior).measurableSet

theorem gateVolume (C : Chart) (n : ℕ) (hn : 0 < n) {b v l : ℝ}
    (hb : -1 < b ∧ b < 1) (hv : 0 < v ∧ v < 1) (u : U b < v)
    (lt : -41/100 ≤ l) (lo : V v-1 ≤ l) (hi : l ≤ V v)
    (g : b < -1/2 ∨ gate b v ≤ l) :
    (∫ t in l..V v, incoming C n .terminal v t)/2 ≤ upperAt C (n+1) b v := by
  have m : MeasurableSet (fiber (upperFiber C (n+1) b) (ang v)) :=
    (insert (n+1)).measurable.comp (measurable_const.prodMk measurable_id)
      (upperMeas C (n+1) b)
  have fi : IntervalIntegrable (incoming C n .terminal v) volume l (V v) :=
    slice_integrable (s := (fun z : ℝ × Torus n => (v,z)) ⁻¹' entrance C n .terminal)
      ((measurable_const.prodMk measurable_id) (entrance_open C n .terminal).measurableSet) _ _
  apply both m hi (by linarith) fi
  intro i il ir t ht
  refine measureReal_mono ?_ (measure_ne_top _ _)
  intro x hx
  have h : (b,v,t,x) ∈ lowSite C n .terminal :=
    ⟨hb,hv,⟨by change V v < 2; unfold V; linarith [hv.2],Or.inl ⟨by decide,by decide⟩⟩,
     lt.trans_lt ht.1,⟨lo.trans_lt ht.1,ht.2⟩,hx⟩
  exact gateSub C n hn ⟨(b,v,insert n (ang (t+2*i),x)),
    ⟨t,i,x,⟨il,ir⟩,⟨h,u,g.imp_right (fun q => q.trans_lt ht.1)⟩,rfl⟩,rfl⟩

#print axioms gateVolume
end
end Signed.Flow
