import Data
import FormData
namespace Signed.OrdinaryCells
theorem same : charts.map (fun t => (t.1,t.2.map (fun p => Plane.mk p.c p.r p.a))) =
  [(0,table0),(209000,table209000),(269000,table269000),(304000,table304000),(340000,table340000),(380000,table380000),(440000,table440000),(500000,table500000)] := by rfl
#print axioms same
end Signed.OrdinaryCells
