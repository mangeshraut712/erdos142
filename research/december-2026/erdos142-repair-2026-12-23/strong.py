"""Check the stronger limiting comparison in addition to the finite one."""
from collections import Counter
from critical import bounds
from dual import wins
from fractions import Fraction as Q
marks={}
for line in open('dual.cost'):
    k,n,t,B,e,s,f,*w=map(int,line.split())
    marks[k,n,t,B]=Q(sum(w[1::2]),s*e)-1
    assert not wins(marks[k,n,t,B],1,k)
C=Counter();low={};prices={}
for line in open('ties.cost'):
    k,n,t,B,e,v,s,r,y,z,c=map(int,line.split())
    a,b=bounds(k-1)
    if r>=a*e*s:
        assert r>b*e*s
        val=marks[k,n,t,B]
        assert val>b
        low[k]=min(low.get(k,val),val)
        C[k,'log and cubic']+=1
    elif not wins(Q(r,s),e,k):
        assert (k,n,t,B) in marks
        C[k,'cubic only']+=1
    else:
        C[k,'below']+=1
assert sum(C.values())==2703 and len(marks)==462
print(C,'min normalized dual bills',low)
for line in open('entire.cost'):
    k,n,t,B,e,v,s,r,y,z,c=map(int,line.split())
    if not wins(Q(r,s),e,k) and wins(Q(y,s),e,k):
        assert (k,n,e,z.bit_count())==(7,49,13,1)
        prices.setdefault(B,[]).append(t)
assert len(prices)==4 and all(T==list(range(7,49,7)) for T in prices.values())
print('full convention at displayed prices',prices)
