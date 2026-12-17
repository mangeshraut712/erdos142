import Recursion
import Mathlib.MeasureTheory.Integral.IntervalIntegral.Periodic
import Mathlib.MeasureTheory.Constructions.Pi
import Mathlib.MeasureTheory.Group.Prod

namespace Signed
open MeasureTheory AllLengths Filter
noncomputable section

local instance unit_probability : IsProbabilityMeasure (volume : Measure UnitAddCircle) :=
  ⟨UnitAddCircle.measure_univ⟩

def massRegion (C : Chart) (d : ℕ) := interior (region C d)

def Mass (C : Chart) : Prop :=
  ∀ d : ℕ, 11 ≤ d →
    (802533767 / 10^28 : ℝ) * (562123001 / 10^9 : ℝ)^d ≤
      volume.real (massRegion C d)

theorem blocks_of_mass {C : Chart} (cert : Mass C) : Blocks := by
  intro d hd
  refine ⟨volume,massRegion C d,inferInstance,inferInstance,
    isOpen_interior.measurableSet,?_,cert d hd⟩
  intro P hp
  exact score C d P (fun x hx => interior_subset (hp x hx))

theorem result {C : Chart} (cert : Mass C) (m : ℕ) (hm : 2 ≤ m) :
    ∀ᶠ n : ℕ in atTop, ∃ A : Finset (Fin n → ZMod m), Good A ∧
      ((562123 / 1000000 : ℝ) * m)^n ≤ A.card :=
  target (blocks_of_mass cert) m hm

#print axioms blocks_of_mass
#print axioms result
end
end Signed
