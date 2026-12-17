"""Independent checks of the projection trace and higher uniformity lift.
No imported local code or randomized tests. Python 3.9 or newer.
"""
from itertools import product
from collections import Counter
import json

counts=Counter()
P=1009

def add(x,y,a,b):
    d={i:a*j for i,j in x}
    for i,j in y:
        d[i]=d.get(i,0)+b*j
    return tuple(sorted((i,j%P) for i,j in d.items() if j%P))

def traces(h):
    R=4*h*h
    I=[0,*range(2,h+1)]
    basis=[((i,1),) for i in range(2*R)]
    for r in I:
        for s in I:
            labels=set(basis[:R])
            targets=[]
            for e in range(R):
                left,right=basis[e],basis[(e+1)%R]
                if r==s:
                    tar=basis[e+R]
                    for u in left,right:
                        for j in I:
                            v=(j-1)*pow(r-1,-1,P)%P
                            z=add(tar,u,1-v,v)
                            assert (z in labels)==(j==r)
                            labels.add(z)
                else:
                    if e%2: left,right=right,left
                    for j in range(h+1):
                        v=(j-r)*pow(s-r,-1,P)%P
                        z=add(left,right,1-v,v)
                        if j==1: tar=z
                        else:
                            assert (z in labels)==(j in (r,s))
                            labels.add(z)
                targets.append(tar)
            assert len(targets)==len(set(targets)) and not labels.intersection(targets)
            # Use all possible label assignments at position zero. Test both parities.
            for v in targets[:2]:
                actual=0
                for z in labels:
                    counts["generic_progressions_tested"]+=1
                    if all(add(z,v,1-i,i) in labels for i in I[1:]): actual+=1
                assert actual==(2 if r==s else 1)
                counts["generic_forced_progressions"]+=actual
            counts["generic_traces"]+=1

def local_rank(h):
    # Expose a word and compute dimension by direct integer Gram minors.
    moments=[]
    for mask in range(1<<h):
        vals=[j-1 for e,j in enumerate((0,*range(2,h+1))) if mask>>e&1]
        moments.append((len(vals),sum(vals),sum(x*x for x in vals)))
    for arms in (1,2):
        for (i,b,c),(j,d,e) in product(moments,moments[:1] if arms==1 else moments):
            n=i+j
            if n==0: continue
            # Gram = [[n,b,d],[b,c,0],[d,0,e]] on parameters (v,t,t').
            det=n*c*e-b*b*e-c*d*d
            minors=n*c-b*b+n*e-d*d+c*e
            rank=1+int(minors>0)+int(det>0)
            assert det>=0 and minors>=0
            delta=h*(arms+1-rank)-(h*arms-n)
            if n==1: assert delta==1
            else: assert delta<=0
            if (i,j)==((2,0) if arms==1 else (1,1)): assert delta==2-h
            counts["exposure_subsets"]+=1
        assert 4*h*h>(h-1)*arms*h

def lifts(h):
    p=7 if h<7 else 11
    q,Q=11,13
    # Include a known crossing solution and a known within solution. Each
    # nonempty local alphabet is cyclically free by its cardinality.
    uv=list(product(range(p),repeat=2))
    def norm(x,y):return (x*x+y*y)%p
    def alph(s,x,y):
        return {(z*(1+(s+2*x+5*y)%(q-1)))%q for z in range(h)}
    def large(s,x,y,a):
        return {(s+z*(1+(s+3*x+y+4*a)%(Q-1)))%Q for z in range(h)}
    inv=[pow(h,-1,l) for l in (p,p,p,q,Q)]
    def projections(digs):
        return tuple(d*iv%t for d,iv,t in zip(digs,inv,(p,p,p,q,Q)))
    def integer_edge(x,y,inside):
        # Evaluate the interpolated small integers and test against actual
        # allowed lifts. The low base endpoints can always use any template.
        mids=[]
        for s in range(1,h):
            cell=tuple((h-s)*a+s*b for a,b in zip(x,y))
            if any(d%t!=h*r%t or not 0<=d<h*t
                   for d,r,t in zip(cell,inside[s],(p,p,p,q))):return False
            mids.append(cell)
        return True
    def low(pt):return (*pt,norm(*pt))
    for A,B in product(uv,repeat=2):
        # Separate the circle constraint from the subsequent tests. All pairs verified.
        U=tuple((b-a)*inv[0]%p for a,b in zip(A,B))
        quad=norm(*U)==1
        points=[tuple((a+s*u)%p for a,u in zip(A,U)) for s in range(h+1)]
        allowed=[(x,y,(norm(x,y)+s*(h-s))%p,0) for s,(x,y) in enumerate(points)]
        assert integer_edge((*low(A),0),(*low(B),0),allowed)==quad
        counts["outer_pairs"]+=1
        if not quad: continue
        for ax,bx in product(alph(0,*A),alph(0,*B)):
            small0,small1=(*low(A),ax),(*low(B),bx)
            aa=[(ax+s*(bx-ax)*inv[3])%q for s in range(h+1)]
            field=all(aa[s] in alph(s,*points[s]) for s in range(1,h))
            projected=[projections([(h-s)*x+s*y for x,y in zip(small0,small1)]) for s in range(h+1)]
            assert [v[3] for v in projected]==aa
            assert all(tuple(a[:3])==b[:3] for a,b in zip(allowed,projected))
            assert integer_edge(small0,small1,projected)
            ok=all(a in alph(s,x,y) for s,(x,y,z,a) in enumerate(projected) if 0<s<h)
            assert ok==field
            counts["small_pairs"]+=1
            if not ok:continue
            # First version only allows final digits in h*[1,h].
            # The set of available digits is too short for a nonconstant word.
            counts["within_edges"]+=h
            symbols=[large(s,x,y,a) for s,(x,y,z,a) in enumerate(projected)]
            lift_sets=[{(h*w)%Q+j*Q for w in group for j in range(h)} for group in symbols]
            for u,v in product(range(h),range(1,h+1)):
                expected=all((u+s*(v-u)*inv[4])%Q in symbols[s] for s in range(1,h))
                actual=all((h-s)*u+s*v in lift_sets[s] for s in range(1,h))
                assert actual==expected
                counts["large_pairs"]+=1
                counts["crossing_edges"]+=actual
    counts["progression_lengths"]+=1

if __name__=="__main__":
    for h in range(3,11):
        traces(h)
        local_rank(h)
        if h<=8:lifts(h)
    print(json.dumps(counts,sort_keys=True,indent=2))
