"""Paired paths for FH."""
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
    terminals={v for e in O for v in e}
    best=max(len(B&terminals) for B in bills)
    for B in bills:
        C=B-terminals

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

                extra=[[(y,v,0) for v in (x,z) if y in B or v in B] for x,y,z in H if B.intersection((x,y,z))]
                for selected in product(*extra):
                    all_links=[(a,b,(a,b)) for a,b,i in graph if i==0]
                    all_links += [(a,b,e) for (a,b,i),e in zip(selected,[e for e in H if B.intersection(e)])]
                    all_links += [(v,(v[0],1-v[1]),(v,(v[0],1-v[1]))) for v in B if (v[0],1-v[1]) in W]

                    touched={lab[v][0] for v in W if v in terminals or any(v in e and B.intersection(e) for a,b,e in all_links)}
                    for flips in product((0,1),repeat=len(touched)):
                        f=dict(zip(sorted(touched),flips))
                        for bit in (0,1):
                            sites={v for v in W if lab[v][1]^f.get(lab[v][0],0)==bit}
                            J=set(C)
                            for u in sorted(B-C):
                                partners={v for e in O if u in e for v in e if v!=u}
                                if partners.isdisjoint(J) and partners&W<=sites:J.add(u)
                            if len(set(sum(O,())))==2*len(O):
                                assert len(J)==len(C)+sum(bool(B.intersection(e)) and (set(e)<=B or bool(sites.intersection(e))) for e in O)
                            equality=[(a,b) for a,b,e in all_links if set(e)<=W|J]
                            counts["multi"]+=len(J)>1
                            for k in range(1,len(J)+1):
                                for sub in combinations(sorted(J),k):
                                    S=set(sub)
                                    ends={v for e in O if set(e)<=W|S for v in e if v in sites}
                                    for i in range(k+1):
                                        for Q in combinations(sorted(sites),i):
                                            if i==k and not (S<=C and len(B&terminals)==best and terminals.intersection(Q)):continue
                                            reached=S.copy()
                                            while True:
                                                nxt=reached|{w for e in equality if reached.intersection(e)
                                                    for w in e if w in sites and w not in Q}
                                                if nxt==reached:break
                                                reached=nxt
                                            assert reached&ends
                                            counts["separators"]+=1
                                            counts["tie"]+=i==k
                            counts["sides"]+=1

for h in (7,9,11):
    for tail in combinations(range(1,2*h+3),6):
        A=(0,)+tail
        if len({v%h for v in A})==7 and all((x+z)%2 or (x+z)//2 not in A for x,z in combinations(A,2)):
            check(A,h)
print(dict(counts))
base=(2,9,10,12,13,23,26)
check(tuple(sorted(3*x+i for i in (0,1) for x in base)),27)
print("including doubled source",dict(counts))
