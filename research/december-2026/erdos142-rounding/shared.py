"""Exact phase counts and physical copy checks for shared slots."""
from itertools import product
from math import gcd
for h in (3,5,7,9,15,21,35,45,77):
    dist=lambda a:min(a%h,(-a)%h)
    masks=[]
    for a in range(h):
        mask=0
        for r in range(h):
            y=(r+a)%h
            z=(r+2*a)%h
            q=(r+z-2*y)//h
            assert (q==0)==((r+2*a)%(2*h)<h)
            mask|=(q==0)<<r
            for sign in (-1,1):
                copies=[(i,j,k) for i,j,k in product(range(2),repeat=3) if i+k-2*j==-2*sign-q]
                assert bool(copies)==(q!=sign)
                if q==0:assert copies==[(int(sign<0),int(sign>0),int(sign<0))]
        masks.append(mask)
    for a,b in product(range(h),repeat=2):
        assert (masks[a]&masks[b]).bit_count()==h-dist(a)-dist(b)-dist(a-b)
    units=[u for u in range(h) if gcd(u,h)==1]
    totals=[sum(dist((u-2)*x) for u in units) for x in range(h)]
    for x,y in product(range(h),repeat=2):
        assert sum((masks[(u-2)*x%h]&masks[(u-2)*y%h]).bit_count() for u in units)==h*len(units)-totals[x]-totals[y]-totals[(x-y)%h]
    print(h,h*h,h*h*h)
from itertools import combinations
def example():
    for n in range(7,19):
        for g in range(n,0,-1):
            maxima=[A for A in combinations(range(n),g) if not any(x+z==2*y for x,y,z in combinations(A,3))]
            if maxima:break
        for A in maxima:
            for h in range(5,n,2):
                B=[x for x in A if x+h<=n]
                if len({x%h for x in B})!=len(B):continue
                E=[(x,y,z,(x+z-2*y)//h) for x,z in combinations(B,2) for y in B if abs(x+z-2*y)==h]
                if len(E)<2 or len(set((y,s) for x,y,z,s in E))!=len(E):continue
                for e,f in combinations(E,2):
                    def slots(row):
                        x,y,z,s=row
                        return {(x,int(s<0)),(y,int(s>0)),(z,int(s<0))}
                    common=slots(e)&slots(f)
                    if not common or e[3]!=f[3]:continue
                    costs=[]
                    for u in range(h):
                        if gcd(u,h)!=1:continue
                        for c in range(h):
                            r={x:((u-2)*x+c)%h for x in B}
                            X={2*x+r[x]+i*h:(x,i) for x in B for i in range(2)}
                            active={row for row in E if (r[row[0]]+r[row[2]]-2*r[row[1]])!=h*row[3]}
                            pay={(y,int(s>0)) for x,y,z,s in active}
                            base=len(pay)
                            if all(row in active and r[row[0]]+r[row[2]]==2*r[row[1]] for row in (e,f)):
                                pay-={(y,int(s>0)) for x,y,z,s in (e,f)}
                                pay.add(min(common))
                            Y=[x for x in sorted(X) if X[x] not in pay]
                            assert len(X)==2*len(B) and max(X)<2*n
                            assert not any(x+z==2*y for x,y,z in combinations(Y,3))
                            costs.append((base,len(pay)))
                    if min(y for x,y in costs)<min(x for x,y in costs):
                        print(n,A,h,B,E,e,f,len(costs),min(x for x,y in costs),min(y for x,y in costs))
                        return
example()
