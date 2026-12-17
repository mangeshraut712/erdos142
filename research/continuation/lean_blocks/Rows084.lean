import Range
namespace Signed.Profiles
set_option maxHeartbeats 100000000
set_option maxRecDepth 20000
theorem row84 : pass 84 = true := by decide +kernel
theorem row85 : pass 85 = true := by decide +kernel
theorem row86 : pass 86 = true := by decide +kernel
theorem row87 : pass 87 = true := by decide +kernel
theorem row88 : pass 88 = true := by decide +kernel
theorem row89 : pass 89 = true := by decide +kernel
theorem section84 : Rows 84 90 := pop 84 90 row84 (pop 85 90 row85 (pop 86 90 row86 (pop 87 90 row87 (pop 88 90 row88 (pop 89 90 row89 (endRows 90))))))
#print axioms section84
end Signed.Profiles
