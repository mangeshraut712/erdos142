import QuickSum
namespace Signed.Lower
set_option maxHeartbeats 1500000
set_option maxRecDepth 6000
theorem partialTest : tallyNat (quickRect 1990) 32 = 76754175885024424 := by decide +kernel
#print axioms partialTest
end Signed.Lower
