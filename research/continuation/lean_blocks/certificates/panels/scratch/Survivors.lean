import LowColumn
namespace Signed.Flow
open MeasureTheory Set Filter RimInput AllLengths
noncomputable section
set_option maxHeartbeats 1800000

def keptLow (C : Chart) (j : ℕ) (u : ℝ) : Set Word :=
  LowPoint.out '' {x | Admit C (tower C j).Z (tower C j).prev x ∧
    x.r < 1-rim u ∧ (x.i = 0 ∨
      (x.i = 1 ∧ x.j = 0 ∧ x.a < 1 ∧ level u+3*x.r/2 ≤ x.a))}

def keptHigh (C : Chart) (j : ℕ) (u : ℝ) : Set Word :=
  {x | ∃ (b v w : ℝ) (i : ℤ) (p : Word), x = push (2+b) (push v (lpush w i p)) ∧
    (-1 < b ∧ b < 1) ∧ (U b ≤ v ∧ v < 3) ∧ lpush w i p ∈ (tower C j).Z b v ∧
    (v < 1 → (V v-1 ≤ w ∧ w < V v) ∧ (0 ≤ i ∧ i ≤ 1) ∧
      (-1/2 ≤ b → gate b v ≤ w)) ∧
    (1 < v → i = 0 ∧ -41/100 < w ∧ w < 3 ∧ V (v-2) ≤ w) ∧
    b < 1-rim u ∧ level u+3*b/2 ≤ v}

def kept (C : Chart) (j : ℕ) (u : ℝ) :=
  interior (truncSet (j+2) (keptLow C j u ∪ keptHigh C j u))

theorem shearPush (s t : ℝ) (p : Word) :
    push s p + push (shear t) 0 = push (s+shear t) p := by
  funext i
  cases i with
  | zero =>
    change ang s + ang (shear t) = ang (s + shear t)
    unfold ang
    rw [add_div,AddCircle.coe_add]
  | succ i => simp [push]

variable {C : Chart} {j : ℕ} {t u : ℝ} {p : Word}

theorem planeOrder (h : t ≤ u) : rim t ≤ rim u ∧ level t ≤ level u := by
  unfold rim shear level
  exact ⟨max_le_max le_rfl (by linarith),by linarith⟩

theorem lowPath (h : t ≤ u) (m : p ∈ keptLow C j u) :
    p ∈ terminal C (tower C j).Z (tower C j).prev ∧
    LeftPath (tower C (j+2)).lag3 t (p + push (shear t) 0) := by
  obtain ⟨x,⟨hx,hr,hb⟩,rfl⟩ := m
  refine ⟨Or.inl ⟨x,hx,rfl⟩,?_⟩
  obtain ⟨l,r⟩ := hx.r
  obtain ⟨a,b⟩ := planeOrder h
  rcases hb with hi|⟨hi,hj,g,f⟩
  · have e : x.out = push x.r (push (x.a+2*x.j) (push (x.s+2*x.k) x.p)) := by
      simp [LowPoint.out,LowPoint.rest,lpush,hi]
    rw [e,shearPush]
    exact ⟨x.r,x.a+2*x.j,x.s+2*x.k,x.p,rfl,l,by linarith,Or.inl (by linarith),
      fun w => (r.not_gt w).elim,fun w => (r.not_gt w).elim⟩
  · have e : x.out = push (x.r+2) (push x.a (push (x.s+2*x.k) x.p)) := by
      simp [LowPoint.out,LowPoint.rest,lpush,hi,hj]
    rw [e,shearPush]
    exact ⟨x.r+2,x.a,x.s+2*x.k,x.p,rfl,by linarith,by linarith,Or.inr ⟨by linarith,by linarith⟩,
      fun _ => ⟨by linarith,by linarith⟩,fun _ w => (g.not_gt w).elim⟩

theorem highPath (hj : 3 ≤ j) (h : t ≤ u) (m : p ∈ keptHigh C j u) :
    p ∈ terminal C (tower C j).Z (tower C j).prev ∧
    LeftPath (tower C (j+2)).lag3 t (p + push (shear t) 0) := by
  obtain ⟨b,v,w,i,q,rfl,hb,hv,z,lo,hi,edge,f⟩ := m
  refine ⟨Or.inr ⟨b,v,w,i,q,rfl,hb,hv,z,lo,hi⟩,?_⟩
  rw [shearPush]
  obtain ⟨r,a⟩ := planeOrder h
  by_cases gt : 1 < v
  · obtain ⟨k,rfl⟩ : ∃ k, j=k+1 := ⟨j-1,by omega⟩
    rw [tower] at z
    simp only [advance,ite_eq_right (by omega : k+2 ≠ 2)] at z
    obtain ⟨_,_,_,_,⟨s,_⟩|⟨_,y,x,e,px,yl,yu,_⟩⟩ := z
    · linarith
    rw [e]
    refine ⟨2+b,v,y,x,rfl,by linarith [hb.1],by linarith [hb.2],
      Or.inr ⟨by linarith [hb.1],by linarith⟩,fun _ => ⟨hv.2,by linarith⟩,?_⟩
    exact fun _ _ => ⟨yu,yl,fun gy => (towerSound C k).input.inc _ _ gy px⟩
  · exact ⟨2+b,v,w+2*i,q,rfl,by linarith [hb.1],by linarith [hb.2],
      Or.inr ⟨by linarith [hb.1],by linarith⟩,fun _ => ⟨hv.2,by linarith⟩,
      fun _ g => (gt g).elim⟩

theorem keptFree (hj : 3 ≤ j) (h : t < u) :
    kept C j u ⊆ freeSet C (j+2) 0 t := by
  have eq : (tower C (j+2)).prev = terminal C (tower C j).Z (tower C j).prev := by
    change (advance C (j+2) (tower C j)).F = _
    simp only [advance,ite_eq_right (show ¬ j+2 ≤ 4 by omega)]
  let s := Iio u ×ˢ kept C j u
  have op : IsOpen s := isOpen_Iio.prod isOpen_interior
  have sub : s ⊆ limitSet C (j+2) 0 := by
    refine interior_maximal ?_ op
    rintro ⟨x,y⟩ ⟨hx,hy⟩
    have hm : y ∈ truncSet (j+2) (keptLow C j u ∪ keptHigh C j u) := interior_subset hy
    have m : pad y ∈ keptLow C j u ∪ keptHigh C j u := hm
    have k := Or.elim m (lowPath (show x < u from hx).le)
      (highPath hj (show x < u from hx).le)
    exact ⟨by rw [eq]; exact k.1,fun _ _ => k.2⟩
  exact fun _ hx => sub ⟨h,hx⟩

theorem survivorVolume (hj : 3 ≤ j) (h : t < u) :
    volume.real (kept C j u) ≤ volume.real (freeSet C (j+2) 0 t) :=
  measureReal_mono (keptFree hj h) (measure_ne_top _ _)

#print axioms lowPath
#print axioms highPath
#print axioms keptFree
#print axioms survivorVolume
end
end Signed.Flow
