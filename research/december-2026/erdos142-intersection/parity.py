"""Exhaustive check on the 3+3 bipartition. Run with assertions enabled."""
from itertools import combinations
from fractions import Fraction
from collections import Counter
from functools import lru_cache
K=4998
alpha=Fraction(1,1+3*K)
eps=alpha/(2+5*K)
assert eps==Fraction(1,374755040)
X=7
Y=56
edges=[sum(1<<j for j in c) for c in combinations(range(6),3) if c not in ((0,1,2),(3,4,5))]
def family(pred):
    return sum(1<<i for i,e in enumerate(edges) if pred(e))
at=[family(lambda e:e&1<<i) for i in range(6)]
avoid=[family(lambda f:not f&e) for e in edges]
@lru_cache(None)
def tau(h):
    if not h:return 0
    e=edges[(h&-h).bit_length()-1]
    return 1+min(tau(h&~at[i]) for i in range(6) if e&1<<i)
@lru_cache(None)
def match(h):
    if not h:return 0,0
    i=(h&-h).bit_length()-1
    v,m=match(h&avoid[i])
    return max((v+1,m|edges[i]),match(h&(h-1)))
bad=bytearray(1<<len(edges))
counts=Counter()
for h in range(len(bad)):
    a=h
    while a:
        x=a&-a
        if bad[h^x]:break
        a^=x
    v,m=match(h)
    if a or (v==1 and tau(h)>2):
        bad[h]=1
        continue
    r=match(h&family(lambda e:(e&m).bit_count()==1))[0]
    loss=3*v-tau(h)
    assert r<=K*loss and eps*v<=loss
    subs=[h&family(lambda e:(e&m).bit_count()==2 and not e&m&color) for color in (X,Y)]
    assert sum(match(f)[0] for f in subs)<=v
    assert all(tau(f)<=(3-alpha)*match(f)[0] for f in subs)
    assert 2*tau(h)<=3*v+5*r+sum(tau(f) for f in subs)
    counts[v,tau(h)]+=1
print('total',len(bad),'eligible',sum(counts.values()),'excluded',sum(bad))
print(sorted(counts.items()))
