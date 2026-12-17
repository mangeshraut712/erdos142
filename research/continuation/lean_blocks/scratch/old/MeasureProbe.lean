import Recursion
import Mathlib.MeasureTheory.Integral.IntervalIntegral.Periodic
import Mathlib.MeasureTheory.Constructions.Pi
import Mathlib.MeasureTheory.Group.Prod
open MeasureTheory
#synth IsProbabilityMeasure (volume : Measure UnitAddCircle)
variable (d : ℕ)
#synth (volume : Measure (AllLengths.Torus d)).IsAddLeftInvariant
#check Measure.addHaar
#check Measure.addHaarMeasure
#check Measure.addHaar_eq_of_isAddHaarMeasure
#check Measure.real
