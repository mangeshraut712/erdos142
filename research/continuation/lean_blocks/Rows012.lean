import Range
namespace Signed.Profiles
set_option maxHeartbeats 100000000
set_option maxRecDepth 20000
theorem row12 : pass 12 = true := by decide +kernel
theorem row13 : pass 13 = true := by decide +kernel
theorem row14 : pass 14 = true := by decide +kernel
theorem row15 : pass 15 = true := by decide +kernel
theorem row16 : pass 16 = true := by decide +kernel
theorem row17 : pass 17 = true := by decide +kernel
theorem section12 : Rows 12 18 := pop 12 18 row12 (pop 13 18 row13 (pop 14 18 row14 (pop 15 18 row15 (pop 16 18 row16 (pop 17 18 row17 (endRows 18))))))
#print axioms section12
end Signed.Profiles
