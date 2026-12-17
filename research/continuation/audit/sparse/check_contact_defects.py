"""Finite integer checks for the tilted score map, with no asymptotic claim."""
from collections import Counter
from functools import lru_cache
from itertools import product
from math import gcd, prod
import json

out = Counter()


def prime_factors(d):
    return [p for p in range(2, d+1) if d % p == 0 and all(p % i for i in range(2, p))]


@lru_cache(None)
def units(d,P):
    small = prod(p for p in prime_factors(d) if p <= P)
    return tuple(u for u in range(1, d+1) if gcd(u,d)==1 and (u-1) % small == 0)


def crt():
    for d in range(1,121):
        for P in [2,4,7]:
            U = units(d,P)
            for q in range(1,d+1):
                if d%q:
                    continue
                table = Counter(u % q for u in U)
                assert set(table)=={u%q for u in units(q,P)}
                assert len(set(table.values()))==1
                L = prod(p for p in prime_factors(q) if p<=P)
                Q = q//L
                assert len(table)==Q*prod(p-1 for p in prime_factors(Q) if p>P)//prod(
                     p for p in prime_factors(Q) if p>P)
                out['uniform CRT reductions']+=1
            for s in range(1,2*d+1):
                steps = Counter((u-1)*s%d for u in U)
                a = b = current = 0
                for j in range(d):
                    current += d*steps[j]
                    b = max(b,current)
                    current -= len(U)
                    a = min(a,current)
                assert current==0
                q = d//gcd(d,s)
                L = prod(p for p in prime_factors(q) if p<=P)
                Q = q//L
                assert (b-a)*len(steps) <= d*len(U)*(2**len(prime_factors(Q)))
                out['interval grid discrepancies']+=1
                # Remark: a finite symmetric difference mask has the same
                # real-part sign as the continuous mask in the proof.
                for size,Z in [(2,5),(4,17),(6,7)]:
                    mass = 0
                    for shift in range(size):
                        mult = size if not shift else 2*(size-shift)
                        for base,count in steps.items():
                            v=(base*Z-shift*s)%(Z*d)
                            mass += mult*count*min(v,Z*d-v)
                    assert 4*P*mass <= (P+1)*Z*d*len(U)*size**2
                    out['triangular averages']+=1


def triple():
    for D in range(1,65):
        for shift in {D,D+1,D+D//2,2*D}:
            for v in range(D):
                for sigma in (-1,1):
                    survivors = sum(0<=2*((z+v)%D)-z-sigma*shift<D for z in range(D))
                    assert survivors<=min(v,D-v)
                    if shift==D:
                        assert survivors==min(v,D-v)
                    out['exact low triple tests']+=1


def image():
    N=23
    for d in range(1,14):
        for Z,L in [(1,1),(32,33),(16,19),(8,13)]:
            D=Z*d
            for u in units(d,2):
                for b in range(0,D,1+D//9):
                    z=[((u*Z-L)*x+b)%D for x in range(N)]
                    y=[u*x-d*(((u*Z-L)*x+b)//D)+d for x in range(N)]
                    inv={v:i for i,v in enumerate(y)}
                    assert len(inv)==N
                    assert min(y)>=0 and max(y)*Z < L*N+2*d*Z
                    for x in range(N):
                        assert Z*y[x]==L*x+z[x]+D-b and (y[x]-u*x)%d==0
                    out['injections']+=1
                    for j in range(3,7):
                        for a0,a1 in product(range(N),repeat=2):
                            if a0==a1: continue
                            w=[y[a0]+i*(y[a1]-y[a0]) for i in range(j)]
                            if any(v not in inv for v in w[2:]): continue
                            src=[inv[v] for v in w]
                            assert len(set(src))==j
                            signs=[]
                            for x0,x1,x2 in zip(src,src[1:],src[2:]):
                                sig,rem=divmod(x0-2*x1+x2,d)
                                assert not rem and abs(sig)<=1
                                assert z[x0]-2*z[x1]+z[x2]==-L*d*sig
                                if sig: signs.append(sig)
                            assert all(s==-t for s,t in zip(signs,signs[1:]))
                            if signs: out['nonzero source words']+=1
                            else: out['zero source words']+=1


def exceptions():
    for K in [2,3]:
        for d in range(1,300):
            counted=sum(abs(s)<K**5*d and d//gcd(d,s)<=K**2
                        for s in range(1,K**5*d))
            assert counted <= K**9
            out['one-sided ratio counts']+=1


if __name__=='__main__':
    triple()
    image()
    crt()
    exceptions()
    print(json.dumps(dict(out),indent=2,sort_keys=True))
