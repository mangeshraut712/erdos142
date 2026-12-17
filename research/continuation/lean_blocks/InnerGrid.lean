import Minorants
namespace Signed.Profiles
set_option maxRecDepth 16000
set_option maxHeartbeats 20000000
def Band (start : Nat) : Prop :=
  ∀ i k, start ≤ i → i < 101 → k < 1001 → lower i k = true

theorem addBand (n d : Nat) (h : rect n d 0 1001 lower = true)
    (r : Band (n+d)) : Band n := by
  intro i k a b c
  by_cases l : i < n+d
  · exact rectangle h a l (Nat.zero_le _) c
  · exact r i k (by omega) b c
theorem lastBand : Band 101 := by intro i k a b c; omega

theorem inner100 : rect 100 1 0 1001 lower = true := by decide +kernel
theorem inner96 : rect 96 4 0 1001 lower = true := by decide +kernel
theorem inner92 : rect 92 4 0 1001 lower = true := by decide +kernel
theorem inner88 : rect 88 4 0 1001 lower = true := by decide +kernel
theorem inner84 : rect 84 4 0 1001 lower = true := by decide +kernel
theorem inner80 : rect 80 4 0 1001 lower = true := by decide +kernel
theorem inner76 : rect 76 4 0 1001 lower = true := by decide +kernel
theorem inner72 : rect 72 4 0 1001 lower = true := by decide +kernel
theorem inner68 : rect 68 4 0 1001 lower = true := by decide +kernel
theorem inner64 : rect 64 4 0 1001 lower = true := by decide +kernel
theorem inner60 : rect 60 4 0 1001 lower = true := by decide +kernel
theorem inner56 : rect 56 4 0 1001 lower = true := by decide +kernel
theorem inner52 : rect 52 4 0 1001 lower = true := by decide +kernel
theorem inner48 : rect 48 4 0 1001 lower = true := by decide +kernel
theorem inner44 : rect 44 4 0 1001 lower = true := by decide +kernel
theorem inner40 : rect 40 4 0 1001 lower = true := by decide +kernel
theorem inner36 : rect 36 4 0 1001 lower = true := by decide +kernel
theorem inner32 : rect 32 4 0 1001 lower = true := by decide +kernel
theorem inner28 : rect 28 4 0 1001 lower = true := by decide +kernel
theorem inner24 : rect 24 4 0 1001 lower = true := by decide +kernel
theorem inner20 : rect 20 4 0 1001 lower = true := by decide +kernel
theorem inner16 : rect 16 4 0 1001 lower = true := by decide +kernel
theorem inner12 : rect 12 4 0 1001 lower = true := by decide +kernel
theorem inner8 : rect 8 4 0 1001 lower = true := by decide +kernel
theorem inner4 : rect 4 4 0 1001 lower = true := by decide +kernel
theorem inner0 : rect 0 4 0 1001 lower = true := by decide +kernel
theorem inside : Band 0 := addBand 0 4 inner0 (addBand 4 4 inner4 (addBand 8 4 inner8 (addBand 12 4 inner12 (addBand 16 4 inner16 (addBand 20 4 inner20 (addBand 24 4 inner24 (addBand 28 4 inner28 (addBand 32 4 inner32 (addBand 36 4 inner36 (addBand 40 4 inner40 (addBand 44 4 inner44 (addBand 48 4 inner48 (addBand 52 4 inner52 (addBand 56 4 inner56 (addBand 60 4 inner60 (addBand 64 4 inner64 (addBand 68 4 inner68 (addBand 72 4 inner72 (addBand 76 4 inner76 (addBand 80 4 inner80 (addBand 84 4 inner84 (addBand 88 4 inner88 (addBand 92 4 inner92 (addBand 96 4 inner96 (addBand 100 1 inner100 (lastBand))))))))))))))))))))))))))
#print axioms inside
end Signed.Profiles
