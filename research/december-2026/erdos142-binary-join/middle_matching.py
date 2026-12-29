from itertools import combinations
def triples(A):
    return [(x,y,2*y-x) for x in A for y in A if x<y and 2*y-x in A]
def cover(E):
    if not E:return 0
    return 1+min(cover([e for e in E if x not in e]) for x in E[0])
def match(E):
    if not E:return 0
    x,y=E[0]
    return max(match(E[1:]),1+match([(a,b) for a,b in E if a!=x and b!=y]))
count=0
for H in range(1,13):
 for mask in range(1<<H):
    Y={x for x in range(H) if mask>>x&1}
    if triples(Y):continue
    for d in ([1,2] if H%2 else [1]):
        X={d*x+i*H for x in Y for i in range(2)}
        M={d*x+H*(2*x<H) for x in Y}
        best=len(M)
        for r in range(1,len(M)+1):
            for S in combinations(M,r):
                if triples(S):continue
                F=(X-M)&{2*v-u for v in S for u in S}
                O=X-M-F
                E=[(x,y) for x,y in combinations(sorted(O),2) if any(x+y==2*v for v in S)]
                if d==2:assert not E
                else:assert all(2*x<H and 2*y>=3*H for x,y in E)
                best=min(best,len(M)-r+len(F)+match(E))
        assert best==cover(triples(X))
        count+=1
print(count,'exact costs verified')
