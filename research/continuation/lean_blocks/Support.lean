import Concrete
namespace Signed
open Gate RimInput
noncomputable section
set_option maxHeartbeats 2000000
structure Segment where
  l : ℤ
  y : ℤ
  r : ℤ
  z : ℤ

def segs : List Segment := [
  ⟨500,159,505,151⟩,⟨505,151,520,130⟩,⟨520,130,535,111⟩,
  ⟨535,111,540,105⟩,⟨540,105,555,88⟩,⟨555,88,565,77⟩,
  ⟨565,77,580,61⟩,⟨580,61,600,41⟩,⟨600,41,620,22⟩,
  ⟨620,22,640,4⟩,⟨640,4,645,0⟩,⟨645,0,1000,0⟩]

def OnSeg (K : Segment) (r a : ℝ) :=
  K.l ≤ 1000*r ∧ 1000*r ≤ K.r ∧
    ((K.r:ℝ)-K.l)*(1000*a-1169*r+324) ≥
      (K.r-1000*r)*K.y+(1000*r-K.l)*K.z

def smallDomain : List Row := [⟨0,1,0,0,0,0,0⟩,⟨1,-2,0,0,0,0,0⟩,
  ⟨0,0,1,0,0,0,0⟩,⟨1,0,-2,0,0,0,0⟩,⟨324,-1169,1000,0,0,0,0⟩]
def leftDomain : List Row := [⟨0,1,0,0,0,0,0⟩,⟨1,-2,0,0,0,0,0⟩,
  ⟨-1,0,2,0,0,0,0⟩,⟨1,0,-1,0,0,0,0⟩]
def rightDomain (old : List Plane) (k : Segment) : List Row :=
  [⟨-k.l,1000,0,0,0,0,0⟩,⟨k.r,-1000,0,0,0,0,0⟩,
   ⟨(k.r-k.l)*324-k.r*k.y+k.l*k.z,-1169*(k.r-k.l)+1000*k.y-1000*k.z,
      1000*(k.r-k.l),0,0,0,0⟩,
   ⟨1,0,-1,0,0,0,0⟩,⟨0,0,0,0,0,1000000,0⟩,⟨436000,0,-1414000,0,0,1000000,0⟩]
    ++ old.map above

def ceilingRow (t : ℤ) (p : Plane) : Row :=
  ⟨564000-t-p.A,-p.B,1414000-p.C,0,0,0,0⟩
def heightRow (p : Plane) : Row := ⟨563999-p.A,-p.B,-p.C,0,0,0,0⟩
def leftRow (p : Plane) : Row := ⟨-436000-p.A,-p.B,1414000-p.C,0,0,0,0⟩
def query (ps : List Plane) (domain : List Row) (f : Plane → Row) : List Test :=
  ps.map (fun p => (domain,f p))

theorem useQuery {ps : List Plane} {domain : List Row} {f : Plane → Row}
    (h : Gate.Valid (query ps domain f)) {pt : Point}
    (inside : ∀ R ∈ domain, 0 ≤ eval pt R)
    (p : Plane) (hp : p ∈ ps) : 0 ≤ eval pt (f p) :=
  h _ (List.mem_map_of_mem (f := fun q => (domain,f q)) hp) pt inside

def Bound (old : List Plane) (t : ℝ) (f : ℝ → ℝ → ℝ) :=
  (∀ r a, 0 ≤ r → r ≤ 1/2 → 0 ≤ a → a ≤ 1/2 → U r-1 ≤ a →
    f r a ≤ 563999/1000000 ∧ f r a ≤ V a-t/1000000) ∧
  (∀ r a, 0 ≤ r → r ≤ 1/2 → 1/2 ≤ a → a ≤ 1 → f r a ≤ D0 a) ∧
  (∀ r a, a ≤ 1 → ∀ k ∈ segs, OnSeg k r a → f r a ≤ roof old r a)

theorem boundRoof (ps old : List Plane) (t : ℤ) (tl : t ≤ 500000)
    (ceil : Gate.Valid (query ps smallDomain (ceilingRow t)))
    (height : Gate.Valid (query ps smallDomain heightRow))
    (left : Gate.Valid (query ps leftDomain leftRow))
    (right : ∀ k ∈ segs, Gate.Valid (query ps (rightDomain old k) above)) :
    Bound old t (roof ps) := by
  refine ⟨?_,?_,?_⟩
  · intro r a l h al ah u
    unfold U at u
    have ins : ∀ R ∈ smallDomain, 0 ≤ eval ⟨r,a,0,0,0,0⟩ R := by
      intro R hr
      simp only [smallDomain,List.mem_cons,List.not_mem_nil,or_false] at hr
      rcases hr with rfl|rfl|rfl|rfl|rfl <;> norm_num [Gate.eval] <;> linarith
    have t' : (t:ℝ) ≤ 500000 := by exact_mod_cast tl
    constructor
    · apply (roof_le _ _ _ _).mpr
      constructor
      · unfold D0 V; apply max_le <;> linarith
      intro p hp
      have g := useQuery height ins p hp
      norm_num [heightRow,Gate.eval] at g
      unfold Plane.val
      linarith
    · apply (roof_le _ _ _ _).mpr
      constructor
      · unfold D0 V; apply max_le <;> linarith
      intro p hp
      have g := useQuery ceil ins p hp
      norm_num [ceilingRow,Gate.eval] at g
      unfold Plane.val V
      linarith
  · intro r a l h al ah
    have ins : ∀ R ∈ leftDomain, 0 ≤ eval ⟨r,a,0,0,0,0⟩ R := by
      intro R hr
      simp only [leftDomain,List.mem_cons,List.not_mem_nil,or_false] at hr
      rcases hr with rfl|rfl|rfl|rfl <;> norm_num [Gate.eval] <;> linarith
    refine (roof_le _ _ _ _).mpr ⟨le_rfl,?_⟩
    intro p hp
    have g := useQuery left ins p hp
    norm_num [leftRow,Gate.eval] at g
    apply le_trans _ (le_max_right _ _)
    unfold Plane.val V
    linarith
  · rintro r a ah k hk ⟨kl,kr,kg⟩
    let pt : Point := ⟨r,a,0,0,roof old r a,0⟩
    have base := roof_base old r a
    have ins : ∀ R ∈ rightDomain old k, 0 ≤ eval pt R := by
      intro R hr
      rcases List.mem_append.mp hr with e|e
      · unfold D0 V at base
        obtain ⟨q,w⟩ := max_le_iff.mp base
        simp only [List.mem_cons,List.not_mem_nil,or_false] at e
        rcases e with rfl|rfl|rfl|rfl|rfl|rfl <;> norm_num [Gate.eval,pt] <;> linarith
      · obtain ⟨p,hp,rfl⟩ := List.mem_map.mp e
        have up := roof_val old r a p hp
        unfold Plane.val at up
        norm_num [Gate.eval,pt,above]
        linarith
    refine (roof_le _ _ _ _).mpr ⟨base,?_⟩
    intro p hp
    have g := useQuery (right k hk) ins p hp
    norm_num [Gate.eval,pt,above] at g
    unfold Plane.val
    linarith

#print axioms boundRoof
end
end Signed
