from itertools import combinations
from random import Random
from collections import Counter
rng=Random(142)
c=Counter()
for k in range(3,8):
    for rep in range(140):
        p=23
        A={i+p*rng.randrange(2) for i in range(p)}
        while True:
            w=next(([x+j*(y-x) for j in range(k)] for x,y in combinations(sorted(A),2)
                    if all(x+j*(y-x) in A for j in range(2,k))),None)
            if not w:break
            A.remove(rng.choice(w))
        heights=[p,3*p]
        if rep==0 and k==4:
            A={0,1,7,8}
            heights=[5,15]
        if rep==0 and k==3:
            A={i+14*3**i for i in range(7)}
            heights=sorted({abs(x+z-2*y) for x,z in combinations(A,2) for y in A if (x+z)%2 and (x+z-2*y)%7==0})
        W=[]
        for h in heights:
            used=set()
            T={2*x+i*h:x for x in A for i in (0,1)}
            for x,y in combinations(sorted(T),2):
                if (y-x)%2 and all(x+j*(y-x) in T for j in range(2,k)):
                    word=tuple(T[x+j*(y-x)] for j in range(k))
                    if used.isdisjoint(word):
                        W.append(word)
                        used.update(word)
        for d in [1,2]:
            V=set(A)
            while True:
                deg=Counter(x for w in W for x in (w if k>=4 else w[::2]))
                bad={x for x in V if deg[x]<d}
                if not bad:break
                V-=bad
                W=[w for w in W if bad.isdisjoint(w if k>=4 else w[::2])]
            if not V:continue
            if k==3:V.update(w[1] for w in W)
            adj={x:{} for x in V}
            for w in W:
                for x,y,z in zip(w,w[1:],w[2:]):
                    for a,b in [(x,z),(z,x)]:
                        assert adj[a].setdefault(b,y)==y
            assert all(len(N)>=d or (k==3 and not N) for N in adj.values())
            roots=set()
            paths=[]
            seen=set()
            for x in sorted(V):
                if x in seen:continue
                roots.add(x)
                todo=[x]
                seen.add(x)
                for a in todo:
                    for b,y in adj[a].items():
                        if b not in seen:
                            paths.append((a,b,y,a+b-2*y))
                            seen.add(b)
                            todo.append(b)
                if adj[x]:assert len(todo)>=2*d
            f={x:0 for x in V}
            for j in range(max(V).bit_length()):
                mod=2**(j+1)
                for x in roots:f[x]=x%mod
                for a,b,y,t in paths:f[b]=(2*f[y]+t-f[a])%mod
                assert all(f[x]==x%mod for x in V)
            c[k,d]+=1
            c['recovered']+=len(paths)
print(c)
