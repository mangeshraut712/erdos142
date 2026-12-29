"""Check the paired cost polynomial and matching bound in ET's lift."""
from itertools import combinations,product
from collections import Counter
def free(A):
    return not any((u+v)%2==0 and (u+v)//2 in A for u,v in combinations(A,2))
def inspect(A,h):
    adj={v:set() for v in A}
    pins=set();even=[];odd=[]
    for x,z in combinations(sorted(A),2):
        for y in A:
            d=x+z-2*y
            i=int(d<0)
            if abs(d)==h:
                pins.add((y,1-i));adj[x].add(z);adj[z].add(x)
                odd.append((x,z,i))
            if abs(d)==2*h:even.append({(x,i),(z,i),(y,1-i)})
    if not odd or not even:return
    comp={}
    for v in sorted(A):
        if v in comp:continue
        stack=[v]
        while stack:
            x=stack.pop()
            if x in comp:continue
            comp[x]=v
            stack.extend(adj[x])
    residual=[e for e in even if not e&pins]
    W=Counter();constant=4*len(pins)
    sign=lambda x,i:1 if i==x%2 else -1
    for e in residual:
        req={(comp[x],sign(x,i)) for x,i in e}
        if len(req)>len(dict(req)):continue
        a=8//2**len(req)
        constant+=a
        for (u,i),(v,j) in combinations(req,2):W[tuple(sorted((u,v)))]+=a*i*j
    C=sorted(set(comp.values()))
    def match(U):
        if not U:return 0
        x,*rest=U
        return max([match(rest)]+[abs(W[x,y])+match([z for z in rest if z!=y]) for y in rest])
    gain=match(C)
    def evaluate(s):
        chosen={(x,i) for x in A for i in [0,1] if sign(x,i)==s[comp[x]]}
        assert not any({(x,i),(z,i)}<=chosen for x,z,i in odd)
        cost=len(chosen&pins)
        chosen-=pins
        pay=[e for e in residual if e<=chosen]
        Y={2*x+h for x in A}|{2*x+2*i*h for x,i in chosen-{min(e) for e in pay}}
        assert free(Y) and len(Y)>=2*len(A)-cost-len(pay)
        return cost+len(pay)
    best=constant
    for labels in product((-1,1),repeat=len(C)):
        s=dict(zip(C,labels))
        cost=4*(evaluate(s)+evaluate({x:-b for x,b in s.items()}))
        assert cost==constant+sum(w*s[x]*s[y] for (x,y),w in W.items())
        best=min(best,cost)
    assert best<=constant-gain
    return 1,2**len(C),int(gain>0),int((constant-gain)//8<constant//8)
for h in [5,7,9,11]:
    counts=[0]*4
    for A in combinations(range(2*h+3),5):
        if A[0] or not free(set(A)) or len({v%h for v in A})<5:continue
        row=inspect(set(A),h)
        if row:counts=[x+y for x,y in zip(counts,row)]
    print(h,*counts)
