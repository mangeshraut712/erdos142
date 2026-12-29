from itertools import combinations,product
def cover(E):
    V=set().union(*E)
    return next(k for k in range(len(V)+1) if any(all(set(S)&e for e in E) for S in combinations(V,k)))
pool=list(map(set,combinations(range(5),3)))
count=0
for bits in product((0,1),repeat=len(pool)):
    E=[e for e,b in zip(pool,bits) if b]
    picked=[]
    deg=[0]*5
    for e in E:
        if all(deg[i]<3 for i in e):
            picked.append(e)
            for i in e: deg[i]+=1
    assert len(picked)>=cover(E)
    count+=1
print(count,'local families checked')
q=11
for z in product(range(7),repeat=5):
    A=[r+q*t for r,t in zip((0,2,1,9,4),z)]
    if any(2*b-a in A for a in A for b in A if a!=b): continue
    defects={}
    for a,c in combinations(A,2):
        for b in A:
            h=abs(a+c-2*b)
            if h%q==0 and h%2: defects.setdefault(h,set()).add(tuple(sorted((a,b,c))))
    defects={h:E for h,E in defects.items() if len(E)==1 and set(A[:2])<=set(next(iter(E)))}
    if len(defects)==3:
        print('sharp pair',A[:2],'set',A,'heights',sorted(defects))
        break
else: raise AssertionError
