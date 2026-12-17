"""Rebuild the high-branch strip certificate from the December 13 source.

Only the active changes described in high_strip.tex are made. This driver
reuses the exact primitive, profile, old geometry and region formulae from
the named source. The analytic comparisons and induction are on paper.
"""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import argparse,json,os,sys
assert __debug__, "do not run with -O"
E=Path(os.environ['E']).resolve()
pins={
    'lower.py':'bf7b093f2ef75a22a05da7a884689e73fbf9e7c25b8f2b27aa16b3a7ffe5eadf',
    'lower.cpp':'0b0f4bb50278ecdf8a15480fc8496f2540968d5f7356479a1ecda57d808e2d96',
    'geometry.py':'f7d1cff273ea52890417bea625f2718a2b83d417fdcf13c0d30cc5fec3dd952c',
    'vertices.py':'c30557960d02afba9c5c071305bc9263d96489ffa6a81def849c3aabb2005a69',
    'constants.py':'5a93c9a68ffab2548b8bb607f0d09db8a6b507913da3f522627ca149569fffcb',
    'planes.json':'cd0f44f8ac1ea2633ccbdfb981f3a960a99545dd83a0471836bb8586e7a28fe4',
    '../envelopes.tex':'e96946cc5d7e9b8283755c0a63d1de7eccbbfa243b68059fd9c92d8b23f2bef0',
}
for name,digest in pins.items():
    assert sha256((E/name).read_bytes()).hexdigest()==digest,name
import lower as old,numpy as np
from bonus import check_inactivity,exact_credit
from constants import log_bounds
assert Path(old.__file__).resolve()==E/'lower.py'
RATE=560675
CREDIT=2500
def cpp_replay(path):
    # Retain the independent bisection calculation, widened integers and
    # separate C++ primitives. Also check a second proof of the new credit.
    st=(E/'lower.cpp').read_text()
    def replace(a,b):
        nonlocal st
        assert st.count(a)==1
        st=st.replace(a,b)
    replace('rate = 560674',f'rate = {RATE}')
    extra=r'''
    const Supplement second(564,1414,0);
    I most=0;
    for(I j=188;j<=200;++j) {
        I full=0;
        for(I i=0;i<1000;++i) full+=credit[j*cols+i]+credit[j*cols+i+1];
        most=std::max(most,full);
    }
    require(most<=4000LL*12324);
    Wide u=0;
    for(I i=880;i<1000;++i) {
        const I b=second.shift[i]+second.shift[i+1]-2*(12324+40);
        require(b>0);
        u+=Wide(i+493)*b;
    }
    require(u*1000000000LL>=Wide(2570)*32000*1169*(rate*1000+1));
'''
    replace('    const Primitive deduct(credit,false);',extra+'    const Primitive deduct(credit,false);')
    replace('final_mass(FZ,M)+diff-removed;',f'final_mass(FZ,M)+diff-removed+{CREDIT};')
    path.write_text(st)

def run():
    old.RATE=RATE
    n,j,unit,s=old.N,old.J,old.UNIT,old.BASE
    assert (n,j,unit,s,old.D,old.STEPS)==(1000,100,10**6,10**9,10,40)
    assert 4*s*12*unit*old.D<2**63
    mu=F(RATE,unit)+F(1,10**9)
    weights,count,add=old.extra_cells()
    plans=[old.cut(i) for i in range(3)]
    charges=old.charge()
    G,W=old.geometry()
    X=Z=np.full((2*j+1,3*n+2),s,dtype=np.int64)
    R=s
    a0=old.supplements(0)
    credit=np.zeros_like(X)
    credit[:,:n+1]=(a0*unit+RATE-1)//RATE
    P=old.primitive(credit)
    hh=(2*unit-492*n)-1497*old.grid+80*old.states*old.D
    top=P(old.grid,np.full_like(old.grid,unit))
    base=P(old.grid,(unit-hh).clip(0,unit))
    d0=2*np.where((hh>=-2400)&(hh<=244800),top-base+2,0)
    # First, use a direct interval-by-interval integration without curvature.
    slack=check_inactivity(old.KNOTS)
    extra,items=exact_credit(credit,RATE)
    assert slack==F(412791,292250000) and extra>CREDIT+47
    # Second, use a chord and uniform upper bound on the entire core loss.
    assert F('.297')*F('1.414')>F('.080')
    assert 1+F('.132')*F('1.5')**2*s/(8*n*n)<40
    a1=old.supplements(1)
    assert np.all(a1==a1[0])
    t=credit[188:,:1001]
    maxcost=F(int((2*t.sum(axis=1)-t[:,0]-t[:,-1]).max()),4000)
    assert maxcost<=12324
    lower=a1[0,880:1000]+a1[0,881:1001]-2*(12324+40)
    assert np.min(lower)>0
    credit2=sum(F((i+493)*int(v),32000*1169*mu) for i,v in enumerate(lower,880))
    assert credit2>2570
    for step in range(41):
        M=R*unit//RATE
        assert 0<M<=4*s and 0<X.min()<=X.max()<=4*s
        assert 0<Z.min()<=Z.max()<=4*s
        I=old.primitive(X)
        z=old.ordinary(I,M,plans[1])
        x=old.ordinary(I,M,plans[0])
        x[:,:n+1]+=4*a0-d0
        gain=old.extra_mass(X,weights)
        r=old.mass(old.primitive(Z),M,plans[2],G,W)+gain-charges+CREDIT
        if step==40: break
        X=(x-1600)*unit//(4*RATE)
        Z=(z-1600)*unit//(4*RATE)
        R=(r-320)*unit//RATE
    old.verify_profile(X)
    assert old.charge(X)==charges
    gaps=[int(np.min((a*unit-b*(4*RATE))//(4*unit))) for a,b in [(x,X),(z,Z)]]
    gaps.append((r*unit-R*RATE)//unit)
    assert max(M,R)<=2*s and gaps==[434,456,449],gaps
    witness=dict(strip_sum=int(a0.sum()),core=old.stats(X-credit,M),removal=int(d0.sum()),
                 extension_cells=add,extension_cost=charges,extra_cell_count=count,extra_margin_term=gain,
                 X=old.stats(X,M),Z=old.stats(Z,M),R=R,M=M,rate=RATE,steps=40,node_margins=gaps,
                 shape=list(X.shape),status='PASS')
    lam=F(RATE,unit)
    diff=mu-lam
    loss=sum([M*diff/mu,2*s*diff/(64*lam*mu),4*s*diff/(64*lam*mu),2*s*diff,2*s*(1/lam-1/mu)/8])
    # Include high-branch outer slices and their extra terms as well as old gaps.
    loss+=200*F('1e-12')*2*s
    assert loss<10 and min(gaps[0]-F(149399,400),gaps[1]-F(149399,400),gaps[2]-F(25625,96))>60
    gl,gh=log_bounds(1/lam)
    import math
    ncr=math.isqrt(int(8*gl*10**20))
    assert F(ncr,10**10)**2<8*gl<=8*gh<F(ncr+1,10**10)**2
    detail={'old_profile_charges':charges,'new_credit':CREDIT,'direct_lower_floor':extra//1,
            'chord_lower_floor':credit2//1,'core_upper':str(maxcost),'plane_clearance':str(slack),
            'coefficient_1e10_open_interval':[ncr,ncr+1],'loss_ceiling':10,'remaining_margin_strict':50}
    return witness,detail
if __name__=='__main__':
    a=argparse.ArgumentParser()
    a.add_argument('--write-cpp',type=Path)
    args=a.parse_args()
    if args.write_cpp:
        cpp_replay(args.write_cpp)
    else:
        witness,detail=run()
        print(json.dumps(witness,sort_keys=True,indent=2))
        print(json.dumps(detail,sort_keys=True,indent=2),file=sys.stderr)
