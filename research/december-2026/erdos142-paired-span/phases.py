from itertools import combinations, product
from rounding import valid

def rank(n):
    if n==0:return 0
    for t in range(n,0,-1):
        if any(valid(a,1) for a in combinations(range(n),t)):
            return t

def matching(edges):
    partners={}
    def visit(x,seen):
        for a,b in edges:
            if a!=x or b in seen:continue
            seen.add(b)
            if b not in partners or visit(partners[b],seen):
                partners[b]=x
                return True
        return False
    return sum(visit(x,set()) for x in set(a for a,b in edges))

def inspect(c):
    t=len(c)
    totals={}
    tested=0
    for p in range(3):
        rows=[]
        for tr in combinations(c,3):
            a,b,d=[(x+p)//3 for x in tr]
            if a+d!=2*b:continue
            totals[tr]=totals.get(tr,0)+1
            rows.append([(x,y) for x in tr for y in tr if (x+p)%3==0 and (y+p)%3==2])
        need=t-ranks[(c[-1]+p)//3+1]
        for graph in product(*rows):
            assert matching(graph)>=need
            tested+=1
    for tr in combinations(c,3):
        a,b,d=tr
        defect=abs(a+d-2*b)
        assert totals.get(tr,0)==(1 if defect==3 and len({x%3 for x in tr})==3 else int(defect==4 and (a-d)%3==0))
    return tested

ranks=[rank(n) for n in range(10)]
count=tests=0
for t in range(2,10):
    for tail in combinations(range(1,25-2*(t-1)),t-1):
        c=(0,)+tuple(x+2*i for i,x in enumerate(tail,1))
        if valid(c,3):
            count+=1
            tests+=inspect(c)
print(count,'configurations through span 24,',tests,'phase projections')
