import os, json
from pathlib import Path
p=Path(os.environ['R'])/'output/erdos142_dec13/envelope'
data=json.loads((p/'planes.json').read_bytes())
def E(r,t): return max((a+b*r+c*t)/1e6 for k,lines in data for a,b,c in lines)
def D(t): return max(0,1.414*t-.436)
def lower(t): return min(((D(t)*1e6-a-c*t)/b if b else (0 if a+c*t>D(t)*1e6 else 1)) for k,lines in data for a,b,c in lines)
for i in range(40,51):
    t=i/100
    rmax=(t-.176)/1.169
    print(i,round(lower(t),5),round(rmax,5),round(E(rmax,t)-D(t),5),round(E(.5,t)-D(t),5))
