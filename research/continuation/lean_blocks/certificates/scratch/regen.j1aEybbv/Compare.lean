import Blocks
import CoeffData
import Sums
namespace Signed.Fast
set_option maxRecDepth 18000
set_option maxHeartbeats 30000000

theorem coefficients : CoeffOK coeff slope := by
  refine ⟨slopeOk,?_⟩
  intro r hr
  have piece (a : ℕ) (h : (List.range 5).all (fun i => coeffAt (a+i)) = true)
      (l : a ≤ r) (u : r < a+5) : coeffAt r = true := by
    have e := List.all_eq_true.mp h (r-a) (List.mem_range.mpr (by omega))
    rwa [Nat.add_sub_of_le l] at e
  change coeffAt r = true
  by_cases h0 : r < 5
  · exact piece 0 coeffOk0 (by omega) h0
  by_cases h5 : r < 10
  · exact piece 5 coeffOk5 (by omega) h5
  by_cases h10 : r < 15
  · exact piece 10 coeffOk10 (by omega) h10
  by_cases h15 : r < 20
  · exact piece 15 coeffOk15 (by omega) h15
  by_cases h20 : r < 25
  · exact piece 20 coeffOk20 (by omega) h20
  by_cases h25 : r < 30
  · exact piece 25 coeffOk25 (by omega) h25
  by_cases h30 : r < 35
  · exact piece 30 coeffOk30 (by omega) h30
  by_cases h35 : r < 40
  · exact piece 35 coeffOk35 (by omega) h35
  by_cases h40 : r < 45
  · exact piece 40 coeffOk40 (by omega) h40
  exact piece 45 coeffOk45 (by omega) hr

theorem compareAll : (List.range 886).all (fun i => finish acc i == Scalar.Gval i) = true :=
  by decide +kernel

theorem finalFormula (all : Complete coeff slope acc 28 400) {i : ℕ} (hi : i < 886) :
    Step.formula i = Scalar.Gval i := by
  have q := List.all_eq_true.mp compareAll i (List.mem_range.mpr hi)
  rw [← finishEq coefficients all hi]
  exact beq_iff_eq.mp q

#print axioms coefficients
#print axioms finalFormula
end Signed.Fast
