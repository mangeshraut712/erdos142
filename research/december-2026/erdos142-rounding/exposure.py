"""Exhaustive tests of separate adaptive searches on one common marking."""
from itertools import product, combinations
def test(H):
    N=[{j for j,(u,B) in enumerate(H) if u!=h and len(A&B)>=2} for h,A in H]
    D=max(map(len,N))
    assert D
    counts=[0,0,0]
    for marks in product(range(2),repeat=len(H)):
        selected=[]
        for h in sorted(set(h for h,A in H)):
            pool={i for i,(u,A) in enumerate(H) if u==h}
            used=set()
            seen=set()
            trials=active=0
            while pool:
                i=min(pool)
                assert i not in seen
                pool.remove(i)
                seen.add(i)
                trials+=1
                if marks[i]:
                    active+=1
                    for j in sorted(N[i]):
                        if j in seen: assert not marks[j]
                        seen.add(j)
                        if marks[j]:
                            pool-=N[j]
                            counts[1]+=1
                            break
                    else:
                        selected.append(i)
                        used.update(H[i][1])
                        pool={j for j in pool if not (used&H[j][1])}
                        counts[2]+=1
                left={j for j,(u,A) in enumerate(H) if u==h and not used&A}
                assert len(left-pool)<=trials+D*active
            counts[0]+=trials
        for i,j in combinations(selected,2):
            h,A=H[i]
            u,B=H[j]
            assert len(A&B)<(1 if h==u else 2)
    print(len(H),D,2**len(H),*counts)
for k in [3,4,5]:
    test([(i%3,set(A)) for i,A in enumerate(combinations(range(k+2),k))][:12])
