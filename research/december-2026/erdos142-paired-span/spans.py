"""Minimum span with gaps and absolute triple defects at least s."""
from functools import lru_cache

@lru_cache(None)
def minimum(t,s):
    if t==1:
        return (0,)
    tails=[0]+[minimum(i,s)[-1] for i in range(1,t)]
    def extend(a,opts,M):
        if len(a)==t:
            return a
        while opts:
            x=(opts&-opts).bit_length()-1
            if x+tails[t-len(a)]>M:
                break
            opts&=opts-1
            o=opts&(-1<<(x+s))
            for y in a:
                o&=~(((1<<(2*s-1))-1)<<(2*x-y-s+1))
            result=extend(a+(x,),o,M)
            if result:
                return result
    M=tails[-1]+s
    while True:
        result=extend((0,),(1<<(M+1))-(1<<s),M)
        if result:
            return result
        M+=1

if __name__=='__main__':
    from itertools import combinations
    for t in range(2,17):
        a=minimum(t,1)
        c=minimum(t,3)
        physical=sorted(x+i for x in c for i in (0,1))
        assert len(set(physical))==2*t
        assert all(x+z!=2*y for x,y,z in combinations(physical,3))
        print(t,a[-1],c[-1],c,flush=True)
