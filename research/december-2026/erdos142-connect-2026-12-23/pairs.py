"""Recover all strict non-free optimal cardinalities, including all tied masks."""
from spectrum import *
from math import isqrt
from itertools import combinations
T=data(3)
def bits(b):
    while b:
        a=b&-b
        yield a.bit_length()-1
        b-=a
def reverse(n,B):return int(format(B,f'0{n}b')[::-1],2)
def edges(n,B):
    for i in bits(B):
        for d in range(1,(n-i+1)//2):
            if (B>>(i+d)) & (B>>(i+2*d)) & 1:yield i,i+d,i+2*d
def samples(end=None):
    # Store all minima at their least containing span. Any minimum
    # that wins strictly still wins strictly at this shorter length,
    # since every shorter competitor is admissible at the longer length.
    tab=defaultdict(set)
    rows={int(r[0]):int(r[2]) for line in Path('history').read_text().splitlines() if (r:=line.split()) and r[0].isdigit() and len(r)==5}
    if not end:end=max(rows)
    assert all(n in rows for n in range(3,end+1)), 'incomplete length'
    count=Counter()
    for line in Path('spans').open():
        if int(line.split()[0])>end:break
        n,m,g,B=map(int,line.split());count[n]+=1
        assert B&1 and B.bit_length()==n and m==B.bit_count()
        assert len(list(edges(n,B)))==g==T[n][m][0] and B not in tab[n,m]
        tab[n,m].add(B)
    for n in range(3,end+1):
        assert count[n]==rows[n]
        L=T[n]
        for m,l,u in hull(L)[1:-1]:
            g=L[m][0]
            Z=sorted(B<<i for j in range(m,n+1) if T[j][m][0]==g for B in tab[j,m] for i in range(n-j+1))
            assert L[m][1] in Z and len(set(Z))==len(Z)
            assert set(Z)=={reverse(n,B) for B in Z}
            yield n,m,g,l,u,Z
def power(L,m,D,v):
    e=L[m][0]
    return all(g*(D*e*v.denominator)**D>=e*max(0,D*e*v.denominator+(i-m)*v.numerator)**D for i,(g,_) in enumerate(L))
def witness2(L,m):
    # Sufficient certified intervals via rational square-root enclosures.
    e=L[m][0]
    den=10**9
    v=max(Q(2*(e*den-isqrt(e*L[i][0]*den*den)),den*(m-i)) for i in range(m))
    u=min(Q(2*(isqrt(e*L[i][0]*den*den)-e*den),den*(i-m)) for i in range(m+1,len(L)))
    if v<=u:
        z=(u+v)/2
        assert power(L,m,2,z)
        return z
    return None
def graph(n,a,b):
    V=a^b
    z=list(bits(V));sg=[1 if (a>>i)&1 else -1 for i in z]
    ix={x:i for i,x in enumerate(z)}
    W=[[0]*len(z) for _ in z]
    for F in edges(n,a|b):
        R=[ix[i] for i in F if i in ix]
        for x,y in combinations(R,2):
            W[x][y]+=(4-len(R));W[y][x]=W[x][y]
    return z,sg,W
def matrix(s,W):
    A=[[s[i]*s[j]*x for j,x in enumerate(row)] for i,row in enumerate(W)]
    for i,row in enumerate(A):row[i]=-sum(row)
    return A
def quadratic(M,z):return sum(i*j*x for i,row in zip(z,M) for j,x in zip(z,row))
if __name__=='__main__':
 import sys
 vals=Counter()
 for n,m,e,l,u,Z in samples(int(sys.argv[1])):
    vals['cells']+=1;vals['masks']+=len(Z)
    vals['pairs']+=len(Z)*(len(Z)-1)//2
    if witness2(T[n],m):
        vals['contacts']+=len(Z);vals['cpairs']+=len(Z)*(len(Z)-1)//2
 print(vals)

