"""Rebuild the support lists without the pattern producer or optimizer.
Use polygon clipping of the unit square, then loop over both endpoints."""
from itertools import combinations, product
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from cert import setup
from cases import weighted, data, endpoints
def points(x):
    return [j for j in range(x.bit_length()) if (x>>j)&1]
def mask(S):
    return sum(2**j for j in S)
@lru_cache(None)
def weights(k):
    D={}
    for word in product([0,1],repeat=k-1):
        if min(word)==max(word):continue
        p=[(Q(x),Q(y)) for x,y in [(0,0),(1,0),(1,1),(0,1)]]
        S=tuple(sum(word[:j]) for j in range(k))
        for i,b in enumerate(S):
            for a,sign in [(b,1),(b+1,-1)]:
                q=[]
                for (x,y),(X,Y) in zip(p,p[1:]+p[:1]):
                    h=sign*(x+i*y-a);g=sign*(X+i*Y-a)
                    if h>=0:q.append((x,y))
                    if h*g<0:q.append((x+(X-x)*h/(h-g),y+(Y-y)*h/(h-g)))
                p=q
        area=abs(sum((x*Y-X*y for (x,y),(X,Y) in zip(p,p[1:]+p[:1])),Q()))/2
        if area:D[S]=area*(k-1)/2
    assert sum(D.values())==Q(k-2,2)
    return D
def recalc(k,B,t,full=False):
    A=points(B);V=set(A)
    E=set()
    for a,b in combinations(A,2):
        if (b-a)%(k-1):continue
        s=set(range(a,b+1,(b-a)//(k-1)))
        if s<=V:E.add(mask(s))
    forbidden={frozenset(uv) for x in E for uv in combinations(points(x),2)} if not full else set()
    H=Counter()
    for a,b in combinations(A,2):
        for S,w in weights(k).items():
            for x,z in ((a,b),(b,a)):
                h,rem=divmod(z-x-t*S[-1],k-1)
                if rem:continue
                s={x+i*h+t*y for i,y in enumerate(S)}
                if len(s)<k or not s<=V:continue
                if any(frozenset(u) in forbidden for u in combinations(s,2)):continue
                H[mask(s)]+=w
    return {x:Q(1) for x in E},dict(H)
def checkpower(k,n,B,v):
    L=data(k)[n];m=B.bit_count();e=L[m][0]
    assert all(4*e*g>=max(0,2*e+v*(j-m))**2 for j,(g,x) in enumerate(L))
    print('power',k,n,B,m,e,v,'inner',*[float(x) for x in endpoints(L,m)[1:3]])
def main():
    for n in (49,50,58):
        B,p,d,e,T=setup(n)
        k=5 if n==58 else 3
        checkpower(k,n,B,Q(p,d))
        for t,L in T.items():
            E,H=recalc(k,B,t)
            assert len(E)==e
            assert sorted((x,w*d) for x,w in (E|H).items())==sorted(L)
        print('matched',n,len(T),'heights',sum(len(a) for a in T.values()),'items')
    B=1125897759883263
    checkpower(3,50,B,19)
    assert points(B)==list(range(19))+list(range(31,50))
    Z=mask([x for x in points(B) if x%3==2])
    vals=[]
    for t in range(3,49,3):
        E,G=recalc(3,B,t,True)
        assert len(E)==186 and sum(not bool(x&Z) for x in E)==36 and Z.bit_count()==12
        a=2*sum(G.values());b=2*sum(w for x,w in G.items() if not x&Z)
        assert a>=332 and b<=98
        vals.append((int(a),int(b)))
    print('full',Z,vals)
    for n,t,claim in [(58,47,[12,25,46]),(53,7,[27,31]),(53,11,[23,26,27,30]),(53,13,[21,30,32])]:
        B=mask(i for i in range(n) if i%5!=4)
        E,H=recalc(5,B,t)
        _,Et,Ht=list(weighted(5,n,B,n))[t-1]
        assert (E,H)==(Et,Ht)
        I=[(x,int(6*w)) for x,w in (E|H).items()]
        print(n,t,'supports',len(E),Counter(str(w) for w in H.values()))
        def order(skip,rev):
            chosen=[];memo={}
            for i in range(6):
                delta=[(sum(w for x,w in I if ((x>>j)&1) and not (mask(chosen)&x)),j) for j in points(B) if j not in chosen+skip]
                c,j=max(delta,key=lambda z:(z[0],z[1] if rev else -z[1]))
                alts=[k for d,k in delta if d==c]
                chosen.append(j)
                memo[tuple(sorted(chosen))]=(c,alts,sum(w for x,w in I if not mask(chosen)&x))
            return memo
        U=order([],False)
        print('first',list(U.items())[:len(claim)+1])
        skips=[s for s in [[],*([j] for j in points(B))] if any(tuple(claim) in order(s,r) for r in (0,1))]
        print('one ban',skips)
        if n==58:
            assert U[51,][:2]==(93,[51]) and U[25,51]==(90,[25],489)
            assert list(U.values())[2][0]==78
            assert sum(w for x,w in I if not x&mask(claim))==403
if __name__=='__main__':main()
