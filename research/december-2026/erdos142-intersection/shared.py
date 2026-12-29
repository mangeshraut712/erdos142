from itertools import combinations, product
def check(grid):
    sets=[frozenset(u) for n in range(1,len(grid)+1) for u in combinations(grid,n)]
    cross={s:[t for t in sets if all(h==k or x==y for h,x in s for k,y in t)] for s in sets}
    count=0
    for a in sets:
        for b in cross[a]:
            for c in set(cross[a])&set(cross[b]):
                assert any(len({z[i] for z in s|t})==1 for s,t in combinations((a,b,c),2) for i in (0,1))
                count+=1
    print(len(grid),count)
check(list(product(range(3),repeat=2)))
