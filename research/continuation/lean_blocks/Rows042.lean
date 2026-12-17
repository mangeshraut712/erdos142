import Range
namespace Signed.Profiles
set_option maxHeartbeats 100000000
set_option maxRecDepth 20000
theorem row42 : pass 42 = true := by decide +kernel
theorem row43 : pass 43 = true := by decide +kernel
theorem row44 : pass 44 = true := by decide +kernel
theorem row45 : pass 45 = true := by decide +kernel
theorem row46 : pass 46 = true := by decide +kernel
theorem row47 : pass 47 = true := by decide +kernel
theorem section42 : Rows 42 48 := pop 42 48 row42 (pop 43 48 row43 (pop 44 48 row44 (pop 45 48 row45 (pop 46 48 row46 (pop 47 48 row47 (endRows 48))))))
#print axioms section42
end Signed.Profiles
