"""Independent finite checks. Integer bitmasks identify actual interval sites."""
from program import *
from search import prog,inside
from anchors import candidates
from paths import separate,regions
from fractions import Fraction as Q
from collections import Counter
from pathlib import Path
from math import log,prod
import re

def sub(A):
    # Independent iterator, using a Cartesian product over coordinates.
    v=[1<<i for i in range(A.bit_length()) if A>>i&1]
    return [sum(x) for x in product(*[(0,j) for j in v])]
def from_pts(L):
    return sum(1<<i for i in L)
def allF(n,k):
    F=[from_pts(x) for x in combinations(range(n),k) if len({v-u for u,v in zip(x,x[1:])})==1]
    assert sorted(F)==sorted(prog(n,k))
    return F
def finite():
    txt=Path('src/Joint.antt').read_text()
    for n,K in ((9,10),(10,11),(17,16)):
        blk=txt.split('pub interval'+str(n)+' :')[1].split('\ninterval'+str(n)+' ')[0]
        rows=re.findall(r'u(\d+) \+ u(\d+) \+ u(\d+) ≤ 2 \+ p(\d+)',blk)
        F=allF(n,3)
        cols=[from_pts(tuple(map(int,r[:3]))) for r in rows]
        assert len(set(cols))==len(cols) and set(cols)<=set(F)
        assert [int(r[-1]) for r in rows]==list(range(len(cols)))
        assert '≤ '+str(K)+' + '+' + '.join('p'+str(i) for i in range(len(cols))) in blk
        w=[2*b.bit_count() for b in range(1<<n)]
        losses=[sum(f&b==f for f in F) for b in range(1<<n)]
        assert max(a-e for a,e in zip(w,losses))==K
        assert max(a if not e else 0 for a,e in zip(w,losses))==2*(K//2)
        assert max(a-sum(f&b==f for f in cols) for b,a in enumerate(w))==K
        print('interval, constraints, all progressions, masks, doubled score',n,len(cols),len(F),len(w),K)
    for n in range(11):
        for A in range(1<<n):
            assert sorted(masks(A))==sorted(sub(A))
    assert sorted(masks(13))==[0,1,4,5,8,9,12,13]
    print('subset iterator checked on all 2047 masks through ten sites')

checks=Counter()
def audit(B,G):
    assert all(1<=g.bit_count()<=2 and g&B==g for g in G)
    W,P,K,w=double(B,G)
    F=[g for g in G if g&K==g]
    paid_min=min(d.bit_count() for d in sub(B) if covers(d,G))
    assert paid_min==lattice(B,G)[0]
    # Independently test the ordinary fractional optimum by enumerating
    # all ternary vectors for the pair system, including forced sites.
    V=list(sites(B))
    if len(V)<=6:
        best=min(sum(y) for y in product((0,1,2),repeat=len(V)) if
             all(sum(y[V.index(i)] for i in sites(g))>=2 for g in G))
        assert best==W
        checks['full ternary']+=1
    assert 2*P.bit_count()+K.bit_count()==W
    assert 2*paid_min==2*lattice(K,F)[0]+2*P.bit_count()
    for d in sub(K):
        if covers(d,F):
            checks['covers']+=1
            assert 2*d.bit_count()-K.bit_count()==sum(w[g] for g in F if g&d==g)
            assert covers(d|P,G)
    z,Z,rows=separate(K,F,w)
    d=floyd(2*K.bit_count(),list(arcs(K,F,w,z)))
    assert consistent(d,1)
    assert all(0<=v<=1 for v in z.values())
    D=regions(K,F,w,z,Z)
    assert covers(D|P,G)
    assert W+2*Z<=2*paid_min<=2*(D|P).bit_count()<=W+24*log(1+2*K.bit_count())*Z+1e-9
    assert (Z==0)==(W==2*paid_min)
    checks['graphs']+=1
    checks['positive']+=int(Z>0)
    checks['constraints']+=rows
    checks['strict LP']+=int(W+2*Z<2*paid_min)
    checks['rounding excess']+=int((D|P).bit_count()>paid_min)
    checks['harmless odd']+=int(Z==0 and oc(K,F)>0)
    return W,Z,paid_min,D|P

def graphs():
    for n in range(2,6):
        E=[from_pts(e) for e in combinations(range(n),2)]
        for mask in range(1<<len(E)):
            audit((1<<n)-1,tuple(E[j] for j in sites(mask)))
    for n in range(1,5):
        E=[from_pts(e) for k in (1,2) for e in combinations(range(n),k)]
        for mask in range(1<<len(E)):
            if mask&((1<<n)-1):audit((1<<n)-1,tuple(E[j] for j in sites(mask)))
    print('all simple graphs n=2..5, plus forced-site systems n=1..4',dict(checks))

def example():
    B=from_pts((0,1,3,4,5,12,13,15,16));X=from_pts((10,11,14))
    A=from_pts((0,1,3));U=from_pts((4,13,15,16));P=from_pts((5,12))
    E=allF(17,3)
    assert len(inside(E,B))==2 and not inside(E,A|X)
    L=list(candidates(B,X,E))
    assert max(t[0] for t in L)==10
    q=next(t[4] for t in L if t[1:4]==(A,U,P))
    assert sorted(q)==sorted([from_pts(v) for v in [(4,16),(13,15),(13,16),(15,16)]])
    W,Z,c,D=audit(U,q)
    assert W==4 and Z==0 and c==2 and oc(U,q)==1
    keep=from_pts((0,1,3,4,10,11,13,14))
    assert not inside(E,keep) and not inside(E,X|A|(U&~D))
    assert set(pts for pts in sites(keep))==set(sites(X|A|(U&~from_pts((15,16)))))
    print('17-site extension, balanced anchors, selected clauses',sum(t[0]==10 for t in L),len(q))
    W,Z,c,D=audit(7,(3,5,6))
    assert (W,Z,c)==(3,Q(1,2),2)
    W,Z,c,D=audit(15,(3,5,6,9,10,12))
    assert (W,Z,c)==(4,Q(2,3),3)
    F=(3,5,6,9,10,12)
    for values,target in [((0,1,1,1,1,0),Q(2,3)),((2,0,0,0,0,2),Q(1,2))]:
        wt=dict(zip(F,values))
        z,Z,_=separate(15,F,wt)
        assert Z==target and consistent(floyd(8,list(arcs(15,F,wt,z))),1)
        assert min(sum(wt[g] for g in F if g&b==g) for b in sub(15) if covers(b,F))==2
        assert regions(15,F,wt,z,Z).bit_count()==3
    print('triangle and K4, excesses above half price 1/2 and 1, path costs 1/2 and (2/3 or 1/2)')


def actual():
    opts=Counter()
    cache={}
    for n in range(5,12):
        for k in (3,4,5):
            E=allF(n,k)
            # Recompute the complete family of maximizers independently.
            losses=[sum(e&b==e for e in E) for b in range(1<<n)]
            rank=max(b.bit_count() for b,c in enumerate(losses) if not c)
            for H in (2,3,4,6):
                scores=[H*b.bit_count()-c for b,c in enumerate(losses)]
                C=max(scores)
                for B,score in enumerate(scores):
                    if score!=C:continue
                    opts['maximizers']+=1
                    for X in sub(((1<<n)-1)^B):
                        if losses[X]:continue
                        opts['exterior']+=int(bool(X))
                        opts['families']+=1
                        L=list(candidates(B,X,E))
                        free={b for b in sub(B) if losses[b|X]==0}
                        assert {t[1] for t in L}==free
                        # Calculate blocked sites without using the residual edge construction.
                        for s,A,U,P,QF in L:
                            blocked=from_pts(x for x in sites(B&~A) if losses[A|X|1<<x])
                            assert P==blocked
                            assert U==B&~(A|P)
                        t=max(item[0] for item in L)
                        for s,A,U,P,QF in L:
                            if s!=t:continue
                            opts['optimal anchors']+=1
                            delta=2*C-H*(s+2*X.bit_count())
                            if X==0:assert delta>=0
                            opts['negative']+=int(delta<0)
                            # Limit exhaustive graph selectors to short lists.
                            if U.bit_count()>7 or prod(max(1,g.bit_count()*(g.bit_count()-1)//2) for g in QF)>160:
                                opts['long']+=1
                                continue
                            opts['selector cases']+=1
                            best=0
                            for G in choose(QF):
                                if (U,G) not in cache:cache[U,G]=audit(U,G)
                                W,Z,cost,D=cache[U,G]
                                assert W==U.bit_count()
                                assert losses[X|A|(U&~D)]==0
                                assert 2*(C-H*rank)<=delta+24*H*log(1+2*U.bit_count())*Z+1e-8
                                best=max(best,U.bit_count()-cost)
                                opts['balanced graphs']+=1
                            assert best==max(b.bit_count()-A.bit_count() for b in free if b&A==A)
    print('interval portfolio',dict(opts))
    print('distinct additional audit cache',len(cache))


def cubes():
    cases=vertices=edges=0
    for t,H in [(2,4),(4,16),(4,24),(4,36)]:
        d=2*t
        u=1<<d
        labels=[x for x in range(u) if x.bit_count()==t and x&1]
        a,b=next((i,j) for i in labels for j in labels if i<j and (i^j).bit_count()==t)
        c=a^b
        masks=[a,b]+[i for i in labels if i not in [a,b]][:H-3]+[c]
        assert len(set(masks))==H
        U=[sum(2*5**j for j in sites(x)) for x in range(u)]
        E={(U[i],(U[i]+U[i^s])//2,U[i^s]) for s in masks for i in range(u) if i<(i^s)}
        P={y for x,y,z in E}|set(U)
        assert len(P)==u+H*u//(1<<t)
        assert {(x,y,2*y-x) for x in P for y in P if x<y and 2*y-x in P}==E
        counts=Counter(x for e in E for x in e)
        assert {counts[x] for x in U}=={H}
        assert {counts[x] for x in P-set(U)}=={1<<(t-1)}
        cliques={tuple(sorted([i,i^a,i^b,i^c])) for i in range(u)}
        assert 4*len(cliques)==u
        assert all(i^j in masks for h in cliques for i,j in combinations(h,2))
        cheap={x for i,x in enumerate(U) if i&1}|{(U[i]+U[i^c])//2 for i in range(u)}
        assert len(cheap)==u//2+u//(1<<t)
        assert all(any(x in cheap for x in e) for e in E)
        cases+=1;vertices+=len(P);edges+=len(E)
    print('cube instances, sites, ordinary triples',cases,vertices,edges)

def interval21():
    # Direct enumeration of [21], independent of the recursive free-set search.
    n=21;E=allF(n,3);H=8*6**8;M=1<<n
    deg=max(sum(f>>x&1 for f in E) for x in range(n))
    assert H>deg
    links=[[f for f in E if x==min(sites(f))] for x in range(n)]
    free=bytearray(M);free[0]=1
    for b in range(1,M):
        x=b&-b
        if free[b^x] and not any(f&b==f for f in links[x.bit_length()-1]):free[b]=1
    R=[i for i in range(M) if free[i]]
    best=-M;opt=[]
    for a in R:
        P=sum(1<<x for x in range(n) if a>>x&1==0 and not free[a|1<<x])
        s=a.bit_count()-P.bit_count()
        if s>best:best=s;opt=[]
        if s==best:opt.append((a,P))
    r=max(i.bit_count() for i in R)
    A=from_pts((0,5,15,20))
    rank=max(b.bit_count() for b in R if b&A==A)
    assert (r,rank,len(R),best,opt)==(9,8,30848,3,[(A,1<<10)])
    assert max(b.bit_count() for b in R if b&A==A)==8
    print('N=21 true price, edges, masks, free sets, best anchors, original and anchored rank',H,len(E),len(free),len(R),len(opt),r,rank)
def regret():
    G=(3,5,6,9,10,12,17,18,20,24,33,34,36,48)
    W,Z,t,out=audit(63,G)
    assert (W,Z,t,out.bit_count())==(6,1,4,5)
    print('K6 minus one edge, path optimum, deletion optimum, algorithm',Z,t,out.bit_count())
if __name__=='__main__':
    finite();example();graphs();actual();cubes();interval21();regret()
def compare21():
    text=Path('src/Joint.antt').read_text()
    def statement(name):
        s=text.split('pub '+name+' : (')[1].split('\n'+name+' ')[0]
        return [line.strip() for line in s.split(' : ℕ) →\n')[1].split(' →\n')]
    E=allF(21,3)
    B=(1<<21)-1
    A=from_pts((0,5,15,20))
    U=B^A^1024
    def terms(M,x='v'):
        return ' + '.join(x+str(i) for i in sites(M))
    for V,name,limit in [(B,'free21',9),(U,'fixed21',4)]:
        rows=statement(name)
        assert rows[0]==' → '.join('v'+str(i)+' ≤ 1' for i in sites(V))
        expected=[terms(e&V)+' ≤ '+str((e&V).bit_count()-1) for e in E if e&V==e or V==U and not e&1024]
        assert sorted(rows[1:-1])==sorted(expected)
        assert rows[-1]==terms(V)+' ≤ '+str(limit)
        print(name,'rank bound, number of requirements',limit,len(expected))
    rows=statement('unique21')
    assert rows[0]=='1 + '+terms(A,'x')+' ≤ 4 + '+terms(B^A,'x')
    assert rows[1:22]==['x'+str(i)+' ≤ 1' for i in range(21)]
    assert rows[22:43]==[f'x{i} + y{i} ≤ 1' for i in range(21)]
    expected=[terms(e^(1<<i),'x')+f' ≤ 1 + y{i}' for e in E for i in sites(e)]
    assert sorted(rows[43:-1])==sorted(expected)
    assert rows[-1]==terms(B,'x')+' ≤ 2 + '+terms(B,'y')
    assert not inside(E,from_pts([0,1,3,4,11,13,14,16,20]))
    assert not inside(E,A|from_pts([1,4,11,14]))
    print('unique21 checked oriented constraints and free lower witnesses',len(expected))

if __name__=='__main__':compare21()

