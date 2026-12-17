import Sample
import SignedCells

namespace Signed.Profiles
open Signed.Scalar
set_option maxRecDepth 14000
set_option maxHeartbeats 24000000

/-- r is the index of a parameter from -1 to 1 in thousandths, shifted up by 1000.
The rows of X are in hundredths. The primitive is rounded only after interpolation. -/
def mix (Y : Nat → Nat → Nat) (r k : Nat) : Nat :=
  let j := r / 10
  let h := r % 10
  (10-h)*Y j k + h*Y (min 200 (j+1)) k

def prim (r t : Nat) : Nat :=
  let i := t / 1000
  let k := if i < 1000 then i else i+1
  let h := t % 1000
  (1000000 * mix pref r k + h*((2000-h)*mix data r k + h*mix data r (k+1))) / 20000000000

def ceilDiv (n d : Nat) := (n+(d-1))/d
def freeFloor : Nat := 1427683559
def exchange (u : Nat) :=
  if u ≤ 1886000 then 0 else
  let h := 2000000-u
  let l := u-1772000
  ceilDiv ((l-h)*(freeFloor-1249000000)+215*(l*l-h*h)) 1000000

def debit (z u : Nat) :=
  if 1000000 ≤ u then 0 else
  ceilDiv (regionL (z+500000) - regionL (z+3*u/2-1000000)) 3000000000

def param (k : Nat) := if k ≤ 1000 then 1000+k else k-1001
def cutPlus (i k : Nat) :=
  if i = 201 then 1150000+1414*param k else 1110000+1500*param k-1000*i
def targetValue (i k : Nat) := if i = 201 then Z k else data i k

/-- A pair of natural numbers represents the undivided credit and bill separately.
The cut is shifted by 2 million to retain negative high cuts. -/
def entry (i k : Nat) : Nat × Nat :=
  let r := param k
  let z := 610000-100*r
  let c := cutPlus i k
  let u := c-2000000
  if 1000 < k then
    (prim r 3000000 + negative z (2000000-c), prim r u + 1 + debit z u)
  else
    let a := min 1000000 (u-1000000)
    let plus := if i = 201 then 0 else 2*negative z (1000000-u)
    let bill := if i = 201 then 0 else exchange u +
      if 997500 ≤ u ∧ u ≤ 1002500 then 460000 else 0
    (2*(prim r (min 1000000 u)+freeFloor*a/1000000)+plus,
      2*(prim r a + 1) + bill)

def covers (i k : Nat) : Prop :=
  let e := entry i k
  let m := if i = 201 then 830 else 742
  1000000000*e.1 ≥ 1000000000*(e.2+4*m) + 4*562123001*targetValue i k

instance (i k : Nat) : Decidable (covers i k) := by unfold covers; infer_instance

def valid (i k : Nat) : Bool :=
  let x := data i k
  let y := data i (k+1)
  let z := data (i-1) k
  decide (230000000 < x ∧ x ≤ 2000000000) &&
  (if k < 3001 then
     decide (pref i (k+1) = pref i k + (if k = 1000 then 0 else x+y)) &&
     (if k = 1000 then decide (x ≤ y ∧ x ≤ freeFloor ∧ freeFloor ≤ x+data i 0)
      else decide (x ≤ y+1700000 ∧ y ≤ x+1700000)) else true) &&
  decide (x ≤ z+1300000 ∧ z ≤ x+1300000)

def accepts (i k : Nat) :=
  decide (covers i k) && (if i = 201 then true else valid i k)
def pass (i : Nat) :=
  (if i = 201 then true else decide (pref i 0 = 0)) &&
  (List.range 3002).all (accepts i)

theorem entryBound {i k : Nat} (h : pass i = true) (hk : k < 3002) : covers i k := by
  simp only [pass,Bool.and_eq_true] at h
  have v := List.all_eq_true.mp h.2 k (List.mem_range.mpr hk)
  simp only [accepts,Bool.and_eq_true,decide_eq_true_eq] at v
  exact v.1
end Signed.Profiles

open Signed.Profiles
theorem preview : (List.range 10).all (accepts 200) = true := by decide +kernel
#print axioms preview
