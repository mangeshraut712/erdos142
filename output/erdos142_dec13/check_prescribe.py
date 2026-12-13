"""Exact tests for Prescribing nonzero errors. No data are extrapolated."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product, permutations
from math import comb, gcd
from pathlib import Path

if not __debug__:
    raise RuntimeError("Assertions are required")

A63=(0,1,4,6,10,15,17,18,23,25,37,38,41,43,47,52,54,55,60,62)
U=(2,8,9,12,13)
V=(1,9,11,14,15,18)

def delta(a,b,c):
    return a+c-2*b

def free(S,n=None):
    return all((delta(x,y,z)%n if n else delta(x,y,z))!=0
               for x,y,z in product(S,repeat=3) if x!=y or y!=z)

def masks():
    assert free(U+(0,),19) and free(V,19)
    checks=[]
    for D,E in ((U,V),(V,U)):
        pairs=list(permutations(D,2))
        for a,b,c in ((1,1,2),(-1,2,1)):
            db=Counter((a*i+b*j+c*k)%19 for i,j in pairs for k in E)
            checks.append(min(db[s] for s in range(19)))
    db=Counter(delta(*tr)%19 for tr in permutations(V,3))
    assert not db[0]
    checks.append(min(db[s] for s in range(1,19)))
    assert checks==[4,4,4,4,4]
    # All signs, macro choices, interval remainders and target residues.
    count=0
    for r in range(57):
        N=57*3000+r
        amap=lambda side,u: u if side==0 else N-1-u
        for sx,sy,sz in ((1,0,0),(0,1,1),(1,0,1),(0,1,0),(1,1,1)):
            T=set()
            for x,y,z in product(*[(U,V)[i] for i in (sx,sy,sz)]):
                labels={(sx,x),(sy,y),(sz,z)}
                if len(labels)==3:
                    T.add(delta(amap(sx,x),amap(sy,y),amap(sz,z))%19)
            assert T==set(range(int(sx==sy==sz),19))
            count+=len(T)
    return checks,count

def open_ranges(rows,coeff,target,table=None):
    eps=F(1,100000)
    L,H=target
    out=[]
    for row in rows:
        assert all(x in {F(1,3**j) for j in range(7)} for x in row)
        low=sum(c*x*(F(2,3) if c>0 else 1) for c,x in zip(coeff,row))
        high=sum(c*x*(F(2,3) if c<0 else 1) for c,x in zip(coeff,row))
        if table:
            assert table[len(out)]==(low,high)
        out.append((low+4*eps,high-4*eps))
    reached=L
    for a,b in sorted(out):
        assert a < reached
        reached=max(b,reached)
    assert reached>H
    return len(out)

def ranges():
    count=open_ranges([(1,1,1)],(1,1,-2),(-F(1,50),F(1,50)))
    count+=open_ranges([(F(1,9),1,1),(1,1,1),(1,1,F(1,729))],(1,2,-1),
                       (F(45,100),F(2995,1000)),
                       [(F(11,27),F(13,9)),(F(1),F(7,3)),(2-F(1,729),3-F(2,2187))])
    t=F(1,3)
    count+=open_ranges([(1,t,t*t),(1,t,t),(1,1,t),(1,t,1),(1,1,1)],(1,1,2),
                       (F(6,5),F(18,5)),
                       [(2*b/3,b) for b in map(F,("14/9","2","8/3","10/3","4"))])
    # Sufficient n. Bound residue contributions independently of target.
    # The bounds improve in n, so we test the lower endpoint explicitly.
    n=10000
    assert F(1,100)+F(2,n)<F(1,50)
    for R in range(57):
        assert F(3)-F(5,2)+F(R-1-54,19*n)>F(45,100)
        assert F(3)-F(1,100)+F(R-1+18,19*n)<F(2995,1000)
        assert F(6)-F(5,2)+F(2*R-2,19*n)<F(18,5)
    assert (F(1,12)+11*F(1,4))/57>F(1,21)
    assert F(1,3*729)>F(1,3000)
    assert F(3456*3,10500)<1
    assert F(16,192)==F(1,12)
    assert F(1,90)>F(1,100) and F(1,180)>F(1,192)
    assert F(18,5)==3*F(6,5)
    return count

def cyclic():
    assert free([0,1,3,4])
    assert set(delta(*w) for w in product((0,1),repeat=3))==set(range(-2,3))
    checked=0
    for p in (3,5,7,9,11,13,15):
        best=[]
        for m in range(p+1):
            stage=[c for c in combinations(range(p),m) if free(c,p)]
            if not stage:
                break
            best=stage
        for F0 in best:
            for s in range(1,p):
                todo=set(F0)
                cert=[]
                while todo:
                    copies=[((x+e*s)%p,x) for x in sorted(todo) for e in (0,1)]
                    dep=defaultdict(list)
                    for target,x in copies:
                        dep[target].append(x)
                    collisions=[v for v in dep.values() if len(v)>1]
                    if collisions:
                        x,y=collisions[0]
                        tri=(x,y,y)
                    else:
                        hit=next(((i,j,(2*j-i)%p) for i in dep for j in dep if i!=j and (2*j-i)%p in dep),None)
                        if not hit:
                            assert 2*len(todo)<=len(F0)
                            break
                        tri=tuple(dep[i][0] for i in hit)
                    assert len(set(tri))>=2 and set(tri)<=todo
                    lam=next(z for z in (-2,-1,1,2) if (delta(*tri)-s*z)%p==0)
                    tr=tuple((x*pow(lam,-1,p))%p for x in tri)
                    assert delta(*tr)%p==s
                    for q in (s,s-p):
                        assert any(delta(*(x+p*b for x,b in zip(tr,B)))==q for B in product((0,1),repeat=3))
                    num=sum(all(col[x]!=i for i,x in enumerate(tri))
                            for C in product(range(3),repeat=len(set(tri)))
                            for col in [dict(zip(set(tri),C))])
                    assert num*9>=2*3**len(set(tri))
                    todo-=set(tri)
                    cert.append(tri)
                assert len(cert)*6>=len(F0)
                checked+=1
    return checked

def probability():
    pairs=affine=bonf=0
    for r in range(22):
        for k in range(1,16,2):
            val=sum((-1)**i*comb(r,i) for i in range(k+1))
            assert val==(1 if not r else -comb(r-1,k))
            bonf+=1
    for Q in (15,21,25,35,37,45,49,55,65,77,83):
        units=[x for x in range(Q) if gcd(x,Q)==1]
        d=Q//2
        A={a+3*b+9*c for a,b,c in product([0,1],repeat=3) if a+3*b+9*c<d}
        assert free(A,Q)
        joint=Counter()
        single=Counter()
        for a in units:
            for b in range(Q):
                V={(a*x+b)%Q for x in A}
                W=V&set(range(d))
                if not (a+b)%17: assert free(W)
                single.update(W)
                joint.update(permutations(W,2))
                affine+=1
        for i in range(d):
            assert single[i]==len(units)*len(A)
            for j in range(d):
                if gcd(i-j,Q)==1:
                    assert joint[i,j]<=len(A)**2
                    pairs+=1
    # Independent pair laws, using an explicit product of two small sample spaces.
    vs=[]
    for Q in (9,15):
        F0=(0,1,3)
        assert free(F0,Q)
        vs.append([set(range(Q//2))&{(a*x+b)%Q for x in F0} for a in range(Q)
                   if gcd(a,Q)==1 for b in range(Q)])
    for u,v in product((-2,-1,1,2),repeat=2):
        d0=Counter(u*x+v*y for x,y in product(range(4),range(7)))
        moments=Counter()
        for X,Y in product(*vs):
            moments.update(u*x+v*y for x,y in product(X,Y))
        for h,c in d0.items():
            assert moments[h]*9*15 == len(vs[0])*len(vs[1])*c*9
    return affine,pairs,bonf

def parity_upper():
    counts=[]
    for parity in [0,1]:
        # Enumeration within the larger parity uses direct tests for a new largest site.
        big=range(parity,63,2)
        small=set(range(1-parity,63,2))
        count=leaves=possibles=0
        def can(C,need):
            nonlocal leaves
            leaves+=1
            if len(C)<need: return False
            for x in sorted(C):
                for y in sorted(C):
                    if x<y and ((x+y)%2==0 and (x+y)//2 in C|B):
                        bad=[x,y]
                        if (x+y)//2 in C: bad.append((x+y)//2)
                        return any(can(C-{v},need) for v in bad)
            return True
        B=set()
        def gen(i):
            nonlocal count,possibles
            if len(B)>=11:
                count+=1
                C=small-{(u+v)//2 for u in B for v in B if u<v}
                if len(C)+len(B)>=21:
                    possibles+=1
                    assert not can(C,21-len(B))
            for j in range(i,len(big)):
                if len(B)+len(big)-j<11: break
                y=big[j]
                if all(2*x-y not in B for x in B):
                    B.add(y)
                    gen(j+1)
                    B.remove(y)
        gen(0)
        counts.append((count,possibles,leaves))
    return counts

def witness():
    assert len(set(A63))==20 and min(A63)==0 and max(A63)==62
    assert free(A63)
    assert free(A63[:10],37) and set(A63)==set(A63[:10])|{x+37 for x in A63[:10]}
    one=[set(edge) for edge in combinations(A63,3) if 1 in {sum(edge)-3*v for v in edge}]
    assert len(one)==23 and comb(23,6)==100947
    assert all(len(set.union(*choices))<18 for choices in combinations(one,6))
    assert comb(76,5)==18474840 and comb(75,4)==1215450
    source=Path(__file__).with_name("lists.cpp").read_text()
    assert "{"+",".join(map(str,A63))+"}" in source
    tex=Path(__file__).with_name("prescribe.tex").read_text()
    for term in (r'(U,V)&4&4&',r'(V,U)&4&4&4',r'U&=\{2,8,9,12,13\}',
                 r'V&=\{1,9,11,14,15,18\}',r'|A|\ge r(N)/21',r'|A|/3456', r'18\,474\,840', r'1\,215\,450',r'100\,947',r'C=\{0,1,4,6,10,15,17,18,23,25\}'):
        assert term in tex
    return parity_upper()

if __name__=="__main__":
    print("Residue minima and targets",masks())
    print("Open ranges with margin",ranges())
    print("Cyclic extremizer and shift pairs",cyclic())
    print("Rotations, unit pairs and alternating sums",probability())
    print("Parity bounds, larger sets, candidate complements, recursion nodes",witness())
