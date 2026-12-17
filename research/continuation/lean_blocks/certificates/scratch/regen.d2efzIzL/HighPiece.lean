import FirstCredits
import Assembly
namespace Signed.Flow
open AllLengths RimInput MeasureTheory Set Filter
noncomputable section
set_option maxHeartbeats 1800000

def HighRegion (C : Chart) (j : ℕ) :=
  interior (truncSet (j+2) (HSet (tower C j).Z))

def feed (C : Chart) (j : ℕ) := {z : ℝ × ℝ × Torus j |
  (-1 < z.1 ∧ z.1 < 1) ∧ (U z.1 < z.2.1 ∧ 1 < z.2.1) ∧
    z ∈ openFamily j (tower C j).Z}

theorem feedOpen (C : Chart) (j : ℕ) : IsOpen (feed C j) := by
  have c : Continuous (fun z : ℝ × ℝ × Torus j => U z.1) := by unfold U; fun_prop
  exact ((isOpen_lt continuous_const continuous_fst).inter
    (isOpen_lt continuous_fst continuous_const)).inter
    (((isOpen_lt c continuous_snd.fst).inter
      (isOpen_lt continuous_const continuous_snd.fst)).inter isOpen_interior)

def pairIn (j : ℕ) : ℝ × ℝ × Torus j → Torus (j+2) :=
  insert (j+1) ∘ Prod.map (fun b => ang (b+2)) (insert j ∘ Prod.map ang id)

theorem pairOpen (j : ℕ) : IsOpenMap (pairIn j) :=
  (insert_open (j+1)).comp ((ang_open.comp (Homeomorph.addRight (2:ℝ)).isOpenMap).prodMap
    ((insert_open j).comp (ang_open.prodMap IsOpenMap.id)))

theorem feedSub (C : Chart) (j : ℕ) (hj : 2 ≤ j) :
    pairIn j '' feed C j ⊆ HighRegion C j := by
  refine interior_maximal ?_ (pairOpen j _ (feedOpen C j))
  rintro _ ⟨⟨b,v,x⟩,h,rfl⟩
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
  change pad (insert (j+1) (ang (b+2),insert j (ang v,x))) ∈ HSet (tower C j).Z
  rw [pad_insert,pad_insert,add_comm b,e]
  rw [e] at hx
  change V (v-2) ≤ s at sl
  refine ⟨b,v,s,0,p,by simp [lpush],hb,⟨u.le,r⟩,by simpa [lpush] using hx,
    fun l => (g.not_gt l).elim,fun _ => ⟨rfl,?_,sr,sl⟩⟩
  change p ∈ (tower C (j-1)).P (v-2) s at hp
  obtain ⟨k,ek⟩ : ∃ k, j-1=k+1 := ⟨j-2,by omega⟩
  rw [ek,tower] at hp
  exact hp.2.2.1

#print axioms feedSub
end
end Signed.Flow
