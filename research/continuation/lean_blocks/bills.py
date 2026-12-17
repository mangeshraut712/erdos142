from pathlib import Path
s=['''import Cost
namespace Signed.Cost
set_option maxHeartbeats 80000000
set_option maxRecDepth 16000
def Bills (a : Nat) : Prop := ∀ i, a ≤ i → i < 443 → matchBill i = true
theorem step (a : Nat) (h : matchBill a = true) (r : Bills (a+1)) : Bills a := by
  intro i l u
  rcases Nat.eq_or_lt_of_le l with e|e
  · exact e ▸ h
  · exact r i e u
theorem done : Bills 443 := by intro i l h; omega
''']
last='done'
for b in reversed(range(0,442,17)):
    e=min(442,b+17)
    t='step 442 trial done' if e==442 else last
    for i in reversed(range(b,e)):
        s.append(f'theorem check{i} : matchBill {i} = true := by decide +kernel')
        t=f'step {i} check{i} ({t})'
    last='batch'+str(b)
    s.append(f'theorem {last} : Bills {b} := {t}')
s+=['''theorem allBills (i : Nat) (h : i < 443) : bill (i+1) = Signed.Scalar.Lval i :=
  of_decide_eq_true (batch0 i (Nat.zero_le _) h)
#print axioms allBills
end Signed.Cost''']
Path('Bills.lean').write_text('\n'.join(s)+'\n')
