from itertools import combinations,product

def free(A,k):
    return all(not all(x+i*(y-x) in A for i in range(2,k)) for x,y in combinations(sorted(A),2))
def rank(n,k):
    return max(r for r in range(n+1) if any(free(set(a),k) for a in combinations(range(n),r)))
for k,q in [(3,7),(4,11),(5,13)]:
    total=0
    lengths=[rank(n,k) for n in range(9)]
    for hseq in product(range(2),repeat=6):
        A={((i*((q+1)//2))%q)+q*b for i,b in enumerate(hseq)}
        if not free(A,k):continue
        groups={}
        for h in (q,3*q,5*q):
            U={2*x+b*h:x for x in A for b in (0,1)}
            for a,b in combinations(sorted(U),2):
                w=[a+i*(b-a) for i in range(k)]
                if not all(x in U for x in w):continue
                X=[U[x] for x in w]
                assert len(set(X))==k
                total+=1
                for i,j in combinations(range(k),2):
                    for c in (-1,1,-3):
                        G=groups.setdefault((i,j,c,X[i]),[])
                        G.append(X[i]+c*X[j])
        for G in groups.values():
            assert len(set(G))==len(G)
            for u in G:
                for step in range(1,8):
                    assert sum(u+i*step in G for i in range(8))<=lengths[8]
    print(k,q,total)
