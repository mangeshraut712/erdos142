"""Check the contraction per word by reconstructing target progressions."""
from itertools import combinations,product
from math import gcd,ceil
from collections import Counter
from fractions import Fraction as Q
from recount import weights

def maps(n,limit,relax=0):
    for p in range(2,limit+1):
        for q in range((p+1)//2,p):
            if gcd(p,q)!=1: continue
            for t in range(1,10):
                h=p*t
                for u in range(t):
                    if (gcd(t,u)==1)==(relax==1): continue
                    for b in range(0,h,max(1,h//5)):
                        S={}
                        for x in range(n):
                            r=((p*u-q)*x+b)%h
                            if r>=q*t+(relax==2):continue
                            assert (q*x+r-b)%p==0
                            y=(q*x+r-b)//p
                            if y in S:
                                yield t,p,q,u,b,{},('collision',S[y],x,y)
                                break
                            S[y]=x
                        else:
                            if S:assert max(S)-min(S)<Q(q*(n+t),p)
                            yield t,p,q,u,b,S,None
def test(relax):
    C=Counter()
    for t,p,q,u,b,V,bad in maps(36,12,relax):
        if bad:
            assert relax
            print('relaxed',relax,(t,p,q,u,b),bad)
            return
        C['maps']+=1
        for a,z in combinations(sorted(V),2):
            for k in range(3,8):
                if (z-a)%(k-1):continue
                step=(z-a)//(k-1)
                source=[V.get(a+i*step) for i in range(k)]
                if None in source:continue
                gaps=[j-i for i,j in zip(source,source[1:])]
                g=min(gaps)
                if max(gaps)==g:
                    C[k,'old']+=1;continue
                S=tuple((x-source[0]-i*g)//t for i,x in enumerate(source))
                if not set(gaps)=={g,g+t} or S not in weights(k):
                    assert relax
                    print('relaxed',relax,(t,p,q,u,b),source,gaps)
                    return
                C[k,'carry']+=1
    assert not relax;print('images',sum(C.values())-C['maps'],C)
def triples(A):
    return [(x,(x+z)//2,z) for x,z in combinations(sorted(A),2) if (x+z)%2==0 and (x+z)//2 in A]
def paircheck(n):
    # Use distinct labels y first, then compare with bit reconstruction.
    C=Counter()
    for mask in range(1,1<<n):
        B={i for i in range(n) if mask>>i&1}
        m=len(B);E=triples(B);e=len(E)
        P={frozenset(p) for w in E for p in combinations(w,2)}
        Full=Counter();Screen=Counter()
        for x,z in combinations(B,2):
            for y in B-{x,z}:
                r=abs(x+z-2*y)
                if not r:continue
                Full[r]+=1
                if all(frozenset(p) not in P for p in combinations((x,y,z),2)):Screen[r]+=1
        for t in range(1,n):
            C['maps']+=1
            Y={a:1 for a in (x+t for x in B) if a<n}
            overlap=len(B & set(Y))
            Y.update({x:0 for x in B})
            assert len(Y)==2*m-overlap-sum(x+t>=n for x in B)
            roles=Counter()
            for edge in triples(Y):
                bits=[Y[x] for x in edge];orig=tuple(x-t*Y[x] for x in edge)
                mode=abs(bits[0]+bits[2]-2*bits[1])
                if len(set(orig))<3:mode=-1
                else:assert abs(orig[0]+orig[2]-2*orig[1])==mode*t
                roles[mode]+=1
            C.update(roles)
            assert roles[0]<=2*e and roles[-1]<=24*m
            assert roles[1]<=2*Full[t] and roles[2]<=Full[2*t]
            assert Full[t]<=Screen[t]+36*e and Full[2*t]<=Screen[2*t]+36*e
    print('copies',C)
def rational():
    C=0
    for p in range(2,41):
        for t in range(1,100):
            if gcd(t,p*(p-1))!=1:continue
            a=pow(t,-1,p);u=(a*t+p-1)//p
            assert gcd(t,u)==1 and p*u-(p-1)==a*t
            for j in range(p):
                b=((p-1-j*a)%p)*t
                for i in range(p):
                    assert (((p*u-p+1)*i+b)%(p*t)>=(p-1)*t)==(i==j)
                C+=1
    print('single-class cuts',C)
if __name__=='__main__':
    for j in range(3):test(j)
    paircheck(12);rational()
