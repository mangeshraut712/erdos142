"""Compare the slot network, the bit minimum and direct complementary covers."""
from itertools import combinations,product
from collections import defaultdict
from functools import lru_cache
def free(A):
    return not any((u+v)%2==0 and (u+v)//2 in A for u,v in combinations(A,2))
@lru_cache(None)
def cover(H):
    if not H:return 0
    return 1+min(cover(tuple(e for e in H if v not in e)) for v in H[0])
def flow(groups,targets):
    adj=defaultdict(set);cap=defaultdict(int)
    def add(x,y,c):
        adj[x].add(y);adj[y].add(x);cap[x,y]+=c
    for u,W in groups.items():
        a,b=(u,0),(u,1)
        add(a,b,1)
        for x in W:add(x,a,999);add(b,x,999)
        if targets.get(u)==1:add('S',a,999)
        if targets.get(u)==0:add(b,'T',999)
    ans=0
    while True:
        parent={'S':None};q=['S']
        for x in q:
            for y in adj[x]:
                if y not in parent and cap[x,y]:
                    parent[y]=x;q.append(y)
        if 'T' not in parent:return ans
        ans+=1
        y='T'
        while y!='S':
            x=parent[y];cap[x,y]-=1;cap[y,x]+=1;y=x
def test(A,h):
    P=set();O=[];H=[]
    for x,z in combinations(A,2):
        for y in A:
            d=x+z-2*y;i=int(d<0)
            if abs(d)==h:
                P.add((y,1-i));O.append(((x,i),(z,i)))
            if abs(d)==2*h:H.append(((x,i),(y,1-i),(z,i)))
    O=[e for e in O if not P.intersection(e)]
    H=[e for e in H if not P.intersection(e)]
    if not O or not H or len(set(sum(O,())))!=2*len(O):return
    bits=[dict(zip(A,v)) for v in product((0,1),repeat=len(A))]
    def cost(s):
        return cover(tuple(e for e in O+H if len({s[x]^i for x,i in e})==1))
    opt=min(map(cost,bits));best=len(O)+len(H);count=shared=0
    for signs in product((0,1),repeat=len(O)):
        targets={u:b^j for e,b in zip(O,signs) for j,u in enumerate(e)}
        for links in product(((0,1),(1,0),(1,2),(2,1)),repeat=len(H)):
            groups={u:{u[0]} for u in targets}
            for e,(a,b) in zip(H,links):
                groups.setdefault(e[a],{e[a][0]}).add(e[b][0])
            f=flow(groups,targets)
            exact=min(sum(len({s[x] for x in W}|({targets[u]} if u in targets else set()))>1
                          for u,W in groups.items()) for s in bits)
            assert f==exact
            count+=1;shared+=any(len(groups[u])>1 for u in targets)
            best=min(best,f)
    assert best==opt
    return 1,count,shared,int(opt>0)
for h in [5,7,9,11]:
    total=[0]*4
    for A in combinations(range(2*h+3),5):
        if A[0] or len({x%h for x in A})<5 or not free(A):continue
        r=test(A,h)
        if r:total=[u+v for u,v in zip(total,r)]
    print(h,*total)
A=[2,9,10,12,13,23,26]
assert free(A) and len({v%9 for v in A})==7
print('seven',*test(A,9))
