import TwoLift
namespace Signed
open AllLengths Set MeasureTheory RimInput
noncomputable section
set_option maxHeartbeats 1800000

def entrance (C : Chart) (n : ℕ) (k : Kind) : Set (ℝ × ℝ × Torus n) :=
  {z | (z.2.1 < 0 ∧ z ∈ openFamily n (tower C n).P) ∨
    ((0 < z.2.1 ∧ z.2.1 < 1) ∧ z ∈ openFamily n (tower C n).T) ∨
    (1 < z.2.1 ∧ k ≠ .signed ∧ z.2.2 ∈ interior (truncSet n (tower C n).prev))}

theorem entrance_open (C : Chart) (n : ℕ) (k : Kind) : IsOpen (entrance C n k) := by
  have q : IsOpen { _z : ℝ × ℝ × Torus n | k ≠ .signed } := by
    by_cases e : k = .signed <;> simp [e]
  exact ((isOpen_lt continuous_snd.fst continuous_const).inter isOpen_interior).union
    ((((isOpen_lt continuous_const continuous_snd.fst).inter
      (isOpen_lt continuous_snd.fst continuous_const)).inter isOpen_interior).union
    ((isOpen_lt continuous_const continuous_snd.fst).inter
      (q.inter (isOpen_interior.preimage continuous_snd.snd))))

variable {C : Chart} {k : Kind} {v a t : ℝ} {n : ℕ} {x : Torus n}

theorem to_child (h : (a,t,x) ∈ entrance C n k) :
    pad x ∈ child (tower C n).input k a t ∧ (k = .signed → t < 1) := by
  simp only [entrance,mem_ofPred_eq,openFamily] at h
  unfold child
  rcases h with ⟨l,h⟩ | ⟨⟨l,r⟩,h⟩ | ⟨l,g,h⟩
  · rw [ite_eq_left l]
    exact ⟨by have q := interior_subset h; exact q,by intro; linarith⟩
  · rw [ite_eq_right l.not_gt,ite_eq_left r]
    exact ⟨by have q := interior_subset h; exact q,fun _ => r⟩
  · rw [ite_eq_right (show ¬t < 0 by linarith),ite_eq_right l.not_gt,ite_eq_right g]
    exact ⟨by have q := interior_subset h; exact q,fun e => (g e).elim⟩

def OrdinaryCut (k : Kind) (v a : ℝ) :=
  raw k v a < 2 ∧ ((k ≠ .signed ∧ k ≠ .plain) ∨ raw k v a < 1886/1000)

def lowSite (C : Chart) (n : ℕ) (k : Kind) := {z : ℝ × ℝ × ℝ × Torus n |
  (-1 < z.1 ∧ z.1 < 1) ∧ (0 < z.2.1 ∧ z.2.1 < 1) ∧
    OrdinaryCut k z.1 z.2.1 ∧ -41/100 < z.2.2.1 ∧
    (raw k z.1 z.2.1-1 < z.2.2.1 ∧ z.2.2.1 < raw k z.1 z.2.1) ∧
    z.2 ∈ entrance C n k}

theorem lowSite_open (C : Chart) (n : ℕ) (k : Kind) : IsOpen (lowSite C n k) := by
  have f : Continuous (fun z : ℝ × ℝ × ℝ × Torus n => raw k z.1 z.2.1) :=
    (rc k).comp (continuous_fst.prodMk continuous_snd.fst)
  have q : IsOpen { _z : ℝ × ℝ × ℝ × Torus n | k ≠ .signed ∧ k ≠ .plain } := by
    cases k <;> simp
  exact ((isOpen_lt continuous_const continuous_fst).inter
    (isOpen_lt continuous_fst continuous_const)).inter
    (((isOpen_lt continuous_const continuous_snd.fst).inter
      (isOpen_lt continuous_snd.fst continuous_const)).inter
    (((isOpen_lt f continuous_const).inter (q.union (isOpen_lt f continuous_const))).inter
    ((isOpen_lt continuous_const continuous_snd.snd.fst).inter
    (((isOpen_lt (f.sub continuous_const) continuous_snd.snd.fst).inter
      (isOpen_lt continuous_snd.snd.fst f)).inter ((entrance_open C n k).preimage continuous_snd)))))

theorem low_push {i : ℤ} (hi : 0 ≤ i ∧ i ≤ 1) (h : (v,a,t,x) ∈ lowSite C n k) :
    lpush t i (pad x) ∈ layer (tower C n).input (n+2) k v a := by
  simp only [lowSite,mem_ofPred_eq] at h
  obtain ⟨⟨vl,vr⟩,⟨al,ar⟩,⟨less,alt⟩,t0,⟨tl,tu⟩,h⟩ := h
  have p := to_child h
  refine ⟨vl.le,vr.le,by linarith,by linarith,
    Or.inl ⟨ar,t,i,pad x,rfl,?_,p.1,t0,tu,fun e => by linarith,?_⟩⟩
  · unfold rule
    split
    · next bad =>
      rcases alt with f|f
      · exact (bad.2.1.elim f.1 f.2).elim
      · exact (not_lt_of_ge f.le bad.2.2).elim
    · rw [min_eq_right less.le]
      exact ⟨tl.le,tu,hi⟩
  · rintro rfl _
    have lt := p.2 rfl
    change cut v a - 1 < t at tl
    refine ⟨?_,fun _ _ tt => by linarith⟩
    rcases show i=0 ∨ i=1 by omega with rfl|rfl
    · left; exact ⟨rfl,by linarith,by linarith⟩
    · right; norm_num; constructor <;> linarith

theorem lift_open (i : ℤ) (hi : 0 ≤ i ∧ i ≤ 1) (h : (v,a,t,x) ∈ lowSite C n k) :
    insert n (ang (t+2*i),x) ∈ atSlice (n+1) (layer (tower C n).input (n+2) k) v a := by
  let g : ℝ → UnitAddCircle := fun u => ang (u+2*i)
  have og : IsOpenMap g := ang_open.comp (Homeomorph.addRight ((2:ℝ)*i)).isOpenMap
  let f : ℝ × ℝ × ℝ × Torus n → ℝ × ℝ × Torus (n+1) :=
    Prod.map id (Prod.map id (insert n ∘ Prod.map g id))
  have op : IsOpenMap f := IsOpenMap.id.prodMap
    (IsOpenMap.id.prodMap ((insert_open n).comp (og.prodMap IsOpenMap.id)))
  have sub : f '' lowSite C n k ⊆ {z | pad z.2.2 ∈ layer (tower C n).input (n+2) k z.1 z.2.1} := by
    rintro _ ⟨⟨w,b,u,p⟩,q,rfl⟩
    change pad (insert n (ang (u+2*i),p)) ∈ layer (tower C n).input (n+2) k w b
    rw [pad_insert]
    exact low_push hi q
  exact interior_maximal sub (op _ (lowSite_open _ _ _)) ⟨(v,a,t,x),h,rfl⟩

def incoming (C : Chart) (n : ℕ) (k : Kind) (a t : ℝ) :=
  volume.real {x : Torus n | (a,t,x) ∈ entrance C n k}

theorem low_volume (C : Chart) (n : ℕ) (k : Kind) (v a l u : ℝ)
    (hv : -1 < v ∧ v < 1) (ha : 0 < a ∧ a < 1) (hc : OrdinaryCut k v a)
    (tl : -41/100 ≤ l) (lo : raw k v a-1 ≤ l) (hi : u ≤ raw k v a) (le : l ≤ u) :
    (∫ t in l..u, incoming C n k a t)/2 ≤
      amount (n+1) (layer (tower C n).input (n+2) k) v a := by
  have f : IntervalIntegrable (incoming C n k a) volume l u :=
    slice_integrable (s := (fun z : ℝ × Torus n => (a,z)) ⁻¹' entrance C n k)
      ((measurable_const.prodMk measurable_id) (entrance_open C n k).measurableSet) l u
  apply both (slice_open _ _ _ _).measurableSet le (by linarith) f
  intro i il ir t ht
  apply measureReal_mono _ (measure_ne_top _ _)
  intro x hx
  exact lift_open i ⟨il,ir⟩ ⟨hv,ha,hc,tl.trans_lt ht.1,⟨lo.trans_lt ht.1,ht.2.trans_le hi⟩,hx⟩

#print axioms low_volume
end
end Signed
