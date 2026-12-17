import FastProof
namespace Signed.Lower
set_option maxHeartbeats 1800000
set_option maxRecDepth 7000
theorem cashKernel : CellTarget := by
  unfold CellTarget
  decide +kernel
#print axioms cashKernel
end Signed.Lower
