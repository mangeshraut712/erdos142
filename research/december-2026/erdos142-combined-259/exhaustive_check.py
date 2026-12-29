"""Secondary numerical cross-check of every completed result, excluding interrupted lengths."""
from verify import *
for file in ['triple.log','four.log']:
    tmp,rank=completed('sample/'+file)
    total=Counter()
    for n in sorted(rank):
        sample=[row for row in tmp if row[1]==n]
        if not sample:continue
        assert len(sample)==rank[n][1]==len({v[3] for v in sample})
        for k,l,q,mask,ni,nx,prices in sample:
            A=[x for x in range(n) if mask>>x&1]
            assert len(A)==rank[n][0]
            assert all(any(x+j*(y-x) not in A for j in range(2,k)) for x,y in combinations(A,2))
            F=families(A,n,k,q)
            assert (ni,nx)==tuple(map(len,F[:2]))
            for f,v in zip(F,prices):
                assert mip(f)==v,(file,n,mask,v)
                total["MILP"]+=1
                if len(f)<=20:
                    assert dp(f)==v
                    total["DP"]+=1
            total["sets"]+=1
        print(file,n,total['sets'],total['MILP'],total['DP'],flush=True)
