from itertools import combinations
def greedy(rows):
    active=set(rows)
    chosen=[]
    paid=set()
    while active:
        x,y,z=min(active,key=lambda t:(t[1]-t[0],t[0]))
        assert sum(x in t and y in t for t in active)==1
        chosen.append({x,y,z})
        paid.update(((x,z),(y,z)))
        active={t for t in active if len({x,y,z}.intersection(t))<2}
    assert all(len(a&b)<=1 for a,b in combinations(chosen,2))
    assert all(any(p in paid for p in combinations(t,2)) for t in rows)
    assert len(paid)==2*len(chosen)
T=[e for e in combinations(range(8),3) if e[0]+e[2]==2*e[1]]
for n in range(len(T)+1):
    for rows in combinations(T,n):greedy(rows)
print(2**len(T),'subfamilies')
