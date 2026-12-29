from itertools import combinations
from collections import Counter
from functools import lru_cache
from fractions import Fraction
@lru_cache(None)
def dp(F):
    if not F:return 0
    return 1+min(dp(frozenset(G for G in F if p not in G)) for p in next(iter(F)))
def test(q,R):
    A={x:x+2*q*3**x for x in range(q)}
    rows={}
    for i,j in combinations(range(q),2):
        if (i-j)%2==0:continue
        m=(i+j)*pow(2,-1,q)%q
        rows[i,j]=frozenset(combinations(sorted([i,m,j]),2))
    D=2**R; W=3*D**3; Z=2*(2*R+1)*W
    T={}
    for i,j in rows:
        d=(j-i)*pow(2,-1,q)%q
        C=Counter()
        for e in range(-R,R+1):
            for sign in [1,-1]:
                b=sign*d*pow(2,e,q)%q
                for l in range(q):
                    C[(i+l*b*pow(D,-1,q))%q,b]+=W//q+(l<W%q)
        assert sum(C.values())==Z
        T[i,j]=C
    groups=Counter()
    for center in set().union(*T.values()):
        prev=0
        for a in sorted(set(C[center] for C in T.values())-{0}):
            groups[frozenset(z for z in T if T[z][center]>=a)]+=a-prev
            prev=a
    lo=hi=Fraction(1)
    for mask in range(1,1<<len(rows)):
        S={x for i,x in enumerate(rows) if mask>>i&1}
        F=frozenset(rows[x] for x in S)
        price=dp(F)
        avg=Fraction(sum(n*dp(frozenset(rows[x] for x in G&S)) for G,n in groups.items()),Z)
        low=high=1
        for p in set().union(*F):
            Q=[T[x] for x in S if p in rows[x]]
            low=min(low,Fraction(sum(min(C[z] for C in Q) for z in set().union(*Q)),Z))
            high=max(high,Fraction(sum(max(C[z] for C in Q) for z in set().union(*Q)),Z))
        assert low*price<=avg<=high*price
        lo=min(lo,avg/price);hi=max(hi,avg/price)
    print(q,R,len(groups),(1<<len(rows))-1,lo,hi)
for q in [5,7]:
    for R in [1,3]:test(q,R)
def weighted_test():
    import random
    r=random.Random(142)
    strict=0
    for iteration in range(1000):
        V=list(range(7))
        T={i:set(r.sample(range(8),6)) for i in V}
        P={i:set(r.sample(range(5),2)) for i in V}
        def cost(S,weights):
            if not S:return 0
            return min(weights[p]+cost({i for i in S if p not in P[i]},weights) for p in P[next(iter(S))])
        low={};high={}
        for p in range(5):
            E=[T[i] for i in V if p in P[i]]
            if not E:continue
            low[p]=Fraction(1,len(set.union(*E)))
            h=len(set.intersection(*E))
            high[p]=Fraction(1,h) if h else 1
        base=cost(V,dict.fromkeys(range(5),1))
        groups=[{i for i in V if j in T[i]} for j in range(8)]
        L=sum(cost(S,low) for S in groups)
        U=sum(cost(S,high) for S in groups)
        assert L<=base<=U
        strict+=L<base<U
    print('weighted cases',iteration+1,'strict both sides',strict)
weighted_test()
