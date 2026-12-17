import RightGrid
import Supports
namespace Signed.RightCost
theorem same : source.map (fun p => Plane.mk p.A p.B p.C) = old := by rfl
#print axioms same
end Signed.RightCost
