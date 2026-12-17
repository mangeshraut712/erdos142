import Range
namespace Signed.Profiles
set_option maxHeartbeats 100000000
set_option maxRecDepth 20000
theorem row114 : pass 114 = true := by decide +kernel
theorem row115 : pass 115 = true := by decide +kernel
theorem row116 : pass 116 = true := by decide +kernel
theorem row117 : pass 117 = true := by decide +kernel
theorem row118 : pass 118 = true := by decide +kernel
theorem row119 : pass 119 = true := by decide +kernel
theorem section114 : Rows 114 120 := pop 114 120 row114 (pop 115 120 row115 (pop 116 120 row116 (pop 117 120 row117 (pop 118 120 row118 (pop 119 120 row119 (endRows 120))))))
#print axioms section114
end Signed.Profiles
