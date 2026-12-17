import Residues
namespace Signed.Fast
set_option maxRecDepth 24000
set_option maxHeartbeats 90000000
theorem slopeOk : audit slope (fun k => 1999-k) = true := by decide +kernel
def coeffAt (r : Nat) := audit (coeff r) (NestedCheck.base (1999-r))
theorem coeffOk0 : (List.range 5).all (fun i => coeffAt (0+i)) = true := by decide +kernel
theorem coeffOk5 : (List.range 5).all (fun i => coeffAt (5+i)) = true := by decide +kernel
theorem coeffOk10 : (List.range 5).all (fun i => coeffAt (10+i)) = true := by decide +kernel
theorem coeffOk15 : (List.range 5).all (fun i => coeffAt (15+i)) = true := by decide +kernel
theorem coeffOk20 : (List.range 5).all (fun i => coeffAt (20+i)) = true := by decide +kernel
theorem coeffOk25 : (List.range 5).all (fun i => coeffAt (25+i)) = true := by decide +kernel
theorem coeffOk30 : (List.range 5).all (fun i => coeffAt (30+i)) = true := by decide +kernel
theorem coeffOk35 : (List.range 5).all (fun i => coeffAt (35+i)) = true := by decide +kernel
theorem coeffOk40 : (List.range 5).all (fun i => coeffAt (40+i)) = true := by decide +kernel
theorem coeffOk45 : (List.range 5).all (fun i => coeffAt (45+i)) = true := by decide +kernel
#print axioms coeffOk45
end Signed.Fast
