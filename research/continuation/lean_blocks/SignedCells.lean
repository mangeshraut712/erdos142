import Ordinary
import Moments
namespace Signed.Scalar
set_option maxRecDepth 12000
set_option maxHeartbeats 15000000

def momentCheck (width bound : Nat) (v m t : Nat → Nat) (i : Nat) :=
  decide (v i ≤ bound ∧ m (i+1) = m i+2*width*v i ∧
     t (i+1) = t i+width*width*(2*i+1)*v i)

def ramp (width n : Nat) (v m t : Nat → Nat) (y : Nat) :=
  let k := min n (y/width)
  y*m k + (if k < n then (y-k*width)^2*v k else 0) - t k
def regionG := ramp 500 886 Gval Gmass Gmom
def regionL := ramp 2000 443 Lval Lmass Lmom
def full (y : Nat) :=
  let x := y-443000
  x*x*(9657000+3*x)
def negative (z shift : Nat) :=
  let t := z-3*shift/2
  (full z-full t)/33780000000 + (regionG z-regionG t)/3378000000

def nHigh (i : Nat) :=
  let j := i+1
  min 1169 (2*(j+492)) * (2000 * negative (510000-100*j) (436000-1414*j) / 563)
def nDiff (i : Nat) :=
  let j := i+1
  let z := 510000-100*j
  negative z (min 218000 (435998-1414*j)) - negative z 2 - 3
def nLow (i : Nat) := min 1169 (2*(i+324)) * nDiff i

def signedHigh := ((List.range 308).map nHigh).sum / (128000*1169)
def signedLow := ((List.range 308).map nLow).sum / (128*1169*563)

theorem gMoments : Gmass 0 = 0 ∧ Gmom 0 = 0 ∧ Gmass 886 = 497981927000 ∧
    (List.range 886).all (momentCheck 500 1000000 Gval Gmass Gmom) = true := by decide +kernel
theorem lMoments : Lmass 0 = 0 ∧ Lmom 0 = 0 ∧ Lmass 443 = 60206564000 ∧
    (List.range 443).all (momentCheck 2000 188135 Lval Lmass Lmom) = true := by decide +kernel
theorem differences : (List.range 308).all (fun i => decide (122146 ≤ nDiff i)) = true :=
  by decide +kernel
theorem highTotal : signedHigh = 233250 := by decide +kernel
theorem lowTotal : signedLow = 88045 := by decide +kernel

def total := ordinary + 663671 + signedHigh + 7*signedLow - 119848 - 16795

theorem exactTotal : total = 451123591 := by
  unfold total
  rw [computed, highTotal, lowTotal]

#print axioms gMoments
#print axioms lMoments
#print axioms differences
#print axioms exactTotal
end Signed.Scalar
