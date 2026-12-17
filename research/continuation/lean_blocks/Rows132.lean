import Range
namespace Signed.Profiles
set_option maxHeartbeats 100000000
set_option maxRecDepth 20000
theorem row132 : pass 132 = true := by decide +kernel
theorem row133 : pass 133 = true := by decide +kernel
theorem row134 : pass 134 = true := by decide +kernel
theorem row135 : pass 135 = true := by decide +kernel
theorem row136 : pass 136 = true := by decide +kernel
theorem row137 : pass 137 = true := by decide +kernel
theorem section132 : Rows 132 138 := pop 132 138 row132 (pop 133 138 row133 (pop 134 138 row134 (pop 135 138 row135 (pop 136 138 row136 (pop 137 138 row137 (endRows 138))))))
#print axioms section132
end Signed.Profiles
