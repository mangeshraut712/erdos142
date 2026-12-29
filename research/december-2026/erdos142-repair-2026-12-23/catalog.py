from collections import Counter,defaultdict
from itertools import combinations
from functools import lru_cache
from pathlib import Path
import sys
rank={int(r[0]):int(r[1]) for line in Path('ranks2').read_text().splitlines() if (r:=line.split())}
def bits(w):
    while w:
        y=w&-w;yield y.bit_length()-1;w-=y
def count(b):
    return sum((b&(b>>i)&(b>>(i+i))).bit_count() for i in range(1,(1+b.bit_length())//2))
def orbit(b,n):return int(format(b,'0%db'%n)[::-1],2)
def records(end,stem='max'):
    totals={int(r[0]):int(r[2]) for line in Path(stem+'history').read_text().splitlines() if len(r:=line.split())==5 and r[0].isdigit()}
    assert end in totals
    tab=defaultdict(set)
    for line in open(stem+'data'):
        if int(line.split()[0])>end:break
        n,hi,lo=map(int,line.split())
        b=(hi<<64)+lo
        assert b&1 and b.bit_count()==rank[n] and b.bit_length()==n and not count(b)
        tab[n].add(b)
    for n in range(1,end+1):
        assert totals[n]==len(tab[n])
        family=set(b<<j for l in range(1,n+1) if rank[l]==rank[n] for b in tab[l] for j in range(n-l+1))
        assert family and all(orbit(b,n) in family for b in family)
        yield n,family
def mates(n,x,y):
    if 0<=2*x-y<n:yield 2*x-y
    if 0<=2*y-x<n:yield 2*y-x
    if (x+y)%2==0:yield (x+y)//2
def extend(n,b):
    w=[0]*n
    for i,j in combinations(bits(b),2):
        for z in mates(n,i,j):
            w[z]=-1 if w[z] else (1<<i)|(1<<j)
    assert all(bool(x)^bool((b>>i)&1) for i,x in enumerate(w))
    cand=[i for i,x in enumerate(w) if x>0]
    def grow(a,used,sites):
        yield a
        for t,i in enumerate(sites):
            if used&w[i]:continue
            c=a|(1<<i)
            keep=[j for j in sites[t+1:] if not any((c>>z)&1 for z in mates(n,i,j))]
            yield from grow(c,used|w[i],keep)
    yield from grow(b,0,cand)
def analyze(end,write):
    for n,F in records(end):
        allb=Counter(q for b in F for q in extend(n,b))
        dist=Counter()
        for q,c in allb.items():
            s=q.bit_count()-rank[n]
            assert c==3**s and count(q)==s
            dist[s]+=1
            if write:print(n,s,q,file=write)
        best=max(dist)
        print(n,rank[n],len(F),len(allb),best,dist[best],min(x for x in allb if x.bit_count()==rank[n]+best),flush=True)
if __name__=='__main__':
    with open(sys.argv[2],'w') as f:analyze(int(sys.argv[1]),f)

