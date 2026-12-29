"""Check (96)-(99) directly from the target sets, with exact fractions."""
from collections import Counter,defaultdict
from itertools import product
from pairs import samples,witness2,T,bits,edges,Q,power
import sys

def families():
    for n,m,e,l,u,F in samples(52):
        v=witness2(T[n],m)
        if v:
            assert power(T[n],m,2,v)
            for B in F: yield n,B,v,e
def shifts(p):
    for l,b,c in product(range(1,p),range(p),range(p)):
        f=tuple((l*i*i+b*i+c+p//2)%p-p//2 for i in range(p))
        yield l,b,c,f
def check(gen,primes,quad):
    count=Counter();example={}
    def note(name,data):
        count[name]+=1
        example.setdefault(name,data)
    for n,B,v,e in gen:
        if e==0:continue
        count['masks']+=1
        U=list(bits(B));m=len(U)
        P,Qv=v.numerator,v.denominator
        E=list(edges(n,B)); assert len(E)==e
        for p in primes:
            inner=[w for w in E if (w[1]-w[0])%p==0]
            ep=len(inner)
            owner={}
            for l,b,c,f in shifts(p):
                I={x+p*f[x%p]:x for x in U if 0<=x+p*f[x%p]<n}
                W=[];J=[]
                for i,j,k in edges(n,sum(1<<i for i in I)):
                    w=x,y,z=I[i],I[j],I[k]
                    h=y-x
                    if (j-i)%p==0:
                        assert w in inner;J.append(w)
                    else:
                        assert h%p and (x+z-2*y+2*l*h*h*p)%(p*p)==0
                        assert owner.setdefault(w,l)==l
                        W.append(w)
                trim=m-len(I)
                assert set(J)=={w for w in inner if set(w)<=set(I.values())}
                data=(n,B,str(v),e,p,l,b,c,trim,ep,len(W))
                note('maps',data)
                if len(W)+ep<e:note('needsBoundary',data)
                if trim==0 and e>ep and len(W)+ep==e:
                    note('tie',data)
                    if set(I)!=set(U):note('differentTie',data)
                used=Counter();pack=[]
                for w in W:
                    if all(used[x]*Qv<P for x in w):
                        pack.append(w);used.update(w)
                S={x for x in used if used[x]*Qv>=P}
                for Z in (set(),S) if S else (set(),):
                    u=trim+len(Z)
                    live=sum(not Z.intersection(w) for w in W)
                    loss=ep-sum(not Z.intersection(w) for w in J)
                    g=ep-loss+live
                    slack=P*u+Qv*(g-e)
                    assert P*u+Qv*(live-e+ep)==slack+Qv*loss and slack>=0
                    if quad:
                        assert 4*e*Qv**2*g>=max(0,2*e*Qv-u*P)**2
                        assert 6*slack*e*Qv>=min(P*P*u*u,P*u*e*Qv)
                    if Z==S:assert P*len(Z)+Qv*live<=3*Qv*len(pack)
                    if Z and e>ep and slack==0 and not loss:note('deletionTie',data+(sorted(Z),))
                    count['repairs']+=1
    print(count)
    for k,v in example.items():print(k,v)
if __name__=='__main__':
    if len(sys.argv)==1:check(families(),[5,7],True)
    else:check(((n,b,Q(1),e) for n,e,b in (map(int,r.split()) for r in open(sys.argv[1]))),[5],False)
