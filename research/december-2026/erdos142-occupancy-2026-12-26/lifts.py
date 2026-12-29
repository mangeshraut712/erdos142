"""Direct verification of AY's recovery and incidence count."""
from collections import Counter
from itertools import product
from math import isqrt
from random import Random
def labels(p):
    return [i+3*p*((i*i%p)+4*p*(i**3%p)) for i in range(p)]
def patterns(p,k):
    b=labels(p);counts=Counter()
    for i in range(p):
        for d in range(1,p):
            seq=[(i+j*d)%p for j in range(k)]
            raw=[b[x]+b[z]-2*b[y] for x,y,z in zip(seq,seq[1:],seq[2:])]
            assert all(a%p==0 and 0<abs(a)<=26*p**3 for a in raw)
            ll=tuple(a//p for a in raw);counts[ll]+=1
            # Recover exactly from the signed integer differences.
            recovered=[]
            for val in ll:
                carry=(val+1)%3-1
                a=(val-carry)//3
                sq=(a+2*p)%(4*p)-2*p
                cu=(a-sq)//(4*p)
                assert sq%p!=0
                recovered.append(cu*pow(3*sq,-1,p)%p)
            assert recovered==seq[1:-1]
    assert set(counts.values())==({2} if k==3 else {1})
    return counts
def edges(X,k):
    return sum(1 for x in X for y in X if x<y and all(x+(y-x)*j in X for j in range(2,k)))
def counts(Y,k,patterns,h):
    # Generate each word by first two occupied sites and the required differences.
    tot=0
    for a,b in product(Y,repeat=2):
        for ll in patterns:
            x,y=a,b
            for l in ll:
                z=2*y-x-h*l
                if z not in Y:break
                x,y=y,z
            else:tot+=1
    return tot
def direct(p,k,h,cases):
    b=labels(p)
    W=patterns(p,k)
    mixed=0
    for Y in cases:
        B={p*x+h*t for x in Y for t in b}
        assert len(B)==p*len(Y)
        m=edges(B,k)-p*edges(Y,k)
        D=counts(Y,k,W,h)
        assert m*(1 if k==3 else 2)==D,(k,h,p,Y,m,D)
        mixed+=m
    assert mixed>0
    print('lift',p,k,h,len(cases),'sets,',mixed,'mixed progressions')
rng=Random(1845)
if __name__=='__main__':
    tested=0
    for p in range(5,132):
        if any(p%i==0 for i in range(2,isqrt(p)+1)):continue
        for k in range(3,8):
            patterns(p,k)
            tested+=p*(p-1)
    print('residue sequences',tested)
    for p,k,h in product([5,7],[3,4,5,6,7],[1,2,3]):
        cases=[{j for j in range(7) if mask>>j&1} for mask in range(128)]
        # Plant nonzero defects, including wrap and repeated source labels.
        for ll in list(patterns(p,k))[:12]:
            X=[0,rng.randint(-5,5)]
            for l in ll:X.append(2*X[-1]-X[-2]-h*l)
            cases.append({x-min(X) for x in X})
        direct(p,k,h,cases)
