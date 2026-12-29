"""Second reading of the packing certificates. No optimizer or LP library.
Use pairs of endpoints for edges, all sizes for price tests, integers
for the two bounds and the enclosure width. Fail on unused records."""
from pathlib import Path
from ast import literal_eval
from fractions import Fraction
import json
for k in range(3,8):
    table={}
    rows=Path('front3' if k==3 else f'long{k}').read_text().splitlines()
    for row in rows:
        K,n,m,g,B=map(int,row.split())
        assert k==K and len(table.setdefault(n,[]))==m
        table[n].append((g,B))
    targets=set()
    for n,A in table.items():
        for m,(g,B) in enumerate(A):
            if not g or m==n:continue
            left=max(Fraction(g-A[i][0],m-i) for i in range(m))
            right=min(Fraction(A[i][0]-g,i-m) for i in range(m+1,n+1))
            if left>=right:continue
            for v in (left,(left+right)/2,right):
                targets.add((n,m,B,v.numerator,v.denominator))
    required=equal=0
    lines=Path(f'pack{k}.jsonl').read_text().splitlines()
    a=k**k;b=(k-1)**k
    for line in lines:
        key,(d,X,Y)=json.loads(line)
        idx=literal_eval(key)
        targets.remove(idx)
        n,m,B,s,t=idx
        assert d>0 and len(Y)==n and min(X+Y)>=0 and b*max(X)<=(a-b)*d
        S=[i for i in range(n) if B>>i&1]
        E=[]
        for i in S:
            for j in S:
                if j<=i or (j-i)%(k-1):continue
                F=range(i,j+1,(j-i)//(k-1))
                if all(z in S for z in F):E.append(list(F))
        assert len(E)==len(X)==table[n][m][0]
        load=[0]*n;deg=[0]*n;uncovered=0
        for F,x in zip(E,X):
            for z in F:
                load[z]+=x
                deg[z]+=1
            uncovered+=max(0,d-sum(Y[z] for z in F))
        assert t*max(load)<=s*d
        scores=[i*s-t*g for i,(g,B0) in enumerate(table[n])]
        assert scores[m]==max(scores)
        scaledDrop=b*scores[m]-max(b*s*i-a*t*g for i,(g,B0) in enumerate(table[n]))
        assert b*t*sum(X)>=scaledDrop*d
        gap=s*b*sum(Y)+(a-b)*t*uncovered-b*t*sum(X)
        assert 0<=100000*gap<=t*b*d
        required+=scaledDrop*max(deg)>s*b*len(E)
        equal+=gap==0
    assert not targets
    print(k,len(lines),'certificates',required,'require nonuniform weights',equal,'exact optima')
