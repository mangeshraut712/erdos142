import Range
namespace Signed.Profiles
set_option maxHeartbeats 100000000
set_option maxRecDepth 20000
theorem row6 : pass 6 = true := by decide +kernel
theorem row7 : pass 7 = true := by decide +kernel
theorem row8 : pass 8 = true := by decide +kernel
theorem row9 : pass 9 = true := by decide +kernel
theorem row10 : pass 10 = true := by decide +kernel
theorem row11 : pass 11 = true := by decide +kernel
theorem section6 : Rows 6 12 := pop 6 12 row6 (pop 7 12 row7 (pop 8 12 row8 (pop 9 12 row9 (pop 10 12 row10 (pop 11 12 row11 (endRows 12))))))
#print axioms section6
end Signed.Profiles
