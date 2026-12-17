import Range
namespace Signed.Profiles
set_option maxHeartbeats 100000000
set_option maxRecDepth 20000
theorem row72 : pass 72 = true := by decide +kernel
theorem row73 : pass 73 = true := by decide +kernel
theorem row74 : pass 74 = true := by decide +kernel
theorem row75 : pass 75 = true := by decide +kernel
theorem row76 : pass 76 = true := by decide +kernel
theorem row77 : pass 77 = true := by decide +kernel
theorem section72 : Rows 72 78 := pop 72 78 row72 (pop 73 78 row73 (pop 74 78 row74 (pop 75 78 row75 (pop 76 78 row76 (pop 77 78 row77 (endRows 78))))))
#print axioms section72
end Signed.Profiles
