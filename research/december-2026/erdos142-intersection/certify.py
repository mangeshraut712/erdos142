"""All intersecting AP families with no two-site cover would appear here."""
from itertools import combinations
from math import gcd
def completions(x,y):
    a,b=x
    c,d=y
    assert (a+c)%2==(b+d)%2==0
    return [(2*a-c,2*b-d),(2*c-a,2*d-b),((a+c)//2,(b+d)//2)]
def search(F,U):
    pairs=[p for p in combinations(set().union(*F),2) if all(e.intersection(p) for e in F)]
    if not pairs:
        raise AssertionError(F)
    choices=min(([e for e in U if not e.intersection(p)] for p in pairs),key=len)
    for e in choices:
        U.remove(e)
        search(F+[e],[f for f in U if f&e])
def run():
    E=[(0,0),(0,8),(0,16)]
    u=(8,0)
    seeds=checks=0
    largest=0
    detmax=0
    primes=set()
    for i in E:
        for v in completions(i,u):
            for j in E:
                if j==i:continue
                for k in (u,v):
                    for w in completions(j,k):
                        seed=[E,[i,u,v],[j,k,w]]
                        C=set().union(*seed)
                        candidates=[(x,y,z) for x,y in combinations(sorted(C),2) for z in completions(x,y)]
                        forms=set().union(*candidates)
                        specials={(1,0)}
                        for (a,b),(c,d) in combinations(forms,2):
                            largest=max(largest,abs(a-c),abs(b-d))
                            if a!=c:
                                g=gcd(d-b,a-c)*(1 if a>c else -1)
                                specials.add(((d-b)//g,(a-c)//g))
                        for (r,s),(a,b) in combinations(specials,2):
                            D=abs(r*b-s*a)
                            detmax=max(detmax,D)
                            z=2
                            while z*z<=D:
                                while D%z==0:
                                    primes.add(z)
                                    D//=z
                                z+=1
                            if D>1:primes.add(D)
                        seeds+=1
                        for r,s in specials:
                            values={x:x[0]*r+x[1]*s if s else x for x in forms}
                            def edge(t):return frozenset(values[x] for x in t)
                            F=list(map(edge,seed))
                            if any(len(e)<3 for e in F) or len(F[0]&F[1])!=1 or values[i] in F[2]:continue
                            U=set(map(edge,candidates))-set(F)
                            U=[e for e in U if len(e)==3 and all(e&f for f in F)]
                            search(F,U)
                            checks+=1
    print(seeds,checks,largest,2*largest**2,detmax,sorted(primes))
if __name__=="__main__":run()
