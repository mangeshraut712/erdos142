"""Exact chi-squared and entropy tests, with all logarithms cleared."""
from collections import Counter
from fractions import Fraction as F
from itertools import product,combinations
from math import prod,lcm
import json


def conv(a,b,p):
    C=Counter()
    for x,y in product(a,b):C[(x+y)%p]+=a[x]*b[y]
    return C


def difference(A,B,p):
    return {(x-y)%p for x,y in product(A,B)}


def add(A,B,p):
    return {(x+y)%p for x,y in product(A,B)}


def tset(A,t,p):
    W={0}
    for _ in range(t):W=add(W,A,p)
    return W


def exp_entropy_scaled(A,d):
    n=sum(A.values())
    assert d%n==0
    return F(n**n,prod(v**v for v in A.values()))**(d//n)


def B(z,t):
    return prod((F(1)+z/j for j in range(1,t+1)),start=F(1))


def chi(X,N,p):
    # 1 + chi²(X;X+N), where the integer weights are unnormalized.
    C=conv(X,N,p);M=sum(N.values())
    return sum(F(X[x]*N[y]**2,M*C[(x+y)%p])
               for x,y in product(X,N))


def entropy(out):
    for p,sample,maxT in ((3,3,3),(5,2,2)):
        for values in product(range(sample),repeat=p):
            X=Counter({x:w for x,w in enumerate(values) if w})
            if not X:continue
            for mask in range(1,1<<p):
                V={i for i in range(p) if mask>>i&1}
                U=Counter(V)
                K=F(min(len(add(V,V,p)),len(difference(V,V,p))),len(V))
                for sign in (-1,1):
                    N=Counter({sign*x%p:1 for x in V})
                    Z=conv(X,N,p);z=F(len(Z),len(V))-1
                    assert chi(X,N,p)==1+z
                    out['channel_identities']+=1
                    Xs=Counter({0:1});Us=Xs
                    for j in range(1,maxT+1):
                        Xs=conv(Xs,X,p);Us=conv(Us,U,p)
                        T=chi(X,N,p)
                        assert T<=1+z/j
                        out['variance_drops']+=1
                        d=lcm(sum(Xs.values()),sum(Us.values()))
                        h=exp_entropy_scaled(Xs,d)
                        g=exp_entropy_scaled(Us,d)
                        assert h <= g*B(z,j)**d
                        assert g <= (len(V)*B(K-1,j)*B(K-1,j-1))**d
                        out['entropy_comparisons']+=2
                        N=conv(N,Z,p)


def cover(A,W,p,K,out):
    V=W.copy()
    Bs=[]
    while True:
        S=[]
        U=set()
        b=-(-2*K.numerator//K.denominator)
        for x in sorted(A):
            Ux={(x+v)%p for v in V}
            if not Ux&U:
                U|=Ux;S.append(x)
            if len(S)==b:break
        Bs.append(set(S))
        if len(S)<b:break
        V=U
        assert len(V)==len(W)*b**len(Bs)
        assert len(V)<=len(A)*K**(1+len(Bs))
    assert A<=add(difference(V,V,p),Bs[-1],p)
    out['shift_coverings']+=1
    out['nonempty_rounds']+=int(len(Bs)>1)
    for t in (8,9,15,16,21):
        T=tset(A,t,p)
        low=2*(-(-t//8))
        assert low<=t//2
        R=tset(A,low,p); base=difference(R,R,p)
        assert tset(difference(W,W,p),2*t,p)<=base
        for S in Bs:base=add(base,tset(difference(S,S,p),2*t,p),p)
        assert difference(T,T,p)<=base
        out['sumset_steps']+=1


def growth(out):
    for p in (7,8):
        for mask in range(1,1<<p):
            A={x for x in range(p) if mask>>x&1}
            K=max(F(2),F(min(len(add(A,A,p)),len(difference(A,A,p))),len(A)))
            for i,j in product(range(4),repeat=2):
                assert len(difference(tset(A,i,p),tset(A,j,p),p))<=K**(i+j)*len(A)
                out['plunnecke']+=1
            D=tset(difference(A,A,p),2,p)
            for w in (1,2):
                W=set(sorted(A)[:w])
                if tset(difference(W,W,p),16,p)<=D:cover(A,W,p,K,out)


def main():
    C=Counter();entropy(C);growth(C)
    print(json.dumps(dict(C),indent=2,sort_keys=True))


if __name__=="__main__":main()

