from pathlib import Path
import re
s=Path("Data.lean").read_text()
tables=re.findall(r'def table(\d+) : List Plane := \[(.*?)\]',s,re.S)
assert len(tables)==8
t1='''namespace Signed.OrdinaryCells
structure Form where
  c : Int
  r : Int
  a : Int
def charts : List (Nat × List Form) := ['''+',\n'.join('('+k+',['+v+'])' for k,v in tables)+''']
end Signed.OrdinaryCells
'''
Path("FormData.lean").write_text(t1)
Path('SameForms.lean').write_text('''import Data
import FormData
namespace Signed.OrdinaryCells
theorem same : charts.map (fun t => (t.1,t.2.map (fun p => Plane.mk p.c p.r p.a))) =
  ['''+','.join('('+k+',table'+k+')' for k,v in tables)+'''] := by rfl
#print axioms same
end Signed.OrdinaryCells
''')
