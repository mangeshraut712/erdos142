import Range
namespace Signed.Profiles
set_option maxHeartbeats 100000000
set_option maxRecDepth 20000
theorem row156 : pass 156 = true := by decide +kernel
theorem row157 : pass 157 = true := by decide +kernel
theorem row158 : pass 158 = true := by decide +kernel
theorem row159 : pass 159 = true := by decide +kernel
theorem row160 : pass 160 = true := by decide +kernel
theorem row161 : pass 161 = true := by decide +kernel
theorem section156 : Rows 156 162 := pop 156 162 row156 (pop 157 162 row157 (pop 158 162 row158 (pop 159 162 row159 (pop 160 162 row160 (pop 161 162 row161 (endRows 162))))))
#print axioms section156
end Signed.Profiles
