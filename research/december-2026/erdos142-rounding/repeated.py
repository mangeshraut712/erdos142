"""Repeated residues, modular completions and physical lifts. Run without -O."""
from itertools import combinations, product
from math import factorial, gcd
from random import Random
rng = Random(142)
P = [sum(x*3**i for i,x in enumerate(t)) for t in product(range(2),repeat=4)]
R = len(P)
n,U = 8800,400
def rows(A,k):
    return {tuple(x+i*(y-x) for i in range(k)) for x,y in combinations(sorted(A),2)
            if all(x+i*(y-x) in A for i in range(k))}
for k in range(3,7):
    totals = [0]*5
    for T in range(11,23):
        if gcd(T,factorial(k-1))!=1: continue
        for p in [5,7]:
            if p<k: continue
            A = {2*i+T*p*i*i for i in range(k)}
            assert not rows(A,k)
            for v in rng.sample(range(n),100):
                if not rows(A|{v},k): A.add(v)
            V = {v%(p*T):v for v in sorted(A,reverse=True)}
            loss = len(A)-len(V)
            assert 0<loss<=sum((y-x)%(p*T)==0 for x,y in combinations(sorted(A),2))
            assert len(V)>T
            E=set()
            for x,y in combinations(V,2):
                for u,v in [(x,y),(y,x)]:
                    r=[(u+i*(v-u))%(p*T) for i in range(k)]
                    if not all(z in V for z in r): continue
                    b=[z%T for z in r]
                    if b[0]<b[1] and (b[1]-b[0])%2==0 and all(z==b[0]+i*(b[1]-b[0]) for i,z in enumerate(b)):
                        E.add(tuple(V[z] for z in r))
            slots=set()
            for e in E:
                for i,j in combinations(range(k),2):
                    key=(e[i],e[j],i,j)
                    assert key not in slots
                    slots.add(key)
                    H=[(j-i)*e[t]-(j-t)*e[i]-(t-i)*e[j] for t in range(k)]
                    assert any(H) and all(h%(p*T)==0 and abs(h)//(p*T)<=6*k*U/p for h in H)
            hits=0
            for a in range(101):
                c={v:R*((v//T*101+p*(a*(v%T)+a*a))%(101*p))//(101*p) for v in V.values()}
                X={v%T+3*T*(3*P[j]+(v%T-P[j])%2):v for v,j in c.items()}
                assert len(X)==len(V) and max(X)<n and all(x%2==0 for x in X)
                actual={tuple(X[x] for x in row) for row in rows(X,k)}
                assert actual=={e for e in E if len({c[v] for v in e})==1}
                hits+=len(actual)
            assert hits
            totals=[a+b for a,b in zip(totals,[loss,len(E),len(slots),101,hits])]
    print(k,'loss, eligible, pair slots, lifts, survivors',*totals)
