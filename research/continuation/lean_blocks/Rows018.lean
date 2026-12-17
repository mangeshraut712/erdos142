import Range
namespace Signed.Profiles
set_option maxHeartbeats 100000000
set_option maxRecDepth 20000
theorem row18 : pass 18 = true := by decide +kernel
theorem row19 : pass 19 = true := by decide +kernel
theorem row20 : pass 20 = true := by decide +kernel
theorem row21 : pass 21 = true := by decide +kernel
theorem row22 : pass 22 = true := by decide +kernel
theorem row23 : pass 23 = true := by decide +kernel
theorem section18 : Rows 18 24 := pop 18 24 row18 (pop 19 24 row19 (pop 20 24 row20 (pop 21 24 row21 (pop 22 24 row22 (pop 23 24 row23 (endRows 24))))))
#print axioms section18
end Signed.Profiles
