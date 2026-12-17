import Range
namespace Signed.Profiles
set_option maxHeartbeats 100000000
set_option maxRecDepth 20000
theorem row174 : pass 174 = true := by decide +kernel
theorem row175 : pass 175 = true := by decide +kernel
theorem row176 : pass 176 = true := by decide +kernel
theorem row177 : pass 177 = true := by decide +kernel
theorem row178 : pass 178 = true := by decide +kernel
theorem row179 : pass 179 = true := by decide +kernel
theorem section174 : Rows 174 180 := pop 174 180 row174 (pop 175 180 row175 (pop 176 180 row176 (pop 177 180 row177 (pop 178 180 row178 (pop 179 180 row179 (endRows 180))))))
#print axioms section174
end Signed.Profiles
