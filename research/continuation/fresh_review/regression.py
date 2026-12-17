"""Test both offsets, truncation sides and neighborhood of crossing."""
from fractions import Fraction as F
import grids as new
import importlib.util
from pathlib import Path
assert __debug__
spec=importlib.util.spec_from_file_location('old',Path(__file__).resolve().parents[1]/'moduli_review/grids.py')
old=importlib.util.module_from_spec(spec)
spec.loader.exec_module(old)
c=0; changed=0
for gap in ['1e-20','1e-13','1e-10','4e-10','5e-10','6e-10','9e-10','1.1e-9']:
 h=F('.114')-F(gap)
 w=(2-h-F('.51'))/F('1.5')
 for t in [1-h,F('.772')+h+new.gamma,F('.8860000002'),F('.8860000005')]:
  for shift in [F('-1e-21'),F(0),F('1e-21')]:
   for bit in [0,2]:
    tau=t+shift
    x=(w,bit+tau,F('1.2'),F('.5'))
    assert new.rec('T',w,x[1:]) if bit==0 else new.rec('T',w,(tau,)+x[2:])
    ok=new.rec('T',F(0),x)
    assert ok==(tau>=(1-h if bit else F('.772')+h+F('1e-9')))
    prev=old.rec('T',F(0),x)
    if prev!=ok:
     assert ok and bit==2 and 1-h<=tau<F('.772')+h+F('1e-9')
     changed+=1
    c+=1
assert changed>0
print('boundary cases',c,'false negatives in old oracle',changed)
