import Paths

namespace Signed
open RimInput
noncomputable section

structure Input where
  T : Fam
  P : Fam
  D : Fam
  F : Set Word

structure Valid (A : Input) : Prop where
  tSafe : Safe A.T
  pSafe : Safe A.P
  deep : Safe A.D
  inc : ∀ v w, 1 < w → A.P v w ⊆ A.T v w
  tThin : ∀ v, Thin (pack (A.T v))
  pThin : ∀ v, Thin (pack (A.P v))
  free : Thin A.F

inductive Kind where
  | first | plain | signed | terminal
  deriving DecidableEq

def raw : Kind → ℝ → ℝ → ℝ
  | .first, _, w => 1/2+w
  | .plain, v, w => cut v w
  | .signed, v, w => cut v w
  | .terminal, _, w => V w

theorem affine (k : Kind) {u v w a b c : ℝ} (hv : u+w=2*v) (h : a+c=4+2*b) :
    raw k u (a-2) + raw k w (c-2) = 2*raw k v b := by
  cases k <;> simp only [raw,cut,V] <;> linarith

def rule (j : ℕ) (k : Kind) (u : ℝ) : Rule :=
  if 4 ≤ j ∧ (k = .signed ∨ k = .plain) ∧ 1886/1000 < u
  then Offset (2-u) else ordinary (min 2 u)

theorem rule_ok (j : ℕ) (k : Kind) (u : ℝ) : GoodRule (rule j k u) := by
  unfold rule
  split
  · exact offset_ok _
  · exact ordinary_ok _

def child (A : Input) (k : Kind) (w t : ℝ) : Set Word :=
  if t < 0 then A.P w t else if t < 1 then A.T w t else
    if k = .signed then {p | ∃ u ∈ A.F, p = u + push (shear t) 0} else A.F

theorem childThin {A : Input} (h : Valid A) (k : Kind) (w t : ℝ) :
    Thin (child A k w t) := by
  unfold child
  split
  · exact sliceThin (h.pThin w) t
  split
  · exact sliceThin (h.tThin w) t
  split
  · exact translated h.free _
  · exact h.free

def High (A : Input) (j : ℕ) (k : Kind) (v a : ℝ) (x : Word) : Prop :=
  ∃ t p, x = push t p ∧ p ∈ A.P (a-2) t ∧ raw k v (a-2) ≤ t ∧ t < 3 ∧
    (k = .signed → 9 ≤ j → 1 < t → RightPath A.D a t p)

def Low (A : Input) (j : ℕ) (k : Kind) (v a : ℝ) (x : Word) : Prop :=
  ∃ (t : ℝ) (i : ℤ) (p : Word), x = lpush t i p ∧
    rule j k (raw k v a) t i ∧ p ∈ child A k a t ∧
    -41/100 < t ∧ t < raw k v a ∧
    (a < 0 → k = .signed ∧ 0 ≤ t ∧ (t < 443/1000 → 9 ≤ j ∧ CenterPath A.D t p)) ∧
    (k = .signed → 0 ≤ a →
      ((i = 0 ∧ cut v a - 145/100 ≤ t ∧ t < 1886/1000) ∨
        (i = 1 ∧ cut v a + 1 ≤ t+2*i ∧ t+2*i < 3886/1000)) ∧
      (9 ≤ j → i = 0 → 1 < t → LeftPath A.D t p))

/-- A containing set for the score calculation. Gaps may be deleted for
the measure calculation. The path requirements retain the reached branches. -/
def layer (A : Input) (j : ℕ) (k : Kind) : Fam :=
  fun v a => {x | -1 ≤ v ∧ v ≤ 1 ∧ -41/100 < a ∧ a < 3 ∧
    ((a < 1 ∧ Low A j k v a x) ∨ (1 < a ∧ High A j k v a x))}

theorem doubleHigh {A : Input} (h : Valid A) {j : ℕ} {k : Kind}
    {u v w a b c : ℝ} {x y z : Word} (hv : u+w=2*v)
    (hx : High A j k u a x) (hy : Low A j k v b y) (hz : High A j k w c z)
    (he : x+z=y+y) (e : a+c=4+2*b) : False := by
  obtain ⟨s,p,rfl,hp,sl,su,_⟩ := hx
  obtain ⟨t,i,q,rfl,_,hq,tl,tu,_,_⟩ := hy
  obtain ⟨r,l,rfl,hl,rl,ru,_⟩ := hz
  obtain ⟨m,eq⟩ := center he
  have gt : 2*t < s+r := by linarith [affine k hv e]
  obtain ⟨carry,lt⟩ := positive su (by linarith : -1<t) ru gt m
  have mid : (a-2)+(c-2)=2*b := by linarith
  simp only [child,ite_eq_left lt] at hq
  split at hq
  · exact h.pSafe mid hp hq hl eq carry
  · exact h.tSafe mid (h.inc _ _ (by linarith : 1<s) hp) hq
        (h.inc _ _ (by linarith : 1<r) hl) eq carry

theorem mixed {A : Input} (h : Valid A) {j : ℕ} {k : Kind}
    {u v w a b c : ℝ} {x y z : Word} (hv : u+w=2*v)
    (ha : a < 1) (hb : -41/100 < b) (hc : c < 3)
    (hx : Low A j k u a x) (hy : Low A j k v b y) (hz : High A j k w c z)
    (he : x+z=y+y) (e : a+c=4+2*b) : False := by
  obtain ⟨t,i,p,rfl,_,_,_,_,_,ll⟩ := hx
  obtain ⟨τ,l,q,rfl,_,_,_,tup,hneg,_⟩ := hy
  obtain ⟨r,o,rfl,_,rl,ru,hr⟩ := hz
  obtain ⟨rfl,nonneg,deep⟩ := hneg (by linarith)
  obtain ⟨br,left⟩ := ll rfl (by linarith)
  obtain ⟨m,eq⟩ := center he
  have al : (cut u a - 145/100 ≤ t+2*i ∧ t+2*i < 1886/1000) ∨
      (cut u a + 1 ≤ t+2*i ∧ t+2*i < 3886/1000) := by
    rcases br with ⟨rfl,lo,hi⟩ | ⟨_,lo,hi⟩
    · left
      simpa using And.intro lo hi
    · exact Or.inr ⟨lo,hi⟩
  obtain ⟨co,lt,rz,small⟩ := mixed_start u v w a b c (t+2*i) τ r hv
    (by linarith) ⟨nonneg,tup⟩ al ⟨rl,ru⟩ m
  obtain ⟨dj,cn⟩ := deep small
  rcases br with ⟨rfl,_,hi⟩ | ⟨_,high,_⟩
  · norm_num at co lt
    exact paths h.deep hc ⟨hi,co,ru⟩ (left dj rfl (by linarith)) cn
      (hr rfl dj (by linarith)) eq
  · change cut w (c-2) ≤ r at rl
    change τ < cut v b at tup
    unfold cut at high rl tup
    linarith

theorem layerSafe {A : Input} (h : Valid A) (j : ℕ) (k : Kind) :
    Safe (layer A j k) := by
  intro u v w a b c x y z hv hx hy hz he e
  obtain ⟨_,_,_,ha,X⟩ := hx
  obtain ⟨_,_,hb,_,Y⟩ := hy
  obtain ⟨_,_,_,hc,Z⟩ := hz
  rcases Y with ⟨_,Y⟩|⟨hi,_⟩
  · rcases X with ⟨l,X⟩|⟨_,X⟩ <;> rcases Z with ⟨r,Z⟩|⟨_,Z⟩
    · linarith
    · exact mixed h hv l hb hc X Y Z he e
    · exact mixed h (by linarith : w+u=2*v) r hb ha Z Y X
        ((add_comm z x).trans he) (by linarith)
    · exact doubleHigh h hv X Y Z he e
  · linarith

theorem layerThin {A : Input} (h : Valid A) (j : ℕ) (k : Kind) (v : ℝ) :
    Thin (pack (layer A j k v)) := by
  apply recurrent _ ((layerSafe h j k).fixed v)
  · intro a ha
    refine ⟨_,h.pThin (a-2),?_⟩
    rintro x ⟨_,_,_,_,⟨lo,_⟩|⟨_,t,p,rfl,hp,_⟩⟩
    · linarith
    · exact ⟨t,p,hp,rfl⟩
  · intro a ha
    refine ⟨_,_,rule_ok j k (raw k v a),childThin h k a,?_⟩
    rintro x ⟨_,_,_,_,⟨_,t,i,p,rfl,hr,hp,_⟩|⟨hi,_⟩⟩
    · exact ⟨t,i,hr,p,hp,rfl⟩
    · linarith
  · rintro a ⟨x,_,_,lo,hi,_⟩
    exact ⟨by linarith,hi⟩

#print axioms layerSafe
#print axioms layerThin
end
end Signed
