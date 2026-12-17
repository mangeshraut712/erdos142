import Range
namespace Signed.Profiles
set_option maxHeartbeats 100000000
set_option maxRecDepth 20000
theorem row138 : pass 138 = true := by decide +kernel
theorem row139 : pass 139 = true := by decide +kernel
theorem row140 : pass 140 = true := by decide +kernel
theorem row141 : pass 141 = true := by decide +kernel
theorem row142 : pass 142 = true := by decide +kernel
theorem row143 : pass 143 = true := by decide +kernel
theorem section138 : Rows 138 144 := pop 138 144 row138 (pop 139 144 row139 (pop 140 144 row140 (pop 141 144 row141 (pop 142 144 row142 (pop 143 144 row143 (endRows 144))))))
#print axioms section138
end Signed.Profiles
