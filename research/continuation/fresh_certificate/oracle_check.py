"""Run an in-memory correction of the offset cutoff, test both lifts and compare existing sections."""
import io,contextlib,json
from pathlib import Path
assert __debug__
p=Path("../moduli_review/grids.py").resolve()
src=p.read_text()
old="""  opts=lifts(pt[1],F('.772')+h+gamma,C)
  opts=[(t,b) for t,b in opts if not b or t>=1-h]"""
new="""  opts=lifts(pt[1],min(F('.772')+h+gamma,1-h),C)
  opts=[(t,b) for t,b in opts if t>=(1-h if b else F('.772')+h+gamma)]"""
scope={'__name__':'oracle','__file__':str(p)}
exec(compile(src.replace(old,new),str(p),'exec'),scope)
F=scope['F'];rec=scope['rec']
for i in [1,3,5,8,9]:
    h=F('.114')-F(i,10**10);w=(2-h-F('.51'))/F('1.5')
    for b in [0,2]:
        bottom=1-h if b else F('.772')+h+F('1e-9')
        for delta in [-1,0,1]:
            assert rec('T',F(0),(w,b+bottom+F(delta,10**11),F('1.2'),F('.5')))==(delta>=0)
rec.cache_clear()
scope['events'].clear()
out=io.StringIO()
with contextlib.redirect_stdout(out):scope['main']()
data=json.loads(out.getvalue())
print('corrected oracle agrees with stored results',data==json.loads(p.with_suffix('.json').read_text()),'sections',len(data['sections']))
assert data==json.loads(p.with_suffix('.json').read_text())
