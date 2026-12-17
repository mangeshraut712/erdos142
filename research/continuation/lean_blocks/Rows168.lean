import Range
namespace Signed.Profiles
set_option maxHeartbeats 100000000
set_option maxRecDepth 20000
theorem row168 : pass 168 = true := by decide +kernel
theorem row169 : pass 169 = true := by decide +kernel
theorem row170 : pass 170 = true := by decide +kernel
theorem row171 : pass 171 = true := by decide +kernel
theorem row172 : pass 172 = true := by decide +kernel
theorem row173 : pass 173 = true := by decide +kernel
theorem section168 : Rows 168 174 := pop 168 174 row168 (pop 169 174 row169 (pop 170 174 row170 (pop 171 174 row171 (pop 172 174 row172 (pop 173 174 row173 (endRows 174))))))
#print axioms section168
end Signed.Profiles
