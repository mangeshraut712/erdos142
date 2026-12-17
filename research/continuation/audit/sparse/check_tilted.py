"""Exact entropy comparisons for transport and prescribed signs."""
from collections import Counter
from fractions import Fraction as F
from itertools import product, combinations_with_replacement, permutations
from math import lcm,prod
import json


def conv(X,Y,p,a=1):
    C=Counter()
    for x,y in product(X,Y):C[(x+a*y)%p]+=X[x]*Y[y]
    return C


def entropy(X):
    # exp[n H(X)] for an integer frequency table of mass n.
    n=sum(X.values())
    return F(n**n,prod(w**w for w in X.values()))


def couplings(X,p,out):
    x=tuple(X.elements());n=len(x)
    W=entropy(X);hp=entropy(conv(X,X,p));hm=entropy(conv(X,X,p,-1))
    assert hp*W**n<=hm**2 and hm*W**n<=hp**2
    best=W
    for y in sorted(set(permutations(x))):
        Q=Counter((a+b)%p for a,b in zip(x,y));q=entropy(Q)
        assert q**n * W**n<=hp*hm
        best=max(best,q)
        out['permutation_couplings']+=1
    return best


def greedy(P,U,C,p,out):
    # A coupling maximizing a finite surrogate is unnecessary here.
    # The residual comparison applies to any positive test probability.
    mass=P.copy();n=sum(P.values());m=sum(U.values())
    x=sorted(P,key=lambda i:(-F(P[i],U[i]),i))
    cum=[];r=0
    for i in x:
        for j in range(1,P[i]+1):
            cum.append(r+F(j*U[i],P[i]))
        r+=U[i]
    q=Counter()
    while mass:
        k=sum(mass.values())
        a,b=min(product(mass,mass),key=lambda u:(C[(sum(u))%p],u))
        f=min(mass[a],mass[b])
        if a==b:q[a,a]+=f;mass[a]-=f
        else:q[a,b]+=f;q[b,a]+=f;mass[a]-=f;mass[b]-=f
        S=set(mass)
        assert C[(a+b)%p]*len({(x+y)%p for x,y in product(S,S)})<=sum(C.values())
        remaining=sum(mass.values())
        assert 0<=remaining<k<=n
        for v in range(remaining+1,k+1):
            assert cum[v-1]<=sum(U[i] for i in S)
            out['rearranged_masses']+=1
        mass=+mass
    assert all(sum(q[i,j] for j in P)==P[i] for i in P)
    assert all(sum(q[i,j] for i in P)==P[j] for j in P)
    out['greedy_tables']+=1


def signed(out):
    p=3
    # Every law is represented by three equally weighted outcomes.
    # Permutation couplings give valid lower bounds on C.
    samples=[(0,0,0),(0,0,1),(0,0,2),(0,1,2)]
    laws=[Counter(x) for x in samples]
    eps=[couplings(X,p,out) for X in laws]
    gaps=[q/entropy(X) for q,X in zip(eps,laws)]
    for t,m in ((1,0),(2,1),(3,1),(4,2),(7,3)):
        for ids in combinations_with_replacement(range(len(laws)),t):
            C=Counter({0:1})
            for i in ids:C=conv(C,laws[i],p)
            n=sum(C.values())
            D=lcm(3*t,3*2**m,n)
            L=max(gaps[i] for i in ids)
            # H(C)>=mean C(p_i)−(m+1)2^(-m)*max[C(p_i)−H(p_i)].
            assert entropy(C)**(D//n)*L**((m+1)*(D//(3*2**m))) >= prod(eps[i] for i in ids)**(D//(3*t))
            out['prescribed_signs']+=1
    # Exact arithmetic for arbitrary independent noise and self-pairing.
    for p,n in ((3,4),(5,4)):
        for x in combinations_with_replacement(range(p),n):
            X=Counter(x);q=couplings(X,p,out)
            for y in combinations_with_replacement(range(p),n):
                Y=Counter(y)
                hp=entropy(conv(X,Y,p));hm=entropy(conv(X,Y,p,-1))
                assert hp*hm>=(q*entropy(Y))**n
                out['noise_triangles']+=1


def main():
    out=Counter();signed(out)
    for weights in product(range(3),repeat=3):
        P=+Counter(dict(enumerate(weights)))
        if not P:continue
        for a in product((1,2),repeat=3):
            U=Counter(dict(enumerate(a)))
            for c in product((1,2),repeat=3):
                C=Counter(dict(enumerate(c)));greedy(P,U,C,3,out)
    print(json.dumps(dict(out),indent=2,sort_keys=True))


if __name__=='__main__':main()

