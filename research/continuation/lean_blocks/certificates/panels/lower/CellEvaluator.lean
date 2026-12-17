import CellCheck
namespace Signed.Lower
open OrdinaryCells
def scan (f : Nat → Nat) : Nat → Array Nat
  | 0 => #[0]
  | i+1 =>
    let v := scan f i
    v.push (v[i]?.getD 0 + f i)

def tallyNat (f : Nat → Nat) (m : Nat) := ((List.range m).map f).sum

def money (v : Array Nat) (b j : Nat) :=
  v[min 5640 j]?.getD 0 - v[min 5640 b]?.getD 0

def fastRect (v : Array Nat) (a r : Nat) :=
  let u := 564000+(1414*(a+1)+9)/10
  let b := (u+101-1000000)/100
  if 1169*(r+1) ≤ 1000*a+3240000 then
    let t := tops a r u
    if 0 < t.2.2 then
      money v b t.1 + 2*money v b (if admits (1000*a+3240000-1169*(r+1)) r then t.2.1 else 0)
    else 0
  else 0

def fastRow (row : Nat → Array Nat) (a : Nat) :=
  let v := scan (cell (row (a/100)) (row (a/100+1)) a) 5640
  tallyNat (fastRect v a) 5000

def fast (row : Nat → Array Nat) := tallyNat (fastRow row) 5000
theorem scan_size (f : Nat → Nat) (n : Nat) : (scan f n).size = n+1 := by
  induction n with
  | zero => rfl
  | succ n ih => rw [scan,Array.size_push,ih]
#print axioms scan_size
end Signed.Lower
