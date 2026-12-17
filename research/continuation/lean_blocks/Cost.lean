import SignedCells
namespace Signed.Cost
open Scalar
set_option maxHeartbeats 80000000
set_option maxRecDepth 16000

def d (j : Nat) := 3000*j-1059000
def zMax (k : Nat) :=
  let i := if k < 1000 then k else k+1
  max (Z i) (Z (i+1))

/-- j ranges from 1 through 443. Shift the signed lower plane cutoff and the
two high endpoints up by 1000000 before rounding to avoid signed division. -/
def strip (j k : Nat) :=
  let l := k*1000
  let u := l+1000
  let b := (2*l+4537000-8600*j)/3
  let h := min 2000000 ((1000*u+493000000+1168)/1169) - min b (2000000-d j)
  let q := min 500000 (min ((1000*(u+324000)+1168)/1169)
    ((1000*(676000-l)+512)/513)) - (b-1000000)
  if h+q = 0 then 0 else zMax k * (h+q)
def sum (j : Nat) := ((List.range 3000).map (strip j)).sum
def bill (j : Nat) :=
  let v := (1200000+180*d j)*16000000000000 + 1000*sum j
  (v + 11360000000000000 - 1)/11360000000000000
def matchBill (i : Nat) := decide (bill (i+1) = Lval i)
theorem trial : matchBill 442 = true := by decide +kernel
#print axioms trial
end Signed.Cost
