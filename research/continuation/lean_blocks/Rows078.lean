import Range
namespace Signed.Profiles
set_option maxHeartbeats 100000000
set_option maxRecDepth 20000
theorem row78 : pass 78 = true := by decide +kernel
theorem row79 : pass 79 = true := by decide +kernel
theorem row80 : pass 80 = true := by decide +kernel
theorem row81 : pass 81 = true := by decide +kernel
theorem row82 : pass 82 = true := by decide +kernel
theorem row83 : pass 83 = true := by decide +kernel
theorem section78 : Rows 78 84 := pop 78 84 row78 (pop 79 84 row79 (pop 80 84 row80 (pop 81 84 row81 (pop 82 84 row82 (pop 83 84 row83 (endRows 84))))))
#print axioms section78
end Signed.Profiles
