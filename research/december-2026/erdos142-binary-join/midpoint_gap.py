from itertools import combinations
def check(n):
    triples=[(1<<i,1<<j,1<<(2*j-i)) for i,j in combinations(range(n),2) if 2*j-i<n]
    free={s for s in range(1<<n) if not any(s&a and s&b and s&c for a,b,c in triples)}
    rank=max(map(int.bit_count,free))
    total=exact=0
    for C in free:
        if not C: continue
        D=((1<<n)-1)^C
        while D:
            if D in free and C<D and C.bit_count()==D.bit_count():
                edges=[(a,b,c) for a,b,c in triples if (C|D)&(a|b|c)==(a|b|c)]
                if all(bool(a&C)==bool(c&C) for a,b,c in edges):
                    total+=1
                    t=C.bit_count()
                    sites=[1<<i for i in range(n) if (1<<i)&(C|D)]
                    centers={x:sum(x==b for a,b,c in edges) for x in sites}
                    E=sum(abs(sum(x in (a,c) for a,b,c in edges)-2) for x in sites)
                    unique=[(a,b,c) for a,b,c in edges if centers[b]==1]
                    pairs={(a,c) for a,b,c in edges}
                    keep=[]
                    for a,b,c in unique:
                        if all(not ({a,c}&{i,k}) or tuple(sorted((b,j))) in pairs for i,j,k in keep):
                            keep.append((a,b,c))
                    assert E<=4*len(edges)+8*t-8*len(keep)
                    if C.bit_count()==rank:
                        exact+=1
                        assert len(edges)>2*rank
            D=(D-1)&(((1<<n)-1)^C)
    return total,exact
print('eligible and exact pairs through 13:',tuple(map(sum,zip(*(check(n) for n in range(2,14))))))
