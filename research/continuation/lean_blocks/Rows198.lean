import Range
namespace Signed.Profiles
set_option maxHeartbeats 100000000
set_option maxRecDepth 20000
theorem row198 : pass 198 = true := by decide +kernel
theorem row199 : pass 199 = true := by decide +kernel
theorem row200 : pass 200 = true := by decide +kernel
theorem row201 : pass 201 = true := by decide +kernel
theorem section198 : Rows 198 202 := pop 198 202 row198 (pop 199 202 row199 (pop 200 202 row200 (pop 201 202 row201 (endRows 202))))
#print axioms section198
end Signed.Profiles
