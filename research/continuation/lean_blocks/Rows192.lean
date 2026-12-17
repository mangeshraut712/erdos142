import Range
namespace Signed.Profiles
set_option maxHeartbeats 100000000
set_option maxRecDepth 20000
theorem row192 : pass 192 = true := by decide +kernel
theorem row193 : pass 193 = true := by decide +kernel
theorem row194 : pass 194 = true := by decide +kernel
theorem row195 : pass 195 = true := by decide +kernel
theorem row196 : pass 196 = true := by decide +kernel
theorem row197 : pass 197 = true := by decide +kernel
theorem section192 : Rows 192 198 := pop 192 198 row192 (pop 193 198 row193 (pop 194 198 row194 (pop 195 198 row195 (pop 196 198 row196 (pop 197 198 row197 (endRows 198))))))
#print axioms section192
end Signed.Profiles
