"""Exact comparison for the signed projected input, including negative inner representatives.

Run with ./rim_replay.sh. The Python implementation reuses the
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
from rim_aux import old, np, KNOTS, evaluate, geometry_tests, log_bounds
from rim_credit import N,M0,series,continuation,check_fixed,full,low,zstrip,terminal
from rim_loss import charge, lengths, density, primitive
from rim_aux import BASE, NEW, gate_charge, translation
assert __debug__
U,S=10**6,10**9
RATE=562123
LAM=F(RATE,U)
MU=LAM+F(1,S)
BOOST=233250
assert sha256((BASE/'GATE_TABLE.tex').read_bytes()).hexdigest()=='4a1ac64929e577ce7fc9037be4d5f3a266a11a3e33be39c0c2bb8df86c4c3aa7'

def charges():
    old_right,triangles,positive=evaluate(RATE)
    assert (triangles,positive)==(4368,2616)
    new_right=math.ceil(old_right*F(116,100))
    new_high=math.ceil(F(gate_charge()['cost'])*560684/RATE*F(124,100))
    assert (new_right,new_high)<=(120000,16800)
    return new_right,new_high

def parameters():
    for r,g in KNOTS:print(r,g)
    for p,rows in NEW:
        print(p,len(rows))
        for row in rows:print(*row)
    print(*charges(),BOOST)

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
    assert np.min(X[:,0])>=S//5 and np.min(X[59:75,0])>=3*S//10
    assert M>=1400000000 and int(X[185:,1000].max())<=1270000000
    t=np.arange(40,61,dtype=np.int64)[:,None]*10
    w=np.arange(120,451,dtype=np.int64)[None,:]
    P=278692*U+(1404124*w-75628*t)*1000+396183*w*w-50737*t*w+1743*t*t
    right=int((116*P//100-1000*X[140:161,120:451]).min())
    assert right>10**6
    a=np.arange(9,38,dtype=np.int64)[:,None]
    j=np.arange(86,dtype=np.int64)[None,:]
    high=int((124*(290000000-700000*a+1560000*j)//100-X[109:138,:86]).min())
    assert high>0
    tail=int((X[185:,660:1001]-1249000000-430000*(np.arange(660,1001)-1000)).min())
    neg=int((X[88:101,443:611]-1017000000-900000*(np.arange(443,611)-500)).min())
    assert min(tail,neg)>0
    return dict(quadratic_gap=right,gate_gap=high,
                tail_gap=tail,negative_gap=neg,
                minimum_zero=int(X[:,0].min()),crossing_zero=int(X[59:75,0].min()),maximum_low_end=int(X[185:,1000].max()))

def analytic(G):
    # m L'(z) for the derivative jump, in units of S.
    z=F('.108')
    jump=(2*F('.9657')*z+F('.9')*z*z)/(4*F('.563'))+F(int(G.sum()),N*U)/(2*F('.563'))
    assert jump<F('.36')
    z=F('.067')
    lowjump=(2*F('.9657')*z+F('.9')*z*z)/(4*F('.563'))+F(int(G.sum()),N*U)/(2*F('.563'))
    assert lowjump/2<F('.18')
    assert F('.18')*F('.0025')*S/4<115000
    jump=2*F('1.27')-F('1.4')-F('1.249')
    assert jump<0
    # Signed credit upper curvature, including the new low term.
    z=F('.167')
    neg=(2*F('.9657')+F('1.8')*z)*F('.1')**2/(16*F('1.5')*F('.563'))
    neg+=F('1')*F('.1')**2/(12*F('.563'))
    assert neg+F('.23')*F('2.15')**2/6<F('.19')
    assert F('.23')*F('.15')**2/6<F('.0009')
    assert 2*neg<F('.008')
    assert 4*MU**3>F('.71')
    w=(F('1.7')*F('1.5')**2+F('.26')*F('1.5'))/2
    v=F('1.7')*F('.1')**2/2
    prof=(w+F('.19'))*S/(8*1000**2)
    prof+=(v+F('.0009'))*S/(8*100**2)
    assert prof==F('404.6875')
    assert (3*w/4+F(53,32))*1000/12<270
    return prof

def compute():
    old.RATE=RATE
    old.CUTS[0]=(510,1500,-100)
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
    h=1490000-1500*a+1000*b
    w=np.arange(-1000,1001,dtype=np.int64)
    seq,esum=series()
    lower=510000+1500*a-1000*b-U
    corner=np.abs(lower)<=2500
    signed=low(lower,seq)-460000*corner
    zcredit=zstrip(seq)
    assert zcredit>=BOOST
    single=terminal(seq)
    assert single>=88045
    rawx=510000+1500*w-1000*b
    rawz=564000+1414*w
    carry_x=continuation(rawx,seq)
    carry_z=continuation(rawz,seq)
    nx=full(rawx)+carry_x
    nz=full(rawz)+carry_z
    X=Z=np.full((201,3002),1003000000,dtype=np.int64)
    R=1003000000
    cuts=[old.cut(i) for i in range(3)]
    G,W=old.geometry()
    # The additional T window is [0.772+h,1-max(h,0)] before the tiny trim.
    length=np.maximum(0,228000-2*h)-np.maximum(0,-h)
    extra=np.where(2*h<228000,215*((228000-h)**2-np.maximum(0,h)**2),0)
    assert int(length.max())==338000
    for step in range(41):
        M=R*U//RATE
        assert 0<M<=4*S and 0<X.min()<=X.max()<=4*S and 0<Z.min()<=Z.max()<=4*S
        d=density(Z)
        cost_x=charge(d,rawx)
        cost_z=charge(d,rawz)
        I=old.primitive(X)
        x=old.ordinary(I,M,cuts[0])
        z=old.ordinary(I,M,cuts[1])
        fee=(length*(M-1249000000)+extra+U-1)//U
        x[:,:1001]+=signed-fee
        x[:,1001:]+=nx-cost_x
        z[:,1001:]+=nz-cost_z
        gain=old.extra_mass(X,weights)
        r=old.mass(old.primitive(Z),M,cuts[2],G,W)+gain-right-high+BOOST+7*88045
        if step<40:
            X,Z,R=(x-2400)*U//(4*RATE),(z-2400)*U//(4*RATE),(r-400)*U//RATE
    assert max(M,R)<=2*S
    margins=[int((x*U-4*RATE*X).min()//(4*U)),int((z*U-4*RATE*Z).min()//(4*U)),
             (r*U-RATE*R)//U]
    qcap=old.mass(old.primitive(Z),M,cuts[2],G,W)-restricted_mass(old.primitive(Z),M,cuts[2],G)
    qmax=int(Z[:,:677].max())
    assert gain+BOOST+3*88045<=1200000 and int(d.max())<=230000
    assert qmax<=1300000000 and Z.max()<=1440000000
    assert F(R,S)>4*MU**2*F('.23')
    assert X[:,:1001].min()>230000000
    profile=analytic(seq)
    assert F(R,1)/MU>=1000*M0
    assert max(M,Z.max())<=1440000000 and int(X[59:75,0].min())>=360000000
    loss=M*(MU-LAM)/MU+F(6,64)/(LAM*MU)+F(2,8)/(LAM*MU)+2+F(2,5)
    assert loss<10
    reserve=min(min(margins[:2])-profile-F(1,2),margins[-1]-F(270))-10
    assert reserve>80
    gl,gh=log_bounds(1/LAM)
    idx=math.isqrt(int(8*gl*10**20))
    assert F(idx,10**10)**2<8*gl<=8*gh<F(idx+1,10**10)**2
    details=dict(rate=RATE,coefficient_times_1e10=[idx,idx+1],reserve_lower=str(reserve),
                 loss_upper=str(loss),curvature_cost=str(profile),
                 gate_translation=translation(),charges=[right,high],bonuses=[BOOST,7*88045])
    witness=dict(R=R,M=M,X=check_profile(X,M),Z=check_profile(Z,M),nested_gap=check_fixed(X),
                 extra_cell_count=num,extension_cells=extension,extra_margin_term=gain,
                 node_margins=margins,gross_x_sum=int(nx.sum()),gross_z_row=int(nz.sum()),
                 nested_x_sum=int(carry_x.sum()),nested_z_row=int(carry_z.sum()),
                 cost_x_sum=int(cost_x.sum()),cost_z_row=int(cost_z.sum()),
                 nested_stats=[esum,int(seq.min()),int(seq.max()),int(seq.sum())],
                 qcap=qcap,qmax=qmax,density=d.tolist(),max_density=int(d.max()),
                 primitive_end=int(primitive(d)(np.array([1886000]))[0]),
                 width_total=int(lengths().sum(axis=1).max()),
                 nested=seq.tolist(),exchange_sum=int(fee.sum()),
                 zstrip_floor=zcredit,single_floor=single,signed_sum=int(signed.sum()),corner_count=int(corner.sum()),
                 **rectangle_checks(X,M))
    return dict(witness=witness,algebra=details)

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--parameters',action='store_true')
    if p.parse_args().parameters:parameters()
    else: print(json.dumps(compute(),indent=2,sort_keys=True))
