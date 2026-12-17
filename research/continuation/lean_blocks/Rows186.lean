import Range
namespace Signed.Profiles
set_option maxHeartbeats 100000000
set_option maxRecDepth 20000
theorem row186 : pass 186 = true := by decide +kernel
theorem row187 : pass 187 = true := by decide +kernel
theorem row188 : pass 188 = true := by decide +kernel
theorem row189 : pass 189 = true := by decide +kernel
theorem row190 : pass 190 = true := by decide +kernel
theorem row191 : pass 191 = true := by decide +kernel
theorem section186 : Rows 186 192 := pop 186 192 row186 (pop 187 192 row187 (pop 188 192 row188 (pop 189 192 row189 (pop 190 192 row190 (pop 191 192 row191 (endRows 192))))))
#print axioms section186
end Signed.Profiles
