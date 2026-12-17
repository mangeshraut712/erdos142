import PrefixSpec
namespace Signed.Step
open NestedCheck Scalar AllLengths MeasureTheory RimInput
set_option maxHeartbeats 1800000
set_option maxRecDepth 12000

theorem computeEq (n : ℕ) : compute n = tabulate n (outer entries) := rfl

theorem programEq (n i : ℕ) (hi : i < n) : (compute n)[i]? = some (formula i) := by
  rw [computeEq,(tabSpec n (outer entries)).2 i hi,outerSpec]

theorem exactCheck (n : ℕ) :
    valid (compute n) = true ↔ n = 886 ∧ ∀ i < n, formula i = Gval i := by
  have e : (compute n).size = n := by rw [computeEq]; exact (tabSpec _ _).1
  unfold valid
  rw [Bool.and_eq_true,beq_iff_eq,e,List.all_eq_true]
  constructor
  · rintro ⟨rfl,p⟩
    refine ⟨rfl,fun i hi => ?_⟩
    have q := p i (List.mem_range.mpr hi)
    rwa [beq_iff_eq,programEq _ _ hi,Option.some.injEq] at q
  · rintro ⟨rfl,p⟩
    refine ⟨rfl,fun i hi => ?_⟩
    have q := List.mem_range.mp hi
    rw [beq_iff_eq,programEq _ _ q,p i q]

theorem validated (h : valid (compute 886) = true) : TableLower :=
  fun i hi => ((exactCheck _ |>.mp h).2 i hi).symm.le

theorem creditFromCheck {C : Chart} {n : ℕ} {v : ℝ} (h : Earlier C n)
    (check : valid (compute 886) = true)
    (hv : -1 < v ∧ v < 1) (z s : ℕ) (hz : cut v 0 = micro z) :
    unit (n+5) * (negative z s:ℝ) ≤ ∫ w in -micro s..0, PSlice C n v w :=
  tableCredit h (validated check) hv z s hz

#check creditFromCheck
#print axioms programEq
#print axioms exactCheck
#print axioms creditFromCheck
end Signed.Step
