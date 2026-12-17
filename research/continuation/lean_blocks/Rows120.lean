import Range
namespace Signed.Profiles
set_option maxHeartbeats 100000000
set_option maxRecDepth 20000
theorem row120 : pass 120 = true := by decide +kernel
theorem row121 : pass 121 = true := by decide +kernel
theorem row122 : pass 122 = true := by decide +kernel
theorem row123 : pass 123 = true := by decide +kernel
theorem row124 : pass 124 = true := by decide +kernel
theorem row125 : pass 125 = true := by decide +kernel
theorem section120 : Rows 120 126 := pop 120 126 row120 (pop 121 126 row121 (pop 122 126 row122 (pop 123 126 row123 (pop 124 126 row124 (pop 125 126 row125 (endRows 126))))))
#print axioms section120
end Signed.Profiles
