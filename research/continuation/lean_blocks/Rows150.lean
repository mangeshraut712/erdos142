import Range
namespace Signed.Profiles
set_option maxHeartbeats 100000000
set_option maxRecDepth 20000
theorem row150 : pass 150 = true := by decide +kernel
theorem row151 : pass 151 = true := by decide +kernel
theorem row152 : pass 152 = true := by decide +kernel
theorem row153 : pass 153 = true := by decide +kernel
theorem row154 : pass 154 = true := by decide +kernel
theorem row155 : pass 155 = true := by decide +kernel
theorem section150 : Rows 150 156 := pop 150 156 row150 (pop 151 156 row151 (pop 152 156 row152 (pop 153 156 row153 (pop 154 156 row154 (pop 155 156 row155 (endRows 156))))))
#print axioms section150
end Signed.Profiles
