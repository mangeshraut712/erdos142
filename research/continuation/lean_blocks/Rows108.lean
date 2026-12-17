import Range
namespace Signed.Profiles
set_option maxHeartbeats 100000000
set_option maxRecDepth 20000
theorem row108 : pass 108 = true := by decide +kernel
theorem row109 : pass 109 = true := by decide +kernel
theorem row110 : pass 110 = true := by decide +kernel
theorem row111 : pass 111 = true := by decide +kernel
theorem row112 : pass 112 = true := by decide +kernel
theorem row113 : pass 113 = true := by decide +kernel
theorem section108 : Rows 108 114 := pop 108 114 row108 (pop 109 114 row109 (pop 110 114 row110 (pop 111 114 row111 (pop 112 114 row112 (pop 113 114 row113 (endRows 114))))))
#print axioms section108
end Signed.Profiles
