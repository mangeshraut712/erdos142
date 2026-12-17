import Terminal
import GateCore
namespace Signed
open Gate RimInput
noncomputable section
set_option maxHeartbeats 1500000

structure Plane where
  A : ℤ
  B : ℤ
  C : ℤ

def Plane.val (p : Plane) (r a : ℝ) := (p.A+p.B*r+p.C*a)/1000000

def roof : List Plane → ℝ → ℝ → ℝ
  | [], _, a => D0 a
  | p::ps, r, a => max (p.val r a) (roof ps r a)

theorem roof_le (ps : List Plane) (r a s : ℝ) :
    roof ps r a ≤ s ↔ D0 a ≤ s ∧ ∀ p ∈ ps, p.val r a ≤ s := by
  induction ps with
  | nil => simp [roof]
  | cons p ps ih => simp [roof,ih,and_left_comm]

theorem roof_base (ps : List Plane) (r a : ℝ) : D0 a ≤ roof ps r a :=
  ((roof_le ps r a _).mp le_rfl).1

theorem roof_val (ps : List Plane) (r a : ℝ) (p : Plane) (h : p ∈ ps) :
    p.val r a ≤ roof ps r a := ((roof_le ps r a _).mp le_rfl).2 p h

theorem Dmid (a b c s t : ℝ) (e : a+c=2*b) (h : D0 a ≤ s) (g : D0 c ≤ t) :
    D0 b ≤ (s+t)/2 := by
  unfold D0 V at *
  obtain ⟨l,r⟩ := max_le_iff.mp h
  obtain ⟨l',r'⟩ := max_le_iff.mp g
  apply max_le <;> linarith

def Conv (f : ℝ → ℝ → ℝ) := ∀ r a s b t c, r+t=2*s → a+c=2*b →
  2*f s b ≤ f r a+f t c
def Mirror (f : ℝ → ℝ → ℝ) := ∀ r a b v, 0 ≤ r → r < 1/2 →
    0 ≤ a → U r - 1 ≤ a → a+3*r/10 ≤ 68/100 → -r ≤ b → U b ≤ v → v ≤ 1-a →
    2*f ((r+b)/2) ((a+v)/2) ≤ f r a + gate b v

theorem convexRoof (ps : List Plane) : Conv (roof ps) := by
  intro r a s b t c er ea
  suffices roof ps s b ≤ (roof ps r a+roof ps t c)/2 by linarith
  refine (roof_le _ _ _ _).mpr ⟨Dmid _ _ _ _ _ ea (roof_base _ _ _) (roof_base _ _ _),?_⟩
  intro p hp
  have h : p.val r a + p.val t c = 2*p.val s b := by
    rw [show s=(r+t)/2 by linarith,show b=(a+c)/2 by linarith]
    unfold Plane.val
    ring
  linarith only [h,roof_val ps r a p hp,roof_val ps t c p hp]

def domLeft : List Row := [
  ⟨0,1,0,0,0,0,0⟩, ⟨1,-2,0,0,0,0,0⟩, ⟨0,0,1,0,0,0,0⟩,
  ⟨324,-1169,1000,0,0,0,0⟩, ⟨680,-300,-1000,0,0,0,0⟩,
  ⟨0,1,0,1,0,0,0⟩, ⟨-676,0,0,-1169,1000,0,0⟩, ⟨1,0,-1,0,-1,0,0⟩,
  ⟨0,0,0,0,0,1000000,0⟩, ⟨436000,0,-1414000,0,0,1000000,0⟩]
def domRight : List Row := [
  ⟨0,0,0,0,0,0,1⟩, ⟨436000,0,0,0,-1414000,0,1000000⟩,
  ⟨-244280,0,0,-327320,280000,0,1000000⟩,
  ⟨-9168000,0,0,-32732000,-21490000,0,100000000⟩]
def above (p : Plane) : Row := ⟨-p.A,-p.B,-p.C,0,0,1000000,0⟩
def demand (p : Plane) : Row := ⟨-2*p.A-2,-p.B,-p.C,-p.B,-p.C,1000000,1000000⟩
def tests (ps : List Plane) : List Test :=
  ps.map (fun p => (domLeft ++ ps.map above ++ domRight, demand p))

theorem gate_base (b v : ℝ) : D0 v ≤ gate b v :=
  le_add_of_nonneg_right (le_max_left _ _)

theorem right_ok (r a b v s : ℝ) : ∀ R ∈ domRight,
    0 ≤ eval ⟨r,a,b,v,s,gate b v⟩ R := by
  have base := gate_base b v
  have pos := le_max_left (0:ℝ) (V v-1)
  have lb := le_max_right (0:ℝ) (V v-1)
  have hs : D0 v+(55/1000-65/100*D0 v-28/100*(v-U b)) ≤ gate b v :=
    add_le_add le_rfl (le_max_right _ _)
  unfold U D0 V at hs
  unfold D0 V at base
  unfold V at pos lb
  intro R hR
  simp only [domRight,List.mem_cons,List.not_mem_nil,or_false] at hR
  rcases hR with rfl|rfl|rfl|rfl <;> norm_num [eval] <;> linarith

theorem left_ok (r a b v s t : ℝ) (l : 0 ≤ r) (h : r < 1/2) (aa : 0 ≤ a)
    (al : U r - 1 ≤ a) (au : a+3*r/10 ≤ 68/100) (br : -r ≤ b)
    (vb : U b ≤ v) (va : v ≤ 1-a) (ds : D0 a ≤ s) :
    ∀ R ∈ domLeft, 0 ≤ eval ⟨r,a,b,v,s,t⟩ R := by
  unfold U at al vb
  unfold D0 V at ds
  obtain ⟨s0,sv⟩ := max_le_iff.mp ds
  intro R hR
  simp only [domLeft,List.mem_cons,List.not_mem_nil,or_false] at hR
  rcases hR with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl <;> norm_num [eval] <;> linarith

theorem checkedMirror (ps : List Plane) (ok : Gate.Valid (tests ps)) :
    Mirror (roof ps) := by
  intro r a b v l h aa al au br vb va
  let pt : Point := ⟨r,a,b,v,roof ps r a,gate b v⟩
  have yes : ∀ R ∈ domLeft ++ ps.map above ++ domRight, 0 ≤ eval pt R := by
    intro R hR
    rcases List.mem_append.mp hR with g|g
    · rcases List.mem_append.mp g with gl|gp
      · exact left_ok r a b v _ _ l h aa al au br vb va (roof_base ps r a) R gl
      obtain ⟨p,hp,rfl⟩ := List.mem_map.mp gp
      have up := roof_val ps r a p hp
      unfold Plane.val at up
      norm_num [eval,pt,above]
      linarith
    · exact right_ok _ _ _ _ _ R g
  suffices roof ps ((r+b)/2) ((a+v)/2) ≤ (roof ps r a+gate b v)/2 by linarith
  refine (roof_le _ _ _ _).mpr ⟨Dmid a _ v _ _ (by ring) (roof_base ps r a) (gate_base b v),?_⟩
  intro p hp
  have hw := ok _ (List.mem_map_of_mem (f := fun u => (domLeft ++ ps.map above ++ domRight,
    demand u)) hp) pt yes
  change 0 ≤ eval pt (demand p) at hw
  norm_num [eval,pt,demand] at hw
  unfold Plane.val
  linarith only [hw]

#print axioms checkedMirror
end
end Signed
