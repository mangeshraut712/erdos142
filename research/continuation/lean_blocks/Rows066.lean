import Range
namespace Signed.Profiles
set_option maxHeartbeats 100000000
set_option maxRecDepth 20000
theorem row66 : pass 66 = true := by decide +kernel
theorem row67 : pass 67 = true := by decide +kernel
theorem row68 : pass 68 = true := by decide +kernel
theorem row69 : pass 69 = true := by decide +kernel
theorem row70 : pass 70 = true := by decide +kernel
theorem row71 : pass 71 = true := by decide +kernel
theorem section66 : Rows 66 72 := pop 66 72 row66 (pop 67 72 row67 (pop 68 72 row68 (pop 69 72 row69 (pop 70 72 row70 (pop 71 72 row71 (endRows 72))))))
#print axioms section66
end Signed.Profiles
