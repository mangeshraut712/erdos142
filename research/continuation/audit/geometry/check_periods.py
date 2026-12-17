"""Finite exact checks for torsion_periods.tex.

Use pure Python integer arithmetic. The tested groups are generated
by polynomial labels in arbitrary products of equal-exponent cyclic
groups. The quotient is represented by a triangular integer lattice
containing the modulus times every standard basis vector.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from math import comb, isqrt, prod
from random import Random
import json

stat = Counter()
rng = Random(8701142)

def prime(p):
    return p > 1 and all(p % d for d in range(2, isqrt(p)+1))

def valuation(v,p):
    assert v
    i=0
    while v % p == 0:
        i+=1
        v//=p
    return i

def add(x,y,a=1):
    return tuple(u+a*v for u,v in zip(x,y))

def mul(x,a):
    return tuple(a*v for v in x)

def basis(d,i):
    return tuple(int(j==i) for j in range(d))

class Lattice:
    """Preimage in Z^d of an additive subgroup modulo modulus."""
    def __init__(self, modulus, d, generators):
        A=[mul(basis(d,i),modulus) for i in range(d)]
        A.extend(v for v in generators if any(v))
        self.rows=[]
        for i in range(d):
            j=next(j for j,v in enumerate(A) if v[i])
            x=A.pop(j)
            for j,y in enumerate(A):
                while y[i]:
                    x,y=y,add(x,y,-(x[i]//y[i]))
                A[j]=y
            self.rows.append(mul(x,-1) if x[i]<0 else x)
        assert not any(map(any,A))
        self.index=prod(a[i] for i,a in enumerate(self.rows))
        self.card=modulus**d//self.index
        assert self.index*self.card==modulus**d
    def __call__(self,x):
        for i,y in enumerate(self.rows):
            x=add(x,y,-(x[i]//y[i]))
        return x
    def contains(self,x):
        return not any(self(x))

def check_quotients():
    from itertools import product
    for m in [2,3,4,5,7,8,9]:
        for d in [1,2,3]:
            space=list(product(range(m), repeat=d))
            for _ in range(9):
                s=rng.sample(space,rng.randrange(1,min(len(space),4)+1))
                L=Lattice(m,d,s)
                H={tuple(0 for _ in range(d))}
                for a in s:
                    H={tuple(x%m for x in add(v,a,j)) for v in H for j in range(m)}
                assert len(H)==L.card and all(L.contains(x) for x in H)
                assert len(set(map(L,space)))==L.index
                assert all(L.contains(x)==(x in H) for x in space)
                stat['lattice_points']+=len(space)

def base(D,p):
    n=1
    while n*p<=D:
        n*=p
    h=(D+n-1)//n
    if p==2:
        n*=4
    elif p<=8*h:
        n*=p
    h=(D+n-1)//n
    assert n*h<=16*D and (h==1 or p>8*h) and h<p
    return n,h

def poly_mul(a,b,m):
    d=len(a)
    return [sum(a[j]*b[i-j] for j in range(i+1))%m for i in range(d)]

def poly_pow(a,v,m):
    d=len(a)
    z=[1]+[0]*(d-1)
    while v:
        if v%2:
            z=poly_mul(z,a,m)
        v//=2
        if v:
            a=poly_mul(a,a,m)
    return z

def check_stride():
    for p in range(2,107):
        if not prime(p):
            continue
        for D in [*range(1,24),29,37,48,63,72]:
            n,h=base(D,p)
            for q in (n,n*p):
                Z=[0]+[comb(q,i)%(p*p) for i in range(1,D)]
                assert not any(poly_pow(Z,h,p))
                assert not any(poly_pow(Z,p-1,p*p))
                assert all(comb(q*p,i)%(4 if p==2 else p)==0 for i in range(1,D))
                # Compute Delta_{pq} as p Z times a polynomial in Z modulo p².
                # Terms involving Z^(p-1)/p vanish mod p before multiplying by p.
                V=[0]*D
                w=[1]+[0]*(D-1)
                for i in range(1,p):
                    V=[(a+b*(comb(p,i)//p))%p for a,b in zip(V,w)]
                    w=poly_mul(w,Z,p) if any(w) else w
                assert V[0]==1
                got=poly_mul(Z,V,p)
                assert all((p*got[i]-comb(q*p,i))%(p*p)==0 for i in range(1,D))
                stat['operator_coefficients']+=D
            for z in [p,p+1,p*p,p*p*2,p**3+p]:
                for i in range(2,min(z,D)+1):
                    assert valuation(comb(z,i),p)+(i-1)*(2 if p==2 else 1)>=valuation(z,p)+1
                    stat['stride_valuations']+=1

def collision(labels,q):
    d=defaultdict(Counter)
    for t,v in enumerate(labels):
        d[v][t%q]+=1
    k=len(labels)
    C=sum((F(sum(c.values()),len(c)) for c in d.values()),F(0))/k
    E=sum((F(sum(a*(a-1) for a in c.values()),sum(c.values()))
           for c in d.values()),F(0))/k
    assert C<=F(len(d),k)+E
    return C,E

def conditional(active,M,l,h,p):
    """Check the stopped sampling drift on incidence data of one row."""
    rows=defaultdict(set)
    for v,b in active:
        assert b not in rows[v]
        rows[v].add(b)
    assert max(map(len,rows.values()))<=h
    incidence=Counter(b for _,b in active)
    gain=len(active)-sum(v for b,v in incidence.most_common(h))
    assert 3*gain>=l and gain<=M*h
    stat['active_rows']+=1
    if p>19 or M>90 or h>3 or stat['stopping_laws']>=180:
        return
    masks=Counter(sum(1<<b for b in r) for r in rows.values())
    masks[0]+=M-len(rows)
    states={0:1}
    r=(12*h*M+l-1)//l
    for j in range(r):
        nxt=Counter()
        for state,count in states.items():
            total=sum((b&~state).bit_count()*freq for b,freq in masks.items())
            assert 3*total>=l
            for b,freq in masks.items():
                s=state|b
                assert s.bit_count()<=2*h
                if s.bit_count()<=h:
                    nxt[s]+=count*freq
            stat['stopping_states']+=1
        states=nxt
    assert 2*sum(states.values())<=M**r
    stat['stopping_laws']+=1
    stat['nonlinear_stopping_laws']+=int(h>=2)

def test_group(p,B,D,k,d,mode):
    assert 64*D<=k and prime(p) and B>0
    mod=p**B
    n,h=base(D,p)
    if mode==0:
        C=[[rng.randrange(mod) for i in range(D)] for _ in range(d)]
        val=lambda t: tuple(sum(c*comb(t,j+1) for j,c in enumerate(row))%mod
                           for row in C)
    elif mode==1:
        assert d==1
        val=lambda t: (pow(t,D,mod),)
    elif mode==2:
        assert d<=D
        val=lambda t: tuple(comb(t,max(1,D-i))%mod for i in range(d))
    else:
        assert d==2
        val=lambda t: ((t*(k-1-t))%mod,p*(t*(k-1-t))**(D//2)%mod)
    value=lru_cache(maxsize=None)(val)
    labels=[value(t) for t in range(k)]
    m=len(set(labels))
    y=F(D*m,k)
    def step(t,q):
        return add(value(t+q),value(t),-1)
    def powers(q):
        return tuple(step(t,q) for t in range(D))
    def lat(gens):
        return Lattice(mod,d,gens)
    def logord(g):
        e=valuation(g.card,p)
        assert p**e==g.card
        return e

    # The initial evaluation group and every short-period quotient.
    G=lat(powers(1))
    assert all(G.contains(v) for v in labels)
    prev=G
    q=1
    off=F(0)
    while q<n:
        nextq=q*p
        nxt=lat(powers(nextq))
        e=(D+(p-1)*q-1)//((p-1)*q)
        assert all(nxt.contains(mul(x,p**e)) for x in powers(q))
        Cq,E=collision(labels,nextq)
        off+=E
        assert logord(prev)-logord(nxt)<=min(2*B*nextq,36*D)*Cq
        prev=nxt
        q=nextq
        stat['short_periods']+=1
    short=logord(G)-logord(prev)
    assert short<=64*B*y+36*D*off
    tall=0
    nsteps=powers(n)
    for j in range(1,B+1):
        A=n*p**j
        scale=p**(j-1)
        gens=[mul(x,p**j) for x in nsteps]
        quotient=lat(gens)
        direct=lat(powers(A))
        assert direct.index==quotient.index
        assert all(quotient.contains(g) for g in powers(A))
        assert all(direct.contains(g) for g in gens)
        rank=logord(prev)-logord(quotient)
        assert rank>=0
        prev=quotient
        tall+=rank
        J=min(k,A)
        l=J//n
        reduced=list(map(quotient,labels))
        assert all(reduced[i]==reduced[i%A] for i in range(k))
        M=len(set(reduced[:J]))
        assert M<=m and l>=2
        if A<=k:
            CA,E=collision(labels,A)
            off+=E
            assert M<=2*A*CA and rank<=960*D*CA
        else:
            assert rank<=960*y
        assert rank*l<=30*h*M
        stat['full_periods' if A<=k else 'truncated_periods']+=1
        if not rank:
            continue
        W=[]
        for a in range(n):
            L=1+(J-a-1)//n
            assert l<=L<=l+1 and L<=p**j
            def f(b):
                return quotient(mul(add(value(a+n*b),value(a),-1),scale))
            fs=[f(b) for b in range(p+h+2)]
            assert fs[p:]==fs[:h+2]
            diffs=[fs]
            for i in range(h+1):
                u=diffs[-1]
                diffs.append([quotient(add(y,x,-1)) for x,y in zip(u,u[1:])])
            assert not any(map(any,diffs[-1]))
            is_active=any(map(any,fs))
            W.extend(fs[:min(p,L)])
            if not is_active:
                continue
            good=set(range(p))
            if j>1:
                good=set()
                for b in range(p):
                    g=quotient(mul(step(a+n*b,n*p),p**(j-2)))
                    rhs=(0,)*d
                    for i in range(1,h+1):
                        rhs=add(rhs,diffs[i][b],comb(p,i)//p)
                    assert g==quotient(rhs)
                    if any(g):
                        good.add(b)
                    stat['derivative_identities']+=1
                assert len(good)>=p-h+1
                if len(good)<p:
                    stat['active_rows_with_unusable_residue']+=1
            active=[(reduced[a+n*b],b%p) for b in range(L) if b%p in good]
            assert len(active)==len(set(active))
            stat['usable_sites']+=len(active)
            conditional(active,M,l,h,p)
            # Verify the row span using actual labels in the larger group.
            choices=defaultdict(list)
            for label,b in active:
                choices[b].append(label)
            chosen=[rng.choice(choices[b]) for b in rng.sample(sorted(choices),h+1)]
            sample=lat(gens+chosen)
            assert all(sample.contains(v) for v in fs)
            stat['row_span_checks']+=1
        assert logord(lat(gens+W))-logord(quotient)==rank
        stat['spanning_layers']+=1
    assert tall+short==logord(G) and prev.card==1
    assert logord(G)<=1024*B*y+960*D*off
    stat['primary_examples']+=1
    stat['nonlinear_examples']+=int(h>1)

def main():
    check_quotients()
    check_stride()
    for p,D in [(17,2),(19,2),(29,3),(37,4),(53,6),(257,2),(17,25),(19,34)]:
        for B in (1,2,4):
            test_group(p,B,D,64*D+3,1,1)
            test_group(p,B,D,80*D+7,min(D,3),2)
    for p,D in [(2,1),(2,6),(2,11),(3,3),(3,13),(5,5),(5,14),
                (7,8),(11,2),(11,12),(13,21),(17,9)]:
        for mode in range(4):
            if mode==3 and D<2:
                continue
            d=1 if mode==1 else 2 if mode==3 else min(D,4)
            B=11 if p==2 else 7 if p==3 else 5
            test_group(p,B,D,65*D+2,d,mode)
    for name in ['nonlinear_stopping_laws','active_rows_with_unusable_residue',
                 'full_periods','truncated_periods','spanning_layers']:
        assert stat[name]>0, (name,stat)
    print(json.dumps(dict(stat),sort_keys=True,indent=2))

if __name__=='__main__':
    main()
