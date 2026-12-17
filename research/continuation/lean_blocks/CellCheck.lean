import FormData
namespace Signed.OrdinaryCells

def cutoff (f : Form) (r a : Nat) : Int :=
  10000*f.c + f.r*(r + if f.r < 0 then 1 else 0) + f.a*(a + if f.a < 0 then 1 else 0)

/-- Height plus one, in millionths. -/
def knot (r a : Nat) (forms : List Form) : Nat :=
  let start : Int := max 0 ((1414000: Int)*a-4360000000)
  (forms.foldl (fun v f => max v (cutoff f r a)) start).toNat / 10000

/-- Maximize at a valid knot or where L(p)+2p first reaches V+2. -/
def endpoint (v l r p q : Nat) :=
  let rise := (2*q+r)-(2*p+l)
  if v ≤ l+2*p then l
  else if v ≤ r+2*q ∧ r < l ∧ 0 < rise then
    (l*(r+2*q-v)+r*(v-l-2*p))/rise
  else 0

def tops (a r v : Nat) : Nat × Nat × Nat := Id.run do
  let mut best := 0
  let mut left := 0
  let mut l := 0
  let mut p := 0
  let mut slack := 1000000
  for (q,forms) in charts do
    let u := knot r a forms
    if q = 0 then left := u else
      slack := min slack ((2*q+u)-(2*p+l))
      best := max best (endpoint (v+3) l u p q)
    p := q
    l := u
  if v+3 ≤ l+2*p then best := max best l
  return ((best-1)/100,(left-1)/100,slack)

def widths : List (Nat × Nat) :=
  [(500,159),(505,151),(520,130),(535,111),(540,105),(555,88),
    (565,77),(580,61),(600,41),(620,22),(640,4),(645,0)]

def admits (h r : Nat) :=
  widths.any fun (p,q) =>
    decide (h*(10000*p+1000*r) ≥ 10000000*(10000*p-1000*r+2*r*q))

def cell (x y : Array Nat) (a i : Nat) :=
  let t := 2*(a%100)+1
  let u := 2*(i%10)+1
  let k := i/10
  let row := fun (z : Array Nat) => (20-u)*z[k]?.getD 0+u*z[k+1]?.getD 0
  (200-t)*row x + t*row y

def sums (x y : Array Nat) (a : Nat) : Array Nat := Id.run do
  let mut s := #[0]
  let mut b := 0
  for i in [:5640] do
    b := b+cell x y a i
    s := s.push b
  return s

structure Totals where
  rects : Nat := 0
  n1 : Nat := 0
  n2 : Nat := 0
  credit : Nat := 0
  slack : Nat := 1000000
  highest : Nat := 0
  deriving Repr

def compute (x : Array (Array Nat)) (n : Nat) : Totals := Id.run do
  let mut rects := 0
  let mut n1 := 0
  let mut n2 := 0
  let mut credit := 0
  let mut slack := 1000000
  let mut high := 0
  for a in [:n] do
    let accum := sums (x[a/100]?.getD #[]) (x[a/100+1]?.getD #[]) a
    let v := 564000+(1414*(a+1)+9)/10
    let bot := (v+101-1000000)/100
    for r in [:5000] do
      if 1000*a+3240000 < 1169*(r+1) then break
      let h := 1000*a+3240000-1169*(r+1)
      rects := rects+1
      let (u,w,sl) := tops a r v
      slack := min slack sl
      let b := if admits h r then w else 0
      high := max high (max u b)
      n1 := n1+(u-bot)
      n2 := n2+(b-bot)
      let pay := fun j => accum[j]?.getD 0 - accum[bot]?.getD 0
      credit := credit + pay u + 2*pay b
  return ⟨rects,n1,n2,credit,slack,high⟩

def awarded (t : Totals) := t.credit * 1000000000 / (4000 * 64 * 10^12 * 562123001)

theorem index (a i : Nat) (ha : a < 5000) (hi : i < 5640) :
    a/100+1 ≤ 50 ∧ i/10+1 ≤ 564 ∧ 2*(a%100)+1 < 200 ∧ 2*(i%10)+1 < 20 := by omega
#print axioms index

end Signed.OrdinaryCells
