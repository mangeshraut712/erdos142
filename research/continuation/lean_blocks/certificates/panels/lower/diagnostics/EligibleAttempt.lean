import CellSpan
namespace Signed.Lower
set_option maxHeartbeats 1800000
set_option maxRecDepth 8000
theorem eligibleCredit : CellTarget := by
  apply requiredTotal.mpr
  decide +kernel
#print axioms eligibleCredit
end Signed.Lower
