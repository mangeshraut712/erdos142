"""Finite checks for concentration.tex. These do not prove uniform estimates."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import fsum, log, log2, ceil
from cmath import exp, pi

assert __debug__


def multiply(xs):
    result=1
    for x in xs:
        result*=x
    return result


def law(seq):
    s=sum(seq)
    return tuple(F(x,s) for x in seq)


def thin_test():
    # Use counting measure for the labels with repeated and unequal positions.
    # Compare the entire biased tuple law, rather than just its normalizer.
    tests=mixed=0
    for n,vals,pos,wt in [(5,(0,2,1,2,0),(2,2,0,4),(1,2,3,5)),
                          (3,(2,1,0),(0,1,1),(3,1,2))]:
        prob=law(wt)
        for s in [2,3,4,5]:
            tuples=list(product(range(len(pos)),repeat=s))
            base=[multiply(prob[i] for i in inds) for inds in tuples]
            z=[F(sum(multiply(vals[(x-pos[i])%n] for i in inds)
                     for x in range(n)),n) for inds in tuples]
            assert sum(base)==1
            conv=[sum(prob[i]*vals[(x-p)%n] for i,p in enumerate(pos)) for x in range(n)]
            assert sum(a*b for a,b in zip(base,z))==sum(t**s for t in conv)/n
            for m in [1,2,3]:
                left=defaultdict(F)
                norm=0
                for data in product(range(n),repeat=m):
                    w=[multiply(vals[(x-y)%n] for x in data) for y in pos]
                    mass=sum(a*b for a,b in zip(prob,w))
                    if not mass:
                        continue
                    # Sum unnormalized bias over uniform ordered observations.
                    norm+=mass**s
                    for j,inds in enumerate(tuples):
                        left[j]+=base[j]*multiply(w[i] for i in inds)
                assert norm==n**m*sum(a*b**m for a,b in zip(base,z))
                for j,(a,b) in enumerate(zip(base,z)):
                    assert left[j]==a*b**m*n**m
                    tests+=1
                # Mixed law and equal laws in the Holder bound, powered to s.
                laws=[prob[i%len(pos):]+prob[:i%len(pos)] for i in range(s)]
                mix=sum(b**m*multiply(laws[i][k] for i,k in enumerate(t))
                        for b,t in zip(z,tuples))
                diag=[sum(b**m*multiply(p[k] for k in t) for b,t in zip(z,tuples))
                      for p in laws]
                assert mix**s<=multiply(diag)
                mixed+=1
    return tests,mixed


def channel(n,heights,shift):
    # Uniform atoms in a region over the group, represented by integer heights.
    atoms=[(x,i) for x,h in enumerate(heights) for i in range(h)]
    def getobs(t):
        return {((x+t)%n,i) for x,i in atoms}
    by={t:getobs(t) for t in shift}
    observations=sorted(set().union(*by.values()))
    allowed={a:tuple(t for t in shift if a in by[t]) for a in observations}
    groups=defaultdict(int)
    for a in allowed:
        groups[allowed[a]]+=1
    freq={key:F(cnt*len(key),len(shift)*len(atoms)) for key,cnt in groups.items()}
    assert sum(freq.values())==1
    return by,groups,freq


def information_test():
    # Compare KL computed by explicit intersection with posterior paths.
    tests=0
    worst=0
    for n,heights in [(3,(1,2,0)),(5,(0,1,3,2,2)),(7,(1,0,3,2,4,0,2))]:
        cache={}
        for start in [tuple(range(n)),tuple(range(0,n,2)),(0,)]:
            states={start:F(1)}
            K=[0]
            er=[]
            for i in range(5):
                nxt=defaultdict(F)
                terms=[]
                for shifts,p in states.items():
                    if shifts not in cache:
                        cache[shifts]=channel(n,heights,shifts)
                    by,groups,freq=cache[shifts]
                    for sub,f in freq.items():
                        nxt[sub]+=p*f
                        terms.append(float(p*f)*log(len(shifts)/len(sub)))
                e=fsum(terms)
                er.append(e)
                states=dict(nxt)
                assert sum(states.values())==1
                k=fsum(float(p)*log(len(start)/len(sub)) for sub,p in states.items())
                K.append(k)
                assert abs(k-K[-2]-e)<2e-14
                if i:
                    assert er[-1]<=er[-2]+2e-14
            by,groups,freq=cache[start]
            for s in range(2,6 if n<7 else 5):
                joint=F(0)
                terms=[]
                # Group all observation strings with identical posterior masks.
                for trace in product(groups,repeat=s):
                    count=len(set.intersection(*map(set,trace)))
                    if not count:
                        continue
                    mult=multiply(groups[a] for a in trace)
                    weight=F(mult*count,len(start)*sum(heights)**s)
                    joint+=weight
                    independent=multiply(freq[a] for a in trace)
                    terms.append(float(weight)*log(float(weight/independent)))
                kl=fsum(terms)
                assert joint==1 and kl>=-2e-14
                diff=abs(kl-(s*er[0]-K[s]))
                worst=max(worst,diff)
                assert diff<2e-14
                tests+=1
    return tests,worst


def norms():
    checked=0
    for s in range(2,31):
        for x,y in product(range(22),repeat=2):
            a=x*x
            c=y*y
            assert (x**s-y**s)**2<=a**s-c**s-s*c**(s-1)*(a-c)
            assert a**(s-1)*c+c**(s-1)*a>=2*(x*y)**s
            checked+=1
    for h in range(2,12):
        q=tuple((i*i*13+3*i+7)%11 for i in range(h))
        t=law(tuple((3*i*i+1)%7 for i in range(h)))
        def fourier(x,k):
            return sum(float(a)*exp(-2j*pi*i*k/h) for i,a in enumerate(x))
        for s in range(2,9):
            z=[(a/10)**(s/2) for a in q]
            var=fsum(a*a for a in z)-fsum(
                fsum(float(t[y])*z[(x-y)%h] for y in range(h))**2 for x in range(h))
            parseval=fsum((1-abs(fourier(t,k))**2)*abs(fourier(z,k))**2/h for k in range(h))
            assert abs(var-parseval)<5e-13
            checked+=1
    return checked


def bins_test():
    # Independently reconstruct the observation density and integer bins,
    # including clipped bins, repeated positions and atomic labels.
    tests=0
    for n,h in [(7,(0,1,0,0,4,0,1)),(13,(2,)+(0,)*12),
                (19,(1,0,4,3,2,6)+(0,)*13)]:
        for step in [1,2,4]:
            t=tuple(range(0,n,step))
            d=max(h)
            by,_,_=channel(n,h,t)
            mass=F(sum(h),d)
            nu=defaultdict(F)
            for y in t:
                for z in by[y]:
                    nu[z]+=F(1,len(t)*sum(h))
            assert sum(nu.values())==1
            for cap in [1,2,100]:
                pos=defaultdict(lambda:defaultdict(F))
                for (x,i),p in nu.items():
                    density=d*p
                    assert density*mass<=1
                    a=int(min(log(float(1/(density*mass))),cap))
                    pos[a][x]+=p
                probs=[]
                for a,row in pos.items():
                    p=sum(row.values())
                    probs.append(float(p))
                    d1=log(float(max(row.values())*n/p))
                    assert d1<=log(float(n/mass))-a-log(float(p))+1e-12
                    tests+=1
                for theta in [1/1000,1/10,1/2,9/10]:
                    for s in [2,3,4]:
                        lhs=fsum(multiply(v**(1-theta) for v in seq)
                                 for seq in product(probs,repeat=s))
                        assert lhs<=len(pos)**(theta*s)+1e-11
                        tests+=1
    return tests


def parameters():
    # Exact rational powers at representative scale choices. Choosing p first
    # makes Lambda/u=p^60 exact. Include small caps and highly unequal scales.
    total=0
    for s in (2,3,9,34,100000):
        for d in (1,50,1000,10**12):
            A=10**6*s*d
            for u in (F(1,4*s*d), F(1), F(10**10), F(10**140)):
                for j in (0,4,99,1234):
                    p=A**3*2**j
                    inv=u*p**60
                    q=p**44
                    eps=F(1,p**8)
                    x0=F(inv,p**13)
                    T=q*u
                    n=ceil(10**15*s**2*u*p**13)
                    v=100*p  # upper bound for 100 log p
                    assert x0/u==p**47 and x0*x0/(inv*u)==p**34
                    assert T* p**3<=x0 and 4*T/inv<=eps/100
                    assert 9*T/inv+F(1,p**50)<eps
                    assert F(v,q)<=x0/(100*s*inv) and F(v,q)<eps
                    assert x0*x0/(10**9*inv*u)>100
                    assert 10**10*s**2*inv*u/n<x0
                    assert 4*s*s*x0/n<eps*q/100
                    assert 100*s*s*F(1,p**6)+4*T/inv<=F(1,p**4)
                    for x in (x0, u*inv,4*s*u*inv):
                        m=int(x/(10**5*u))
                        assert m*u>=x/(2*10**5)
                        assert (4*T+3*m*u)/inv+F(1,p**50)+F(1,p**40)+F(v,q)<=x/(10*inv)
                        assert F(m)*x/(4*inv)>=x*x/(10**8*inv*u)
                        assert m<=4*s*inv/(10**5)
                        assert 5*s+2*u+60*p<=x/10
                        assert 4*s*u*inv>=x
                    total+=1
    return total


def relative():
    # Limiting schedule with H/L arbitrarily large. Worst case at the
    # beginning and middle is controlled analytically by the geometric factor.
    total=0
    for steps in [30,90,200,1000]:
        L=2**steps
        last=ceil(log2(50)+steps)
        H=10**100*L
        losses=F(0)
        for j in range(last):
            u=F(L,2**j)
            assert u>F(1,50)
            eps=F(1,10**20*(1+min(j,last-j))**2)
            q=int(eps*H/(10**4*u))
            assert q*eps>=10**5*eps.denominator.bit_length()
            assert 9*q*u/H<eps/100
            n=ceil(10**9*L*L/(eps*q))
            assert F(4*10**5*L*L,n)<=eps*q/100
            losses+=500*eps+4*q*u/H
            total+=1
        assert losses<F(1,1000)
    return total


if __name__=='__main__':
    print('Biased tuple weights and mixed bounds',thin_test())
    info,worst=information_test()
    print('Posterior histories',info,'absolute errors below 2e-14',worst<2e-14)
    print('Power inequalities and variance checks',norms())
    print('Binned observations and product costs',bins_test())
    print('Exact base schedules',parameters())
    print('Simultaneous schedules',relative())

def projection():
    # Direct experiments over observations versus the collision-counting
    # identity at arbitrary inner supports, including repeated shifts.
    tests=exact=strict=trims=0
    for f in ((0,2,1),(0,0,1,2,2),(4,0,1,1,0,0,1)):
        n=len(f)
        sites=range(n)
        Z=[[F(sum(f[(x-y)%n]*f[(x-z)%n] for x in sites),n)
            for z in sites] for y in sites]
        for inner in (list(sites),list(sites)[:-1],[0,n-1]):
            for q in (1,2,3):
                base=sum(Z[y][z]**q for y in inner for z in inner)/len(inner)**2
                # Use point masses and nonsymmetric laws as well.
                for rho in (law([1]+[0]*(n-1)),law([1]*n),law(f)):
                    num=sum(rho[y]*rho[z]*Z[y][z]**q for y in sites for z in sites)
                    bound=n*num/(len(inner)*base)
                    got=tot=F(0)
                    for data in product(sites,repeat=q):
                        mass=[multiply(f[(u-y)%n] for u in data) if y in inner else 0
                              for y in sites]
                        if not sum(mass):continue
                        dist=[sum(a*rho[(x-y)%n] for y,a in enumerate(mass)) for x in sites]
                        got+=n*sum(a*a for a in dist)
                        tot+=sum(mass)**2
                    assert tot==base*len(inner)**2*n**q
                    assert got/tot<=bound
                    if len(inner)==n:assert got/tot==bound
                    tests+=1
                    exact+=int(got/tot==bound)
                    strict+=int(got/tot<bound)
    # Trim a projected distribution after allowing a further tilt,
    # bounding mass by an exact second moment.
    for n in range(3,32):
        for shift in range(n):
            orig=law([(i+shift+1)%n for i in range(n)])
            changed=law([a*(1+(i==0)*8) for i,a in enumerate(orig)])
            k=max(b/a for a,b in zip(orig,changed) if a)
            cap=k*k*n*sum(x*x for x in orig)
            for d in (F(5,4),F(3,2),2,4,8):
                lost=sum(y for y in changed if n*y>d)
                assert lost<=cap/d
                trims+=1
    assert exact and strict
    return tests,exact,strict,trims


if __name__=='__main__':
    print('Projected comparisons, exact, strict, tail estimates',projection())
