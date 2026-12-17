import Numeric
namespace Signed.Scalar
set_option maxRecDepth 15000
set_option maxHeartbeats 18000000

/-- Primitive below the cutoff t in millionths. The two one-sided values
at one have consecutive indices and no interval between them. -/
def primitive (t : Nat) : Nat :=
  let j := t / 1000
  let h := t % 1000
  let k := if j < 1000 then j else j+1
  (pref k * 1000000 + h*((2000-h)*Z k + h*Z (k+1))) / 2000000000

def ratio (r a b : Nat) := (1000*(a-r)+2*r*b)*1000/(a+r)
def widths : List (Nat × Nat) :=
  [(500,159),(505,151),(520,130),(535,111),(540,105),(555,88),
    (565,77),(580,61),(600,41),(620,22),(640,4),(645,0)]
def B (r : Nat) : Nat :=
  widths.foldl (fun v p => min v (ratio r p.1 p.2)) 1000000

def interpol (r x y a b : Nat) :=
  (1000*((a-r)*y+(r-x)*b) + (a-x-1))/(a-x)

def g (r : Nat) : Nat :=
  if r ≤ 505 then interpol r 500 159 505 151 else
  if r ≤ 520 then interpol r 505 151 520 130 else
  if r ≤ 535 then interpol r 520 130 535 111 else
  if r ≤ 540 then interpol r 535 111 540 105 else
  if r ≤ 555 then interpol r 540 105 555 88 else
  if r ≤ 565 then interpol r 555 88 565 77 else
  if r ≤ 580 then interpol r 565 77 580 61 else
  if r ≤ 600 then interpol r 580 61 600 41 else
  if r ≤ 620 then interpol r 600 41 620 22 else
  if r ≤ 640 then interpol r 620 22 640 4 else
  if r ≤ 645 then interpol r 640 4 645 0 else 0

def u (r : Nat) := 676000+1169*r
def low (r Δ : Nat) :=
  let a := u r-1000000
  2*(primitive (min (u r) 1000000) + 1427683559*a/1000000 - primitive (a+Δ) - 1)
def left (r : Nat) :=
  low r 0 + primitive (min 1000000 (u r+B r-1000000)) - primitive (u r-1000000) - 1
def right (i : Nat) := low (500+i) (g (500+i))
def high (i : Nat) := primitive 3000000 - primitive (1169*i-493000) - 1

def trap (f : Nat → Nat) (n : Nat) :=
  ((List.range n).map fun i => f i + f (i+1)).sum

def ordinary := (trap left 500 + trap right 500 + trap high 2000) / 32000

theorem computed : ordinary = 449746998 := by decide +kernel
#print axioms computed
end Signed.Scalar
