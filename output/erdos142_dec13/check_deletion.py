"""Local checks for deletion.tex. No external modules or network."""
import itertools as it
from collections import Counter, defaultdict
from fractions import Fraction as F
from math import log, sqrt, prod, ceil
from random import Random

if not __debug__:
    raise RuntimeError("Run with asserts enabled.")

rng=Random(1421313)

def peel(A):
    A=set(A)
    hit={}
    k=0
    while A:
        k+=1
        nxt={y for y in A if any(x<y and 2*y-x in A for x in A)}
        assert A-nxt
        for x in A-nxt:
            hit[x]=k
        A=nxt
    return k,{x:k+1-hit[x] for x in hit}

def ordered(A,b):
    return all(b[x]<max(b[u],b[2*x-u]) for x in A for u in A if u<x and 2*x-u in A)

def brute(A):
    if not A:
        return 0
    for t in range(1,len(A)+1):
        for v in it.product(range(1,t+1),repeat=len(A)):
            if ordered(A,dict(zip(A,v))):
                return t
    raise AssertionError

def deletion():
    sizes=[]
    ncheck=0
    br=0
    for n in range(1,14):
        classes=Counter()
        for mask in range(1<<n):
            A=[x for x in range(n) if (mask>>x)&1]
            k,b=peel(A)
            assert ordered(A,b)
            assert k<=(len(A)+1)//2
            if n<=8:
                assert brute(A)==k
                br+=1
            classes[k]+=1
            ncheck+=1
        sizes.append(max(classes))
        assert sizes[-1]==(n+1)//2
    print("Deletion and orders",ncheck,br,sizes)

def mixed():
    # Direct moment sums. Independently check the reflected convolution
    # and all upper parts, including the contribution at step zero.
    ncheck=ac=0
    for n in range(2,10):
        M=2*n+1
        for mask in range(1,1<<n):
            A={i for i in range(n) if (mask>>i)&1}
            q,b=peel(A)
            y=rng.randrange(M)
            B={0}
            for j in range(1,n+1):
                if rng.randrange(2):
                    B.update([j,M-j])
            V=[rng.randrange(M) for _ in range(4)]
            K=Counter((u-v)%M for u in V for v in V)
            wt=Counter((2*h)%M for h in K.elements())
            f=[int(i in B and (y+i)%M in A) for i in range(M)]
            d=sum(f)
            if not d:
                continue
            f0=[v*len(B)-d*(i in B) for i,v in enumerate(f)]
            def auto(u):
                return {w:sum(u[t]*u[(t+w)%M] for t in range(M)) for w in wt}
            X=auto(f0)
            for k in (1,2,3,4,5,6):
                assert sum(c*X[w]**k for w,c in wt.items())>=0
                ac+=1
            for j in range(1,q+1):
                u=[a*int(b.get((y+t)%M,0)>=j) for t,a in enumerate(f)]
                U=auto(u)
                R={w:sum(f0[t]*u[(w-t)%M] for t in range(M)) for w in wt}
                for k in (2,4,6,8):
                    def mom(g):
                        return sum(c*g[w]**k for w,c in wt.items())
                    assert mom(R)**2<=mom(X)*mom(U)
                for h in K:
                    if b.get((y+h)%M,0)>=j:
                        a=sum(u[t]*f[(2*h-t)%M] for t in range(M))
                        z=sum(f[t]*f[(2*h-t)%M] for t in range(M))
                        assert z<=2*a
                        if q==1:
                            assert z<=1
                ncheck+=1
    print("Mixed moments and top-label checks",ac,ncheck)

def observations():
    # Direct enumeration vs the backward convolution and transition.
    paths=left=0
    for M in (5,7,11,13,15,17):
        for depth in (1,2,3,4):
            for _ in range(6):
                A={i for i in range(M) if rng.randrange(2)}|{0}
                b={x:rng.randrange(4) for x in A}
                B=[(0,)]
                for j in range(depth):
                    u=rng.randrange(1,(M+1)//2)
                    B.append((M-u,0,u))
                post=[defaultdict(Counter) for _ in range(depth+1)]
                trans=[Counter() for _ in range(depth)]
                total=len(A)*3**depth
                for x in A:
                    for u in it.product(*B[1:]):
                        Z=tuple((x+sum(u[j:]))%M for j in range(depth))
                        for i in range(depth+1):
                            post[i][Z[:i]][b[x]]+=1
                            if i:
                                trans[i-1][(Z[i-2] if i>1 else None,Z[i-1])]+=1
                        paths+=1
                D=[None]
                for i in range(1,depth+1):
                    R=Counter(sum(t)%M for t in it.product(*B[i:]))
                    norm=sum(R.values())
                    D.append([F(sum(R[(z-x)%M] for x in A),norm) for z in range(M)])
                    for hist,v in post[i].items():
                        z=hist[-1]
                        den=sum(v.values())
                        for t in v:
                            direct=F(sum(R[(z-x)%M] for x in A if b[x]==t),norm)
                            assert F(v[t],den)==direct/D[i][z]
                        assert F(den,total)==D[i][z]/(len(A)*3**(i-1))
                    if i>1:
                        for z in range(M):
                            for y in range(M):
                                assert F(trans[i-1][z,y],total)==(
                                    F((z-y)%M in B[i-1],3)*D[i][y]/len(A))
                for i in range(1,depth+1):
                    for hist,v in post[i].items():
                        h=post[i-1][hist[:-1]]
                        p=[h[t]/sum(h.values()) for t in range(4)]
                        u=[v[t]/sum(v.values()) for t in range(4)]
                        net=sum(s*min(2,log(s/t)) for s,t in zip(u,p) if s)
                        H=sum((sqrt(t)-sqrt(s))**2 for s,t in zip(u,p))
                        V=sum(abs(s-t) for s,t in zip(u,p))/2
                        assert net+1e-12>=H and H+1e-12>=V*V
                        left+=1
                for hist,v in post[-1].items():
                    for t in v:
                        P=[post[i][hist[:i]] for i in range(depth+1)]
                        logs=[log(w[t]/sum(w.values())) for w in P]
                        assert sum(min(2,r-l) for l,r in zip(logs,logs[1:]))<=logs[-1]-logs[0]+1e-12
    print("Posterior paths and transitions",paths,left)


def margins():
    # All decimals here are exact rational inputs. For the moment
    # lower bound log(100)>4.5 follows from e<11/4 and (11/4)^9<10000.
    assert F(11,4)**9<10000
    e=F('1e-21')
    eta=F('1e-20')
    assert F('4.5e-8')-5*e>F('4e-8')
    assert 6*1002*10**8+1<10**(40-9)
    assert F('1e-6')*F('1.001')<(F('.002')-2*e)**2
    assert (1-F('.004'))/2-F('.004')>F(1,3)
    err=(1+eta)*(1+e)-1
    assert err/F('1e-18')<F('.02')
    assert (1-F('1e-18'))*F('.01')-4*e>=F('.0099')
    assert (F('.0099')-F('.001'))/(1+eta)>F('.008')
    assert (eta+F('1e-18')+2*e)/F('1e-14')<F('.001')
    assert ((1-F('1e-14'))/3-2*e)/(1+eta)>F('.3')
    assert F('.007')*F('.99')/(1+eta)>F('.006')
    assert F('.98')*F('.006')*F('.2')**2/2>F('1e-4')
    assert F('5e-5')/(2-F('5e-5'))>F('2e-5')
    assert F('2e-5')-2*err-F(1,2**100)>F('1e-5')
    print("Rational margin checks",13)

def perturbations():
    import math
    cases=wraps=0
    for d in (2,3,4,10,24):
        assert 200*d*5**d*4 <= 10**(4*(d+1))
        for _ in range(1000):
            a=[rng.uniform(-1,1) for j in range(d)]
            b=[rng.uniform(-1,1) for j in range(d)]
            x=[rng.random()*4 for j in range(d)]
            h=[rng.uniform(-2,2) for j in range(d)]
            y=[(s+t*.5+2*rng.randrange(2))%4 for s,t in zip(x,h)]
            z=[(s+t)%4 for s,t in zip(x,h)]
            def pair(u):
                return (math.cos(math.pi*u),math.sin(math.pi*u))
            def psi(u):
                return .01*sum(c*g+k*r for c,k,(g,r) in zip(a,b,map(pair,u)))
            wraps+=sum(abs(s+t-2*v)>.01 for s,t,v in zip(x,z,y))
            R2=sum(t*t for t in h)
            r2=sum(((t+1)%2-1)**2 for t in h)
            assert abs(psi(x)+psi(z)-2*psi(y))<=R2/4+1e-12
            assert r2<=R2+1e-12
            mx=max(abs(p-q) for s,t in zip(x,z) for p,q in zip(pair(s),pair(t)))
            assert mx+1e-12>=sqrt(r2/d)
            cases+=1
    print("Perturbation tests and wraps",cases,wraps)

if __name__ == "__main__":
    deletion()
    mixed()
    observations()
    margins()
    perturbations()
