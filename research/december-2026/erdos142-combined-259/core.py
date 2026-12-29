from verify import *
from collections import deque
from itertools import combinations
from fractions import Fraction
def trim(R,d,P):
    incident=defaultdict(set)
    deleted=Counter()
    for i,(t,w) in enumerate(R):
        if any(p in P for p in combinations(sorted(w),2)):continue
        for x in w:incident[x].add(i)
    queue=deque(x for x,I in incident.items() if len(I)<d)
    while queue:
        x=queue.popleft()
        for i in list(incident[x]):
            t,w=R[i];deleted[t]+=1
            for z in w:
                incident[z].remove(i)
                if len(incident[z])==d-1:queue.append(z)
        del incident[x]
    return [R[i] for i in sorted(set().union(*incident.values()))],deleted
def gram(R,d,k):
    G=Counter()
    for t,w in R:
        for a,b,c in zip(w,w[1:],w[2:]):
            row={a:1,b:-2,c:1}
            for x,v in row.items():
                for y,u in row.items():G[x,y]+=u*v
    S={x for x,y in G}
    assert all(G[x,x]>=d for x in S)
    K=k*(k-1)//2
    assert all(abs(v)<=4*K for (x,y),v in G.items() if x!=y)
    assert all(sum(abs(G.get((x,y),0)) for y in S if y!=x)<=3*G[x,x] for x in S)
    return len(S),sum(Fraction(v*v,G[x,x]*G[y,y]) for (x,y),v in G.items() if x!=y)
def modular_rank(R):
    # A pivot modulo a prime certifies an independent row over Q.
    p=1009;basis={}
    for t,w in R:
        V={w[0]:1,w[1]:p-2,w[2]:1}
        while V:
            i=max(V);a=V[i]
            if i not in basis:
                basis[i]={j:v*pow(a,-1,p)%p for j,v in V.items()}
                break
            for j,u in basis[i].items():
                V[j]=(V.get(j,0)-u*a)%p
                if not V[j]:del V[j]
        if len(basis)==bound:break
    return len(basis)
small=Counter()
for name in ['triple.log','four.log']:
    rows,_=completed('sample/'+name)
    for k,n,q,mask,*_ in rows:
        A=[x for x in range(n) if mask>>x&1]
        R=[(t,w) for t in [1,3,5] for w in words(A,2*n,k,q*t) if len(set(w))==k]
        if len(R)>17 or not R:continue
        pairs=Counter(p for t,w in R for p in combinations(sorted(w),2))
        for P in [set(),{max(pairs,key=pairs.get)}]:
            for d in [1,2,3,4]:
                C,D=trim(R,d,P)
                V=set(x for t,w in C for x in w)
                assert sum(D.values())<=(len(A)-len(V))*(d-1)
                for s in [1,2,3]:
                    cost=len(P)
                    for t in [1,3,5]:
                        X=set(x for a,w in C if a==t for x in w)
                        cost+=min(s,D[t]+min(sum(x%2==p for x in X) for p in range(2)))
                    assert cost<=len(P)+(len(A)-len(V))*(d-1)+3*min(sum(x%2==p for x in V) for p in range(2))
                    U=min(s*(3-j)+dp([(t,tuple(sorted(w))) for t,w in R if t in J]) for j in range(4) for J in combinations([1,3,5],j))
                    assert U<=cost,(R,C,P,d,D,s,U,cost)
                    small['costs']+=1
        small['sets']+=1
print('distinct-entry subfamilies',small,flush=True)
q=401
Y=[i+2*q*i*i for i in range(q)]
n=2*max(Y)+1
R=[]
for i,j in combinations(range(q),2):
    a=(i+j)*pow(2,-1,q)%q
    x,y,z=Y[i],Y[a],Y[j]
    h=abs(x+z-2*y)
    assert h and h%q==0 and h<2*n
    if h%2:
        R.append((h,(x,y,z)))
        assert max(2*x+h,2*z+h,2*y+h)<2*n
for d in [40,80,120]:
    C,_=trim(R,d,set())
    v,tr=gram(C,d,3)
    assert v and tr*d<=36*v
    bound=v-1
    rank=modular_rank(C)
    assert v-rank<=tr
    print('q,d,sites,words,rank_at_least,trace_ceiling,lemma_ceiling',q,d,v,len(C),rank,-(-tr.numerator//tr.denominator),-(-36*v//d),flush=True)
