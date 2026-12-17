"""Exact checks for nested degree words, interval fits and interpolation."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb, gcd, prod
from random import Random
import json

def base(p,l,q):
    b=2**p*(q-1)+1
    while gcd(b,l)>1:
        b+=1
    assert b<=2**p*(q-1)+l
    return b

def widths(out):
    for k in [5,6,8,9,10,16,17,18,32]:
        l=k-1
        s=l.bit_length()
        deg=[2**j for j in range(s)]
        assert deg[-1]<k<=2*deg[-1]
        assert 2**(s-1)*prod(deg[:-1])==2**(s*(s-1)//2)
        for d in range(2,6):
            Q=2**(256+64*((d+3)**(s-2)//2**(s-2)))
            N=Q**2//(100*l)
            top=N
            B=[]
            D=[]
            for j in range(1,s-1):
                p=deg[j]
                def size(q):
                    return base(p,l,q)**d*(2*d*q*q+2)
                a,b=1,2**(1+N.bit_length()//(d+2))
                while b-a>1:
                    m=(a+b)//2
                    if size(m)>N:
                        b=m
                    else:
                        a=m
                assert size(a)<=N<size(a+1)
                q=a
                assert q>1
                R=base(p,l,q)
                assert 2**p*(q-1)*sum(R**t for t in range(d)) < R**d
                assert l*pow(l,-1,R**d)%(R**d)==1
                assert all(sum(comb(p+1,v) for v in range(t,p+2,2))==2**p for t in (0,1))
                B.append(R**d)
                D.append(N)
                N=d*q*q+1
                out['integer_radices']+=1
            z=0
            for r,n in reversed(list(zip(B,D))):
                z=r-1+r*(N-1+z)
                assert z<n
                N=n
            assert top==N
            out['full_range_bounds']+=1

def words(k,dims,out):
    l=k-1
    assert len(dims)==l.bit_length()-2
    M=41
    W=2*l*M+1
    X=tuple(product(*[range(q) for q in [5]+[q for q,d in dims for _ in range(d)]]))
    def H(v):
        return (197*v*v+13*v+1)//7
    def norm_sum(x):
        p=1
        A=[]
        for j,(q,d) in enumerate(dims,start=1):
            b=base(2**j,l,q)
            v=x[p:p+d]
            p+=d
            A.append((sum(t*b**i for i,t in enumerate(v)),b**d,sum(t*t for t in v)))
        return A
    f={}
    for x in X:
        t=0
        for v,c,h in reversed(norm_sum(x)):
            t=v+c*(h+t)
        # Crossing the end of the cyclic coordinate is allowed.
        f[x]=(x[0]-2)%M+W*(H(x[0])+8*l*t)
    assert len(set(f.values()))==len(f)
    groups=defaultdict(list)
    keyed=defaultdict(dict)
    for x,z in product(X,repeat=2):
        h=tuple(t-v for t,v in zip(z,x))
        w0=H(z[0])-H(x[0])
        rest=tuple((a[2]-b[2])//l for a,b in zip(norm_sum(z),norm_sum(x)))
        color=(w0//97,w0%8,w0//l,rest)
        groups[h,color].append((x,z))
        for i in range(k):
            v=(l-i)*f[x]+i*f[z]
            assert v not in keyed[h,i]
            keyed[h,i][v]=x
            out['shift_injections']+=1
    def test(sites):
        first=sites[0]
        second=sites[1]
        for a,b in product(first,second):
            if a==b and sites[2].get(a)==first[a]==second[b]:
                continue
            t=2*b-a
            if t in sites[2] and all((a+j*(b-a)) in sites[j] for j in range(3,k)):
                assert len({sites[j][a+j*(b-a)] for j in range(k)})==1
                out['valid_crossing_lines']+=1
        out['initial_pairs']+=len(first)*len(second)
    for g in groups.values():
        sites=[{(l-i)*f[x]+i*f[z]:x for x,z in g} for i in range(k)]
        test(sites)
        for s in sites:
            test([s]*k)
    # Without increment colors a full varying interpolation can have changing sources.
    if dims[0][0]>=(3*l//2+1 if l%2==0 else 3*l+1):
        h=l//2 if l%2==0 else l
        step=2*h//l
        y=[]
        for i in range(k):
            x=(0,h+i*step)+(0,)*(len(X[0])-2)
            z=(0,i*step)+(0,)*(len(X[0])-2)
            y.append((l-i)*f[x]+i*f[z])
        assert y[0]!=y[-1] and len({b-a for a,b in zip(y,y[1:])})==1
        out['uncolored_witnesses']+=1
    out['test_families']+=1

def quadratic(out):
    rng=Random(142)
    for k in [5,6,8,9,10,16,17,32,33]:
        s=(k-1).bit_length()
        p=2**(s-2)
        for _ in range(300):
            r=rng.randrange(2,p+1)
            l=k-1
            v=[[rng.randrange(-6,7) for _ in range(r+1)] for _ in range(4)]
            v[0][-1]=rng.randrange(1,10)
            h=[rng.randrange(-4,5) for _ in v]
            def value(t):
                x=[sum(a*t**i for i,a in enumerate(u)) for u in v]
                return sum(l*z*z+t*(2*z*w+w*w)+z*(23**j) for j,(z,w) in enumerate(zip(x,h)))
            u=[value(t) for t in range(k)]
            c=l*sum(vv[-1]**2 for vv in v)
            for i in range(2*r):
                u=[b-a for a,b in zip(u,u[1:])]
                c*=i+1
            assert u and set(u)=={c} and c>0
            out['positive_top_coefficients']+=1

if __name__=='__main__':
    out=Counter()
    widths(out)
    for k,dims in [(5,[(7,1)]),(6,[(16,1)]),(7,[(3,2)]),(8,[(3,2)]),(9,[(3,1),(3,1)]),(10,[(2,2),(2,1)]),(17,[(2,1),(2,1),(2,1)])]:
        words(k,dims,out)
    quadratic(out)
    print(json.dumps(dict(out),indent=2,sort_keys=True))
