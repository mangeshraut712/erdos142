import Range
namespace Signed.Profiles
set_option maxHeartbeats 100000000
set_option maxRecDepth 20000
theorem row126 : pass 126 = true := by decide +kernel
theorem row127 : pass 127 = true := by decide +kernel
theorem row128 : pass 128 = true := by decide +kernel
theorem row129 : pass 129 = true := by decide +kernel
theorem row130 : pass 130 = true := by decide +kernel
theorem row131 : pass 131 = true := by decide +kernel
theorem section126 : Rows 126 132 := pop 126 132 row126 (pop 127 132 row127 (pop 128 132 row128 (pop 129 132 row129 (pop 130 132 row130 (pop 131 132 row131 (endRows 132))))))
#print axioms section126
end Signed.Profiles
