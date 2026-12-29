"""Check the CRT entropy and exact mass identities for X.4–X.5."""
from collections import Counter
from math import gcd,lcm,log,sqrt,prod
from random import Random
from fractions import Fraction
from shifts import families
from catalog import bits
from descent import cyc

def test(B):
    m=len(B)
    def counts(q):return Counter(x%q for x in B)
    def loss(q):
        return log(q)+sum((j/m)*log(j/m) for j in counts(q).values())
    def testrow(M,q):
        g=gcd(M,q)
        a,c=counts(q),counts(g)
        mass=[q*a[i] for i in range(q)]
        ideal=[g*c[i%g] for i in range(q)]
        assert sum(mass)==sum(ideal)==q*m
        d=sum(abs(x-y) for x,y in zip(mass,ideal))
        diff=loss(lcm(M,q))-loss(M)
        assert diff+2e-12>=loss(q)-loss(g)
        assert loss(q)-loss(g)+2e-12>=2*(d/(2*q*m))**2
        return d,g,a,c
    for tol in [Fraction(1,4),Fraction(1,10)]:
        M=1
        steps=0
        while True:
            for q in range(2,17):
                d,g,a,c=testrow(M,q)
                if d>tol*2*q*m:
                    M=lcm(M,q)
                    steps+=1
                    break
            else:break
        assert 2*steps*tol*tol<=loss(M)+2e-12
        assert log(M)<=steps*log(16)+2e-12
        yield 'chains'
        for q in range(2,17):
            d,g,a,c=testrow(M,q)
            for s in (1,cyc(q),q):
                top=sum(sorted(a.values(),reverse=True)[:s])
                assert 2*q*top<=2*s*g*max(c.values())+d
                yield 'mass'
            kept=[i for i in range(q) if q*a[i]<=2*g*max(c.values())]
            assert q*sum(j for i,j in a.items() if i not in kept)<=d
            yield 'trims'
    # Sample cases where the intermediate modulus need not divide the final lcm.
    for q in range(2,17):
        for w in [2,5,6,21,35,88]:
            d,g,a,c=testrow(w,q)
            if g!=1 and g<q:yield 'overlapping'
            yield 'extra'

def run():
    R=Counter()
    for n,b,v,e in families():
        R.update(test(list(bits(b))))
        R['models']+=1
    for q in range(3,61,3):
        B=[0,1,3,4,9,10,12,13,18,19,21,22]
        cnt=Counter(x%q for x in B)
        assert sum(abs(q*cnt[i]-len(B)) for i in range(q))>=2*q*len(B)//3
        R['bias']+=1
    rng=Random(117)
    for _ in range(1000):
        x=rng.randint(3,600)
        M=rng.randint(1,10**9)
        theta=rng.choice([1/3,1/4,1/5,1/7])
        primes=set()
        t=M;j=2
        while j*j<=t:
            while t%j==0:
                primes.add(j);t//=j
            j+=1
        if t>1:primes.add(t)
        upper=prod(1+(p**theta-1)/(p-p**theta) for p in primes)
        actual=sum(gcd(i,M)**theta for i in range(1,x+1))/x
        assert actual<=upper+1e-12
        R['moments']+=1
    print(R)
if __name__=='__main__':run()
