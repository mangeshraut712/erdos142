"""Test the binary masks exactly on both leaf and whole-column laws."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
from math import prod
import json

counts = Counter()

def carry(h):
    t = (8*h).bit_length()
    d = F(1,2*((1<<t)-1))
    assert h*d/2 <= F(1,32)
    pr = [F(1<<(t-1-j),(1<<t)-1) for j in range(t)]
    assert sum(pr)==1
    for j in range(t):
        assert sum((1<<i)*(1 if i==j else -1 if i<j else 0) for i in range(t)) == 1
        counts['carry_choices']+=1
    for i in range(t):
        pl = pr[i]/2
        mn = sum(pr[i+1:],F(0))/2
        assert pl-mn==d
        for p in {F(1,2)-h*d/2,F(1,2)+(h-2)*d/2,F(3,8),F(5,8)}:
            a=(p-mn)/(1-pl-mn)
            assert 0<=a<=1
            assert pl+(1-pl-mn)*a==p+d and mn+(1-pl-mn)*a==p
            counts['leaf_laws']+=1
    return t,d

for h in list(range(1,501))+[2**i+j for i in range(10,51,5) for j in (-1,0,1)]:
    carry(h)
for h in (1,2):
    t,d=carry(h)
    nodes=list(range(2,2**(h+1)))
    leaves=list(range(2**h,2**(h+1)))
    columns=list(product([0,1],repeat=len(leaves)))
    laws={k:Counter() for k in product(nodes,[-1,1])}
    base=Counter()
    for edges in product([-1,1],repeat=len(nodes)):
        val={1:F(1,2)}
        for v,z in zip(nodes,edges):
            val[v]=val[v//2]+d*z/2
        for col in columns:
            a=prod(val[v] if m else 1-val[v] for m,v in zip(col,leaves))/2**len(nodes)
            base[col]+=a
            for k in zip(nodes,edges):
                laws[k][col]+=2*a
    assert sum(base.values())==1
    for col in columns:
        assert base[col]==base[tuple(1-c for c in col)]
    for (v,z),law in laws.items():
        assert sum(law.values())==1
        for col in columns:
            assert law[col]<=2*base[col]
            counts['domination_tests']+=1
    for v in nodes:
        for l in leaves:
            def mean(z):
                return sum(p*col[leaves.index(l)] for col,p in laws[v,z].items())
            assert mean(1)-mean(-1)==d*int(l//(1<<(h-v.bit_length()+1))==v)
            counts['path_bias_tests']+=1
print(json.dumps(dict(counts),sort_keys=True,indent=2))

