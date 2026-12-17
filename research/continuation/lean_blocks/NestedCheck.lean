import Minorants
namespace Signed.NestedCheck
open Signed.Profiles Signed.Scalar

def bottom (i j : Nat) := (15*j+24-i)/10-980
def top (i j : Nat) := min 3772 ((10200+15*j-i-1)/10)
def cap (j : Nat) := max (888+3*j/2) ((1423*2000+4300*j)/3000)
def base (i k : Nat) :=
  let t := k%100
  let j := k/100
  10*((100-t)*pRow[j]?.getD 0 + t*pRow[j+1]?.getD 0) + (1999-i)*(1999-k)/50
def primitive (f : Nat → Nat) (endIndex : Nat) : Array Nat := Id.run do
  let mut p := #[0]
  let mut v := 0
  for k in [:endIndex] do
    v := v+f k
    p := p.push v
  return p
def extend (p : Array Nat) (k : Nat) :=
  p[min 2000 k]?.getD 0 + 1420000*(k-2000)
def weight (v : Nat) := 500*v/(563*2000) - 1
def band (p : Array Nat) (a b : Nat) :=
  weight (extend p b - extend p a)
def inner (p : Array (Array Nat)) (i j : Nat) :=
  if i < 200 ∧ 1320 ≤ j then 0 else
  band (p[j]?.getD #[]) (bottom i j) (min (cap j) (top i j))
def outer (e : Array (Array Nat)) (i : Nat) : Nat := Id.run do
  let l := max 140 ((43*(i+1)+29-26960)/30)
  let u := min 2000 (991+3*i/2)
  let mut s := 0
  for j in [l:u] do
    s := s+band (e[j]?.getD #[]) (bottom i j) (top i j)
  return weight s

def compute (n : Nat) : Array Nat := Id.run do
  let mut rows := #[]
  for i in [:2000] do
    rows := rows.push (primitive (base i) 2000)
  let mut e := #[]
  for i in [:2000] do
    e := e.push (if i < 140 then #[] else primitive (inner rows i) 2000)
  let mut g := #[]
  for i in [:n] do
    g := g.push (outer e i)
  return g

def valid (a : Array Nat) : Bool :=
  a.size == 886 && (List.range 886).all fun i => a[i]? == some (Gval i)

theorem indexBounds (i j : Nat) (hi : i < 886)
    (hj : max 140 ((43*(i+1)+29-26960)/30) ≤ j) (hu : j < min 2000 (991+3*i/2)) :
    140 ≤ j ∧ j < 2000 ∧ top i j ≤ 3772 ∧ bottom i j ≤ 2000 ∧
    (j < 200 → top i j ≤ 1320) := by
  unfold top bottom
  omega

theorem floorValid (i j : Nat) (hi : i < 2000) (hj : j < 2000) :
    bottom i j ≤ 2020 ∧ 0 < top i j ∧ top i j ≤ 3772 ∧ cap j ≤ 3886 := by
  unfold top bottom cap
  omega

#print axioms indexBounds
#print axioms floorValid
end Signed.NestedCheck
