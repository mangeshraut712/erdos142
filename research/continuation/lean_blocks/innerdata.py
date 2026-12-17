from pathlib import Path
s=['''import Minorants
namespace Signed.Profiles
set_option maxRecDepth 16000
set_option maxHeartbeats 20000000
def Band (start : Nat) : Prop :=
  ∀ i k, start ≤ i → i < 101 → k < 1001 → lower i k = true

theorem addBand (n d : Nat) (h : rect n d 0 1001 lower = true)
    (r : Band (n+d)) : Band n := by
  intro i k a b c
  by_cases l : i < n+d
  · exact rectangle h a l (Nat.zero_le _) c
  · exact r i k (by omega) b c
theorem lastBand : Band 101 := by intro i k a b c; omega
''']
t='lastBand'
for i in reversed(range(0,101,4)):
    d=min(101-i,4)
    s.append(f'theorem inner{i} : rect {i} {d} 0 1001 lower = true := by decide +kernel')
    t=f'addBand {i} {d} inner{i} ({t})'
s.extend(['theorem inside : Band 0 := '+t,'#print axioms inside','end Signed.Profiles'])
Path('InnerGrid.lean').write_text('\n'.join(s)+'\n')
