import Merge

namespace Signed
open RimInput
noncomputable section
set_option maxHeartbeats 800000

def D0 (v : ℝ) := max 0 (V v-1)
def gate (b v : ℝ) := D0 v + max 0 (55/1000-65/100*D0 v-28/100*(v-U b))

structure Chart where
  E : ℝ → ℝ → ℝ → ℝ
  κ : ℝ → ℝ
  kn : ∀ u, 0 ≤ κ u
  conv : ∀ p r a s b t c, r+t=2*s → a+c=2*b → 2*E p s b ≤ E p r a+E p t c
  mirror : ∀ p r a b v, 0 ≤ p → p ≤ 1/2 → 0 ≤ r → r < 1/2 →
    0 ≤ a → U r - 1 ≤ a → a+3*r/10 ≤ 68/100 → -r ≤ b → U b ≤ v → v ≤ 1-a →
    2*E p ((r+b)/2) ((a+v)/2) ≤ E p r a + gate b v

structure LowPoint where
  r : ℝ
  i : ℤ
  a : ℝ
  j : ℤ
  s : ℝ
  k : ℤ
  p : Word
  witness : ℝ

namespace LowPoint
def rest (x : LowPoint) := lpush x.s x.k x.p
def out (x : LowPoint) := lpush x.r x.i (lpush x.a x.j x.rest)
def h (x : LowPoint) := 1+x.a-U x.r
def q (x : LowPoint) := V x.a-x.s
def θ (x : LowPoint) := (1+x.h)/2
def phi (x : LowPoint) (C : Chart) (t : ℝ) :=
  if x.a < 1 then max 0 (C.E t x.r x.a-x.s) else 0
def psi (x : LowPoint) (C : Chart) (u : ℝ) := max 0 (u-x.h-C.κ u*x.r)
end LowPoint

structure Admit (C : Chart) (Z : Fam) (F : Set Word) (x : LowPoint) : Prop where
  r : 0 ≤ x.r ∧ x.r < 1
  i : 0 ≤ x.i ∧ x.i ≤ 1
  a : 0 ≤ x.a ∧ U x.r-1 ≤ x.a ∧ x.a < U x.r
  j : 0 ≤ x.j ∧ x.j ≤ 1
  k : 0 ≤ x.k ∧ x.k ≤ 1
  win : x.a < 1 → V x.a-1 ≤ x.s ∧ x.s < V x.a ∧ -218/1000 ≤ x.s
  next : x.rest ∈ (if x.a < 1 then Z x.r x.a else F)
  support : ∀ t, 0 ≤ t → t ≤ 1/2 → 0 < x.phi C t →
    x.r < 1/2 ∧ x.a < 1/2 ∧ t < x.q
  vanish : ∀ u, 0 < x.psi C u → x.r < 1/2
  extra : x.i ≠ 0 → x.r < 1/2 ∧ x.a < 1 ∧
    ((x.j = 0 ∧ x.a+3*x.r/10 ≤ 68/100 ∧
        (0 < x.psi C x.θ ∨ 0 < x.phi C 0)) ∨
     (x.j = 1 ∧ x.a < 1/2 ∧ x.k = 0 ∧ x.s ≤ 563999/1000000 ∧
      x.q/2 < x.witness ∧ x.witness ≤ 1/2 ∧ 0 < x.phi C x.witness))

def HSet (Z : Fam) : Set Word :=
  {x | ∃ (b v s : ℝ) (l : ℤ) (p : Word), x = push (2+b) (push v (lpush s l p)) ∧
    (-1 < b ∧ b < 1) ∧ (U b ≤ v ∧ v < 3) ∧ lpush s l p ∈ Z b v ∧
    (v < 1 → (V v-1 ≤ s ∧ s < V v) ∧ (0 ≤ l ∧ l ≤ 1) ∧
      (-1/2 ≤ b → gate b v ≤ s)) ∧
    (1 < v → l = 0 ∧ -41/100 < s ∧ s < 3 ∧ V (v-2) ≤ s)}

def terminal (C : Chart) (Z : Fam) (F : Set Word) :=
  (LowPoint.out '' {x | Admit C Z F x}) ∪ HSet Z

variable {C : Chart} {Z : Fam} {F : Set Word} {x y z : LowPoint}

theorem low_mid (hx : Admit C Z F x) (hy : Admit C Z F y) (hz : Admit C Z F z)
    (e : x.out+z.out=y.out+y.out) :
    x.r+z.r=2*y.r ∧ x.a+z.a=2*y.a ∧
    (x.a < 1 → y.a < 1 → z.a < 1 → x.s+z.s=2*y.s) := by
  obtain ⟨mr,m⟩ := heads e
  obtain ⟨ma,m'⟩ := heads m
  have re := (signedMidpoint 1 1 1 _ _ _ _ _ _ (by norm_num)
    ⟨by linarith [hx.r.1],hx.r.2⟩ ⟨by linarith [hy.r.1],hy.r.2⟩
    ⟨by linarith [hz.r.1],hz.r.2⟩ hx.i hz.i mr).1
  have ua : U x.r+U z.r=2*U y.r := by unfold U; linarith
  have ae := (signedMidpoint _ _ _ _ _ _ _ _ _ ua hx.a.2 hy.a.2 hz.a.2 hx.j hz.j ma).1
  refine ⟨re,ae,fun l m r => ?_⟩
  have vs : V x.a+V z.a=2*V y.a := by unfold V; linarith
  exact (signedMidpoint _ _ _ _ _ _ _ _ _ vs
    ⟨(hx.win l).1,(hx.win l).2.1⟩ ⟨(hy.win m).1,(hy.win m).2.1⟩
    ⟨(hz.win r).1,(hz.win r).2.1⟩ hx.k hz.k (heads m').1).1

theorem highThin (hZ : ∀ r, Thin (pack (Z r))) : Thin (HSet Z) := by
  let B : Slices := fun w => {x | 1 < w ∧ w < 3 ∧ x ∈ pack (Z (w-2))}
  have h : Thin (pack B) := by
    apply outside
    · rintro a ⟨x,l,r,_⟩
      exact ⟨by linarith,r⟩
    · rintro a b c x y z ⟨_,ha,_⟩ ⟨hb,_⟩ ⟨_,hc,_⟩ _ eq
      linarith
    · exact fun w => (hZ _).sub (fun _ h => h.2.2)
  apply h.sub
  rintro x ⟨b,v,s,l,p,rfl,⟨bl,br⟩,_,mem,_⟩
  refine ⟨2+b,_,⟨by linarith,by linarith,?_⟩,rfl⟩
  rw [show 2+b-2=b by ring]
  exact ⟨v,_,mem,rfl⟩

theorem lowThin (C : Chart) (hZ : ∀ r, Thin (pack (Z r))) (hF : Thin F) :
    Thin (LowPoint.out '' {x | Admit C Z F x}) := by
  let T (r a : ℝ) := if a < 1 then Z r a else F
  have input (r a) : Thin (T r a) := by
    unfold T
    split
    · exact sliceThin (hZ r) a
    · exact hF
  have h := lifted (ordinary_ok 1) (fun r => lifted (ordinary_ok (U r)) (input r))
  apply h.sub
  rintro _ ⟨x,hx,rfl⟩
  change Admit C Z F x at hx
  exact ⟨x.r,x.i,⟨by linarith [hx.r.1],hx.r.2,hx.i⟩,_,
    ⟨x.a,x.j,⟨hx.a.2.1,hx.a.2.2,hx.j⟩,_,hx.next,rfl⟩,rfl⟩

theorem HH (nw : Safe Z) (hy : Admit C Z F y)
    {u w : Word} (hu : u ∈ HSet Z) (hw : w ∈ HSet Z) : u+w ≠ y.out+y.out := by
  rintro he
  obtain ⟨b,v,s,i,p,rfl,⟨bl,br⟩,⟨vu,v3⟩,hp,_⟩ := hu
  obtain ⟨d,t,a,j,q,rfl,⟨dl,dr⟩,⟨tu,t3⟩,hq,_⟩ := hw
  obtain ⟨mr,e⟩ := center he
  obtain ⟨ma,eq⟩ := center e
  have inv := outerCenter (2+b) y.r (2+d) ⟨by linarith,by linarith⟩ hy.r
    ⟨by linarith,by linarith⟩ mr
  have rel : b+d=2*y.r := by linarith
  have lt : 2*y.a < v+t := by
    have e' : U b + U d = 2*U y.r := by unfold U; linarith
    linarith [hy.a.2.2]
  obtain ⟨co,ay,_⟩ := force_wrap v y.a t v3 hy.a.1 t3 lt ma
  have input := hy.next
  rw [ite_eq_left ay] at input
  exact nw rel hp input hq eq co

#print axioms lowThin
#print axioms highThin
#print axioms HH
end
end Signed
