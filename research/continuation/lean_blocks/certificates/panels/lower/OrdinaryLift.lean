import AddCells
namespace Signed.Lower
open AllLengths RimInput MeasureTheory Set Flow Step
noncomputable section
set_option maxHeartbeats 1900000
set_option maxRecDepth 7000

def floorRegion (k : Bit) : Set Region := interior {z |
  z ∈ allowed k ∧ 0 < z.2.2 ∧
    (k.1 = 0 ∨ (k.2.1 = 0 ∧ ordinary z.1 z.2.1))}
def loft (k : Bit) : Set (ℝ × ℝ) := interior {z |
  k.1 = 0 ∧ k.2.2 = 0 ∧ 0 < z.1 ∧ z.1 < 1 ∧ 1 < z.2 ∧
    U z.1-1 < z.2 ∧ z.2 < U z.1 ∧
    (1/2 ≤ z.1 → ∃ g ∈ segs, OnSeg g z.1 z.2)}

def doubleIn (j : ℕ) (k : Bit) (z : ℝ × ℝ × Torus j) :=
  insert (j+1) (ang (z.1+2*k.1),insert j (ang (z.2.1+2*k.2.1),z.2.2))

theorem doubleOpen (j : ℕ) (k : Bit) : IsOpenMap (doubleIn j k) := by
  have o (i : ℤ) : IsOpenMap (fun t => ang (t+2*i)) :=
    ang_open.comp (Homeomorph.addRight (2*(i:ℝ))).isOpenMap
  exact (insert_open _).comp ((o k.1).prodMap ((insert_open _).comp
    ((o k.2.1).prodMap IsOpenMap.id)))

variable {n : ℕ} {k : Bit} {r a s : ℝ}
theorem loftPoint (hk : k ∈ Assembly.bits) (h : (r,a) ∈ loft k)
    {x : Torus (n+1)} (hx : x ∈ massRegion concrete (n+1)) :
    doubleIn (n+1) k (r,a,x) ∈ truncSet (n+1+2)
      (piece concrete (tower concrete (n+1)).Z (tower concrete (n+1)).prev k) := by
  obtain ⟨l,b,rl,rr,al,w,u,g⟩ := interior_subset h
  have mem : pad x ∈ (tower concrete (n+1)).prev := (show x ∈ region concrete (n+1) from interior_subset hx)
  obtain ⟨v,p,e⟩ := unpush (pad x)
  let y : LowPoint := ⟨r,k.1,a,k.2.1,v,0,p,0⟩
  have eq : y.rest = pad x := by rw [e]; simp [y,LowPoint.rest,lpush]
  have na : ¬ y.a < 1 := not_lt.mpr al.le
  have h0 : y.i = 0 := l
  have c : Cuts (tower concrete (n+1)).Z (tower concrete (n+1)).prev y :=
    ⟨⟨rl.le,rr⟩,(bits hk).1,⟨by change 0 ≤ a; exact zero_le_one.trans al.le,w.le,u⟩,
     (bits hk).2.1,⟨le_rfl,zero_le_one⟩,fun t => (na t).elim,
     by rw [ite_eq_right na,eq]; exact mem,
     fun t => ⟨g t,fun m => (na m).elim⟩,fun t => (t h0).elim⟩
  refine ⟨y,⟨cuts_admit c,?_⟩,?_⟩
  · unfold code
    rw [ite_eq_right na,← b]
  · simp only [doubleIn,pad_insert,LowPoint.out,eq]
    rfl

theorem loftIn (hk : k ∈ Assembly.bits) (h : (r,a) ∈ loft k) :
    massRegion concrete (n+1) ⊆ middle (n+1) k r a := by
  let S := {z : ℝ × ℝ × Torus (n+1) | (z.1,z.2.1) ∈ loft k ∧
    z.2.2 ∈ massRegion concrete (n+1)}
  have op : IsOpen S := (isOpen_interior.preimage
    (show Continuous (fun z : ℝ × ℝ × Torus (n+1) => (z.1,z.2.1)) by fun_prop)).inter
    (isOpen_interior.preimage continuous_snd.snd)
  have sub : doubleIn (n+1) k '' S ⊆ Assembly.lower (n+1) k := by
    refine interior_maximal ?_ (doubleOpen _ _ _ op)
    rintro _ ⟨⟨_,_,_⟩,⟨u,v⟩,rfl⟩
    exact loftPoint hk u v
  intro x hx
  exact sub ⟨(r,a,x),⟨h,hx⟩,rfl⟩

def sun (k : Bit) : Region → ℝ := (floorRegion k).indicator (fun z => model z.2.1 z.2.2)
def sky (k : Bit) : ℝ × ℝ → ℝ := (loft k).indicator (fun _ => 4*(mu*(Profiles.freeFloor:ℝ)))
def ground (k : Bit) (r a : ℝ) := (∫ s in (0:ℝ)..2, sun k (r,a,s)) + sky k (r,a)

theorem floorFacts (h : (r,a,s) ∈ floorRegion k) :
    (r,a,s) ∈ interior (allowed k) ∧ (0 < a ∧ a < 1) ∧
    0 < s ∧ (k.1 = 0 ∨ (k.2.1 = 0 ∧ ordinary r a)) := by
  have j := interior_subset h
  exact ⟨interior_mono (t:=allowed k) (fun _ p => p.1) h,
    ⟨j.1.2.2.1,j.1.2.2.2.1⟩,j.2⟩

theorem sunBound (hk : k ∈ Assembly.bits) (p : priorMass n) (r a s : ℝ) :
    unit (n+5)*sun k (r,a,s) ≤ depth (n+4) k r a s := by
  unfold sun
  by_cases h : (r,a,s) ∈ floorRegion k
  · obtain ⟨t,ha,l,_⟩ := floorFacts h
    rw [indicator_of_mem h]
    change unit (n+5)*model a s ≤ _
    unfold model
    rw [ite_eq_right l.not_gt]
    split
    · rename_i hs
      exact densityBound (by omega) (lowPropagation _ (fun j hl hu => p j hl (by omega))) hk t hs
    · split
      · rename_i hs
        refine (freeBill (p (n+4) (by omega) (by omega))).trans
          (le_trans ?_ (entranceBound (by omega) hk t))
        exact measureReal_mono (fun x m => Or.inr (Or.inr ⟨hs,by decide,show x ∈ massRegion concrete (n+4) from m⟩)) (measure_ne_top _ _)
      · rw [mul_zero]
        exact measureReal_nonneg
  · rw [indicator_of_notMem h,mul_zero]
    exact measureReal_nonneg

#print axioms loftIn
#print axioms sunBound
end
end Signed.Lower
