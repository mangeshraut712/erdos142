import Range
namespace Signed.Profiles
set_option maxHeartbeats 100000000
set_option maxRecDepth 20000
theorem row60 : pass 60 = true := by decide +kernel
theorem row61 : pass 61 = true := by decide +kernel
theorem row62 : pass 62 = true := by decide +kernel
theorem row63 : pass 63 = true := by decide +kernel
theorem row64 : pass 64 = true := by decide +kernel
theorem row65 : pass 65 = true := by decide +kernel
theorem section60 : Rows 60 66 := pop 60 66 row60 (pop 61 66 row61 (pop 62 66 row62 (pop 63 66 row63 (pop 64 66 row64 (pop 65 66 row65 (endRows 66))))))
#print axioms section60
end Signed.Profiles
