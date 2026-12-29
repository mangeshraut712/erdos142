"""Restoring individual payments for FG."""
from functools import lru_cache
@lru_cache(None)
def cover(rows):
    if not rows:return frozenset()
    return min((cover(tuple(e for e in rows if u not in e))|{u} for u in rows[0]),key=len)
from itertools import combinations, product
from collections import Counter
counts=Counter()
def check(A,h):
    P=set()
    O=[]
    H=[]
    for x,z in combinations(A,2):
        for y in A:
            d=x+z-2*y
            i=int(d<0)
            if abs(d)==h:
                P.add((y,1-i))
                O.append(((x,i),(z,i)))
            if abs(d)==2*h:
                H.append(((x,i),(y,1-i),(z,i)))
    O=[e for e in O if not P.intersection(e)]
    H=[e for e in H if not P.intersection(e)]
    if not H or not O:return
    counts['sources']+=1
    optimum=min(len(cover(tuple(e for e in O+H if len({t[v]^i for v,i in e})==1)))
                for t in (dict(zip(A,seq)) for seq in product((0,1),repeat=len(A))))


    if not optimum:return
    counts["positive"]+=1
    nodes={(v,i) for v in A for i in (0,1)}-P
    bills=set()
    for t in (dict(zip(A,seq)) for seq in product((0,1),repeat=len(A))):
        active=tuple(e for e in O+H if len({t[v]^i for v,i in e})==1)
        if len(cover(active))!=optimum:continue
        for choices in product(*active):
            B=frozenset(choices)
            if len(B)!=optimum:continue
            bills.add(B)
    for B in bills:
        W=nodes-B
        pairs=[(a,b,1) for a,b in O if a in W and b in W]
        pairs+=[((v,0),(v,1),0) for v in A if (v,0) in W and (v,1) in W]
        opts=[[(y,x,0),(y,z,0)] for x,y,z in H if {x,y,z}<=W]
        for links in product(*opts):
            lab={}
            graph=pairs+list(links)
            for u in sorted(W):
                if u in lab:continue
                lab[u]=(u,0)
                queue=[u]
                for v in queue:
                    for a,b,i in graph:
                        if v not in (a,b):continue
                        w=b if v==a else a
                        val=(u,lab[v][1]^i)
                        if w not in lab:lab[w]=val;queue.append(w)
                        if lab[w]!=val:break
                    else:continue
                    break
                else:continue
                break
            else:
                for removed in W:
                    left=W-{removed}
                    adj={v:[] for v in left}
                    for a,b,i in graph:
                        if a in left and b in left:
                            adj[a].append(b);adj[b].append(a)
                    root={}
                    for v in sorted(left):
                        if v in root:continue
                        root[v]=v
                        q=[v]
                        for a in q:
                            for w in adj[a]:
                                if w not in root:root[w]=v;q.append(w)
                    for index in (0,1):
                        for parity in (0,1):
                            total=0
                            for u in B:
                                if u[1]!=index or u[0]%2!=parity:continue
                                req=[(v,0) for v in left if v[0]==u[0]]
                                req += [(v,1) for e in O if u in e for v in e if v in left]
                                req += [(v,0) for e in H if u in e for v in e if v in left and v[1]!=index]
                                vals={}
                                for v,i in req:
                                    c=root[v];j=i^lab[v][1]
                                    if c in vals and vals[c]!=j:break
                                    vals[c]=j
                                else:total+=2**(-max(0,len(vals)-1))
                            assert total<=1
                            counts["exchange_tests"]+=1
                            counts["tight"]+=total==1
                for u in B:
                    private=[e for e in H if B.intersection(e)=={u}]
                    same=Counter()
                    opp=Counter()
                    requests=[]
                    twin=(u[0],1-u[1])
                    if twin in W:requests.append((twin,0))
                    for e in O:
                        if B.intersection(e)=={u}:requests.append((next(v for v in e if v!=u),1))
                    options=[]
                    for x,y,z in private:
                        for v in (x,y,z):
                            if v!=u:(same if v[1]==u[1] else opp).update([v])
                        options.append([x,z] if y==u else [y])
                    assert max(same.values(),default=0)<=1 and max(opp.values(),default=0)<=2
                    for selected in product(*options):
                        vals={}
                        for v,i in requests+[(v,0) for v in selected]:
                            c,b=lab[v]
                            if c in vals and vals[c]!=b^i:break
                            vals[c]=b^i
                        else:raise AssertionError("restoration succeeded")
                        counts["request_tests"]+=1
                    relevant={v for v,i in requests}|set(same)|set(opp)
                    roots=sorted({lab[v][0] for v in relevant})
                    for bits in product((0,1),repeat=len(roots)):
                        f=dict(zip(roots,bits))
                        t={v:f[lab[v][0]]^lab[v][1] for v in relevant}
                        if any(t[v]!=i for v,i in requests):continue
                        t[u]=0
                        assert any(t[x]==t[z]!=t[y] for x,y,z in private)
                    counts["restorations"]+=1
                    counts["with_private"]+=bool(private)
                    counts["two_roles"]+=max(opp.values(),default=0)==2
for h in (7,9,11):
    for tail in combinations(range(1,2*h+3),6):
        A=(0,)+tail
        if len({v%h for v in A})==7 and all((x+z)%2 or (x+z)//2 not in A for x,z in combinations(A,2)):
            check(A,h)
print(dict(counts))
