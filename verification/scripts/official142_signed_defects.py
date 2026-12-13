"""Finite adversarial tests of the two lifts, allowing all source sets implicitly."""
from collections import Counter
import json

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def progressions(values,k):
    R=max(values)
    for x in values:
        for d in range(1,(R-x)//(k-1)+1):
            if all(x+d*j in values for j in range(1,k)):
                yield [values[x+d*j] for j in range(k)]


counts=Counter()
for q in range(1,26):
    v=q&(-q)
    p=q//v
    for i in range(2*v):
        n=4*q+13
        def h(x):
            return p*(((x-i-p)*pow(p,-1,v))%v)
        for full in (False,True):
            A={}
            for x in range(n):
                t=2*x-h(x)
                for z in ([t,t+q] if full or x%(2*v)==i else [t]):
                    assert z not in A
                    A[z]=x
                    assert (z-x-i-p)%v==0 and (z-2*x)%p==0
                    assert p-q<=z-2*x<=(q if full else p)
                    counts['images']+=1
            assert max(A)-min(A)+1<=2*n+(2*q-p if full else q)-1
            k=2*v+2 if full else 3
            for a in progressions(A,k):
                defects={x+z-2*y for x,y,z in zip(a,a[1:],a[2:])}
                assert defects<={0,q,-q}
                if defects!={0}:
                    assert q in defects
                    if full: assert -q in defects
                    counts['both' if full else 'positive']+=1
                counts['total']+=1
print(json.dumps(counts, sort_keys=True))
