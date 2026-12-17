import Range
namespace Signed.Profiles
set_option maxHeartbeats 100000000
set_option maxRecDepth 20000
theorem row180 : pass 180 = true := by decide +kernel
theorem row181 : pass 181 = true := by decide +kernel
theorem row182 : pass 182 = true := by decide +kernel
theorem row183 : pass 183 = true := by decide +kernel
theorem row184 : pass 184 = true := by decide +kernel
theorem row185 : pass 185 = true := by decide +kernel
theorem section180 : Rows 180 186 := pop 180 186 row180 (pop 181 186 row181 (pop 182 186 row182 (pop 183 186 row183 (pop 184 186 row184 (pop 185 186 row185 (endRows 186))))))
#print axioms section180
end Signed.Profiles
