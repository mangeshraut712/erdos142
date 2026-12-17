from json import load
from math import prod
from test import power,edges
from fractions import Fraction as F
data={(x['k'],x['N']):x for x in load(open('../certificates/interval_profile.json'))['runs']}
checks=0
found=None
for (k,n),x in sorted(data.items()):
    E=edges(n,k)
    for j,m in enumerate(x['witness_masks']):
        assert m.bit_count()==j and sum(all(m>>i&1 for i in e) for e in E)==x['edges'][j]
    if n<2: continue
    ps=power(n)
    def rank(p):
        j,s=divmod(n,p)
        return (p-s)*data[k,j]['r']+(s*data[k,j+1]['r'] if s else 0)
    for j in range(1,len(ps)+1):
        P=ps[:j]
        for H in range(1,26):
            if prod(P)<n**H:break
            score,size=max((H*m-v,m) for m,v in enumerate(x['edges']))
            # H*(weighted rank) >= H*C by exact cross multiplication
            assert prod(p**(H*rank(p)) for p in P)>=prod(P)**score
            checks+=1
            if score>H*min(map(rank,P)) and not found:
                p=min(P,key=rank)
                found=(n,k,H,P,p,rank(p),F(score,H),[i+1 for i in range(n) if x['witness_masks'][size]>>i&1])
print('finite rank comparisons',checks)
print('minimum shortcut failure',found)
