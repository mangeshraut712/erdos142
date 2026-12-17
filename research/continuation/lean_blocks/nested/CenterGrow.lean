import PathLift
namespace Signed.Step
open AllLengths Set MeasureTheory RimInput
noncomputable section
set_option maxHeartbeats 1800000

def innerSite (C : Chart) (n : ℕ) := {z : Site n |
  common z.1 z.2.1 z.2.2.1 ∧ z.2.2.1 < cap z.2.1 ∧ z.2 ∈ entrance C n .plain}

def midSite (C : Chart) (n : ℕ) := {z : Site (n+1) |
  common z.1 z.2.1 z.2.2.1 ∧ ((z.2.2.1 < 1 ∧ z.2 ∈ grow (innerSite C n)) ∨
    (1 < z.2.2.1 ∧ z.2.2.2 ∈ massRegion C (n+1)))}

def outerSite (C : Chart) (n : ℕ) := {z : Site (n+2) |
  common z.1 z.2.1 z.2.2.1 ∧ 7/100 < z.2.2.1 ∧ z.2.2.1 < 1 ∧
    z.2.2.1 < 4955/10000+3*z.2.1/2 ∧ z.2 ∈ grow (midSite C n)}

variable {C : Chart} {n : ℕ}
theorem innerOpen : IsOpen (innerSite C n) := by
  have c : Continuous (fun z : Site n => cap z.2.1) := by unfold cap; fun_prop
  exact commonOpen.inter ((isOpen_lt continuous_snd.snd.fst c).inter
    ((entrance_open C n .plain).preimage continuous_snd))

theorem midOpen : IsOpen (midSite C n) :=
  commonOpen.inter (((isOpen_lt continuous_snd.snd.fst continuous_const).inter
    ((growOpen innerOpen).preimage continuous_snd)).union
    ((isOpen_lt continuous_const continuous_snd.snd.fst).inter
    (isOpen_interior.preimage continuous_snd.snd.snd)))

theorem outerOpen : IsOpen (outerSite C n) := by
  have c : Continuous (fun z : Site (n+2) => 4955/10000+3*z.2.1/2) := by fun_prop
  exact commonOpen.inter ((isOpen_lt continuous_const continuous_snd.snd.fst).inter
    ((isOpen_lt continuous_snd.snd.fst continuous_const).inter
      ((isOpen_lt continuous_snd.snd.fst c).inter ((growOpen midOpen).preimage continuous_snd))))

theorem freeEntrance {a t : ℝ} {x : Torus n} (hn : 0 < n) (ht : 1 < t)
    (p : x ∈ massRegion C n) : (a,t,x) ∈ entrance C n .plain := by
  have eq : (tower C n).prev = (tower C (n-1)).F := by
    cases n with
    | zero => omega
    | succ m => rfl
  refine Or.inr (Or.inr ⟨ht,by decide,?_⟩)
  rw [eq]
  exact p

theorem outerT (hn : 4 ≤ n) :
    grow (outerSite C n) ⊆ openFamily (n+3) (tower C (n+3)).T := by
  have inner : grow (innerSite C n) ⊆ openFamily (n+1) (tower C (n+1)).T :=
    growT innerOpen (by omega) (fun _ h => ⟨h.1,h.2.2⟩)
  have mid : grow (midSite C n) ⊆ openFamily (n+2) (tower C (n+2)).T := by
    apply growT midOpen (by omega)
    rintro ⟨v,a,t,x⟩ ⟨h,⟨lt,p⟩|⟨gt,p⟩⟩
    · exact ⟨h,Or.inr (Or.inl ⟨⟨h.2.2.1,lt⟩,inner p⟩)⟩
    · exact ⟨h,freeEntrance (by omega) gt p⟩
  apply growT outerOpen (by omega)
  rintro _ ⟨h,_,lt,_,p⟩
  exact ⟨h,Or.inr (Or.inl ⟨⟨h.2.2.1,lt⟩,mid p⟩)⟩

theorem innerPath {s a : ℝ} {x : Torus (n+1)}
    (h : (s,a,x) ∈ grow (innerSite C n)) :
    ∃ (t : ℝ) (k : ℤ) (p : Word), pad x = lpush t k p ∧
      0 ≤ t ∧ t < min (cut s a) (cap a) ∧ (t < 1 → p ∈ (tower C n).T a t) := by
  simp only [grow,innerSite,mem_ofPred_eq] at h
  obtain ⟨t,k,y,_,⟨f,c,b⟩,rfl⟩ := h
  rw [pad_insert]
  refine ⟨t,k,pad y,rfl,f.2.2.1.le,lt_min f.2.2.2.2.1 c,?_⟩
  intro ht
  have p := (to_child b).1
  unfold child at p
  rw [ite_eq_right f.2.2.1.not_gt,ite_eq_left ht] at p
  exact p

theorem centerSub :
    Prod.snd '' grow (outerSite C n) ⊆ centerDomain C (n+3) := by
  refine interior_maximal ?_ (isOpenMap_snd _ (growOpen outerOpen))
  rintro _ ⟨⟨w,t,x⟩,h,rfl⟩
  change CenterPath (tower C n).T t (pad x)
  simp only [grow,outerSite,midSite,mem_ofPred_eq] at h
  obtain ⟨s,i,y,_,⟨_,sl,su,sc,a,j,z,_,⟨ha,b⟩,rfl⟩,rfl⟩ := h
  rw [pad_insert,pad_insert]
  have tail : ∃ (r : ℝ) (k : ℤ) (p : Word), pad z = lpush r k p ∧
      (a < 1 → 0 ≤ r ∧ r < min (cut s a) (cap a) ∧ (r < 1 → p ∈ (tower C n).T a r)) := by
    rcases b with ⟨_,b⟩|⟨gt,_⟩
    · obtain ⟨r,k,p,e,q⟩ := innerPath (C:=C) (n:=n) (s:=s) (a:=a) (x:=z) b
      exact ⟨r,k,p,e,fun _ => q⟩
    · obtain ⟨r,p,e⟩ := unpush (pad z)
      exact ⟨r,0,p,by simpa [lpush] using e,fun l => (gt.not_gt l).elim⟩
  obtain ⟨r,k,p,e,q⟩ := tail
  rw [e]
  exact ⟨s,a,r,i,j,k,p,rfl,⟨sl.le,lt_min su sc⟩,⟨ha.2.2.1.le,ha.2.2.2.2.1⟩,q⟩

theorem included (hn : 4 ≤ n) : grow (outerSite C n) ⊆ negEntry C (n+3) :=
  fun z h => ⟨outerT hn h,Or.inr ⟨by omega,centerSub ⟨z,h,rfl⟩⟩⟩
#print axioms included
end
end Signed.Step
