import Range
namespace Signed.Profiles
set_option maxHeartbeats 100000000
set_option maxRecDepth 20000
theorem row24 : pass 24 = true := by decide +kernel
theorem row25 : pass 25 = true := by decide +kernel
theorem row26 : pass 26 = true := by decide +kernel
theorem row27 : pass 27 = true := by decide +kernel
theorem row28 : pass 28 = true := by decide +kernel
theorem row29 : pass 29 = true := by decide +kernel
theorem section24 : Rows 24 30 := pop 24 30 row24 (pop 25 30 row25 (pop 26 30 row26 (pop 27 30 row27 (pop 28 30 row28 (pop 29 30 row29 (endRows 30))))))
#print axioms section24
end Signed.Profiles
