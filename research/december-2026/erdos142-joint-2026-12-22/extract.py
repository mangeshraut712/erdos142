"""Exhaust the three states per pair, and recover alternating simple odd cycles."""
from collections import deque,Counter
from itertools import combinations,product
from program import masks
counts=Counter()
def walk(A,s):
    D={s:None};q=deque([s])
    while q:
        v=q.popleft()
        for t in A[v]:
            if t in D:continue
            D[t]=v
            if t==s^1:
                path=[]
                while t!=None:
                    path.append(t);t=D[t]
                return path[::-1]
            q.append(t)
def extract(path,hard,soft):
    v=path
    assert v[0]^1==v[-1]
    assert len(set(v))==len(v)
    for i,x in enumerate(v[:-1]):
        j=next((j for j in range(i+1,len(v)) if v[j]==x^1),None)
        if j!=None:
            if i==0 or j-i<best:best=j-i;start=i
    v=v[start:start+best+1]
    assert best%2 and best>=3 and len(set(i//2 for i in v))==best
    marks=[]
    for i,j in zip(v,v[1:]):
        tag=1<<(i//2)|1<<(j//2)
        assert tag in hard
        assert (i^j)&1
        if i%2:
            assert tag in soft
            marks.append(tag)
    marks=marks[:best//2]
    assert sum(m.bit_count() for m in marks)==best-1
    assert sum(marks).bit_count()==best-1
    assert len(marks)*3>=best
    counts['cycles']+=1
    counts['shortened']+=int(len(path)>len(v))
    counts['length '+str(best)]+=1

def graphs(n):
    pairs=list(combinations(range(n),2))
    for codes in product(range(3),repeat=len(pairs)):
        hard=set();soft=set();A=[[] for i in range(2*n)]
        for (i,j),c in zip(pairs,codes):
            if not c:continue
            edge=1<<i|1<<j
            hard.add(edge)
            A[2*i].append(2*j+1);A[2*j].append(2*i+1)
            if c==2:
                soft.add(edge)
                A[2*i+1].append(2*j);A[2*j+1].append(2*i)
        ok=any(all(b&f for f in hard) and all(b&f!=f for f in soft) for b in masks((1<<n)-1))
        bad=False
        for i in range(n):
            a=walk(A,2*i);b=walk(A,2*i+1)
            if a and b:
                extract(a,hard,soft);extract(b,hard,soft)
                bad=True
        assert ok!=bad
        counts['graphs']+=1
        counts['contradictions']+=int(bad)
if __name__=='__main__':
    for n in range(2,6):graphs(n)
    print('partial soft labels and cycle extraction',dict(counts))

