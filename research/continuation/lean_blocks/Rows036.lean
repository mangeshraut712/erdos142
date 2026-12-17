import Range
namespace Signed.Profiles
set_option maxHeartbeats 100000000
set_option maxRecDepth 20000
theorem row36 : pass 36 = true := by decide +kernel
theorem row37 : pass 37 = true := by decide +kernel
theorem row38 : pass 38 = true := by decide +kernel
theorem row39 : pass 39 = true := by decide +kernel
theorem row40 : pass 40 = true := by decide +kernel
theorem row41 : pass 41 = true := by decide +kernel
theorem section36 : Rows 36 42 := pop 36 42 row36 (pop 37 42 row37 (pop 38 42 row38 (pop 39 42 row39 (pop 40 42 row40 (pop 41 42 row41 (endRows 42))))))
#print axioms section36
end Signed.Profiles
