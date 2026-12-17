import Range
namespace Signed.Profiles
set_option maxHeartbeats 100000000
set_option maxRecDepth 20000
theorem row96 : pass 96 = true := by decide +kernel
theorem row97 : pass 97 = true := by decide +kernel
theorem row98 : pass 98 = true := by decide +kernel
theorem row99 : pass 99 = true := by decide +kernel
theorem row100 : pass 100 = true := by decide +kernel
theorem row101 : pass 101 = true := by decide +kernel
theorem section96 : Rows 96 102 := pop 96 102 row96 (pop 97 102 row97 (pop 98 102 row98 (pop 99 102 row99 (pop 100 102 row100 (pop 101 102 row101 (endRows 102))))))
#print axioms section96
end Signed.Profiles
