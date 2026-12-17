import StartLift
import Inclusion
import CellCheck
import SameForms
namespace Signed.Lower
open AllLengths RimInput MeasureTheory Set Flow
noncomputable section
set_option maxHeartbeats 2000000

abbrev Bit := ℤ × ℤ × ℤ
abbrev Region := ℝ × ℝ × ℝ

def triple (n : ℕ) (k : Bit) (z : ℝ × ℝ × ℝ × Torus n) :=
  insert (n+2) (ang (z.1+2*k.1),insert (n+1)
    (ang (z.2.1+2*k.2.1),insert n (ang (z.2.2.1+2*k.2.2),z.2.2.2)))

theorem tripleOpen (n : ℕ) (k : Bit) : IsOpenMap (triple n k) := by
  have o (i : ℤ) : IsOpenMap (fun t => ang (t+2*i)) :=
    ang_open.comp (Homeomorph.addRight (2*(i:ℝ))).isOpenMap
  exact (insert_open _).comp ((o k.1).prodMap ((insert_open _).comp
    ((o k.2.1).prodMap ((insert_open _).comp ((o k.2.2).prodMap IsOpenMap.id)))))

def branch (k : Bit) (r a s : ℝ) : Prop :=
  k.1 ≠ 0 → r < 1/2 ∧
    ((k.2.1 = 0 ∧ ∀ p ∈ knots, 1+a-U r <
      (p.1/1000-r+2*r*(p.2/1000))/(p.1/1000+r)) ∨
     (k.2.1 = 0 ∧ a < 1/2 ∧ s < concrete.E 0 r a) ∨
     (k.2.1 = 1 ∧ a < 1/2 ∧ k.2.2 = 0 ∧ ∃ w : ℝ, (V a-s)/2 < w ∧
       w ≤ 1/2 ∧ s < concrete.E w r a))

def allowed (k : Bit) : Set Region := {z |
  let r := z.1
  let a := z.2.1
  let s := z.2.2
  0 < r ∧ r < 1 ∧ 0 < a ∧ a < 1 ∧ U r-1 < a ∧ a < U r ∧
  -218/1000 < s ∧ V a-1 < s ∧ s < V a ∧
  (1/2 ≤ r → (∃ g ∈ segs, OnSeg g r a) ∧ roof old r a ≤ s) ∧ branch k r a s}

theorem bits {k : Bit} (h : k ∈ Assembly.bits) :
    (0 ≤ k.1 ∧ k.1 ≤ 1) ∧ (0 ≤ k.2.1 ∧ k.2.1 ≤ 1) ∧ (0 ≤ k.2.2 ∧ k.2.2 ≤ 1) := by
  simp only [Assembly.bits,Finset.mem_insert,Finset.mem_singleton] at h
  rcases h with rfl|rfl|rfl|rfl|rfl|rfl|rfl <;> norm_num

theorem point {k : Bit} (hk : k ∈ Assembly.bits) {n : ℕ} (hn : 0 < n)
    {r a s : ℝ} {x : Torus n} (h : (r,a,s) ∈ allowed k)
    (p : (a,s,x) ∈ entrance concrete n .terminal) :
    pad (triple n k (r,a,s,x)) ∈ piece concrete (tower concrete (n+1)).Z
      (tower concrete (n+1)).prev k := by
  simp only [allowed,mem_ofPred_eq] at h
  obtain ⟨rl,rr,al,ar,au,ua,sl,ls,su,del,br⟩ := h
  obtain ⟨hi,hj,hm⟩ := bits hk
  have hsite : (r,a,s,x) ∈ lowSite concrete n .terminal :=
    ⟨⟨by linarith,rr⟩,⟨al,ar⟩,⟨by change V a < 2; unfold V; linarith,
      Or.inl ⟨by decide,by decide⟩⟩,by linarith,⟨ls,su⟩,p⟩
  have z : lpush s k.2.2 (pad x) ∈ (tower concrete (n+1)).Z r a := by
    rw [tower]
    simp only [advance,ite_eq_right (by omega : n+2 ≠ 2)]
    exact low_push hm hsite
  obtain ⟨w,wb⟩ : ∃ w : ℝ, k.1 ≠ 0 → r < 1/2 ∧ Addition
      ⟨r,k.1,a,k.2.1,s,k.2.2,pad x,w⟩ := by
    by_cases e : k.1 = 0
    · exact ⟨0,fun h => (h e).elim⟩
    obtain ⟨l,g⟩ := br e
    rcases g with q|q|⟨j,b,c,w,d,f,g⟩
    · exact ⟨0,fun _ => ⟨l,Or.inl q⟩⟩
    · exact ⟨0,fun _ => ⟨l,Or.inr (Or.inl q)⟩⟩
    · exact ⟨w,fun _ => ⟨l,Or.inr (Or.inr ⟨j,b,c,d,f,g⟩)⟩⟩
  let y : LowPoint := ⟨r,k.1,a,k.2.1,s,k.2.2,pad x,w⟩
  have c : Cuts (tower concrete (n+1)).Z (tower concrete (n+1)).prev y :=
    ⟨⟨rl.le,rr⟩,hi,⟨al.le,au.le,ua⟩,hj,hm,fun _ => ⟨ls.le,su,sl.le⟩,
     by rw [ite_eq_left (show y.a < 1 from ar)]; exact z,
     fun h => ⟨(del h).1,fun _ => (del h).2⟩,fun h => ⟨(wb h).1,ar,(wb h).2⟩⟩
  refine ⟨y,⟨cuts_admit c,?_⟩,?_⟩
  · unfold code
    rw [ite_eq_left (show y.a < 1 from ar)]
  · simp only [triple,pad_insert]
    rfl

theorem interiorPoint {k : Bit} (hk : k ∈ Assembly.bits) {n : ℕ} (hn : 0 < n)
    {r a s : ℝ} {x : Torus n} (h : (r,a,s) ∈ interior (allowed k))
    (p : (a,s,x) ∈ entrance concrete n .terminal) :
    triple n k (r,a,s,x) ∈ Assembly.lower (n+1) k := by
  let A := {z : ℝ × ℝ × ℝ × Torus n | (z.1,z.2.1,z.2.2.1) ∈ interior (allowed k)
      ∧ z.2 ∈ entrance concrete n .terminal}
  have op : IsOpen A := (isOpen_interior.preimage
    (show Continuous (fun z : ℝ × ℝ × ℝ × Torus n => (z.1,z.2.1,z.2.2.1)) by fun_prop)).inter
      ((entrance_open _ _ _).preimage continuous_snd)
  have sub : triple n k '' A ⊆ Assembly.lower (n+1) k := by
    refine interior_maximal ?_ (tripleOpen n k A op)
    rintro _ ⟨⟨b,v,t,q⟩,⟨u,g⟩,rfl⟩
    exact point hk hn (interior_subset u) g
  exact sub ⟨(r,a,s,x),⟨h,p⟩,rfl⟩

#print axioms point
#print axioms interiorPoint
end
end Signed.Lower
