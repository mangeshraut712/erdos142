from itertools import combinations,product
def flow(rows,s):
    used={}
    def aug(node,seen):
        if node in seen:return False
        seen.add(node)
        for h,x,p in rows:
            if (h,x)!=node:continue
            if p not in used or aug(used[p],seen):
                used[p]=node
                return True
        return False
    # Enumerate subsets of local vertices meeting height caps.
    best=0
    nodes=sorted(set((h,x) for h,x,p in rows))
    for r in range(1,len(nodes)+1):
        for subset in combinations(nodes,r):
            if any(sum(h==i for h,x in subset)>s for i in (0,1)):continue
            used.clear()
            if all(aug(node,set()) for node in subset):best=r
    return best
def direct(rows,s):
    options=[{('h',h)}|{('x',h,x) for x in F}|{('p',p) for p in combinations(F,2)} for h,F in rows]
    return min(sum(s if a[0]=='h' else 1 for a in set(z)) for z in product(*options))
cases=changes=0
pool=list(product(range(2),combinations(range(4),3)))
for rows in combinations(pool,3):
    for s in (1,2):
        choices=[[(h,x,p) for p in combinations(F,2) for x in p] for h,F in rows]
        vals={flow(z,s) for z in product(*choices)}
        assert min(vals)==direct(rows,s)
        cases+=1
        changes+=len(vals)>1
print(cases,'systems;',changes,'with projection dependence')
