import NestedCheck
namespace Signed.Fast
open Signed.NestedCheck

def digit (a k : Nat) := (a >>> (32*k)) % 4294967296
def good (a : Nat) (f : Nat → Nat) (k : Nat) := digit a (k+1) == digit a k + f k
def audit (a : Nat) (f : Nat → Nat) :=
  (digit a 0 == 0) && (List.range 2000).all (good a f)
def rawSum (c : Nat → Nat) (lin j k : Nat) :=
  digit (c ((1999-j)%50)) k + (1999-j)/50 * digit lin k
def extendB (c : Nat → Nat) (lin j k : Nat) :=
  rawSum c lin j (min 2000 k) + 1420000*(k-2000)
def innerAt (c : Nat → Nat) (lin i j : Nat) :=
  if i < 200 ∧ 1320 ≤ j then 0 else
  weight (extendB c lin j (min (cap j) (top i j)) - extendB c lin j (bottom i j))
def extendE (a k : Nat) := digit a (min 2000 k) + 1420000*(k-2000)
def midAt (a i j : Nat) := weight (extendE a (top i j) - extendE a (bottom i j))
def link (m : Nat → Nat) (a j : Nat) :=
  (List.range 178).all fun q =>
    digit (m (j+1)) q == digit (m j) q + midAt a (5*q) j
def block (c : Nat → Nat) (lin : Nat) (m : Nat → Nat) (g a : Nat) :=
  audit a (innerAt c lin (5*g)) &&
    (List.range 5).all (fun r => link m a (5*g+r))
end Signed.Fast
