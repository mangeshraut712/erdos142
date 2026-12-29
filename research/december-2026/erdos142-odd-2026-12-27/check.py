from itertools import combinations,product
from functools import lru_cache
from collections import Counter
stats=Counter()
examples={}
def maxima(n):
    best=[()]
    def extend(A,z):
        if len(A)+n-z<len(best[0]): return
        if z==n:
            if len(A)>len(best[0]): best.clear()
            best.append(A)
            return
        if not any(2*y-z in A for y in A): extend(A+(z,),z+1)
        extend(A,z+1)
    extend((),0)
    if n<=12:
        candidates=[tuple(i for i in range(n) if mask>>i&1) for mask in range(1<<n)]
        free=[A for A in candidates if all(x+z!=2*y for x,y,z in combinations(A,3))]
        assert set(best)=={A for A in free if len(A)==max(map(len,free))}
    return best
@lru_cache(None)
def tau(F):
    if not F:return 0
    return 1+min(tau(frozenset(W for W in F if x not in W)) for x in next(iter(F)))
def pairs(W):return set(combinations(sorted(W),2))
def pack(F,s):
    rounds=[]
    for h,words in F.items():
        choices=[]
        for C in combinations(words,s):
            if len(set().union(*C))==sum(map(len,C)):
                choices.append((set().union(*(pairs(W) for W in C)),C))
        if choices: rounds.append((h,choices))
    best=[]
    def visit(i,P,L):
        if len(L)+len(rounds)-i<=len(best):return
        if i==len(rounds):
            best[:]=L
            return
        h,choices=rounds[i]
        for Q,C in choices:
            if not P&Q:visit(i+1,P|Q,L+[(h,C)])
        visit(i+1,P,L)
    visit(0,set(),[])
    return dict(best),len(rounds)
def matching(edges):
    adj={}
    for x,z in edges:
        if x%2:x,z=z,x
        assert x%2==0 and z%2
        adj.setdefault(x,set()).add(z)
    owner={}
    def visit(x,seen):
        for z in adj[x]-seen:
            if z in seen:continue
            seen.add(z)
            if z not in owner or visit(owner[z],seen):
                owner[z]=x
                return True
        return False
    return sum(visit(x,set()) for x in adj)
def mu(f):
    choices=[[q for q in pairs(w) if sum(q)%2] for w in f]
    return min(matching(Q) for Q in product(*choices))
def cost(F,P,t,a):
    return len(P)+sum(min(t-a,max(0,tau(frozenset(w for w in f if not pairs(w)&P))-a)) for f in F.values())
ranks={n:len(maxima(n)[0]) for n in range(2,11,2)}
for n in range(3,21):
    for A in maxima(n):
        stats['maxima']+=1
        F={}
        for h in range(1,n,2):
            T={2*x:x for x in A}
            T.update({2*x+h:x for x in A if 2*x+h<2*n})
            seq=[(T[x],T[y],T[z]) for x,y,z in combinations(sorted(T),3) if x+z==2*y]
            assert all(abs(x+z-2*y)==h and (x+z)%2 for x,y,z in seq)
            f=frozenset(map(frozenset,seq))
            if h<=9:F[h]=f
            b=matching([(x,z) for x,y,z in seq])
            a=tau(f)
            assert a<=b
            if a<b:
                stats['strict']+=1
                examples.setdefault('strict',(n,A,h,a,b,seq))
                if all(len(w)==3 for w in f):examples.setdefault('distinct',(n,A,h,a,b,seq))
            if len(f)<=9:
                assert mu(f)==a
                stats['all projections']+=1
            stats['heights']+=1
        counts=Counter(q for f in F.values() for q in set().union(*(pairs(w) for w in f)))
        for q,d in counts.items():
            assert d<=(2+sum(q)%2)*ranks[2*len(F)]
            stats["pair counts"]+=1
        for s in [1,2]:
            I,eligible=pack(F,s)
            P=set().union(*(pairs(w) for C in I.values() for w in C))
            for h,f in F.items():
                if h not in I:assert tau(frozenset(w for w in f if not pairs(w)&P))<=3*(s-1)
            U=set().union(*(pairs(w) for f in F.values() for w in f))
            assert cost(F,P,6*s,3*s)<=6*s*len(I)
            def value(P):
                c=cost(F,P,s,0)
                L=min(map(tau,F.values()))
                D=max(counts.values(),default=1)
                if L>=s:
                    assert D*c>=len(F)*min(s*D,L)
                    stats["lower bounds"]+=1
                if s==2:assert cost(F,P,2,1)>=len(I)
                return c
            empty=value(set())
            best=min([(value(set()),())]+[(value({p}),(p,)) for p in U])
            if best[0]<empty:
                stats['one pair improves']+=1
                examples.setdefault('one pair',(n,A,s,len(I),empty,best,F))
            assert s*len(I)<=best[0]
            stats['packings']+=1
print(stats)
for key,v in examples.items():print(key,v)
