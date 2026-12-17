import Profile
namespace Signed.Scalar
set_option maxRecDepth 12000
set_option maxHeartbeats 10000000
def rowCheck (i : Nat) : Bool :=
  let a := Z i
  let b := Z (i+1)
  decide (pref (i+1) = pref i + (if i = 1000 then 0 else a + b)) &&
  decide (0 < a ∧ a ≤ 1440000000 ∧ 0 < b ∧ b ≤ 1440000000) &&
  (if i = 1000 then decide (a ≤ b) else decide (a ≤ b+1700000 ∧ b ≤ a+1700000))

theorem allRows : (List.range 3001).all rowCheck = true := by decide +kernel
theorem everyRow (i : Nat) (hi : i < 3001) : rowCheck i = true :=
  List.all_eq_true.mp allRows i (List.mem_range.mpr hi)
theorem primitiveZero : pref 0 = 0 := by decide +kernel
#print axioms everyRow
end Signed.Scalar
