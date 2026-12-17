import Range
namespace Signed.Profiles
set_option maxHeartbeats 100000000
set_option maxRecDepth 20000
theorem row162 : pass 162 = true := by decide +kernel
theorem row163 : pass 163 = true := by decide +kernel
theorem row164 : pass 164 = true := by decide +kernel
theorem row165 : pass 165 = true := by decide +kernel
theorem row166 : pass 166 = true := by decide +kernel
theorem row167 : pass 167 = true := by decide +kernel
theorem section162 : Rows 162 168 := pop 162 168 row162 (pop 163 168 row163 (pop 164 168 row164 (pop 165 168 row165 (pop 166 168 row166 (pop 167 168 row167 (endRows 168))))))
#print axioms section162
end Signed.Profiles
