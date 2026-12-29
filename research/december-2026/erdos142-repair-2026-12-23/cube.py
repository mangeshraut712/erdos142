"""Reprice all interior-size examples at exponent three.
Classify feasibility using integer cubes and the free rank. Use the
algebraic finite coefficient 2(1-1/sqrt(k-1)) without logarithms."""
from cases import data,weighted,allsets,power,shapes
from math import lcm
from fractions import Fraction as F
from collections import Counter
import sys
def locate(L,m,D):
    e=L[m][0]
    lo=F(1);hi=F(100000);outlo=lo;outhi=hi
    A=10**10
    for i,(y,_) in enumerate(L):
        if i==m:continue
        left=0;right=100000*A
        while right-left>1:
            mid=(left+right)//2
            if e*mid**D<=y*(D*e*A)**D:left=mid
            else:right=mid
        if e*left**D==y*(D*e*A)**D:right=left
        def f(x):return F(x-D*e*A,(i-m)*A)
        if i<m:lo=max(lo,f(left));outlo=max(outlo,f(right))
        else:hi=min(hi,f(left));outhi=min(outhi,f(right))
    if lo<=hi:
        assert power(L,m,D,lo) and power(L,m,D,hi)
        return lo,hi
    assert outlo>outhi
def masks():
    for k in range(3,8):
        T=data(k)
        hist=Counter()
        for n,m,e,B,iv in allsets(k):
            v=locate(T[n],m,3)
            if not v:continue
            assert not locate(T[n],m,4)
            print(k,n,m,e,B,*v,file=sys.stderr,flush=True)
            yield k,n,e,B,v[0],max(T)
        shapes.cache_clear()
def ties():
    from pathlib import Path
    masks3=list(masks())
    lookup={(k,n,B.bit_count()):(e,v,cap) for k,n,e,B,v,cap in masks3}
    S={tuple(map(int,line.split())) for line in Path('tied3').read_text().splitlines()}
    assert len(S)==len(Path('tied3').read_text().splitlines())
    for k,n,e,B,v,tall in masks3:assert (k,n,B.bit_count(),e,B) in S
    for k,n,m,e,B in sorted(S):
        assert m==B.bit_count() and B<2**n
        assert (k,n,m,e,int(format(B,'0'+str(n)+'b')[::-1],2)) in S
        g,v,tall=lookup[k,n,m];assert e==g
        # The lower endpoint is exact here or within 10^(-10).
        yield k,n,e,B,v,tall
def make():
    for k,n,e,B,v,tall in (ties() if 'ties' in sys.argv else masks()):
        for t,E,H in weighted(k,n,B,tall,'full' in sys.argv):
            assert len(E)==e
            den=lcm(v.denominator,*(w.denominator for w in H.values()))
            X=[(x,int(w*den)) for group in (E,H) for x,w in group.items()]
            assert sum(w for x,w in X)+v*den*n<1<<62
            print(k,n,t,B,e,int(v*den),den,len(X),*(j for a in X for j in a))
def analyze():
    def cheap(y,s,e,q):
        return y<2*e*s and q*(2*e*s-y)**2>4*e**2*s**2
    C=Counter()
    out={}
    for line in sys.stdin:
        k,n,t,B,e,v,s,F0,M,Z,calls=map(int,line.split())
        raw=cheap(F0,s,e,k-1); win=cheap(M,s,e,k-1)
        C[k,'below' if raw else ('repair' if win else 'never at v')]+=1
        out.setdefault((k,n,B),[]).append(('+' if raw else 'R') if win else '.')
        if win and not raw:print('repair',k,n,B,t,F(v,s),F(F0,s),F(M,s),Z)
    print(C)
    for (k,n,B),S in out.items():
        assert len(S)==n-1
        print(k,n,B,''.join(S))
if __name__=='__main__':
    if 'check' in sys.argv:analyze()
    else:make()
