"""Exact comparison for the signed projected input, including negative inner representatives.

Run with ./seven_replay.sh. The Python implementation reuses the
earlier CE primitive and the elimination of the lower graph. The
separate C++17 implementation uses crossing points of the new rows,
an independent primitive and a centroid calculation for the exchange.
Both use the same integer upper estimates on the two gate charges.
"""
import argparse
from fractions import Fraction as F
from hashlib import sha256
import json
import math
from pathlib import Path
from third_cert import old, np, KNOTS, evaluate, geometry_tests, log_bounds
from seven_credit import N,M0,series,continuation,check_fixed,full,low,zstrip,terminal,fee as removal
from gate_audit import BASE, NEW, charge as gate_charge, translation
assert __debug__
U,S=10**6,10**9
RATE=561950
LAM=F(RATE,U)
MU=LAM+F(1,S)
HAT,BOOST=2500,174600
assert sha256((BASE/'GATE_TABLE.tex').read_bytes()).hexdigest()=='4a1ac64929e577ce7fc9037be4d5f3a266a11a3e33be39c0c2bb8df86c4c3aa7'

def charges():
    old_right,triangles,positive=evaluate(RATE)
    assert (triangles,positive)==(4368,2616)
    new_right=math.ceil(old_right*F(109,100))
    new_high=math.ceil(F(gate_charge()['cost'])*560684/RATE*F(57,50))
    assert (new_right,new_high)==(112650,15445)
    return new_right,new_high

def parameters():
    for r,g in KNOTS:print(r,g)
    for p,rows in NEW:
        print(p,len(rows))
        for row in rows:print(*row)
    print(*charges(),HAT,BOOST)

def strip(h,w):
    # Evaluate CE (10d) after the inner cut is changed. h uses 1e-6,
    # w uses 1e-3, and the arguments of G use 1e-9.
    x=391970000-1100*h-100000*w
    y=x-216000000+800*h
    assert 0<y<x<330000000
    def G(z):
        return ((600*(284000000+35*h)+264*z)*S+55*z*z)*z*z//(1200*10**24)
    return (G(x)-G(y)-1)*(h-20)*U//(8*RATE*(784000000-700*h))

def restricted_mass(F,M,plan,g):
    # Four trapezoids reduce to three. All endpoints of v=[0,.5]
    # use the full lower window, so reconstruct its right limit.
    u,d=plan
    x=old.grid
    a=np.maximum(u-U,0)
    b=np.minimum(u,U)
    L0=F(x,b)-F(x,a)-1+M*a//U
    L1=F(x,b)-F(x,a+g)-1+M*a//U
    H=F(old.high,np.full_like(old.high,3*U))-F(old.high,d)-1
    return (2*(old.integral(L0[:501])+old.integral(L1[500:]))+old.integral(H))//(32*old.N)

def check_profile(A,M):
    assert 0<A.min()<=A.max()<=2*S
    assert np.all(A[:,1000]<=M) and np.all(M<=A[:,0]+A[:,1000])
    assert np.all(A[:,1000]<=A[:,1001])
    dv=100*int(np.max(abs(np.diff(A,axis=0))))
    dw=1000*max(int(np.max(abs(np.diff(t,axis=1)))) for t in (A[:,:1001],A[:,1001:]))
    assert dw<=17*S//10 and dv<=13*S//100
    return [int(A.min()),int(A.max()),int(A.sum()),dw,dv]

def rectangle_checks(X,M):
    assert np.min(X[:,0])>=S//5 and np.min(X[60:75,0])>=3*S//10
    assert M>=1400000000 and int(X[187:,1000].max())<=1270000000
    t=np.arange(40,61,dtype=np.int64)[:,None]*10
    w=np.arange(120,451,dtype=np.int64)[None,:]
    P=278692*U+(1404124*w-75628*t)*1000+396183*w*w-50737*t*w+1743*t*t
    right=int((109*P//100-1000*X[140:161,120:451]).min())
    assert right>10**6
    a=np.arange(9,38,dtype=np.int64)[:,None]
    j=np.arange(86,dtype=np.int64)[None,:]
    high=int((57*(290000000-700000*a+1560000*j)//50-X[109:138,:86]).min())
    assert high>0
    a=np.arange(-27,1,dtype=np.int64)[:,None]
    j=np.arange(331,dtype=np.int64)[None,:]
    strip_gap=int((X[73:101,:331]-284000000+700000*a-1320000*j-550*j*j).min())
    assert strip_gap>0
    tail=int((X[187:,720:1001]-1253000000-424000*(np.arange(720,1001)-1000)).min())
    neg=int((X[90:101,456:601]-1005000000-950000*(np.arange(456,601)-500)).min())
    assert min(tail,neg)>0
    return dict(quadratic_gap=right,gate_gap=high,cut0_gap=strip_gap,
                tail_gap=tail,negative_gap=neg,
                minimum_zero=int(X[:,0].min()),crossing_zero=int(X[60:75,0].min()),maximum_low_end=int(X[187:,1000].max()))

def analytic(G):
    # Bounds on the new strip, including curvature in the two variables.
    assert F('1.1')*F('.2424')<F('.32')
    for h in (F(0),F('.2424')):
        den=F('.784')-F('.7')*h
        assert den>F('.595')
        assert h/den<F('.454')
        assert 2*F('.7')*F('.784')/den**3<F('5.2')
        assert F('.32')-F('1.1')*h<F('.48')*den
        for w in (F('.77'),F(1)):
            x=F('.39197')-F('1.1')*h-F('.1')*w
            y=x-F('.216')+F('.8')*h
            assert 0<y<x<F('.33')
    assert F('.3')*F('1.414')>F('.1')
    z=F('.34')
    assert (F('.294')+F('1.32')*z+F('.55')*z*z)*F('1.1')**2 < F('.98')
    assert F('.294')*z*z/2+F('.22')*z**3+F(11,240)*z**4 < F('.027')
    assert (F('5.2')*F('.027')+F('.454')*F('.98'))/(8*LAM)<F('.132')
    # m L'(z) for the derivative jump, in units of S.
    z=F('.084')
    jump=(2*F('.9632')*z+F('.95')*z*z)/(4*F('.563'))+F(int(G.sum()),N*U)/(2*F('.563'))
    assert jump<F('.27')
    z=F('.044')
    lowjump=(2*F('.9632')*z+F('.95')*z*z)/(4*F('.563'))+F(int(G.sum()),N*U)/(2*F('.563'))
    assert lowjump/2<F('.12')
    assert F('.12')*F('.0025')*S/4<85000
    jump=2*F('1.27')-F('1.4')-F('1.253')
    assert jump<0
    # Signed credit upper curvature, including the new low term.
    z=F('.144')
    neg=(2*F('.9632')+F('1.9')*z)*F('.1')**2/(16*F('1.5')*F('.563'))
    neg+=F('.8')*F('.1')**2/(12*F('.563'))
    assert neg+F('.087')*F('2.15')**2/6<F('.070')
    assert F('.087')*F('.15')**2/6<F('.00033')
    assert 2*neg<F('.006')
    div=4*F('.561')**3
    assert F('.00102')/div<F('.0015')
    assert F('1.3')/32<F('.041') and F('.041')/div<F('.060')
    assert F('.00860')/div<F('.060')*F('.204')
    assert F('1.429')/(16*F('.662'))<F('.135') and F('.135')/div<F('.192')
    assert F('.0015')+F('.060')*F('.204')+F('.192')*F('.6138')**2<F('.087')
    w=(F('1.7')*F('1.5')**2+F('.26')*F('1.5'))/2
    v=F('1.7')*F('.1')**2/2
    prof=(w+F('.070'))*S/(8*1000**2)
    prof+=(v+F('.00033'))*S/(8*100**2)
    assert prof==F('382.5625')
    assert (3*w/4+F(53,32))*1000/12<270
    return prof

def compute():
    old.RATE=RATE
    old.CUTS[0]=(500,1500,-100)
    old.NODES=KNOTS
    assert old.N==1000 and old.J==100 and old.UNIT==U and old.BASE==S
    assert 4*S*12*U*old.D<2**63
    geometry_tests()
    olddata=old.KNOTS
    try:
        old.KNOTS=NEW
        weights,num,extension=old.extra_cells()
    finally:
        old.KNOTS=olddata
    right,high=charges()
    a,b=old.grid,old.states
    h=1500000-1500*a+1000*b
    w=np.arange(-1000,1001,dtype=np.int64)
    seq,esum=series()
    lower=500000+1500*a-1000*b-U
    corner=np.abs(lower)<=2500
    signed=low(lower,seq)-340000*corner
    zcredit=zstrip(seq)
    assert zcredit>=BOOST
    single=terminal(seq)
    assert single>=66650
    rawx=500000+1500*w-1000*b
    rawz=564000+1414*w
    carry_x=continuation(rawx,seq)
    carry_z=continuation(rawz,seq)
    cost_x=removal(rawx)
    cost_z=removal(rawz)
    nx=full(rawx)+carry_x-cost_x
    nz=full(rawz)+carry_z-cost_z
    p1=[strip(1436000-1414*w,w) for w in range(880,1001)]
    assert min(p1)>40
    chord=sum((i+493)*(q+r-80) for i,(q,r) in enumerate(zip(p1,p1[1:]),880))
    hat=chord*S//(32000*1169*(1000*RATE+1))
    assert hat>=HAT
    X=Z=np.full((201,3002),1003000000,dtype=np.int64)
    R=1003000000
    cuts=[old.cut(i) for i in range(3)]
    G,W=old.geometry()
    # The additional T window is [0.824+h,1-max(h,0)] before the tiny trim.
    length=np.maximum(0,176000-2*h)-np.maximum(0,-h)
    extra=np.where(2*h<176000,212*((176000-h)**2-np.maximum(0,h)**2),0)
    assert int(length.max())==276000
    for step in range(41):
        M=R*U//RATE
        assert 0<M<=4*S and 0<X.min()<=X.max()<=4*S and 0<Z.min()<=Z.max()<=4*S
        I=old.primitive(X)
        x=old.ordinary(I,M,cuts[0])
        z=old.ordinary(I,M,cuts[1])
        fee=(length*(M-1253000000)+extra+U-1)//U
        x[:,:1001]+=signed-fee
        x[:,1001:]+=nx
        z[:,1001:]+=nz
        gain=old.extra_mass(X,weights)
        r=old.mass(old.primitive(Z),M,cuts[2],G,W)+gain-right-high+HAT+BOOST+7*66650
        if step<40:
            X,Z,R=(x-2400)*U//(4*RATE),(z-2400)*U//(4*RATE),(r-400)*U//RATE
    assert max(M,R)<=2*S
    margins=[int((x*U-4*RATE*X).min()//(4*U)),int((z*U-4*RATE*Z).min()//(4*U)),
             (r*U-RATE*R)//U]
    qcap=old.mass(old.primitive(Z),M,cuts[2],G,W)-restricted_mass(old.primitive(Z),M,cuts[2],G)
    qmax=int(Z[:,:677].max())
    assert gain+HAT+BOOST+3*66650<=1020000 and qcap<=8600000
    assert qmax<=1300000000 and Z.max()<=1429000000
    assert F(R,S)>4*MU**2*F('.087')
    assert X[:,:1001].min()>87000000
    profile=analytic(seq)
    assert F(R,1)/MU>=1000*M0
    loss=M*(MU-LAM)/MU+F(6,64)/(LAM*MU)+F(2,8)/(LAM*MU)+2+F(2,5)
    assert loss<10
    reserve=min(min(margins[:2])-profile-F(1,2),margins[-1]-F(270))-10
    assert reserve>80
    gl,gh=log_bounds(1/LAM)
    idx=math.isqrt(int(8*gl*10**20))
    assert F(idx,10**10)**2<8*gl<=8*gh<F(idx+1,10**10)**2
    details=dict(rate=RATE,coefficient_times_1e10=[idx,idx+1],reserve_lower=str(reserve),
                 loss_upper=str(loss),curvature_cost=str(profile),
                 gate_translation=translation(),charges=[right,high],bonuses=[HAT,BOOST,7*66650])
    witness=dict(R=R,M=M,X=check_profile(X,M),Z=check_profile(Z,M),nested_gap=check_fixed(X),
                 extra_cell_count=num,extension_cells=extension,extra_margin_term=gain,
                 node_margins=margins,negative_x_sum=int(nx.sum()),negative_z_row=int(nz.sum()),
                 nested_x_sum=int(carry_x.sum()),nested_z_row=int(carry_z.sum()),
                 cost_x_sum=int(cost_x.sum()),cost_z_row=int(cost_z.sum()),
                 nested_stats=[esum,int(seq.min()),int(seq.max()),int(seq.sum())],
                 qcap=qcap,qmax=qmax,
                 nested=seq.tolist(),exchange_sum=int(fee.sum()),
                 chord_floor=hat,zstrip_floor=zcredit,single_floor=single,seven_sum=int(signed.sum()),corner_count=int(corner.sum()),
                 **rectangle_checks(X,M))
    return dict(witness=witness,algebra=details)

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--parameters',action='store_true')
    if p.parse_args().parameters:parameters()
    else: print(json.dumps(compute(),indent=2,sort_keys=True))
