#!/usr/bin/env python3
"""Integer checks on the finite progressions in PAIRED_SAMPLING.md."""
from math import gcd
from itertools import product
from collections import Counter
from random import Random
import json

def grid():
    c=Counter()
    rng=Random(142)
    for N in range(2,60):
        for P in sorted({2*N-1,2*N,2*N+1,3*N,4*N,8*N-1,17*N+3,250*N-1}):
            d=max(1,P//(2*N))
            assert 4*N*d>=P and (2*N-1)*d<=P
            progression=[i*d%P for i in range(N)]
            assert len(set(progression))==N
            assert all(4*N*min((x-y)%P,(y-x)%P)>=P
                       for i,x in enumerate(progression) for y in progression[i+1:])
            c["separations"]+=1
            marked={rng.randrange(P) for _ in range(4*N)}
            counts=Counter((x-j)%P for x in marked for j in progression)
            M=max(counts.values())
            assert sum(counts.values())==N*len(marked)<=P*M
            for k in (1,2,4,8,16):
                sums={i*d%P for i in range(-k*(N-1),k*(N-1)+1)}
                assert len(sums&marked)<=(2 if k==1 else 2*k+1)*M
                c["sum_covers"]+=1
            c["translate_averages"]+=1
    for N in range(2,15):
        for P in (2*N-1,2*N,3*N+1):
            d=max(1,P//(2*N))
            samples=[i*d%P for i in range(N)]
            for _ in range(12):
                A=[x for x in samples if rng.randrange(5)]
                if not A: continue
                p=Counter((x-y)%P for x,y in product(A,repeat=2))
                good={u for u in p if rng.randrange(3)}
                weight=sum(p[u] for u in good)
                if not weight: continue
                V=[v for v in A if sum(1 for x in A if (x-v)%P in good)*2*len(A)>=weight]
                assert 2*len(V)*len(A)>=weight
                for v in V:
                    T=[x for x in A if (x-v)%P in good]
                    reps={(x-y)%P:(x,y) for x,y in product(T,repeat=2)}
                    assert all((x-v)%P in good and (y-v)%P in good and (x-y)%P==D
                               for D,(x,y) in reps.items())
                    c['representative_families']+=1
    return c

if __name__=="__main__":
    print(json.dumps(dict(status="passed",**grid()),indent=2))
