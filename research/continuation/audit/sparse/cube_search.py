from itertools import combinations,product
from collections import Counter


def cube(n=3,one=True):
    lo=[sum(a*100**i for i,a in enumerate(row)) for row in product([0,1],repeat=n)]
    low=set(2*x for x in lo)
    pairs=[tuple([x+y,4*x-2*y,4*y-2*x]) for x,y in combinations(lo,2)]
    hi=set(v for edge in pairs for v in edge)
    assert not hi & low
    options=[set(e) for e in pairs]
    count=Counter()
    def solve(U,veto):
        count["calls"]+=1
        impossible=set()
        for edge in options:
            if edge&U:
                continue
            viable=edge-veto
            if not viable:
                return None
            if not impossible or len(viable)<len(impossible):
                impossible=viable
        if not impossible:
            return U
        for x in impossible:
            other=veto.copy()
            good=True
            for y in U:
                for z in (2*x-y,2*y-x,(x+y)//2 if (x+y)%2==0 else None):
                    if z in U or (one and z in low):
                        good=False
                        break
                    if z in hi:
                        other.add(z)
                if not good:
                    break
            if good:
                for y in low if one else ():
                    for z in (2*x-y,2*y-x,(x+y)//2 if (x+y)%2==0 else None):
                        if z in hi:
                            other.add(z)
                ans=solve(U|{x},other)
                if ans is not None:
                    return ans
        return None
    ans=solve(set(),set())
    print(n,one,count,ans,flush=True)

if __name__=="__main__":
    for n in [2,3,4]:
        cube(n,True)
