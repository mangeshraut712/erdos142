import Range
namespace Signed.Profiles
set_option maxHeartbeats 100000000
set_option maxRecDepth 20000
theorem row102 : pass 102 = true := by decide +kernel
theorem row103 : pass 103 = true := by decide +kernel
theorem row104 : pass 104 = true := by decide +kernel
theorem row105 : pass 105 = true := by decide +kernel
theorem row106 : pass 106 = true := by decide +kernel
theorem row107 : pass 107 = true := by decide +kernel
theorem section102 : Rows 102 108 := pop 102 108 row102 (pop 103 108 row103 (pop 104 108 row104 (pop 105 108 row105 (pop 106 108 row106 (pop 107 108 row107 (endRows 108))))))
#print axioms section102
end Signed.Profiles
