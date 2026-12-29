"""The finite repair objective of (108). Its asymptotic errors are not set to zero in a theorem."""
from shifts import families
from catalog import bits
from pairs import edges
from collections import Counter,defaultdict
from fractions import Fraction as Q
from itertools import combinations

def terms(n,B):
    old=[sum(1<<x for x in w) for w in edges(n,B)]
    pairs={pair for w in old for pair in combinations(bits(w),2)}
    G=defaultdict(list)
    V=list(bits(B))
    for triple in combinations(V,3):
        if any(pair in pairs for pair in combinations(triple,2)):continue
        mask=sum(1<<i for i in triple)
        for y in triple:
            h=abs(sum(triple)-3*y)
            assert h>0
            if h<n:G[h].append(mask)
    return old,G

def solve(B,v,E,G):
    # Work in units of 1/(2v.denominator).
    D=v.denominator;fee=2*v.numerator
    weight=Counter()
    for w in E:weight[w]+=2*D
    for w in G:weight[w]+=D
    base=-2*D*len(E)
    nodes=0
    def rec(U,L):
        nonlocal nodes
        nodes+=1
        deg=Counter()
        for w,q in L.items():
            for i in bits(w&U):deg[i]+=q
        a=max(deg,key=deg.get,default=None)
        if a is None or deg[a]<=fee:return sum(L.values()),0
        i=1<<a
        c0,Z0=rec(U^i,L)
        c1,Z1=rec(U^i,{w:q for w,q in L.items() if not w&i})
        return min((c0,Z0),(fee+c1,Z1|i))
    y,Z=rec(B,weight)
    val=Q(y+base,2*D)
    assert val==v*Z.bit_count()-sum(bool(w&Z) for w in E)+Q(sum(not w&Z for w in G),2)
    return val,Z,nodes
def run():
    c=Counter();maxi=None;eg={}
    for n,B,v,e in families():
        E,G=terms(n,B)
        assert len(E)==e
        high=0
        for h in range(1,n):
            val,Z,nodes=solve(B,v,E,G[h])
            c['trials']+=1;c['nodes']+=nodes
            data=n,B,str(v),e,h,len(G[h]),str(val),Z
            assert 0<=val<=Q(len(G[h]),2)
            for name,yes in [('belowHalf',2*val<e),('atLeastSevenTenths',10*val>=7*e),('strictRepair',2*val<len(G[h])),('flips',10*len(G[h])>=14*e and 2*val<e)]:
                if yes:c[name]+=1;eg.setdefault(name,data)
            if 10*val>=7*e:high+=1
            if int(B).bit_count()<=12:
                assert val==min(v*Z.bit_count()-sum(bool(w&Z) for w in E)+Q(sum(not w&Z for w in G[h]),2) for Z in subsets(B))
                c['direct']+=1
        hit=Q(high,n-1),n,B,v,e,high
        if maxi is None or hit>maxi:maxi=hit
    print(c);print(eg);print('highest share',maxi)
def subsets(B):
    x=B
    while x:
        yield x;x=(x-1)&B
    yield 0
if __name__=='__main__':run()

def length23():
    masks=[int(row.split()[1]) for row in open('mask23') if row.startswith('mask ')]
    assert sorted(masks)==[7091739,7119963,7148187,7176411,7176423,7569627,7569639]
    rows=[];price=Q(8,3)
    for B in masks:
        E,G=terms(23,B)
        assert len(E)==4 and len(set(i for w in E for i in bits(w)))==12
        # Reconstruct by midpoint and target height independently of terms.
        sites=set(bits(B))
        pairs={frozenset((i,j)) for w in E for i,j in combinations(bits(w),2)}
        row=[]
        for t in range(1,23):
            H=[]
            for i in sites:
                for j in sites:
                    for d in (-t,t):
                        k=2*j-i+d
                        if k not in sites or i>=k or j in (i,k):continue
                        if any(frozenset(ij) in pairs for ij in combinations([i,j,k],2)):continue
                        H.append(sum(1<<x for x in (i,j,k)))
            assert Counter(H)==Counter(G[t])
            best=min(16*Z.bit_count()-6*sum(bool(Z&w) for w in E)+3*sum(not (Z&w) for w in H) for Z in subsets(B))
            assert Q(best,6)==solve(B,price,E,G[t])[0]
            if B==7569627 and t>=5:
                assert len(H)>=6 and all(sum(not (w>>x&1) for w in H)>=3 for x in sites)
            row.append(best)
        rows.append(row)
        print('N=23, six times cost',B,*row)
    assert len([r for r in rows if all(r[j-1]==0 for j in range(3,23,3))])==4
    assert [i+1 for i,col in enumerate(zip(*rows)) if min(col)>=18]==[5,7,8,10,11,19,20,22]
if __name__=='__main__':length23()
