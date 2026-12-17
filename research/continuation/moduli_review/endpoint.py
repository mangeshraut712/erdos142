"""Specialize the independent direct witness evaluation to mu = 562123001/10^9."""
from pathlib import Path
p=Path(__file__).resolve().parents[1]/'behrend_review/tests/direct.py'
s=p.read_text()
assert 'rates=(562123000,562123040)' in s
s=s.replace('rates=(562123000,562123040)','rates=(562123000,562123001,562123040)')
# mass1 + mass2 is independent of rate. The floor is monotone and
# intersections.cpp checked 663671 at BOTH endpoints.
exec(compile(s,str(p),'exec'),{'__file__':str(p),'__name__':'__main__'})
