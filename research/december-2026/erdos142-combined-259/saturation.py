from verify import *
from fractions import Fraction
def search(lists,used,d,rounds):
    if not lists:return tuple(rounds)
    selected=lists[0]
    if len(selected)<d:return
    if not d:
        return search(lists[1:],used,dem,rounds+[[]]) if len(lists)>1 else tuple(rounds)
    for i,w in enumerate(selected):
        if any(not set(w).isdisjoint(r) for r in rounds[-1]):continue
        edges=set(combinations(w,2))
        if not used.isdisjoint(edges):continue
        ans=search([selected[i+1:]]+lists[1:],used|edges,d-1,rounds[:-1]+[rounds[-1]+[w]])
        if ans:return ans
for name in ['triple.log','four.log']:
    cases,b=completed('sample/'+name)
    results=Counter()
    for k,n,q,mask,ni,nx,p in cases:
        A=[x for x in range(n) if mask>>x&1]
        F=families(A,n,k,q)[3:]
        lists=sorted([[w for t,w in sorted(i,key=lambda e:len(e[1]))] for i in F],key=len)
        for dem in [1,2]:
            ans=search(lists,set(),dem,[[]])
            if not ans:break
            assert len(ans)==3
            pairs=set()
            for r,G in zip(ans,lists):
                assert all(w in G for w in r)
                assert len(r)==dem and len(set().union(*r))==sum(map(len,r))
                for w in r:
                    e=set(combinations(w,2))
                    assert not pairs&e
                    pairs.update(e)
            results[dem]+=1
        if not ans and dem==1:
            print('unit failure',k,n,q,A,F)
    print(name,len(cases),min(b),max(b),results)
