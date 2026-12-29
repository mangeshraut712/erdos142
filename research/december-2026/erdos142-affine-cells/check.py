from itertools import combinations,product
from collections import Counter
from math import prod
def test(k,q,R):
    primes=[p for p in range(2,k) if all(p%i for i in range(2,p))]
    D=prod(primes)**R
    W=k*D**3
    # Each step bucket holds a cyclic interval of W integers reduced mod q.
    weights=Counter()
    for exps in product(range(-R,R+1),repeat=len(primes)):
        r=prod(pow(p,e,q) for p,e in zip(primes,exps))%q
        weights[r]+=1;weights[-r%q]+=1
    Z=sum(weights.values())*W
    def law(x,d):
        out=Counter()
        for r,n in weights.items():
            b=d*r%q
            step=b*pow(D,-1,q)%q
            for j in range(min(q,W)):
                out[(x+j*step)%q,b]+=n*(1+(W-1-j)//q)
        return out
    worst=0
    for d in {1,*[a for a in range(2,q) if q%a==0]}:
        for i,j in combinations(range(k),2):
            P=law(-i*d,d)
            assert sum(P.values())==Z
            for u,v in product(range(k),repeat=2):
                if u==v:continue
                e=(j-i)*d*pow(v-u,-1,q)%q
                Q=law(-u*e,e)
                loss=Z-sum((P&Q).values())
                assert loss*(2*R+1)*D<=Z*(sum(max(a for a in range(k) if p**a<k) for p in primes)*D+2*(2*R+1))
                worst=max(worst,loss/Z)
    print(k,q,R,round(worst,6))
for k in [3,4,5,6]:
    for q in [29,49]:
        for R in [1,3]:test(k,q,R)
