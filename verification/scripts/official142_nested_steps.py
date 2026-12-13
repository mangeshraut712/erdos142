#!/usr/bin/env python3
"""Finite identities and witnesses for the nested faces in (S39)--(S60)."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import ceil, comb, prod
from random import Random
import json


def masks(indices, number):
    return [sum(1 << i for i in subset) for subset in combinations(indices,number)]


def groups_face(groups, H, h):
    choices=[masks(range(l*H,(l+1)*H),h) for l in range(groups)]
    return [sum(t) for t in product(*choices)]


def groups_inside(mask, groups, H, h):
    choices=[masks([i for i in range(l*H,(l+1)*H) if mask & (1 << i)],h)
             for l in range(groups)]
    return [sum(t) for t in product(*choices)]


def exercise_faces(group_count,H,hs,indicator,out):
    n=group_count*H
    total=1 << n
    def face_stat(D):
        occupied=Counter(x & ~D for x in indicator)
        both=Counter(x & ~D for x in indicator if x ^ D in indicator)
        size=1 << D.bit_count()
        m2=F(sum(t*t for t in occupied.values()),size*total)
        assert sum(occupied.values())==len(indicator)
        assert all(0<v<=occupied[u] for u,v in both.items())
        return occupied,both,m2
    faces=[groups_face(j+1,H,h) for j,h in enumerate(hs)]
    faces.append([total-1])
    stats={D:face_stat(D) for sets in faces for D in sets}
    sum_loss=F()
    for j,h in enumerate(hs):
        next_h=hs[j+1] if j+1<len(hs) else H
        small=faces[j]
        large=faces[j+1]
        occupancy=Counter()
        loss=F()
        pairs=0
        for T in large:
            sub=groups_inside(T,j+1,H,h)
            assert set(sub)=={D for D in small if D & T==D}
            size=1 << T.bit_count()
            outer,_,outer_energy=stats[T]
            total_good=Counter()
            for D in sub:
                occupancy[D]+=1
                inner,good,energy=stats[D]
                inner_size=1 << D.bit_count()
                for z,count in good.items():
                    total_good[z & ~T]+=count
                # Expand the squared difference of conditional densities.
                cross=F(sum(v*outer[z & ~T] for z,v in inner.items()),size*total)
                assert cross==outer_energy
                assert energy>=cross
                assert inner_size<=size
                loss+=energy-2*cross+outer_energy
                pairs+=1
            # Average autocorrelation after the exact-size flips.
            no_collisions=F(prod(range(next_h-h+1,next_h+1)),next_h**h)**(j+1)
            bound=F((j+1)*h*(h-1),2*next_h)
            assert 1-no_collisions<=bound
            for z,count in outer.items():
                upper=F(count,size)
                autocorrelation=F(total_good[z],size*len(sub))
                assert upper**2<=autocorrelation+1-no_collisions
                out["conditional_face_checks"]+=1
        assert set(occupancy)==set(small)
        assert len(set(occupancy.values()))==1
        sum_loss+=loss/pairs
    initial=sum(stats[D][2] for D in faces[0])/len(faces[0])
    assert sum_loss==initial-F(len(indicator),total)**2
    assert 0<=sum_loss<=1
    out["energy_telescopes"]+=1


def sign_checks(out):
    for bits in range(256):
        exercise_faces(1,3,[2],{x for x in range(8) if bits >> x & 1},out)
    rng=Random(142)
    for threshold in (0,1,2,3,5,7,9,10):
        exercise_faces(2,5,[2,4],{x for x in range(1024) if rng.randrange(10)<threshold},out)
    # Walsh multipliers under exact sampling versus independent draws.
    for L in range(3,38):
        for h in range(2,min(L,10)+1,2):
            repeat=1-F(prod(range(L-h+1,L+1)),L**h)
            for s in range(L+1):
                exact=F(sum((-1)**t*comb(s,t)*comb(L-s,h-t) for t in range(h+1)),comb(L,h))
                independent=F(L-2*s,L)**h
                assert independent>=0 and abs(exact-independent)<=2*repeat
                out["flip_multipliers"]+=1


def block_checks(out):
    # The finite example uses two groups with squared step norms 8 and 72.
    H=5
    radii=(2,6)
    hs=(2,4)
    gaps=[h*sum(2*r*r for r in radii[:j+1]) for j,h in enumerate(hs)]
    assert gaps==[16,320] and all(delta%(2*hs[-1])==0 for delta in gaps)
    b=[0]+[delta//h for delta,h in zip(gaps,hs)]
    assert [b[j+1]-b[j] for j in range(2)]==[2*r*r for r in radii]
    upper=[]
    for x in range(1 << (2*H)):
        digits=[]
        for i in range(2*H):
            v=radii[i//H]*(1-2*((x>>i)&1))
            digits.extend((8-v,8+v))
        upper.append(tuple(digits))
    def moments(y):
        return sum(y),sum(i*i for i in y)
    s,u=moments(upper[0])
    assert all(moments(y)==(s,u) and min(y)>=0 and max(y)<17 for y in upper)
    for j,h in enumerate(hs):
        for D in groups_face(j+1,H,h):
            mids={}
            for x,y in enumerate(upper):
                z=upper[x^D]
                assert y!=z
                middle=tuple((v+w)//2 for v,w in zip(y,z))
                assert all(2*t==v+w for t,v,w in zip(middle,y,z))
                assert moments(middle)==(s,u-gaps[j])
                assert mids.setdefault(x & ~D,middle)==middle
                out["block_progressions"]+=1
            assert len(mids)==1 << (2*H-D.bit_count())


def tuple_checks(out):
    # Conditional block distributions before and after a squared sum shift.
    m=5
    classes=Counter()
    for x in product(range(m),repeat=4):
        classes[sum(x),sum(t*t for t in x)]+=1
    digit_mass=sum(2**x for x in range(m))
    probabilities={(s,u):F(count*2**s,digit_mass**4) for (s,u),count in classes.items()}
    assert sum(probabilities.values())==1
    def tuples(s,u):
        tab={}
        for a,b in product(classes,repeat=2):
            c=s-a[0]-b[0],u-a[1]-b[1]
            if c in classes:
                tab[a,b,c]=classes[a]*classes[b]*classes[c]
        return tab
    s,u=24,74
    upper=tuples(s,u)
    total=sum(upper.values())
    for shifts in ((2,0,0),(2,0,2),(2,2,2)):
        lower=tuples(s,u-sum(shifts))
        mass=sum(lower.values())
        P=F(total*2**s,digit_mass**12)
        Q=F(mass*2**s,digit_mass**12)
        good={}
        for key,count in upper.items():
            new=tuple((x,y-v) for (x,y),v in zip(key,shifts))
            if new in lower:
                actual=F(lower[new],mass)/F(count,total)
                formula=P/Q*prod(probabilities[t]/probabilities[w] for t,w in zip(new,key))
                assert actual==formula
                good[new]=(count,actual)
                out["tuple_ratio_identities"]+=1
        assert good
        viable=sum(k for k,_ in good.values())
        ratio=min(t for _,t in good.values())
        overlap=sum(min(F(k,viable),F(lower[new],mass)) for new,(k,_) in good.items())
        assert overlap>=min(1,ratio)*F(viable,total)
        out["tuple_overlap_bounds"]+=1


def packing_checks(out):
    # An independent exhaustive check of the gap-selection induction.
    for K in (2,3,4):
        def depth(S):
            best=0
            for u in S:
                length=0
                minimum=2
                for v in reversed(S):
                    if u-v>=minimum:
                        length+=1
                        minimum=K*(u-v)
                best=max(best,length)
            return best
        for bits in range(1,1<<11):
            S=[i for i in range(11) if (bits>>i)&1]
            level=depth(S)
            y=F(2)
            while y<=S[-1]-S[0]:
                z=y*(1+F(1,K))
                shell=[u for u in S if y<=u-S[0]<z]
                if shell:
                    assert depth(shell)<level
                    out["packing_shells"]+=1
                y=z
    for gamma in (F(1,4),F(1,8),F(1,32),F(1,100)):
        xi=gamma/4
        eta=gamma**2/64
        J=ceil(eta**-2)
        assert J*eta**2>=1
        assert xi+2*eta/xi<=gamma/2
        out["parameter_checks"]+=1


def four_level_check(out):
    """Exhaust all four nested truth tables for (S52)--(S53)."""
    pairs=list(combinations(range(4),2))
    assert sum(2**(3-i) for i,j in pairs)==34
    assert sum(2**(2-i) for i,j in pairs if j<=2)==10
    histogram=Counter()
    for a in range(1<<15):
        offsets=(0,8,12,14)
        rows=[[(a>>(offsets[i]+(s>>i)))&1 for i in range(4)] for s in range(8)]
        total=0
        for s,x in enumerate(rows):
            total+=8*x[0]+4*x[1]+2*x[2]+5*x[3]
            for i,j in pairs:
                y=rows[s^(1<<(j-1))][i]
                if x[i]*x[j]*y:
                    break
                total-=(8>>i)*x[i]*x[j]
                if j<=2:
                    total-=(4>>i)*x[i]*y
            else:
                continue
            break
        else:
            assert total>=0
            # (S57) iterated for every sublist, with the next flip
            # acting on the entire previous majority.
            for subset in range(1,16):
                levels=[i for i in range(4) if subset>>i&1]
                g=[row[levels[0]] for row in rows]
                for j in levels[1:]:
                    new=[]
                    for u in range(8):
                        a,b,c=g[u],g[u^(1<<(j-1))],rows[u][j]
                        assert a+b+c<=2
                        value=a*b+c*(a+b)
                        assert value==int(a+b+c>=2)
                        new.append(value)
                    g=new
                    assert all(g[u]==g[u^(1<<(j-1))] for u in range(8))
                for j in range(levels[-1]+1,4):
                    assert all(not (g[u]*g[u^(1<<(j-1))]*rows[u][j]) for u in range(8))
                out["iterated_majorities"]+=1
            histogram[total]+=1
    assert min(histogram)==0 and histogram[0]==334 and sum(histogram.values())==6991
    out["four_level_tables"]=1<<15
    out["admissible_tables"]=sum(histogram.values())
    out["equality_tables"]=histogram[0]


def nested_reversals(out):
    # Three levels of lower words. A zero entry denotes a block midpoint.
    H=6
    orders=[[5,2,1,3,0,4],[0,5,4,1,2,3],[2,4,5,0,3,1]]
    D=[sum(1<<(l*H+x) for l in range(i) for x in orders[l][:2*i])
       for i in range(1,4)]
    def middle(signs,mask):
        return [0 if (mask>>i)&1 else 1-2*((signs>>i)&1) for i in range(3*H)]
    for s in range(0,1<<(3*H),1321):
        for i,j in combinations(range(3),2):
            x=middle(s,D[i])
            y=middle(s^D[j],D[i])
            z=middle(s,D[j])
            assert x!=y and z==middle(s^D[i],D[j])
            assert all(a+b==2*c for a,b,c in zip(x,y,z))
            out["nested_reversals"]+=1
    # The smaller selected and available sizes in the first groups
    # cost no more in the union bound for repetitions.
    for a,b,c in combinations(range(2,52,2),3):
        assert (b-a)*(b-a-1)*c<=b*(b-1)*(c-a)
        out["conditional_repetition_bounds"]+=1
    for theta in (F(25,44)-F(1,10000), F(1,2), F(1,5), F(1,20), F(1,10000)):
        gamma=theta/2
        eta=gamma**2/64
        omega=theta/8
        beta=F(19,44)+theta/2
        t=2+ceil(1/(4*omega))
        J=ceil(eta**-2)
        assert J>=comb(t+2,3)
        assert F(t,4)-t*(t-1)*omega<0
        assert eta<=omega and 44*(beta**2-omega)>19*beta
        assert F(19,44)+theta-gamma/4>=beta
        out["improved_threshold_checks"]+=1


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    report=Counter()
    sign_checks(report)
    block_checks(report)
    tuple_checks(report)
    packing_checks(report)
    four_level_check(report)
    nested_reversals(report)
    for numerator in (34,35,38,46,50,64,75):
        beta=F(numerator,100)
        # Round down after each step, so crossing one certifies growth.
        v=beta
        while v<=1:
            new=F(int((v*v+2*beta*v)*10**10),10**10)
            assert new>v
            v=new
            report["majority_growth_steps"]+=1
    print(json.dumps(report,sort_keys=True))
