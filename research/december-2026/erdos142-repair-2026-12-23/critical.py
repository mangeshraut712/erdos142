"""Classify threshold crossings on whole intervals of supporting prices."""
from cases import allsets, weighted, data, shapes, endpoints
from fractions import Fraction as F
from functools import lru_cache
from catalog import bits
from collections import Counter
from math import lcm

@lru_cache(None)
def bounds(q):
    z=F(q-1,q+1)
    h=sum(2*z**(2*j+1)/(2*j+1) for j in range(75))
    a=(h*10**15).__floor__()
    assert h+2*z**151/(151*(1-z*z))<F(a+1,10**15)
    return F(a,10**15),F(a+1,10**15)

def paths(V,items,reverse):
    Z=0
    order=[]
    while items:
        deg=Counter()
        for x,w in items:
            for i in bits(x):deg[i]+=w
        j=max(deg,key=lambda i:(deg[i],i if reverse else -i))
        order.append((j,deg[j]))
        Z|=1<<j
        items=[(x,w) for x,w in items if not x&Z]
        yield Z,sum(w for x,w in items),tuple(order)
def best(k,e,B,E,L,interval,mode='log'):
    s=lcm(*(w.denominator for w in L.values()))
    items=[(x,int(w*s)) for C in (E,L) for x,w in C.items()]
    raw=sum(u for x,u in items)
    # The target is s*e*(1+log q) or s*e*(1+Lambda_2)
    q=k-1
    logs=bounds(q) if mode=='log' else [F(q-1,q)]*2
    H0,H1=[s*e*(1+x) for x in logs]
    if raw<H0:return 'free',()
    assert raw>=H1
    a,b,c,d=interval
    low=(s*a)
    high=(s*d)
    if mode=="log":
        # No two lines of different slope can meet in this tiny
        # bracket for the target. Check each possible slope denominator.
        for j in range(1,B.bit_count()+1):
            assert (H0*j).__floor__()==(H1*j).__floor__() and (H0*j).denominator>1
    def price(u):
        Z,w=u[:2]
        return (H0-w)/Z.bit_count()
    def price1(u):
        Z,w=u[:2]
        return (H1-w)/Z.bit_count()
    G=[max(paths(B,items,r),key=price) for r in [False,True]]
    old=max(G,key=price)
    if price(old)>high:return 'greedyAll',(old,)
    if price(old)>low:cut=price(old)
    else:cut=low
    champion=old
    calls=0
    def walk(Z,L,U):
        nonlocal champion,cut,calls
        calls+=1
        W=sum(w for x,w in L)
        if Z and price((Z,W))>cut:
            champion=(Z,W)
            cut=price(champion)
            if cut>high:return
        if not U:return
        deg=Counter()
        for x,w in L:
            for i in bits(x&U):deg[i]+=w
        # Lower-bound all remaining costs by charging each newly
        # removed edge once per deleted incident site.
        use=[i for i in deg if deg[i]>cut]
        if not use:return
        lb=W+cut*(Z.bit_count()+len(use))-sum(deg[i] for i in use)
        if lb>H1:return
        j=max(use,key=lambda i:deg[i])
        S=sum(1<<i for i in use)^(1<<j)
        walk(Z|1<<j,[(x,w) for x,w in L if not x>>j&1],S)
        if cut<=high:walk(Z,L,S)
    walk(0,items,B)
    if price1(champion)<=low:return 'never',(calls,)
    assert price(champion)>s*b, ('low',price(champion),s*b)
    if price(champion)>high:place='All'
    else:
        assert price1(champion)<=s*c,('high',price1(champion),s*c)
        place='Partial'
    if price(champion)==price(old):
        assert price1(champion)==price1(old)
        return 'greedy'+place,(old,calls)
    assert price(champion)>price1(old)
    mid=(max(b,price1(old)/s)+min(c,price(champion)/s))/2
    assert b<=mid<=c and price1(old)<=s*mid<price(champion)
    return 'miss'+place,(float(price(old)/s),float(price(champion)/s),float(mid),champion,old,calls)
def run(filename,check='log'):
    from analyze import load
    rows=load(filename)
    for k in range(3,8):
        T=max(data(k));C=Counter()
        for n,m,e,B,iv in allsets(k):
            for t,E,L in weighted(k,n,B,T):
                head,raw,values=next(rows)
                assert head==(k,n,t,B,e) and raw==sum(L.values()) and tuple(v for v,y,z in values)==iv
                H=e*(bounds(k-1)[1] if check=='log' else F(k-2,k-1))
                if values[0][1]>=H:
                    C['never']+=1
                    continue
                if raw<H:
                    assert check!='log' or raw<e*bounds(k-1)[0]
                    C['free']+=1;continue
                label,details=best(k,e,B,E,L,iv,check)
                C[label]+=1
                if label.startswith('miss'):print('miss',check,k,n,t,B,e,details,flush=True)
        print('total',check,k,C,flush=True)
        shapes.cache_clear()
if __name__=='__main__':
    import sys
    run(sys.argv[1]);run(sys.argv[1],'finite')
