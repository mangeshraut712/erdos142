from itertools import combinations
for m in range(1,33):
    for p in range(1,13):
        M=m*p
        used=set()
        for a in list(range(1,2*m,2))*p:
            for u in range(2*m+2,2*m+10*M+1,2):
                D={2*u,u-a,u+a}
                if not D&used:break
            assert len(D)==3 and min(D)>0 and not D&used
            used.update(D)
        assert len(used)==3*M
print('384 arrays checked')
count=0
for q in (5,7,11,13):
    for mask in range(1<<q):
        V=[i+q*((mask>>i)&1) for i in range(q)]
        freq={}
        for x,y in combinations(V,2):
            for z in V:
                if z in (x,y):continue
                for a,b,c in [(x,y,z),(x,z,y),(z,x,y)]:
                    d=abs(a+c-2*b)
                    if d and d%q==0:freq.setdefault((x,y),set()).add(d)
        assert all(len(s)<=3 for s in freq.values())
        count+=1
print(count,'injective sets checked')
