from itertools import combinations
from collections import defaultdict
checks=labels=0
for n in range(3,12):
 for mask in range(1,1<<n):
    A={x for x in range(n) if mask>>x&1}
    if any(2*y-x in A for x,y in combinations(sorted(A),2)):continue
    for q in (3,5,7,9,11):
        loc=defaultdict(set)
        for h in range(q,2*n,2*q):
            V={2*x+i*h for x in A for i in (0,1)}
            for a,c in combinations(sorted(V),2):
                b=(a+c)//2
                if a+c!=2*b or b not in V:continue
                u=a%2
                x,z=sorted(((a-u*h)//2,(c-u*h)//2),key=lambda x:x%2)
                y=(b-(1-u)*h)//2
                d=x+z-2*y
                assert d==h*(1-2*u)
                for i,(label,site,phys) in enumerate(((x+z,y,b),(2*y-z,x,2*x+u*h),(2*y-x,z,2*z+u*h))):
                    key=i,label
                    loc[key].add((h,site))
                    signed=label-2*site if not i else site-label
                    assert phys==2*site+h*int((signed>0)==(i==0))
                checks+=1
        if len(A)==len({x%q for x in A}):
            assert all(len(s)==1 for s in loc.values())
            labels+=len(loc)
for k in range(3,501):
    a=k//4
    if k%4==3:
        sides=(2*a+1,a+1,a+1)
        assert (2*a+1)+6*(a+1)==2*k+1
    elif k%4==1:
        sides=(3*a,3*a,3*a,a+1)
        assert 9*a+7*(a+1)==4*k+3
    else:continue
    assert 2*max(sides)<=sum(sides)
print(checks,'physical triples;',labels,'separated labels; odd k through 499')
