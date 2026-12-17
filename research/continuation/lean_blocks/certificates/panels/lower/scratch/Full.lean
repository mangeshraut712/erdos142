import QuickSum
namespace Signed.Lower
set_option maxHeartbeats 6000000
set_option maxRecDepth 18000
theorem fullRowTest : tallyNat (quickRect 1990) 5000 = 19473518869601949727 := by decide +kernel
#print axioms fullRowTest
end Signed.Lower
