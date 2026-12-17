import Range
namespace Signed.Profiles
set_option maxHeartbeats 100000000
set_option maxRecDepth 20000
theorem row0 : pass 0 = true := by decide +kernel
theorem row1 : pass 1 = true := by decide +kernel
theorem row2 : pass 2 = true := by decide +kernel
theorem row3 : pass 3 = true := by decide +kernel
theorem row4 : pass 4 = true := by decide +kernel
theorem row5 : pass 5 = true := by decide +kernel
theorem section0 : Rows 0 6 := pop 0 6 row0 (pop 1 6 row1 (pop 2 6 row2 (pop 3 6 row3 (pop 4 6 row4 (pop 5 6 row5 (endRows 6))))))
#print axioms section0
end Signed.Profiles
