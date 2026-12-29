from itertools import combinations,product
from rounding import valid
def reach(a):
    arcs={(i+1,i) for i in range(len(a)-1) if a[i+1]-a[i]==1}
    for i,j,k in combinations(range(len(a)),3):
        d=a[i]+a[k]-2*a[j]
        if d==1: arcs.update([(i,j),(k,j)])
        if d==-1: arcs.update([(j,i),(j,k)])
    r={len(a)-1}
    while True:
        s=r|{j for i,j in arcs if i in r}
        if r==s:return 0 in r
        r=s
count=0
for m in range(1,17):
    for mask in range(1<<(m-1)):
        a=(0,)+tuple(i+1 for i in range(m-1) if mask>>i&1)+(m,)
        if not valid(a,1):continue
        possible=any(valid(tuple(3*x-y for x,y in zip(a,(0,)+b+(1,))),3) for b in product((0,1),repeat=len(a)-2))
        assert possible!=reach(a)
        count+=1
print(count,'normalized free configurations through span 16')
