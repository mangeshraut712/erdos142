"""Verify the boundary-switch identity against actual target triples."""
from itertools import combinations,product
def check(A,h,p,t,a):
    B=[x for x in A if x%p==a]
    base={x:2*t*(x-a)%h for x in A}
    def cost(bits):
        r={x:base[x]+h*bits.get(x,0) for x in A}
        X={2*x+r[x]+i*h:(x,i) for x in A for i in (0,1)}
        assert len(X)==2*len(A)
        paid=set()
        seen=set()
        for l,m,u in combinations(sorted(X),3):
            if l+u!=2*m:continue
            (x,i),(y,j),(z,k)=X[l],X[m],X[u]
            D=x+z-2*y
            assert abs(D) in (h,2*h)
            if abs(D)==h:
                paid.add((min(x,z),y,max(x,z),j))
            else:
                assert {x,y,z}<=set(B)
                assert (i,j,k)==(bits[x],bits[y],bits[z])
                seen.add((min(x,z),y,max(x,z)))
        expected={(x,y,z) for x,z in combinations(B,2) for y in B
                  if abs(x+z-2*y)==2*h and bits[x]==bits[z]==1-bits[y]
                  and (x+z>2*y)==bool(bits[y])}
        assert seen==expected
        for y in B:
            outer=any(z==y and j==bits[y] for x,z,w,j in paid)
            assert outer==any(x+w-2*y==(2*bits[y]-1)*h for x,w in combinations(A,2))
        return len(paid),len(seen)
    low=cost(dict.fromkeys(B,0))[0]
    high=cost(dict.fromkeys(B,1))[0]
    total=hits=cuts=0
    for v in product((0,1),repeat=len(B)):
        s=dict(zip(B,v))
        c=sum(s[x]!=s[z] and abs(x+z-2*y)==h for x,z in combinations(B,2) for y in B)
        a0,b0=cost(s)
        a1,b1=cost({x:1-s[x] for x in B})
        assert a0+a1==low+high-c
        total+=1
        hits+=b0+b1
        cuts+=c
    return total,hits,cuts
for p,h in [(3,9),(3,27),(5,25),(9,27)]:
    counts=[0,0,0]
    for j in (1,p-1):
        for i in range(1,12):
            for mult in (1,2):
                A=sorted({0,p*i,2*p*i+mult*h,1,2*h+2,4,7})
                B=[]
                for x in A:
                    if all((x-z)%h for z in B) and not any(y+x==2*z for y,z in combinations(B,2)):B.append(x)
                for a in range(p):
                    counts=[x+y for x,y in zip(counts,check(B,h,p,j*h//p,a))]
    print(p,h,*counts)
