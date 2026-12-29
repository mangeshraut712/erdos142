from pathlib import Path
from collections import Counter
from verify import completed
raw=[list(map(int,row.split())) for row in open('critical.log')]
cost={}
for k,n,q,mask,g,h1,h3,h5,p35,p15,p13,b,v in raw:
    key=(k,n,q,mask)
    assert key not in cost
    cost[key]=(v,b,(h1,h3,h5))
    assert v==min(6*min(h1,h3,h5),3*min(p35,p15,p13),2*b)
for k,name,lower,upper in [(3,'triple.log',16,47),(4,'four.log',26,38)]:
    data,r=completed('sample/'+name)
    assert len(data)==sum(r[n][1] for n in range(lower,upper+1))
    assert max(r)==upper
    totals=Counter()
    for a,n,q,mask,ni,nx,p in data:
        key=(a,n,q,mask)
        v,b,local=cost.pop(key)
        assert tuple(p[3:])==local and p[2]==b
        assert p[0]+p[1]>=b>=max(p[:2]) and sum(local)>=b>=max(local)
        assert mask.bit_count()==r[n][0]
        totals['optimizers']+=1
        if p[0]+p[1]>b:totals['below separate column sum']+=1
        if sum(local)>b:totals['below separate height sum']+=1
        if v<6*min(local):totals['lower mean than best height']+=1
        if v//6<min(local):totals['lower first strict demand']+=1
        assert v>=6
    print(k,lower,upper,totals)
assert not cost
