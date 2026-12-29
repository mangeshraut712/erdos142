from pairs import data,hull,witness2
from patterns import law
from collections import Counter
from itertools import combinations
from catalog import bits
from fractions import Fraction as Q
from functools import lru_cache
from math import lcm

@lru_cache(None)
def shapes(k,nmax,t):
    out=Counter()
    for S,w in law(k).items():
        if not w or S[-1] in (0,k-1):continue
        for g in range(-(nmax-1+t*S[-1])//(k-1),(nmax-1-t*S[-1])//(k-1)+1):
            X={j*g+t*S[j] for j in range(k)}
            if len(X)!=k or max(X)-min(X)>=nmax:continue
            L=min(X)
            out[sum(1<<(i-L) for i in X)]+=w*Q(k-1,2)
    return out
def terms(k,n,t,B,pairs,nmax):
    G=Counter()
    for w,q in shapes(k,nmax,t).items():
        for d in range(n-w.bit_length()+1):
            x=w<<d
            if x&B==x and not any(pairs[i]&x for i in bits(x)):G[x]+=q
    return G
def solve(v,E,G):
    # Preserve direction by aggregating equal supports only after weighting.
    scale=lcm(v.denominator,*(w.denominator for w in G.values()))
    price=int(v*scale)
    cost={x:scale for x in E}
    cost.update({x:int(q*scale) for x,q in G.items()})
    nodes=0
    def rec(forbid,C):
        nonlocal nodes
        nodes+=1
        deg=Counter()
        for x,q in C.items():
            for i in bits(x&~forbid):deg[i]+=q
        top=max(deg,key=deg.get,default=None)
        if top is None or deg[top]<=price:return sum(C.values())
        a=1<<top
        return min(rec(forbid|a,C),price+rec(forbid,{x:q for x,q in C.items() if not x&a}))
    return Q(rec(0,cost),scale)-len(E),nodes
def scan(k):
    F=data(k);nmax=max(F)
    c=Counter();worst=(Q(-1),);possible=(Q(-1),);cases=[]
    for n,L in F.items():
        for j,l,u in hull(L)[1:-1]:
            v=witness2(L,j)
            if not v:continue
            e,B=L[j];c['masks']+=1
            assert B.bit_count()==j and B.bit_length()<=n
            E=[w for x in bits(B) for h in range(1,(n-1-x)//(k-1)+1) if (w:=sum(1<<(x+a*h) for a in range(k)))&B==w]
            assert e==len(E)
            pairs=[0]*n
            for x in E:
                for i in bits(x):pairs[i]|=x^(1<<i)
            for t in range(1,n):
                G=terms(k,n,t,B,pairs,nmax)
                c['trials']+=1
                if not G:c['empty']+=1;continue
                raw=sum(G.values())
                val,nodes=solve(v,E,G)
                assert 0<=val<=raw
                c['nodes']+=nodes
                possible=max(possible,(raw/e,n,B,v,e,t))
                worst=max(worst,(val/e,n,B,v,e,t))
                c['ratioAtLeastOne']+=val>=e
                c['strictRepair']+=val<raw
    print(k,c,'max ratio',worst,'before repair',possible,flush=True)
    shapes.cache_clear()
if __name__=='__main__':
    for k in range(4,8):scan(k)

def example4():
    from itertools import permutations
    B=121527;n=17
    for b in range(1<<n):
        count=sum((b&(b>>d)&(b>>(2*d))&(b>>(3*d))).bit_count() for d in range(1,6))
        assert count>=max(0,b.bit_count()-11)**2 and 2*b.bit_count()<=23+count
        assert (2*b.bit_count()==23+count)==(b==B)
    V=list(bits(B));H=sum(1<<x for x in (5,7,9,11))
    E=[sum(1<<i for i in x) for x in combinations(V,4) if x[3]-x[2]==x[2]-x[1]==x[1]-x[0]]
    assert E==[H]
    direct=[Counter() for _ in range(17)]
    for x in permutations(V,4):
        a=sum(1<<i for i in x)
        if (a&H).bit_count()>1:continue
        gaps=[j-i for i,j in zip(x,x[1:])]
        t=max(gaps)-min(gaps)
        if t>16 or len(set(gaps))!=2:continue
        direct[t][a]+=Q(1,4) if gaps[0]==gaps[2] else Q(1,8)
    P=[0 if i not in (5,7,9,11) else H^(1<<i) for i in range(n)]
    values=[]
    for t in range(1,17):
        G=direct[t]
        assert G==terms(4,17,t,B,P,17)
        if t!=15:
            assert sum(G.values())>=2
            assert all(sum(q for x,q in G.items() if not (x>>i&1))>=Q(3,2) for i in bits(H))
        costs=[]
        Z=B
        while True:
            loss=2*Z.bit_count()-int(bool(H&Z))
            costs.append(loss+sum(v for x,v in G.items() if not x&Z))
            if not Z:break
            Z=(Z-1)&B
        assert min(costs)==solve(Q(2),E,G)[0]
        values.append(min(costs))
    assert [i+1 for i,x in enumerate(values) if x<2]==[15]
    assert values[4]==Q(17,4) and values[14]==1
    print('Four-term check',*(str(x) for x in values))
if __name__=='__main__':example4()
