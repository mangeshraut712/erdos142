"""Check multiplicities across both defect types and the finite path bound."""
from itertools import combinations,product
from collections import Counter,defaultdict
from functools import lru_cache
@lru_cache(None)
def tau(rows):
    if not rows:return 0
    return 1+min(tau(tuple(e for e in rows if u not in e)) for u in rows[0])
stats=Counter()
def check(A,q):
    used=defaultdict(set)
    for h in (q,3*q,5*q):
        pins=set();odd=[];even=[]
        for x,z in combinations(A,2):
            for y in A:
                d=x+z-2*y
                if abs(d) not in (h,2*h):continue
                key=(h,abs(d)//h,x,y,z)
                for p in combinations(sorted((x,y,z)),2):used[p].add(key)
                i=int(d<0)
                if abs(d)==h:
                    pins.add((y,1-i));odd.append(((x,i),(z,i)))
                else:even.append(((x,i),(y,1-i),(z,i)))
        O=[e for e in odd if pins.isdisjoint(e)]
        H=[e for e in even if pins.isdisjoint(e)]
        if not O or not H:continue
        D=min(tau(tuple(e for e in O+H if len({t[v]^b for v,b in e})==1))
              for t in (dict(zip(A,(0,)+seq)) for seq in product((0,1),repeat=len(A)-1)))
        stats['positive']+=D>0
        terminals={v for e in O for v,b in e}
        for choices in product((0,2),repeat=len(H)):
            adj=defaultdict(list)
            for j,(row,i) in enumerate(zip(H,choices)):
                a,b=row[1][0],row[i][0]
                adj[a].append((b,j));adj[b].append((a,j))
            dist={}
            for start in terminals:
                def walk(path,marked):
                    v=path[-1]
                    if v in terminals and (v-start)%2:
                        for j in marked:dist[j]=min(dist.get(j,100),len(path)-1)
                    for w,j in adj[v]:
                        if w not in path:walk(path+[w],marked+[j] if (v-w)%2 else marked)
                walk([start],[])
            for r in (1,3,10,30):
                taken=set()
                for j in dist:
                    support={v for v,b in H[j]}
                    if dist[j]<=r and support.isdisjoint(taken):taken.update(support)
                assert r*D<=2*r*len(taken)+2*len(A)
                stats["bounds"]+=1
    for rows in used.values():
        assert len(rows)<=3
        stats["pairs"]+=1
        stats["both"]+=len({r[1] for r in rows})==2
        stats["three"]+=len(rows)==3
for q in (7,9,11):
    for tail in combinations(range(1,2*q+3),6):
        A=(0,)+tail
        if len({v%q for v in A})==7 and all((x+z)%2 or (x+z)//2 not in A for x,z in combinations(A,2)):check(A,q)
print(dict(stats))
