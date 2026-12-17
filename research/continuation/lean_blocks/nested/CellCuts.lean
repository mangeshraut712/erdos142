import MeshVolume
namespace Signed.Step
open RimInput Set
noncomputable section
set_option maxHeartbeats 1300000
local notation "bot" => NestedCheck.bottom
local notation "top" => NestedCheck.top

def start (i : ℕ) := max 140 ((43*(i+1)+29-26960)/30)
def stop (i : ℕ) := min 2000 (991+3*i/2)
variable {i j k : ℕ} {v w a t : ℝ}

theorem ends (h : t ∈ cell i) : (i:ℝ) < 2000*t ∧ 2000*t < i+1 := by
  simp only [cell,mem_Ioo,edge,Nat.cast_add,Nat.cast_one] at h
  constructor <;> linarith [h.1,h.2]

theorem inside (h : t ∈ core i) : t ∈ cell i :=
  ⟨lt_trans (lt_add_of_pos_right _ (by norm_num [trim] : 0 < trim)) h.1,h.2⟩

theorem below (hi : i < 2000) (h : t ∈ cell i) : 0 < t ∧ t < 1 := by
  have e : (i:ℝ)+1 ≤ 2000 := by exact_mod_cast hi
  obtain ⟨l,r⟩ := ends h
  constructor <;> linarith [Nat.cast_nonneg (α:=ℝ) i]

theorem above (hi : 2000 ≤ i) (h : t ∈ core i) : 1 < t := by
  have e : (2000:ℝ) ≤ i := by exact_mod_cast hi
  linarith [(ends (inside h)).1]

theorem cutCell (hi : i < 2000) (hj : j < 2000) (hv : v ∈ cell i) (ha : a ∈ cell j)
    (l : bot i j ≤ k) (r : k < top i j) (ht : t ∈ core k) : common v a t := by
  have hl : 15*j+15 ≤ 10*k+9800+i := by unfold NestedCheck.bottom at l; omega
  have hu : 10*(k+1)+i+1 ≤ 10200+15*j := by unfold NestedCheck.top at r; omega
  have hm : k+1 ≤ 3772 := by unfold NestedCheck.top at r; omega
  have pl := (Nat.cast_le (α:=ℝ)).mpr hl
  have pu := (Nat.cast_le (α:=ℝ)).mpr hu
  have pm := (Nat.cast_le (α:=ℝ)).mpr hm
  push_cast at pl pu pm
  obtain ⟨vl,vr⟩ := below hi hv
  obtain ⟨v0,v1⟩ := ends hv
  obtain ⟨a0,a1⟩ := ends ha
  obtain ⟨t0,t1⟩ := ends (inside ht)
  have tc : (k:ℝ)/2000 + trim < t := ht.1
  refine ⟨⟨by linarith,vr⟩,below hj ha,by linarith [Nat.cast_nonneg (α:=ℝ) k],?_,?_,?_⟩
  · unfold cut; linarith only [pl,a1,v0,tc]
  · unfold cut; linarith only [pu,a0,v1,t1]
  · linarith only [pm,t1]

theorem capCell (ha : a ∈ cell j) (r : k < NestedCheck.cap j) (ht : t ∈ core k) :
    t < cap a := by
  have al := (ends ha).1
  have tu := (ends (inside ht)).2
  unfold NestedCheck.cap at r
  unfold cap
  rcases lt_max_iff.mp r with h|h
  · have p : 2*(k+1) ≤ 1776+3*j := by omega
    have e := (Nat.cast_le (α:=ℝ)).mpr p
    push_cast at e
    exact lt_max_of_lt_left (by linarith)
  · have p : 3000*(k+1) ≤ 1423*2000+4300*j := by omega
    have e := (Nat.cast_le (α:=ℝ)).mpr p
    push_cast at e
    exact lt_max_of_lt_right (by linarith)

theorem outerCell (hi : i < 886) (hv : -1 < v) (hw : w < 0) (ha : a ∈ cell i)
    (ha' : a < cut v w) (l : start i ≤ j) (r : j < stop i) (ht : t ∈ core j) :
    common w a t ∧ 7/100 < t ∧ t < 1 ∧ t < 4955/10000+3*a/2 := by
  unfold start at l
  unfold stop at r
  have l' : 43*(i+1) ≤ 30*j+26960 := by omega
  have r' : 2*(j+1) ≤ 1982+3*i := by omega
  have hl := (Nat.cast_le (α:=ℝ)).mpr l'
  have hr := (Nat.cast_le (α:=ℝ)).mpr r'
  have lm : (140:ℝ) ≤ j := by exact_mod_cast (by omega : 140 ≤ j)
  push_cast at hl hr
  have tc : (j:ℝ)/2000 + trim < t := ht.1
  obtain ⟨tl,tu⟩ := below (by omega : j < 2000) (inside ht)
  obtain ⟨a0,a1⟩ := ends ha
  have tr := (ends (inside ht)).2
  have ts := (ends (inside ht)).1
  have aa := below (by omega : i < 2000) ha
  unfold cut at ha'
  have cap' : t < 4955/10000+3*a/2 := by linarith only [tr,hr,a0]
  refine ⟨⟨⟨by linarith [aa.1],by linarith⟩,aa,tl,?_,?_,by linarith⟩,by linarith,tu,cap'⟩
  · unfold cut; linarith only [ha',hv,a1,hl,tc]
  · unfold cut; linarith only [cap',hw]

#print axioms cutCell
#print axioms capCell
#print axioms outerCell
end
end Signed.Step
