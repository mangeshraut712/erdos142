"""Exact window, projection, and noncoprime height-grid checks."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from random import Random
from math import gcd,prod

def aps(S,k):
    return {tuple(x+j*d for j in range(k)) for x,y in combinations(sorted(S),2)
            for d in (y-x,) if all(x+j*d in S for j in range(2,k))}
@lru_cache(None)
def edges(n,k):
    return [sum(1<<x for x in e) for e in aps(range(n),k)]
@lru_cache(None)
def profile(n,k):
    # Generate the table by bit shifts, independently of aps.
    res=[n*n]*(n+1)
    for x in range(1<<n):
        count=0
        for d in range(1,(n-1)//(k-1)+1):
            z=x
            for j in range(1,k):
                z &= x>>(d*j)
            count+=z.bit_count()
        res[x.bit_count()]=min(res[x.bit_count()],count)
    return res
@lru_cache(None)
def price(n,k,v):
    return max(j-e/v for j,e in enumerate(profile(n,k)))

def windows():
    direct=compared=sharp=0
    for k in range(3,7):
        for h in range(k,10):
            S=sum(h-(k-1)*l for l in range(1,(h-1)//(k-1)+1))
            for R in range(1,10):
                for T in range(1,15):
                    for w in (F(1),F(5,4),F(15,7),F(4)):
                        v=w*h*R/S
                        lhs=price(T,k,v)*h*R
                        rhs=price(h,k,w)*(R*T+(h-1)*R*(R+1)//2)
                        assert lhs<=rhs
                        compared+=1
                if R not in (1,3,6):continue
                T=9
                count=Counter()
                singles=Counter()
                for d in range(1,R+1):
                    for x in range(-(h-1)*d,T):
                        U=set(range(x,x+h*d,d)).intersection(range(T))
                        singles.update(U)
                        count.update(aps(U,k))
                assert all(singles[j]==h*R for j in range(T))
                assert set(count)<=aps(range(T),k) and max(count.values())<=S
                sharp+=max(count.values())==S
                for mask in range(1<<T):
                    hits=sum(w for e,w in count.items() if all(mask>>x&1 for x in e))
                    u=sum(singles[x] for x in range(T) if mask>>x&1)
                    assert u==h*R*mask.bit_count()
                    assert hits<=S*sum(mask&e==e for e in edges(T,k))
                    direct+=1
    print('Window tests, price comparisons, sharp multiplicity tests',direct,compared,sharp)
    # The clipped windows at both ends are needed.
    assert price(4,3,F(3)) > F(4,3)*price(3,3,F(1))

def grids():
    rng=Random(116)
    fired=total=cases=0
    for T in (47,100,400,2000,10000):
        for _ in range(160):
            primes=rng.sample([11,13,17,19,23,29,31,37,41,43],rng.randint(3,8))
            b=rng.randint(1,500)*prod(rng.sample(primes,rng.randrange(len(primes))))
            c=rng.randint(1,200)
            P=[p for p in primes if b%p]
            if not P:continue
            rows=[c+b*j for j in range(T)]
            z=Counter()
            for p in P:
                z.update(range((-c*pow(b,-1,p))%p,T,p))
            assert set(z)=={j for j,r in enumerate(rows) if any(r%p==0 for p in P)}
            H=sum(z.values())
            G=sum(f*(f-1) for f in z.values())
            s=sum(F(1,p) for p in P)
            assert H>=T*s-len(P) and G<=T*s*s+len(P)**2
            assert 2*H<=2*len(z)+G
            assert s<=1 and T*s<=2*len(z)+2*len(P)+len(P)**2
            fired+=len(P)<len(primes);total+=T;cases+=1
    print('Grid tests, noncoprime cases, indices',cases,fired,total)
    assert all((1+i*11*13*17)%p for i in range(1000) for p in (11,13,17))

def projection():
    rng=Random(117)
    cases=orient=hits=0
    for k in range(3,8):
        for _ in range(100):
            b,c,T=rng.randint(1,6),rng.randint(1,9),rng.randint(3,19)
            U={i for i in range(-25,31) if rng.randrange(4)}
            i,j=sorted(rng.sample(range(k),2))
            x,y=rng.sample(sorted(U),2)
            eps=[rng.randrange(2) for _ in range(k-1)]
            if len(set(eps))<2:continue
            S=[sum(eps[:a]) for a in range(k)]
            l=next(a for a in range(k) if (j-i)*(S[a]-S[i])!=(a-i)*(S[j]-S[i]))
            f=(j-i)*(S[l]-S[i])-(l-i)*(S[j]-S[i])
            base=(j-i)*x+(l-i)*(y-x)
            vals=[]
            for t in range(c,c+b*T,b):
                q=base+f*t
                if q%(j-i)==0:vals.append(q//(j-i))
            assert len(set(vals))==len(vals)<=T and len({z-w for w,z in zip(vals,vals[1:])})<=1
            used=[]
            for t in range(c,c+b*T,b):
                for g in range(-55-t,56):
                    word=tuple(x+(r-i)*g+t*(S[r]-S[i]) for r in range(k))
                    if word[j]!=y or len(set(word))!=k or not set(word)<=U:continue
                    assert word[l] in vals and word[l] not in used
                    used.append(word[l])
            cases+=1;orient+=f<0;hits+=len(used)
    print('Projection tests, negative slopes, completed words',cases,orient,hits)
if __name__=='__main__':
    windows();grids();projection()
