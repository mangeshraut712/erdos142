import Range
namespace Signed.Profiles
set_option maxHeartbeats 100000000
set_option maxRecDepth 20000
theorem row144 : pass 144 = true := by decide +kernel
theorem row145 : pass 145 = true := by decide +kernel
theorem row146 : pass 146 = true := by decide +kernel
theorem row147 : pass 147 = true := by decide +kernel
theorem row148 : pass 148 = true := by decide +kernel
theorem row149 : pass 149 = true := by decide +kernel
theorem section144 : Rows 144 150 := pop 144 150 row144 (pop 145 150 row145 (pop 146 150 row146 (pop 147 150 row147 (pop 148 150 row148 (pop 149 150 row149 (endRows 150))))))
#print axioms section144
end Signed.Profiles
