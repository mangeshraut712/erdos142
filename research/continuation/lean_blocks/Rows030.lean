import Range
namespace Signed.Profiles
set_option maxHeartbeats 100000000
set_option maxRecDepth 20000
theorem row30 : pass 30 = true := by decide +kernel
theorem row31 : pass 31 = true := by decide +kernel
theorem row32 : pass 32 = true := by decide +kernel
theorem row33 : pass 33 = true := by decide +kernel
theorem row34 : pass 34 = true := by decide +kernel
theorem row35 : pass 35 = true := by decide +kernel
theorem section30 : Rows 30 36 := pop 30 36 row30 (pop 31 36 row31 (pop 32 36 row32 (pop 33 36 row33 (pop 34 36 row34 (pop 35 36 row35 (endRows 36))))))
#print axioms section30
end Signed.Profiles
