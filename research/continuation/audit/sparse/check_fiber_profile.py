"""Exact finite checks of the reserve transfer and its arithmetic embedding."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from random import Random
from math import prod
import json

def trace(q,r,out):
    H=2*r*q*q+1
    traces=Counter()
    for x in product(range(q),repeat=4):
        v=[x[j]-x[(j+1)%4] for j in range(4)]
        for y in product(range(q),repeat=4):
            t=sum(a*b for a,b in zip(v,y))
            traces[t]+=1
            assert (2*t%H==0)==(t==0)
    assert traces[0]<=200*q**6
    out['trace_grid_equalities']+=sum(traces.values())
    for u in range(1,q+1):
        # Range identity behind averaging translated quadratic sums.
        w=Counter(j+t for j,t in product(range(q),range(u)))
        assert sum(abs(w[j]-u*int(j<q)) for j in range(q+u))<=2*u*u
        out['interval_shift_bounds']+=1


def energy(q,r,P,out):
    rng=Random(q+r+P)
    X=list(product(range(q),repeat=r))
    G=list(product(X,range(P)))
    for _ in range(4):
        f={(x,t):rng.randrange(5) for x,t in G}
        g={x:sum(f[x,t] for t in range(P)) for x in X}
        sums=Counter()
        for (x,t),(y,u) in product(G,repeat=2):
            a=tuple(i+j for i,j in zip(x,y))
            b=sum(i*i+j*j for i,j in zip(x,y))
            assert all(v<2*q-1 for v in a) and b<2*r*q*q+1
            sums[a,b,(t+u)%P]+=f[x,t]*f[y,u]
        moment=sum(v*v for v in sums.values())
        rhs=0
        for a,b,c in product(X,repeat=3):
            if sum((x-y)*(z-y) for x,y,z in zip(a,b,c))==0:
                rhs+=4*g[a]*g[b]*g[c]
        assert moment<=rhs
        out['weighted_orthogonal_bounds']+=1


def walsh(value,frequency):
    return (-1)**((value&frequency).bit_count())


def transfer(d,p,out):
    rng=Random(14213+d+p)
    n=2**d;P=2**p;M=n*P
    shifts=[rng.randrange(P) for _ in range(n)]
    law=Counter(x+shifts[x]*n for x in range(n))
    spec=[sum(w*walsh(u,j) for u,w in law.items()) for j in range(M)]
    assert spec[0]==n and max(abs(v) for v in spec[1:n])==0
    eps=max(abs(v) for v in spec[1:])
    for _ in range(18):
        chosen=rng.sample(range(M),5)
        b={j:rng.randrange(-5,6) for j in chosen}
        poly=[sum(v*walsh(x,j) for j,v in b.items()) for x in range(M)]
        mass=sum(abs(v) for v in b.values())
        for power in [2,4]:
            ref=sum(v**power for v in poly)
            src=sum(poly[x]**power for x in law)
            assert abs(src*M-ref*n)<=eps*M*mass**power
            out['moment_transfer_bounds']+=1
        A={x for x in law if rng.randrange(3)}
        b={j:sum(walsh(x,j) for x in A)**3 for j in chosen}
        pol={x:sum(v*walsh(x,j) for j,v in b.items()) for x in law}
        Q=sum(pol[x] for x in A)
        assert Q==sum(sum(walsh(x,j) for x in A)**4 for j in chosen)
        assert Q**4<=len(A)**3*sum(v**4 for v in pol.values())
        out['dual_fourth_identities']+=1


def exponents(out):
    for r in range(24,512):
        p=F(4*r,r+8)
        assert F(3,1)+F(3,2)*(4-p)==(4-F(3,4)*p)*(3-F(24,r+32))
        assert 4-p>0 and F(r,3)>=8
        assert F(1,3)>2*F(1,8)/3 and 3*F(1,16)<F(1,3)
        assert F(1,32)*2+F(1,16)<=F(1,8)
        out['transfer_exponents']+=1


def embeddings(q,d,out):
    b=2*q-1
    C={sum(b**j*u for j,u in enumerate(x))+b**d*sum(v*v for v in x):x for x in product(range(q),repeat=d)}
    R=1+max(C)
    B=b**d*(1+(2*R+b**d-1)//b**d)
    P=7;F0=[0,1,3,4]
    rng=Random(142761)
    for _ in range(4):
        shift={c:rng.randrange(P) for c in C}
        W={c+B*(x+shift[c]):(c,x) for c,x in product(C,F0)}
        assert len(W)==len(C)*len(F0)
        for a,v in product(W,repeat=2):
            assert (a+v)%2 or (a+v)//2 not in W or a==v
            c,x=W[a];e,y=W[v]
            assert (a+v)%B==c+e and (a+v)//B==x+shift[c]+y+shift[e]
            assert a%b**d==c%b**d
            out['integer_pair_decodings']+=1


def main():
    out=Counter()
    for q in [2,3,4]:trace(q,24,out)
    for q,r,P in [(2,2,3),(2,3,5),(3,2,3)]:energy(q,r,P,out)
    for d,p in [(3,2),(5,3),(6,2)]:transfer(d,p,out)
    exponents(out)
    embeddings(3,2,out);embeddings(2,4,out)
    print(json.dumps(dict(out),indent=2,sort_keys=True))


if __name__=='__main__':main()

