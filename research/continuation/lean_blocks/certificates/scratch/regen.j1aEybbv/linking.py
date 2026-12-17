from pathlib import Path
def emit(name,s):
 f=Path(name+'.lean')
 if not f.exists() or f.read_text()!=s:f.write_text(s)
def join(xs):
 if len(xs)==1:return xs[0]
 k=len(xs)//2
 return f'(join {join(xs[:k])} {join(xs[k:])})'
head='namespace Signed.Fast\nset_option maxRecDepth 18000\nset_option maxHeartbeats 30000000\n'
s='import Blocks\nimport CoeffData\nimport Sums\n'+head+'''
theorem coefficients : CoeffOK coeff slope := by
  refine ⟨slopeOk,?_⟩
  intro r hr
  have piece (a : ℕ) (h : (List.range 5).all (fun i => coeffAt (a+i)) = true)
      (l : a ≤ r) (u : r < a+5) : coeffAt r = true := by
    have e := List.all_eq_true.mp h (r-a) (List.mem_range.mpr (by omega))
    rwa [Nat.add_sub_of_le l] at e
  change coeffAt r = true
'''
for i in range(0,45,5):
 s+=f'  by_cases h{i} : r < {i+5}\n  · exact piece {i} coeffOk{i} (by omega) h{i}\n'
s+='''  exact piece 45 coeffOk45 (by omega) hr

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
'''
emit('Compare',s)
s='import Compare\n'+''.join(f'import Group{i:03d}\n' for i in range(28,400,12))+head
for a in range(28,400,12):
 s+=f'theorem part{a} : Complete coeff slope acc {a} {a+12} :=\n  '+join([f'(single b{g})' for g in range(a,a+12)])+'\n'
s+='theorem complete : Complete coeff slope acc 28 400 :=\n  '+join([f'part{i}' for i in range(28,400,12)])+'\n'
s+='''
theorem formulaExact (i : ℕ) (hi : i < 886) : Step.formula i = Scalar.Gval i :=
  finalFormula complete hi

theorem checkG : NestedCheck.valid (NestedCheck.compute 886) = true :=
  (Step.exactCheck 886).mpr ⟨rfl,formulaExact⟩

theorem tableLower : Step.TableLower := Step.validated checkG

open Step MeasureTheory RimInput
theorem signedCredit {C : Chart} {n : ℕ} {v : ℝ} (h : Earlier C n)
    (hv : -1 < v ∧ v < 1) (z s : ℕ) (hz : cut v 0 = micro z) :
    unit (n+5) * (Scalar.negative z s:ℝ) ≤ ∫ w in -micro s..0, PSlice C n v w :=
  tableCredit h tableLower hv z s hz

#check signedCredit
#print axioms formulaExact
#print axioms checkG
#print axioms tableLower
#print axioms signedCredit
end Signed.Fast
'''
emit("TableProof",s)
