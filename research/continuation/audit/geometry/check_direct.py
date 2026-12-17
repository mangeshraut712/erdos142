"""Exact, finite diagnostics for the proof in adaptive_direct.tex.

The tests cover finite probability comparisons and the countervailing
balanced assignment. They do not claim verification of asymptotic assertions.
"""
from fractions import Fraction as F
from math import comb
from collections import Counter
from itertools import combinations
from functools import lru_cache
import json
assert __debug__

def subsets(xs):
    for j in range(len(xs)+1):
        yield from combinations(xs,j)

def mark_case(q=7,k=3,d=3):
    bit=lambda a:1<<a
    mask=lambda T:sum(map(bit,T))
    forbidden={tuple(sorted((x+i*t)%q for i in range(k))) for x in range(q) for t in range(1,q)}
    chosen=[T for T in combinations(range(q),d) if T not in forbidden]
    assert chosen
    if d==1:
        # Use two disjoint k-label groups, one selected by a state
        # of probability 1/2^k each, independently per residue.
        pats=(0,1,0)
        idx=0
    else:
        pats=(0,1,3,0)
        idx=1
    events=[]
    for T in chosen[:5]:
        for v in pats:
            if d==1:
                labels=tuple((T[0],a+v*k) for a in range(k))
            else:
                labels=tuple((a,(v>>i)&1) for i,a in enumerate(T))
            events.append((T,labels))
    p=F(1,200)
    coin=F(1,200)
    nu=F(1,2)
    forbidden=list(sorted(forbidden))
    n0=len(forbidden)
    # A test index is negative for an unchosen modular progression.
    def scope(i):
        return forbidden[-i-1] if i<0 else events[i][0]
    @lru_cache(maxsize=None)
    def joint(test):
        need=set()
        assigned={}
        coins=0
        for i in test:
            need.update(scope(i))
            if i<0:continue
            coins+=1
            T,labels=events[i]
            for a,b in labels:
                c=b if d!=1 else b//k
                if assigned.setdefault(a,c)!=c:
                    return F(0)
        return p**len(need)*coin**coins*nu**(len(assigned)*(k if d==1 else 1))
    def prob(*indices):
        return joint(tuple(sorted(set(indices))))
    ratio=[]
    costs=Counter()
    by_overlap=Counter()
    alltests=list(range(-n0,len(events)))
    for u in range(q):
        assert sum(prob(i) for i in alltests if u in scope(i)) < F(1,8*k)
    for i,(S,ls) in enumerate(events):
        assert prob(i)==p**d*coin*nu**k
        v=F(0)
        for j in range(-n0,i):
            if set(S).isdisjoint(scope(j)):continue
            x=prob(i,j)/prob(i)
            h=len(set(scope(j))-set(S))
            if j<0:
                assert x==p**h and h>=1
                costs['forbidden']+=x
            else:
                t=len(set(ls)&set(events[j][1]))
                by_overlap[t]+=1
                assert x<=p**h*coin*nu**(k-t)
                costs['label'+str(t)]+=x
            v+=x
        assert v<F(1,4)
        ratio.append(v)
    tests=0; worst=F(0)
    # Verify the local conditional bound by inclusion-exclusion in
    # nonmonotone events using overlapping supports and duplicate labels.
    test0=[-1,-3,0,1,3,4,7,10]
    allD=list(subsets(test0))
    q0=[(-1,), (1,), (4,),(10,),(0,2),(-1,3),(1,4),(5,9),(3,11)]
    @lru_cache(maxsize=None)
    def avoid_and(D,B):
        return sum((-1)**len(U)*prob(*B,*U) for U in subsets(D))
    for D in allD:
        den=avoid_and(D,())
        assert den>0
        for B in q0:
            if not prob(*B):continue
            r=avoid_and(D,B)/(den*prob(*B))
            assert r<=2
            tests+=1;worst=max(worst,r)
    return dict(k=k,d=d,events=len(events),cond_checks=tests,
                overlaps=dict(by_overlap), max_cond_ratio_1e9=int(10**9*worst),
                max_union_cost_1e9=int(10**9*max(ratio)))

def progressions(n,k):
    return {sum(1<<(i+j*d) for j in range(k))
           for d in range(1,n) for i in range(n-(k-1)*d)}
def balanced(m=4):
    n=2*m; hits=Counter(); uses=Counter()
    def assign(rem,images):
        if not rem:
            uses[len(images)]+=1
            for j in range(m+1):
                hits[j,sum(images[:j])]+=1
            return
        for a,b in combinations(rem,2):
            assign(tuple(x for x in rem if x!=a and x!=b),images+[(1<<a)+(1<<b)])
    assign(tuple(range(n)),[])
    for j in range(m+1):
        nums=[v for (k,_),v in hits.items() if k==j]
        assert len(nums)==comb(n,2*j) and len(set(nums))==1
    return dict(n=n,m=m,assignments=uses[m],supports=len(hits))
def avoid(n=16):
    count=0
    for k in [3,4,5]:
        E=progressions(n,k)
        bysize=Counter(x.bit_count() for x in range(1<<n)
                       if not any(x&e==e for e in E))
        law=[F(bysize[i],comb(n,i)) for i in range(n+1)]
        assert all(x>=y for x,y in zip(law,law[1:]))
        for p in [F(1,2),F(1,5),F(1,11)]:
            prob=sum(v*p**i*(1-p)**(n-i) for i,v in bysize.items())
            assert prob>=(1-p**k)**len(E)
            count+=1
    return count
if __name__=='__main__':
 print(json.dumps(dict(mark=[mark_case(d=d,k=k) for k in [3,4] for d in [1,k]],
                       assignment=balanced(), avoid=avoid()),sort_keys=True,indent=2))
