"""Verify the periodic price obstruction using exact rational lengths and costs."""
from fractions import Fraction as Q
from math import lcm
from itertools import product
from pathlib import Path
import sys

if not __debug__:
    sys.exit("Keep assertions enabled")

a = (Q(146075,100000),Q(146075,100000),Q(146744,100000))
b = tuple(a[j]*a[0]/2-Q(1,10**7) for j in range(3))
d = tuple(Q(i,10**5) for i in (100582,100490,98928))
z = tuple(Q(i,10**5) for i in (16880,18306,17036))
sigma = 1+Q(1,10**8)
kappa = Q(1,10**30)
H = 23
overshoot = Q(1,10**12)
delta = Q(1,10**5)
slack = Q(1,1000)
threshold = Q(34229,25000)

def price(i, typ):
    return z[i%3] if typ else Q(0)

def displacement(j, h):
    if h<0:
        assert h == -1
        return -d[j]
    return sum((d[(j-i)%3] for i in range(1,h+1)),Q(0))

def relative_size(j,h,typ):
    x = a[j] if h<0 else Q(1)
    for i in range(1,h+1):
        x /= a[(j-i)%3]
    return x*(b[(j-h)%3] if typ else 1)

def tests():
    assert Q('1.46') < min(a) <= max(a) < Q('1.47')
    assert Q('.98') < min(d) <= max(d) < Q('1.02') and sum(d)==3
    assert 0 < min(z) <= max(z) < Q('.19')
    for i in range(3):
        assert 1 < b[i] < Q('1.08')
        assert max(b[i],a[i]/b[i]) < threshold
        assert a[i]*a[(i+1)%3] > 2*b[i]+overshoot
        assert a[i] * (1-2*kappa) > b[i] * (1+kappa)
        assert (1-2*kappa)*a[i]>1
    assert (1-sigma**(-H)) * (Q('1.02')*H+1)<delta
    assert 1-(1-2*kappa)/sigma < delta
    assert 10*kappa < overshoot
    # Bounds for the harmonic sum and the product inequality.
    assert (sigma+1)/(sigma-1)==200000001
    assert Q(146,100)**498 > 16*kappa**(-2)
    assert max(max(y,x/y) for x,y in zip(a,b)) == Q(233720000,170703229)
    assert 1+12*kappa<1+100*kappa
    r=Q(1,1)/min(a)
    assert 1/(1-r/(1-2*kappa))-1/(1-r)<50*kappa
    assert (1-100*kappa)**2>Q(99,100)
    print("Largest gap ratio",max(a[i]/b[i] for i in range(3)), "<", threshold)

def onecase(j,v):
    # All lengths and integer charges are now scaled by common denominators.
    t = 2*(b[j] if v else Q(1))
    pieces=[]
    for h in range(-1,H):
        for typ in (0,1):
            u=relative_size(j,h,typ)
            w=displacement(j,h)+price(j-h,typ)
            pieces.append((w,u,h,typ))
    pieces.sort()
    ceiling=displacement(j,H)
    assert pieces[-1][0]<ceiling
    den=lcm(t.denominator,overshoot.denominator,*(u.denominator for w,u,h,typ in pieces))
    length=int(t*den)
    excess=int(overshoot*den)
    gain=10**5
    count=len(pieces)
    weights=[int(w*gain) for w,u,h,typ in pieces]+[int(ceiling*gain)]
    units=[int(u*den) for w,u,h,typ in pieces]
    assert all(Q(weights[i],gain)==p[0] and Q(units[i],den)==p[1] for i,p in enumerate(pieces))
    target=int(price(j,v)*gain)*length+int(slack*gain)*den
    assert Q(target,den*gain)==t*price(j,v)+slack
    skip=next(i for i,p in enumerate(pieces) if p[2:]==(0,v))
    return count,length,excess,weights,units,target,skip

def branch(data):
    count,length,excess,weights,units,target,skip=data
    nodes=pruned=exceptions=0
    def visit(i,remaining,w,exact):
        nonlocal nodes,pruned,exceptions
        nodes+=1
        assert remaining>=-excess
        # Cheapest remaining price times minimum necessary rest. If negative,
        # use the maximum allowable fill to account for any overcoverage.
        charge=weights[i]
        bound = max(remaining,0) if charge>=0 else remaining+excess
        if w+bound*charge>=target:
            pruned+=1
            return
        if i==count:
            if exact and remaining==0:
                exceptions+=1
                return
            raise AssertionError((remaining,w,target))
        u=units[i]
        for k in range((remaining+excess)//u+1):
            visit(i+1,remaining-k*u,w+k*u*charge,exact and k==(2 if i==skip else 0))
    visit(0,length,0,True)
    assert exceptions==1
    return nodes,pruned,exceptions

if __name__=="__main__":
    tests()
    for j,v in product(range(3),range(2)):
        print("Phase and type",j,v,"nodes, pruned, double",branch(onecase(j,v)))
