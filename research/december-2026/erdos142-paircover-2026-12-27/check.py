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
maxima_cache={n:maxima(n) for n in range(1,6)}
for n in range(3,21):
    As=maxima(n)
    print(n,len(As[0]),len(As))
    for A in As:
        stats['maxima']+=1
        g=len(A)
        defects={}
        for x,y,z in product(A,repeat=3):
            defects.setdefault(abs(x+z-2*y),set()).add(frozenset((x,y,z)))
        F={}
        for h in range(1,n,2):
            odd,even=[frozenset(defects.get(j*h,())) for j in (1,2)]
            b=sum(x+h>=n for x in A)
            p=sum(x+h in A for x in A)
            assert 2*tau(odd|even)>=g-b-p
            Y={x for x in A if x+h<n and all(x+d not in A for d in (h,-h,2*h,-2*h))}
            O,E=[frozenset(W for W in family if W<=Y) for family in (odd,even)]
            assert all(len(W)==3 for W in O|E)
            assert 2*tau(O|E)>=2*len(Y)-g
            for size in range(len(Y),-1,-1):
                for E0 in combinations(Y,size):
                    E0=set(E0)
                    if any(W<=E0 for W in O):continue
                    mid={(x+z)//2 for x,z in combinations(E0,2) if (x+z)%2==0}
                    assert sum(y+d in mid for y in E0 for d in (h,-h))>=2*size-g
                    stats["midpoint tests"]+=1
            T={2*x:x for x in A}
            T.update({2*x+h:x for x in A if 2*x+h<2*n})
            words=frozenset(frozenset((T[x],T[y],T[z])) for x,y,z in combinations(sorted(T),3) if x+z==2*y)
            assert O<=words<=odd
            stats['heights']+=1
            if h<=9:F[h]=words
        if n==15 and A==(0,1,3,4,9,10,12,13):
            used=set()
            for h,triples in [(3,[(1,4,10),(0,3,9)]),(5,[(0,4,13),(1,9,12)]),(7,[(9,10,13),(3,4,12)])]:
                assert len(set().union(*triples))==6
                for W in triples:
                    assert frozenset(W) in F[h] and not used & pairs(W)
                    used.update(pairs(W))
            assert len(used)==18 and g==8
            stats["witness"]+=1
        G={h:frozenset(W for W in F[h] if len(W)==3) for h in F}
        J,_=pack(G,2)
        if len(J)>examples.get('distinct',(0,))[0]:
            examples['distinct']=(len(J),n,A,{h:[sorted(W) for W in C] for h,C in J.items()})
        for s in (1,2):
            I,eligible=pack(F,s)
            r=len(I)
            P=set().union(*(pairs(W) for C in I.values() for W in C))
            assert len(P)<=3*s*r
            D=Counter(q for family in F.values() for q in set().union(*(pairs(W) for W in family)))
            assert max(D.values(),default=0)<=12*len(maxima_cache[len(F)][0])
            U={}
            for h,family in F.items():
                if h in I:U[h]=set(A)
                else:
                    U[h]=set()
                    for W in family:
                        if not pairs(W)&P and not W&U[h]:U[h].update(W)
                    assert len(U[h])<=3*(s-1)
                assert all(W&U[h] or pairs(W)&P for W in family)
            assert sum(max(0,tau(F[h])-3*(s-1)) for h in F if h not in I)<=sum(D[q]-1 for q in P)
            for t in (1,2):
                J,_=pack(F,t)
                assert sum(max(0,t-len(U[h])) for h in J)<=len(P)
            assert sum(max(0,tau(F[h])-len(U[h])) for h in F)<=sum(D[q] for q in P)
            if eligible>r:
                stats['strict']+=1
                examples.setdefault('strict',(n,A,s,eligible,r))
            if s==2 and r>examples.get('largest',(0,))[0]:
                examples['largest']=(r,n,A,{h:[sorted(W) for W in C] for h,C in I.items()})
            stats['round tests']+=1
print(stats,examples)
