"""Independent arithmetic cross-check. No Lean proof depends on this script."""
from pathlib import Path
import re
from itertools import accumulate
from ast import literal_eval
if not __debug__:raise RuntimeError("Use Python without optimization")
def numbers(text,name):
    result={}
    for k,s in re.findall(r'def '+name+r'(\d+) : Nat := 0x([a-f0-9]+)',text):
        assert len(s)%8==0 and int(k) not in result
        result[int(k)]=[int(s[p:p+8],16) for p in range(0,len(s),8)][::-1]
    return result
p=literal_eval(re.search(r'def pRow : List Nat :=\s*(\[.*?\])',Path('../Minorants.lean').read_text(),re.S)[1])
e=numbers('\n'.join(t.read_text() for t in sorted(Path('.').glob('Group*.lean'))),'e')
m=numbers(Path('Sums.lean').read_text(),'acc')
assert set(e)==set(range(28,400)) and set(m)==set(range(140,2001))
assert m[140]==[0]*178
def prefix(f):return list(accumulate(f,initial=0))
def cost(v,low,high):
    def at(t):return v[t] if t<2001 else v[-1]+1420000*(t-2000)
    return max(0,(500*max(at(high)-at(low),0))//(563*2000)-1)
def bottom(i,j):return max(0,-((i-15*j-15)//10)-980)
def top(i,j):return min(3772,(10200+15*j-i-1)//10)
def term(j,k):
    return (10*((100-k%100)*p[k//100]+(k%100)*p[k//100+1])+(1999-j)*(1999-k)//50)
base=[prefix(term(j,k) for k in range(2000)) for j in range(2000)]
print('Direct base maximum',max(v[-1] for v in base),flush=True)
G=[0]*886
spans=[(max(140,-((26960-43*(i+1))//30)),min(2000,991+3*i//2)) for i in range(886)]
for j in range(140,2000):
    v=prefix(0 if j < 200 and k >= 1320 else cost(base[k],bottom(j,k),
        min(top(j,k),max(888+3*k//2,(2846000+4300*k)//3000))) for k in range(2000))
    assert v==e[j//5],j
    for i,(l,u) in enumerate(spans):
        b=cost(v,bottom(i,j),top(i,j))
        assert b==m[j+1][i//5]-m[j][i//5],(j,i)
        if l<=j<u:G[i]+=b
G=[max(0,500*x//(563*2000)-1) for x in G]
stored=int(re.search(r'def GvalData : Nat := (0x[0-9a-f]+)',Path('../Moments.lean').read_text())[1],16)
assert all(x == ((stored>>(20*i))&1048575) for i,x in enumerate(G))
print('Direct maxima for inner and outer prefixes',max(max(v) for v in e.values()),max(max(v) for v in m.values()))
print('All 886 direct entries matched. Sum',sum(G),'range',min(G),max(G))
