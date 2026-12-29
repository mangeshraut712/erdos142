"""FV. Group competing grids at a common base endpoint."""
from itertools import combinations
from fractions import Fraction
from collections import defaultdict

def indices(bits):
    while bits:
        yield (bits&-bits).bit_length()-1
        bits &= bits-1

def bound(k,h,power=0):
    pairs=list(combinations(range(k),2))
    base=set(range(k))
    rows=[]
    ends=[]
    through=[0]*k
    at=defaultdict(int)
    for i,l in pairs:
        d=l-i
        delta=(d+(-1)**i*(d%2)*h)//2
        for j,v in pairs:
            e=v-j
            if e%2==0 and delta%(e&-e)!=(e&-e)//2:continue
            row={i+Fraction(d*(t-j),e) for t in range(k)}
            if len(row&base)!=2:continue
            mask=1<<len(rows)
            through[i]|=mask
            through[l]|=mask
            for x in row:at[x]|=mask
            rows.append(row)
            ends.append({i,l})
    def valuation(row):
        a,b=sorted(row)[:2]
        gap=b-a
        return (gap.numerator&-gap.numerator).bit_length()-(gap.denominator&-gap.denominator).bit_length()
    levels=list(map(valuation,rows))
    layers=defaultdict(int)
    for u,z in enumerate(levels):layers[z]|=1<<u
    adj=[]
    for (i,l),row in zip(ends,rows):
        one=two=three=0
        for x in row:
            three|=two&at[x]
            two|=one&at[x]
            one|=at[x]
        adj.append(three&(through[i]|through[l]|~layers[levels[len(adj)]]))
    left=(1<<len(rows))-1
    groups=[]
    while left:
        pool=left
        common=defaultdict(lambda:set(base))
        group=[]
        while pool:
            u=min(indices(pool),key=lambda v:(0 if pool==left else -(adj[v]&pool).bit_count()/(adj[v]&left).bit_count()**power,(adj[v]&left).bit_count()))
            assert all(len(rows[u]&rows[v])>=3 for v in group)
            group.append(u)
            left^=1<<u
            z=levels[u]
            common[z] &= ends[u]
            assert common[z]
            pool &= left&adj[u]
            if len(common[z])==1:pool &= through[next(iter(common[z]))]|~layers[z]
        groups.append(group)
    assert sorted(u for g in groups for u in g)==list(range(len(rows)))
    for g in groups:
        for z in {levels[u] for u in g}:
            assert set.intersection(*(ends[u] for u in g if levels[u]==z))
        assert all(len(rows[u]&rows[v])>=3 for u,v in combinations(g,2))
    return len(groups)

if __name__=='__main__':
    for k in range(6,15):
        powers=[3,2,1,4,5,6,0] if k==13 else [0]
        costs=[]
        for h in range(1,16,2):
            for power in powers:
                c=bound(k,h,power)
                if c<15*k:break
            costs.append(c)
        print(k,costs,max(costs)+k,16*k,flush=True)
