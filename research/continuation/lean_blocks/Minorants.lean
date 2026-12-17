import Range
namespace Signed.Profiles
set_option maxRecDepth 16000
set_option maxHeartbeats 40000000

def pRow : List Nat :=
  [262,324,390,461,534,608,682,753,822,890,951,1005,1053,1094,1129,1159,1184,1205,
    1223,1239,1243,1243]
def inner (i k : Nat) :=
  let q := k/50
  let u := k%50
  ((50-u)*(pRow[q]?.getD 0) + u*(pRow[q+1]?.getD 0))*20000 + 800*(100-i)*(1000-k)
def lower (i k : Nat) := decide (inner i k + 1594156 ≤ data (i+100) k)

def tail (i k : Nat) :=
  decide (819000000 + 430000*k + 659943 ≤ data i k)
def signed (i k : Nat) :=
  decide (567000000 + 900000*k + 845460 ≤ data i k)

def triangle (i k : Nat) :=
  decide (100*(1000*data (100+i) k + 1085952272) +
    116*(756280000*i + 507370*i*k) ≤
    116*(278692000000 + 1404124000*k + 396183*k*k + 174300*i*i))
def gateMajor (i k : Nat) :=
  decide (data (100+i) k + 1705018 + 124*7000*i ≤ 124*(2900000+15600*k))

def rect (x w y h : Nat) (test : Nat → Nat → Bool) : Bool :=
  (List.range w).all fun i => (List.range h).all fun k => test (x+i) (y+k)
theorem rectangle {x w y h i k : Nat} {test : Nat → Nat → Bool}
    (ok : rect x w y h test = true)
    (l : x ≤ i) (r : i < x+w) (a : y ≤ k) (b : k < y+h) : test i k = true := by
  have t := List.all_eq_true.mp ok (i-x) (List.mem_range.mpr (by omega))
  have u := List.all_eq_true.mp t (k-y) (List.mem_range.mpr (by omega))
  rwa [Nat.add_sub_of_le l,Nat.add_sub_of_le a] at u

theorem topRow : (List.range 201).all (fun i => decide (data i 1000 ≤ 1270000000)) = true :=
  by decide +kernel
theorem lowerZero : rect 59 16 0 1 (fun i k => decide (360000000 ≤ data i k)) = true :=
  by decide +kernel
theorem right_major : rect 40 21 120 331 triangle = true := by decide +kernel
theorem gate_major : rect 9 29 0 86 gateMajor = true := by decide +kernel
theorem tail_minor : rect 185 16 660 341 tail = true := by decide +kernel
theorem signed_minor : rect 88 13 443 168 signed = true := by decide +kernel

#print axioms topRow
#print axioms lowerZero
#print axioms right_major
#print axioms gate_major
#print axioms signed_minor
#print axioms tail_minor
end Signed.Profiles
