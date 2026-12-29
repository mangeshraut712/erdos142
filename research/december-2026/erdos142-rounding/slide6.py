"""Check the slot count and threshold rounding in FN."""
from itertools import combinations,product
from math import gcd
from collections import Counter
totals=[]
for i,j in combinations(range(6),2):
    d=j-i
    costs=[]
    for e in range(1,6):
        starts=[a for a in range(6-e) if gcd(d,e)==1 and (i<d or a<e)
                and (j+d>=6 or a+2*e>=6)]
        if starts:
            assert starts==list(range(min(starts),max(starts)+1))
        costs.append((len(starts)+2)//3)
    totals.append(costs[0]+max(costs[1],costs[3])+costs[2]+costs[4])
print('cross costs',totals,'total',sum(totals))
assert sum(totals)==57
# Realizations along an alternating physical progression, odd step, either orientation.
count=0
for h,step,phase,shift in product((1,3,5,7),(9,11,13),(0,1),(-2,-1,0,1,2)):
    site=lambda i:(i*step+phase*h-((i+phase)%2)*h)//2
    for i in range(6):
        for j in range(i+1,6):
            if not (0<=i+shift<6 and 0<=j+shift<6):continue
            assert {site(t) for t in range(6)} & {site(t-shift) for t in range(6)}
            if j-i in (2,4):
                val=abs(site(i)+site(j)-2*site((i+j)//2))
                assert val==(h if j-i==2 else 0)
            count+=1
print('shift and midpoint cases',count)
# Dual price units 1/12. Each of six starts is a word on six consecutive sites.
# Compute cheapest integer window completion greedily from left to right.
cases=0
for prices in product(range(3),repeat=8):
    x=(0,)+prices+(0,0)
    y=Counter()
    groups=[]
    for i in range(6):
        y[i]=max(0,12-sum(x[i:i+6])-sum(y[t] for t in range(i-2,i)))
    remaining=set(range(6))
    while remaining:
        i=min(remaining,key=lambda v:max(x[v:v+6]))
        groups.append(i)
        remaining-={v for v in remaining if abs(v-i)<=2}
    total=0
    for threshold in (1,2):
        S={i for i,v in enumerate(x) if v>=threshold}
        S.update(i+2 for i in groups if max(x[i:i+6])<threshold)
        assert all(S.intersection(range(i,i+6)) for i in range(6))
        total+=len(S)
    assert 6*total<=6*sum(x)+sum(y.values())
    cases+=1
print('dual rounding cases',cases)
