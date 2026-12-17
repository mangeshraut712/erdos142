import Sections
import Forced
namespace Signed
open MeasureTheory AllLengths Set RimInput
noncomputable section
set_option maxHeartbeats 1700000

theorem ang_open : IsOpenMap ang := by
  have d : IsOpenMap (fun t : ℝ => t/4) := by
    intro s hs
    have e : (fun t : ℝ => t/4) '' s = (fun x : ℝ => 4*x) ⁻¹' s := by
      ext x
      constructor
      · rintro ⟨t,ht,rfl⟩
        simpa [show 4*(t/4)=t by ring]
      · intro hx
        exact ⟨4*x,hx,by ring⟩
    rw [e]
    exact hs.preimage (continuous_const.mul continuous_id)
  exact (show IsOpenMap ((↑) : ℝ → UnitAddCircle) from
    QuotientAddGroup.isOpenMap_coe).comp d

theorem insert_open (d : ℕ) : IsOpenMap (insert d) := by
  let g : Torus (d+1) → UnitAddCircle × Torus d := fun z => (z 0,fun i => z i.succ)
  have c : Continuous g := (continuous_apply 0).prodMk (continuous_pi fun i => continuous_apply i.succ)
  have right (x : Torus (d+1)) : insert d (g x) = x := by
    simp [insert,g,MeasurableEquiv.piFinSuccAbove_symm_apply]
    exact (Fin.cons_self_tail (α := fun _ : Fin (d+1) => UnitAddCircle) x)
  intro s hs
  have e : insert d '' s = g ⁻¹' s := by
    ext z
    constructor
    · rintro ⟨x,hx,rfl⟩
      exact (show g (insert d x) = x from (insert d).injective (right _)).symm ▸ hx
    · exact fun h => ⟨g z,h,right z⟩
  rw [e]
  exact hs.preimage c

def openFamily (d : ℕ) (f : Fam) :=
  interior {z : ℝ × ℝ × Torus d | pad z.2.2 ∈ f z.1 z.2.1}

def atSlice (d : ℕ) (f : Fam) (v a : ℝ) :=
  {x : Torus d | (v,a,x) ∈ openFamily d f}

theorem slice_open (d : ℕ) (f : Fam) (v a : ℝ) : IsOpen (atSlice d f v a) :=
  isOpen_interior.preimage (show Continuous (fun x : Torus d => (v,a,x)) by fun_prop)

theorem rc (k : Kind) : Continuous (Function.uncurry (raw k)) := by
  change Continuous (fun x : ℝ × ℝ => raw k x.1 x.2)
  cases k <;> simp only [raw,cut,V] <;> fun_prop

variable {n : ℕ} {v a t : ℝ} {x : Torus n} {C : Chart}

def site (n : ℕ) (C : Chart) (k : Kind) := {z : ℝ × ℝ × ℝ × Torus n |
  (-1 < z.1 ∧ z.1 < 1) ∧ (1 < z.2.1 ∧ z.2.1 < 3) ∧
  (raw k z.1 (z.2.1-2) < z.2.2.1 ∧ z.2.2.1 < 3) ∧
  (z.2.1-2,z.2.2.1,z.2.2.2) ∈ openFamily n (tower C n).P}

theorem site_open (n : ℕ) (C : Chart) (k : Kind) : IsOpen (site n C k) := by
  have h : Continuous (fun z : ℝ × ℝ × ℝ × Torus n => raw k z.1 (z.2.1-2)) :=
    (rc k).comp (continuous_fst.prodMk (continuous_snd.fst.sub continuous_const))
  exact ((isOpen_lt continuous_const continuous_fst).inter
      (isOpen_lt continuous_fst continuous_const)).inter
    (((isOpen_lt continuous_const continuous_snd.fst).inter
      (isOpen_lt continuous_snd.fst continuous_const)).inter
    (((isOpen_lt h continuous_snd.snd.fst).inter
      (isOpen_lt continuous_snd.snd.fst continuous_const)).inter
    (isOpen_interior.preimage (show Continuous
      (fun z : ℝ × ℝ × ℝ × Torus n => (z.2.1-2,z.2.2.1,z.2.2.2)) by fun_prop))))

theorem high_open (k : Kind) (hv : -1 < v ∧ v < 1)
    (ha : 1 < a ∧ a < 3) (ht : raw k v (a-2) < t ∧ t < 3)
    (hx : x ∈ atSlice n (tower C n).P (a-2) t) :
    insert n (ang t,x) ∈ atSlice (n+1) (layer (tower C n).input (n+2) k) v a := by
  let f : ℝ × ℝ × ℝ × Torus n → ℝ × ℝ × Torus (n+1) :=
    Prod.map id (Prod.map id (insert n ∘ Prod.map ang id))
  have op : IsOpenMap f := IsOpenMap.id.prodMap
    (IsOpenMap.id.prodMap ((insert_open n).comp (ang_open.prodMap IsOpenMap.id)))
  have sub : f '' site n C k ⊆ {z | pad z.2.2 ∈ layer (tower C n).input (n+2) k z.1 z.2.1} := by
    rintro _ ⟨⟨w,b,u,p⟩,⟨⟨l,r⟩,hb,⟨bl,br⟩,h⟩,rfl⟩
    change pad (insert n (ang u,p)) ∈ layer (tower C n).input (n+2) k w b
    rw [pad_insert]
    unfold openFamily at h
    have hm := interior_subset h
    exact lift_high n k ⟨l.le,r.le⟩ hb ⟨bl.le,br⟩ hm
  exact interior_maximal sub (op _ (site_open _ _ _)) ⟨(v,a,t,x),⟨hv,ha,ht,hx⟩,rfl⟩

#print axioms high_open
end
end Signed
