"""Generate full-interval price endpoints and defect instances."""
from pairs import data, power, samples, hull, witness2
from higher import terms,shapes
from catalog import bits
from objective import terms as triples
from fractions import Fraction as F
from math import isqrt,lcm
from collections import Counter
def endpoints(L,m):
    e=L[m][0]
    precision=10**8
    def coeff(i,up):
        y=L[i][0]*e*precision**2
        root=isqrt(y)
        if up and root**2<y:root+=1
        return F(2*(root-precision*e),(i-m)*precision)
    lo=max(coeff(i,False) for i in range(m))
    hi=min(coeff(i,False) for i in range(m+1,len(L)))
    lo0=max(coeff(i,True) for i in range(m))
    hi0=min(coeff(i,True) for i in range(m+1,len(L)))
    if lo>hi:
        assert hi0<lo0,(m,lo,hi,lo0,hi0)
        return
    assert power(L,m,2,lo) and power(L,m,2,hi)
    return lo0,lo,hi,hi0
def allsets(k):
    table=data(k)
    sets={(n,m):masks for n,m,e,l,u,masks in samples(52)} if k==3 else {}
    for n,L in table.items():
        if n<k or (k==3 and n>52):continue
        for m,l,h in hull(L)[1:-1]:
            e,B=L[m]
            bounds=endpoints(L,m)
            if bounds:
                for mask in sets[n,m] if k==3 else [B]:
                    yield n,m,e,mask,bounds
def weighted(k,n,B,T,full=False):
    E=[sum(1<<(i+j*h) for j in range(k)) for i in bits(B) for h in range(1,(n-1-i)//(k-1)+1) if all(B>>(i+j*h)&1 for j in range(k))]
    G=triples(n,B)[1] if k==3 else None
    P=[0]*n
    for w in E:
        for i in bits(w):P[i]|=w^(1<<i)
    for t in range(1,n):
        L=terms(k,n,t,B,[0]*n if full else P,T)
        if k==3 and not full:assert {z:F(r,2) for z,r in Counter(G[t]).items()}==L
        yield t,{x:F(1) for x in E},L
def generate():
    for k in range(3,8):
        T=max(data(k))
        for n,m,e,B,(l0,l,h,h0) in allsets(k):
            for t,E,L in weighted(k,n,B,T):
                assert len(E)==e and not E.keys()&L.keys()
                for v in [l0,l,h,h0]:
                    D=lcm(v.denominator,*(w.denominator for w in L.values()))
                    fee=int(D*v)
                    W=[(x,int(c*D)) for F0 in [E,L] for x,c in F0.items()]
                    assert n*fee+sum(w for x,w in W)<1<<62
                    yield (k,n,t,B,e,fee,D),W
        shapes.cache_clear()
if __name__=='__main__':
    for head,W in generate():print(*head,len(W),*(i for pair in W for i in pair))
