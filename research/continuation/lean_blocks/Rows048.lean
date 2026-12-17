import Range
namespace Signed.Profiles
set_option maxHeartbeats 100000000
set_option maxRecDepth 20000
theorem row48 : pass 48 = true := by decide +kernel
theorem row49 : pass 49 = true := by decide +kernel
theorem row50 : pass 50 = true := by decide +kernel
theorem row51 : pass 51 = true := by decide +kernel
theorem row52 : pass 52 = true := by decide +kernel
theorem row53 : pass 53 = true := by decide +kernel
theorem section48 : Rows 48 54 := pop 48 54 row48 (pop 49 54 row49 (pop 50 54 row50 (pop 51 54 row51 (pop 52 54 row52 (pop 53 54 row53 (endRows 54))))))
#print axioms section48
end Signed.Profiles
