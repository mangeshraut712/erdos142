import Ordinary
namespace Signed.Scalar
set_option maxRecDepth 14000
set_option maxHeartbeats 30000000

def window (r d : Nat) :=
  let a := u r-1000000
  let b := min (u r) 1000000
  decide (a+d ≤ b ∧ b ≤ 1000000 ∧ primitive (a+d)+1 ≤
    primitive b+1427683559*a/1000000)
def qtest (r : Nat) :=
  let x := u r-1000000
  let y := min 1000000 (u r + B r-1000000)
  decide (x ≤ y ∧ primitive x+1 ≤ primitive y)

theorem leftTest : (List.range 501).all (fun i => window i 0 && qtest i) = true :=
  by decide +kernel

theorem rightTest : (List.range 501).all (fun i =>
    window (500+i) (g (500+i))) = true := by decide +kernel

theorem highTest : (List.range 2001).all (fun i => decide
    (1169*i-493000 ≤ 3000000 ∧ primitive (1169*i-493000)+1 ≤ primitive 3000000)) = true :=
  by decide +kernel

#print axioms leftTest
#print axioms rightTest
#print axioms highTest
end Signed.Scalar
