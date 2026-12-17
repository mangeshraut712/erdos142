import Knots
namespace Signed.Profiles
set_option maxRecDepth 20000
set_option maxHeartbeats 100000000
theorem test : pass 200 = true := by decide +kernel
#print axioms test
end Signed.Profiles
