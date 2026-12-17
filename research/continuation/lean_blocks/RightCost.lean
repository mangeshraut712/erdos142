import OldData
namespace Signed.RightCost
set_option maxRecDepth 18000
set_option maxHeartbeats 80000000

def S : Nat := 1000000000
/-- r in thousandths. a in millionths. Vertical coordinates in billionths. -/
structure Point where
  r : Nat
  a : Nat

def Point.base (v : Point) := 1414*v.a-436000000
def Point.h (v : Point) :=
  let y := source.foldl (fun (n : Int) p =>
    max n (1000000*p.A + (1000*v.r:Nat)*p.B + v.a*p.C)) 0
  ((y.toNat - 1000*v.base) + 999)/1000

def edge (i j : Nat) :=
  let e := [(500,159),(505,151),(520,130),(535,111),(540,105),(555,88),
    (565,77),(580,61),(600,41),(620,22),(640,4),(645,0)]
  let p := e[i]?.getD (649+4*(i-12),0)
  Point.mk p.1 (1169*p.1+1000*p.2+2000*j-324000)

structure Vec where
  x : Nat
  y : Nat
  z : Nat

def Vec.sum (v : Vec) := v.x+v.y+v.z
def Vec.dot (v u : Vec) := v.x*u.x+v.y*u.y+v.z*u.z
def m2 (v u : Vec) := v.sum*u.sum + v.dot u
def m3 (v u w : Vec) :=
  v.sum*u.sum*w.sum + v.dot u*w.sum + u.dot w*v.sum + v.dot w*u.sum +
    2*(v.x*u.x*w.x+v.y*u.y*w.y+v.z*u.z*w.z)

/-- Triangle average after vertical integration with denominator 360*S^3*10^6. -/
def moment (h a s : Vec) :=
  let hs := 30*m2 h s+15*m2 h h
  let hss := 6*m3 h s s + 6*m3 h s h + 2*m3 h h h
  let has := 6*m3 h a s + 3*m3 h a h
  let pos := 278692*120*S*S*h.sum + 1404124*S*hs+396183*hss+1743*6*m3 h a a
  let neg := 75628*30*S*m2 h a + 50737*has
  pos - neg

def within (v : Point) := decide (400000 ≤ v.a ∧ v.a ≤ 600000 ∧
  120000000 ≤ v.base ∧ v.base+v.h ≤ 450000000)

def triangle (x y z : Point) :=
  let h := Vec.mk x.h y.h z.h
  if h.sum = 0 then (true,0) else
    (within x && within y && within z,
     moment h ⟨1000*x.a,1000*y.a,1000*z.a⟩ ⟨x.base,y.base,z.base⟩)

def tile (i j : Nat) :=
  let l := edge i j
  let u := edge i (j+1)
  let m := edge (i+1) j
  let v := edge (i+1) (j+1)
  let a := triangle l u m
  let b := triangle m u v
  (a.1 && b.1, (m.r-l.r)*(a.2+b.2))

def panel (i : Nat) :=
  let tiles := (List.range 56).map (tile i)
  (tiles.all Prod.fst && decide ((edge i 56).h = 0 ∧ (edge (i+1) 56).h = 0),
    (tiles.map Prod.snd).sum)

theorem trial : (panel 0).1 = true := by decide +kernel
#print axioms trial
end Signed.RightCost
