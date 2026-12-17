import Range
namespace Signed.Profiles
set_option maxHeartbeats 100000000
set_option maxRecDepth 20000
theorem row90 : pass 90 = true := by decide +kernel
theorem row91 : pass 91 = true := by decide +kernel
theorem row92 : pass 92 = true := by decide +kernel
theorem row93 : pass 93 = true := by decide +kernel
theorem row94 : pass 94 = true := by decide +kernel
theorem row95 : pass 95 = true := by decide +kernel
theorem section90 : Rows 90 96 := pop 90 96 row90 (pop 91 96 row91 (pop 92 96 row92 (pop 93 96 row93 (pop 94 96 row94 (pop 95 96 row95 (endRows 96))))))
#print axioms section90
end Signed.Profiles
