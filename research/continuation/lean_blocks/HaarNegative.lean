import HaarSigned
namespace Signed
open MeasureTheory AllLengths Set RimInput
noncomputable section
set_option maxHeartbeats 1600000

def centerDomain (C : Chart) (n : ℕ) :=
  interior {z : ℝ × Torus n | CenterPath (tower C n).lag3 z.1 (pad z.2)}

def negEntry (C : Chart) (n : ℕ) := {z : ℝ × ℝ × Torus n |
  z ∈ openFamily n (tower C n).T ∧ (443/1000 < z.2.1 ∨
  (9 ≤ n+2 ∧ z.2 ∈ centerDomain C n))}

def negSite (C : Chart) (n : ℕ) :=
  {z : ℝ × ℝ × ℝ × Torus n | (-1 < z.1 ∧ z.1 < 1) ∧ z.2.1 < 0 ∧
    (0 < z.2.2.1 ∧ z.2.2.1 < cut z.1 z.2.1) ∧ z.2 ∈ negEntry C n}

theorem neg_op (C : Chart) (n : ℕ) : IsOpen (negEntry C n) := by
  have c : IsOpen {_z : ℝ × ℝ × Torus n | 9 ≤ n+2} := by
    by_cases h : 9 ≤ n+2 <;> simp [h]
  exact isOpen_interior.inter ((isOpen_lt continuous_const continuous_snd.fst).union
    (c.inter (isOpen_interior.preimage continuous_snd)))

theorem negSite_op (C : Chart) (n : ℕ) : IsOpen (negSite C n) := by
  have f : Continuous (fun z : ℝ × ℝ × ℝ × Torus n => cut z.1 z.2.1) := by unfold cut; fun_prop
  exact ((isOpen_lt continuous_const continuous_fst).inter
    (isOpen_lt continuous_fst continuous_const)).inter
    ((isOpen_lt continuous_snd.fst continuous_const).inter
    (((isOpen_lt continuous_const continuous_snd.snd.fst).inter
      (isOpen_lt continuous_snd.snd.fst f)).inter ((neg_op C n).preimage continuous_snd)))

variable {C : Chart} {n : ℕ} {v a t : ℝ} {i : ℤ} {x : Torus n}

theorem push_neg (hi : 0 ≤ i ∧ i ≤ 1) (h : (v,a,t,x) ∈ negSite C n) :
    lpush t i (pad x) ∈ layer (tower C n).input (n+2) .signed v a := by
  simp only [negSite,negEntry,openFamily,centerDomain,mem_ofPred_eq] at h
  obtain ⟨⟨vl,vr⟩,al,⟨tl,tu⟩,p,q⟩ := h
  obtain ⟨ar,tr,_⟩ := negative_range v a t vl.le al tl.le tu
  have c : cut v a < 61/100 := by unfold cut; linarith
  refine ⟨vl.le,vr.le,ar,by linarith,Or.inl ⟨by linarith,t,i,pad x,rfl,?_,?_,
    by linarith,tu,fun _ => ⟨rfl,tl.le,?_⟩,fun _ l => (not_le_of_gt al l).elim⟩⟩
  · change rule (n+2) .signed (cut v a) t i
    unfold rule
    split
    · next b => linarith [b.2.2]
    · rw [min_eq_right (by linarith : cut v a ≤ 2)]
      exact ⟨by linarith,tu,hi⟩
  · unfold child
    rw [ite_eq_right tl.not_gt,ite_eq_left (by linarith : t < 1)]
    have e := interior_subset p
    exact e
  · intro g
    rcases q with q|⟨m,q⟩
    · linarith
    · have e := interior_subset q
      exact ⟨m,e⟩

theorem neg_lift (hi : 0 ≤ i ∧ i ≤ 1) (h : (v,a,t,x) ∈ negSite C n) :
    insert n (ang (t+2*i),x) ∈ atSlice (n+1) (layer (tower C n).input (n+2) .signed) v a := by
  let g : ℝ → UnitAddCircle := fun u => ang (u+2*i)
  have og : IsOpenMap g := ang_open.comp (Homeomorph.addRight ((2:ℝ)*i)).isOpenMap
  let f : ℝ × ℝ × ℝ × Torus n → ℝ × ℝ × Torus (n+1) :=
    Prod.map id (Prod.map id (insert n ∘ Prod.map g id))
  have op : IsOpenMap f := IsOpenMap.id.prodMap
    (IsOpenMap.id.prodMap ((insert_open n).comp (og.prodMap IsOpenMap.id)))
  have sub : f '' negSite C n ⊆
      {z | pad z.2.2 ∈ layer (tower C n).input (n+2) .signed z.1 z.2.1} := by
    rintro _ ⟨⟨w,b,u,p⟩,q,rfl⟩
    change pad (insert n (ang (u+2*i),p)) ∈ layer (tower C n).input (n+2) .signed w b
    rw [pad_insert]
    exact push_neg hi q
  exact interior_maximal sub (op _ (negSite_op _ _)) ⟨(v,a,t,x),h,rfl⟩

def restrictedT (C : Chart) (n : ℕ) (a t : ℝ) :=
  volume.real {x : Torus n | (a,t,x) ∈ negEntry C n}

theorem wholeT (C : Chart) (n : ℕ) (a t : ℝ) (ht : 443/1000 < t) :
    restrictedT C n a t = amount n (tower C n).T a t := by
  simp only [restrictedT,amount,atSlice,negEntry,mem_ofPred_eq,ht,true_or,and_true]

theorem negative_volume (C : Chart) (n : ℕ) (v a : ℝ) (hv : -1 < v ∧ v < 1)
    (ha : a < 0) (h : 0 ≤ cut v a) :
    (∫ t in (0:ℝ)..cut v a, restrictedT C n a t)/2 ≤
      amount (n+1) (layer (tower C n).input (n+2) .signed) v a := by
  have f : IntervalIntegrable (restrictedT C n a) volume 0 (cut v a) :=
    slice_integrable (s := (fun z : ℝ × Torus n => (a,z)) ⁻¹' negEntry C n)
      ((measurable_const.prodMk measurable_id) (neg_op C n).measurableSet) _ _
  apply both (slice_open _ _ _ _).measurableSet h (by unfold cut; linarith [hv.1]) f
  intro i il ir t ht
  apply measureReal_mono _ (measure_ne_top _ _)
  intro x hx
  exact neg_lift ⟨il,ir⟩ ⟨hv,ha,ht,hx⟩

#print axioms negative_volume
#print axioms wholeT
end
end Signed
