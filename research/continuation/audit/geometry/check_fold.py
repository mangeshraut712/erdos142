"""Small exact finite calculations for the variant using real projected APs."""
from itertools import product,combinations
from math import prod
from functools import cache
import json
assert __debug__

def edges(m,q,d):
    n=m*q
    I=list(product(range(n),repeat=d))
    where={p:i for i,p in enumerate(I)}
    res=set()
    for j,y in enumerate(I):
        for i,x in enumerate(I):
            for c in product((-1,0,1),repeat=d):
                z=tuple((2*b-a-u)%n for a,b,u in zip(x,y,c))
                if any(a%q+r%q-2*(b%q)+u for a,b,r,u in zip(x,y,z,c)):
                    res.add((1<<i)|(1<<j)|(1<<where[z]))
    return res

def mesh_edges(m,q,d):
    # Doubled grid, enough to realize c=-1,0,1.
    n=m*q
    a=2*n
    I=list(product(range(a),repeat=d))
    J=list(product(range(n),repeat=d))
    where={p:1<<i for i,p in enumerate(J)}
    data={p:(where[tuple(i//2 for i in p)],tuple(i%(2*q) for i in p)) for p in I}
    res=set()
    for x in I:
        i,u=data[x]
        for y in I:
            j,v=data[y]
            z=tuple((2*b-a0)%a for a0,b in zip(x,y))
            k,w=data[z]
            if any(e+g!=2*f for e,f,g in zip(u,v,w)):res.add(i|j|k)
    return res

def optimum(A,N):
    # Branch on a violated edge. Memoize all attained bit masks.
    E=sorted(A,key=lambda e:(e.bit_count(),e))
    @cache
    def grow(mask):
        for e in E:
            if e&mask==e:
                return max(grow(mask^(1<<i)) for i in range(N) if e>>i&1)
        return mask.bit_count()
    result=grow((1<<N)-1)
    if N<=16:
        trial=max(mask.bit_count() for mask in range(1<<N) if all(mask&e!=e for e in E))
        assert result==trial
    return result

def check(m,q,d):
    A=edges(m,q,d)
    B=mesh_edges(m,q,d)
    assert A==B
    n=(m*q)**d
    value=optimum(A,n)
    assert value*2**d<=n or m%2==0
    assert value>=(m*(q//2))**d
    if m%2 and q%2==0:assert value*2**d==n
    return {'m':m,'q':q,'d':d,'n':n,'value':value,'edges':len(A)}

if __name__=='__main__':
    rows=[check(m,q,1) for m in range(1,7) for q in range(1,13) if m*q<=16]
    rows.extend(check(m,q,2) for m in range(1,5) for q in range(1,5) if m*q<=4)
    print(json.dumps(rows,sort_keys=True,indent=2))
