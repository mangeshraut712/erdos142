from itertools import combinations, product, permutations
from collections import Counter
from fractions import Fraction
from math import lcm
assert __debug__

def aps(A):
    return {(x,(x+z)//2,z) for x,z in combinations(sorted(A),2) if (x+z)%2==0 and (x+z)//2 in A}

def pivots(M):
    M=[row[:] for row in M]
    piv=[]
    for j in range(len(M[0]) if M else 0):
        i=len(piv)
        k=next((k for k in range(i,len(M)) if M[k][j]),None)
        if k is None:continue
        M[i],M[k]=M[k],M[i]
        piv.append(j)
        for k in range(i+1,len(M)):
            if M[k][j]:
                M[k]=[a*M[i][j]-b*M[k][j] for a,b in zip(M[k],M[i])]
    return piv,M

def test(L,y):
    U=set().union(*L)
    E={frozenset(T)-{y} for T in aps(U|{y}) if y in T}
    pair=any(all(frozenset(z) in E for z in zip(A,C)) for A,B in combinations(L,2) for C in permutations(B))
    t=len(L)
    pos={x:(i,j) for i,T in enumerate(L) for j,x in enumerate(T,-1)}
    M=[]
    for x,z in E:
        row=[0]*(2*t)
        a,b=x-y,z-y
        c,d=(1,1) if a==-b else (2,-1) if 2*a==b else (-1,2)
        assert c*a+d*b==0
        for v,h in [(x,c),(z,d)]:
            i,j=pos[v]
            row[i]+=h
            row[i+t]+=h*j
        M.append(row)
    piv,A=pivots(M)
    flex=all(i<t for i in piv)
    for j,row in zip(piv,A):
        if j>=t:
            assert not any(row[:t]) and sum(v*(b-a) for v,(a,b,_) in zip(row[t:],L))==0
    successes=0
    for D in product(*L):
        ok=not aps((U-set(D))|{y})
        assert ok==all(set(D)&e for e in E)
        successes+=ok
    assert not (pair and successes)
    assert not flex or pair or successes
    p=Fraction(successes,3**t)
    assert not p or p*3**len(E)>=1
    return flex,pair,p,len(E)

def audit(n):
    I=set(range(n))
    triples=aps(I)
    masks=[sum(1<<v for v in T) for T in triples]
    rank=0
    families=[]
    for m in range(1<<n):
        ts=[k for k,h in enumerate(masks) if h&m==h]
        if not ts:
            rank=max(rank,m.bit_count())
        elif len(ts)*3==m.bit_count() and sum(masks[k] for k in ts)==m:
            # sum equality plus union size check to rule out carries
            L=[T for k,T in enumerate(triples) if k in ts]
            if len(set().union(*L))==3*len(L):families.append(L)
    C=Counter()
    for L in families:
        U=set().union(*L)
        Y=I-U
        adj={y:set() for y in Y}
        for T in triples:
            W=sorted(Y.intersection(T))
            if len(W)>=2:
                x,z=W[:2]
                adj[x].add(z)
                adj[z].add(x)
        G=0
        for y in Y:
            f,b,p,d=test(L,y)
            C[f,b,bool(p)]+=1
            G+=p/(1+len(adj[y]))
        assert G+2*len(L)<=rank
    print(n,rank,len(families),sum(C.values()),sorted(C.items()),flush=True)

def shell(d):
    H={}
    for X in product(range(2**d),repeat=d):
        H.setdefault(sum(v*v for v in X),[]).append(sum(v<<(i*(d+32)) for i,v in enumerate(X)))
    return max(H.values(),key=len),2**(d*(d+32))
def extend(d,D):
    A,H=shell(d)
    R,t=shell(D)
    W=64*H
    V=16*60*lcm(*range(1,d+1))*t
    P=16*V*3*W
    labels=[tuple(P*y+V*(j*W+(j+1)*x)+r for j in range(4)) for y,x,r in product(R,A,R)]
    U=set().union(*labels)
    assert len(U)==4*len(labels) and max(U)<P*t
    assert aps(U)=={T[i:i+3] for T in labels for i in (0,1)}
    assert not aps(U-{T[2] for T in labels})
    print('shell',d,D,len(labels))
for L,f,b in [([(-8,1,10),(2,5,8)],True,True),([(-1,1,3),(4,6,8)],False,False)]:
    assert aps(set().union(*L))==set(L)
    print(L,test(L,0))
    assert test(L,0)==(f,b,0,3)
for d,D in [(1,1),(2,2),(3,2),(2,3)]:extend(d,D)
for n in range(3,19):audit(n)

def common(A,B,y):
    for a,b,c in (A,A[::-1]):
        for d,e,f in (B,B[::-1]):
            if 2*b+c==2*e+f and 3*y==2*b+c-2*(c-b+f-e):
                yield {(a,d),(b,f),(c,e)}
def check_pairs(n):
    C=Counter()
    for A,B in combinations(sorted(aps(set(range(n)))),2):
        U=set(A+B)
        if len(U)!=6 or len(aps(U))!=2:continue
        for T in permutations(B):
            Y=set(range(n))-U
            for x,z in zip(A,T):
                Y &= {2*x-z,2*z-x} | ({(x+z)//2} if (x+z)%2==0 else set())
            for y in Y:
                M=[]
                for i,(x,z) in enumerate(zip(A,T),-1):
                    j=B.index(z)-1
                    h,k=(1,1) if x+z==2*y else (2,-1) if 2*x==z+y else (-1,2)
                    M.append([h,k,i*h,j*k])
                flex=all(i<2 for i in pivots(M)[0])
                assert flex==(set(zip(A,T)) in list(common(A,B,y)))
                C[flex]+=1
        for a,b,c in (A,A[::-1]):
            for d,e,f in (B,B[::-1]):
                if 2*b+c!=2*e+f:continue
                y,r=divmod(2*b+c-2*(c-b+f-e),3)
                if r or y in U or not 0<=y<n:continue
                assert all(len(aps({x,z,y}))==1 for x,z in zip((a,b,c),(d,f,e)))
    print('pair classification',n,C)
check_pairs(43)
for h in range(2,26):
    w=500*100**h
    ts=[100**(h+1)+100**i for i in range(h)]
    L=[tuple(w+k*t for k in (-4,-1,2)) for t in ts]
    U=set().union(*L)
    assert aps(U)==set(L)
    Y=set()
    for i,j in combinations(range(h),2):
        y=w-2*(ts[i]+ts[j])
        assert y not in U and y not in Y
        Y.add(y)
        assert test([L[i],L[j]],y)==(True,True,0,3)
        assert len(aps(U|{y}))==h+3
    assert min(Y)>0 and max(U)<800*100**h
    assert not aps(Y|{T[2] for T in L})
    for i,t in enumerate(ts):
        star={w-2*(t+u) for u in ts if u!=t}
        assert not aps(star|{x for T in L for x in T[::2]}-{L[i][0]})
print('common point tests passed through h=25')
