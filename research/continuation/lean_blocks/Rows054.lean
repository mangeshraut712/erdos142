import Range
namespace Signed.Profiles
set_option maxHeartbeats 100000000
set_option maxRecDepth 20000
theorem row54 : pass 54 = true := by decide +kernel
theorem row55 : pass 55 = true := by decide +kernel
theorem row56 : pass 56 = true := by decide +kernel
theorem row57 : pass 57 = true := by decide +kernel
theorem row58 : pass 58 = true := by decide +kernel
theorem row59 : pass 59 = true := by decide +kernel
theorem section54 : Rows 54 60 := pop 54 60 row54 (pop 55 60 row55 (pop 56 60 row56 (pop 57 60 row57 (pop 58 60 row58 (pop 59 60 row59 (endRows 60))))))
#print axioms section54
end Signed.Profiles
