"""Finite consistency tests for counting.tex. No test asserts an asymptotic."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import ceil, comb, exp, floor, fsum, log, log1p, sqrt

assert __debug__


def supports(n,k):
    return {tuple(a+j*d for j in range(k))
            for d in range(1,(n-1)//(k-1)+1)
            for a in range(n-(k-1)*d)}


def mask(edge):
    return sum(1<<i for i in edge)


def enumerate_laws(n,edges):
    # Extend a free set one site at a time.
    family=[0]
    r=[0]
    counts=[1]
    forb=[[] for _ in range(n)]
    for e in edges:
        assert len(e)>=2
        forb[e[-1]].append(mask(e[:-1]))
    for x,row in enumerate(forb):
        family += [f | (1<<x) for f in family if all(f & e != e for e in row)]
        r.append(max(f.bit_count() for f in family))
        counts.append(len(family))
    masks=tuple(map(mask,edges))
    assert all((f & e) != e for f in family for e in masks)
    return r,counts,family


def matchings(n,edges,r,k):
    # Any order works. Tally every offered pair in the matchings even if the
    # final choice would keep just one uniformity.
    primes=[2,3,5,7,11,13,17]
    edge_masks={j:tuple(mask(e) for e in edges if e[-1]<j) for j in range(n+1)}
    lists={p:[e for e in sorted(edges) if len({i%p for i in e})==1] for p in primes}
    cases=nonzero=collisions=0
    for v in range(1,1<<n):
        pairs=Counter()
        for p in primes:
            remaining=v
            match=[]
            for e in lists[p]:
                a=mask(e)
                if remaining & a == a:
                    match.append(e)
                    remaining ^= a
                    pairs.update(combinations(e,2))
            left=remaining.bit_count()
            assert left<=p*r[ceil(n/p)]
            assert k*len(match)>=v.bit_count()-p*r[ceil(n/p)]
            for a in range(min(p,n)):
                sites=range(a,n,p)
                sub=mask(j for j,i in enumerate(sites) if (remaining>>i)&1)
                assert sub.bit_count()<=r[len(sites)]
                assert all(sub & bits != bits for bits in edge_masks[len(sites)])
            cases+=1
            nonzero+=v.bit_count()>p*r[ceil(n/p)]
        for (a,b),c in pairs.items():
            assert 2**c <= b-a and c<=sum((b-a)%p==0 for p in primes)
        collisions+=max(pairs.values(),default=0)>1
    assert nonzero and collisions
    return cases,nonzero,collisions


def replay(n,edges,j,alpha,D,tau,independent):
    # Direct implementation on small hypergraphs. Threshold constants here
    # are used to test replay even outside the asymptotic parameter range.
    words=[]
    terminal=[]
    for r in range(j,0,-1):
        if r==1:
            terminal.append('singletons')
            return tuple(words),((1<<n)-1)^mask(set(e[0] for e in edges)),terminal
        available=set(range(n))
        W=set()
        S=set()
        Fset=set()
        J=[]
        degJ=Counter()
        while True:
            deg=Counter(x for e in edges for x in e)
            x=min(available,key=lambda x:(-deg[x],x))
            if (independent>>x)&1:
                Fset.add(x)
                for e in edges:
                    if x in e:
                        link=tuple(t for t in e if t!=x)
                        J.append(link)
                        degJ.update(link)
                        assert independent & mask(link)!= mask(link)
            else:
                W.add(x)
            available.remove(x)
            new={z for z in available if degJ[z]>=tau*D}
            available.difference_update(new)
            S.update(new)
            edges=[e for e in edges if set(e).issubset(available)]
            if len(W)>=alpha*n/8 or len(Fset)>=ceil(tau*n) or len(S)>=alpha*n/8:
                break
        words.append(mask(Fset))
        assert len(Fset)<=ceil(tau*n)
        if len(W)>=alpha*n/8:
            terminal.append('omission')
            return tuple(words),((1<<n)-1)^mask(W),terminal
        terminal.append('saturation' if len(S)>=alpha*n/8 else 'record')
        edges=J
        D*=2*tau
        alpha/=16*j
    raise AssertionError


def replay_tests():
    tests=0
    events=Counter()
    for n,k in [(12,2),(13,3),(13,4),(12,5)]:
        if k==2:
            edges=[(i,j) for i in range(n) for j in range(i+1,n) if (i+3*j)%4!=1]
        else:
            edges=sorted(supports(n,k))
        for copies in [1,3]:
            mult=edges*copies
            D=max(Counter(x for e in mult for x in e).values())
            alpha=F(len(mult),n*D)
            for tau in [F(1,n),F(2,n),F(3,n)]:
                decoded={}
                for i in enumerate_laws(n,edges)[2]:
                    words,container,events_i=replay(n,mult,k,alpha,D,tau,i)
                    assert i & container==i and container.bit_count()<n
                    assert decoded.setdefault(words,container)==container
                    events.update(events_i)
                    tests+=1
    star=[(0,j) for j in range(1,10)]+[(10,11)]
    for i in enumerate_laws(12,star)[2]:
        _,container,history=replay(12,star,2,F(10,108),9,F(1,6),i)
        assert i & container==i and container.bit_count()<12
        events.update(history)
        tests+=1
    assert all(events[x] for x in ['saturation','record','omission','singletons'])
    return tests,dict(sorted(events.items()))


def full_sizes():
    # Complete hypergraphs K_n^j large enough to meet the stated constants.
    # Consecutive yes replies have accumulating link degree d(x)
    # at every remaining vertex. At most j-1 such replies are feasible.
    # Test the formula for every feasible count of consecutive yes replies.
    count=0
    for k in range(2,11):
        c=F(1,(16*k)**k*32)
        for j in range(2,k+1):
            alpha=F(1,j)
            tau=c*alpha
            n=(j-1)*int(1/tau)**(j-1)+1
            D=comb(n-1,j-1)
            assert comb(n,j)==alpha*D*n and n*tau>=1
            assert comb(n-2,j-2)<=tau**(j-1)*D
            for a in range(j):
                link=D-comb(n-a-1,j-1)
                assert link==sum(comb(n-i-2,j-2) for i in range(a))
                assert a<=ceil(tau*n)
                if a:
                    prev=D-comb(n-a,j-1)
                    if prev<tau*D:
                        assert link<=2*tau*D
                    if link>=tau*D or a>=ceil(tau*n):
                        edges=comb(n,j)-comb(n-a,j)
                        assert edges>=alpha/(16*k)*n*(2*tau*D)
                count+=1
    return count


def integral():
    # Compare the sliding discrete sum with two boundary integrals for
    # nonmonotone input, including windows shorter than the shift.
    def L(j):
        return log(1+(73*j+13*j*j)%19)
    def piece(lo,hi):
        return fsum(L(i)*log(min(i+1,hi)/max(i,lo))
                    for i in range(floor(lo),ceil(hi)))
    n=0
    for t in range(2,14):
        for x in range(t*t,t*t+11):
            for y in (x,x+1,x+10,2*x,4*t*x+7):
                left=fsum(log1p(1/j)*(L(j)-L(j//t)) for j in range(x,y+1))
                right=piece((y+1)/t,y+1)-piece(x/t,x)
                assert abs(left-right)<1e-12
                n+=1
    return n


if __name__=='__main__':
    for k in (3,4,5):
        r,counts,family=enumerate_laws(16,supports(16,k))
        for m in range(1,17):
            assert 2**r[m]<=counts[m]
            for u in range(1,m+1):
                assert r[m]<=ceil(m/u)*r[u]
                for v in range(1,1+m//(2*u)):
                    assert r[m]>=r[u]*r[v]
        print('AP',k,'r(16)',r[16],'sets',counts[16])
    n=13
    base=supports(n,3)
    extra={tuple(sorted(set(e)|{w})) for e in base for w in range(n)}
    # x+y=2z and x+y=2z with an unconstrained fourth coordinate.
    for k,edges in [(3,base),(4,extra)]:
        r,_,_=enumerate_laws(n,edges)
        print('Matchings',k,'tested, forced, pair collisions',matchings(n,edges,r,k))
    print('Replays and events',replay_tests())
    print('Full size inequalities',full_sizes())
    print('Rounded telescoping',integral())
