"""Two-language certificate for the less costly deletion.
Run through outer_replay.sh. No optimizer and no exploratory files needed.
"""
from fractions import Fraction as F
from pathlib import Path
import argparse, sys, json, math
from high_cert import cpp_replay as high_cpp, old, np, log_bounds, E
import high_cert
from bonus import check_inactivity,exact_credit
from new_profile import KNOTS,POLY
from precise_cost import evaluate, nodes
assert __debug__
RATE=560678
CREDIT=2500
def cpp_replay(path):
    high_cert.RATE=RATE
    high_cpp(path)
    st=path.read_text()
    j=st.index('I strip(I r) {')
    k=st.index('I extra_width(I r)',j)
    st=st[:j]+r'''struct Arc { I y,z; };
constexpr std::array<Arc,12> profile={{{500,159},{505,151},{520,130},{535,111},
    {540,105},{555,88},{565,77},{580,61},{600,41},{620,22},{640,4},{645,0}}};
I strip(I r) {
    require(r>=500);
    for(std::size_t i=1;i<profile.size();++i) {
        const auto [u,a]=profile[i-1];
        const auto [v,b]=profile[i];
        if(r>=v) continue;
        const I top=(v-r)*a+(r-u)*b;
        return quotient(Wide(N)*top+v-u-1,v-u);
    }
    return 0;
}

'''+st[k:]
    def replace(a,b):
        nonlocal st
        assert st.count(a)==1
        st=st.replace(a,b)
    replace('    return std::min({U,bound(500,156),bound(567,74),bound(643,0)});',
            '    I best=U; for(auto [y,z]:profile) best=std::min(best,bound(y,z)); return best;')
    replace('                    if (above(500,156)||above(567,74)||above(643,0)) {',
            '                    if (std::any_of(profile.begin(),profile.end(),[&](Arc p){return above(p.y,p.z);})) {')
    j=st.index('// Integrate the triangular cross sections')
    k=st.index('struct Supplement',j)
    st=st[:j]+Path('outer_cost.h').read_text()+'\n'+st[k:]
    replace('const I removed = loss();','const I removed = loss(region);')
    replace('    for (I v=40;v<=60;++v) for(I s=120;s<=450;++s)\n        require(X[(J+v)*cols+s]<=263000000-750000*v+1590000*s);',
            '''    for(I v=40;v<=60;++v) for(I s=120;s<=450;++s) {
        const I t=10*v;
        const I cap=278692*U+(1404124*s-75628*t)*N+396183*s*s-50737*s*t+1743*t*t;
        require(1000*X[(J+v)*cols+s]+U<=cap);
    }''')
    path.write_text(st)
def geometry_tests():
    assert POLY==old.KNOTS and old.NODES==KNOTS
    assert KNOTS[0]==(500,159) and KNOTS[-1]==(645,0)
    for (a,b),(c,d) in zip(KNOTS,KNOTS[1:]):
        assert a<c and b>=d>=0
        assert abs(F('1.169')+F(d-b,c-a))<=F('1.5')
    assert F('1.169')-2*(1-F('.159'))<=-F('.3')
    pts=list(nodes(KNOTS))
    assert pts[-1][0]==757
    for r,t in pts+[(1000,845000)]:
        assert 400000<=t<1000000
        for p,rows in POLY:
            for a,b,c in rows:
                assert c<1414000
                u=t+(112000 if r<757 else 0)
                assert a*1000000+b*1000*r+c*u<=(1414000*u-436000000000)
    assert F('.396183')*F('.001')**2/4+F('.001743')*F('.01')**2/4<F('.000001')
    assert F('.278692')-F('.075628')*F('.6')-F('.050737')*F('.6')*F('.45')>0
    return len(pts)
def run():
    old.RATE=RATE
    old.NODES=KNOTS
    n,j,unit,s=old.N,old.J,old.UNIT,old.BASE
    assert (n,j,unit,s,old.D,old.STEPS)==(1000,100,10**6,10**9,10,40)
    assert 4*s*12*unit*old.D<2**63
    mu=F(RATE,unit)+F(1,10**9)
    pts=geometry_tests()
    weights,count,add=old.extra_cells()
    plans=[old.cut(i) for i in range(3)]
    charges,cells,positive=evaluate(RATE)
    assert (charges,cells,positive)==(103583,4368,2616)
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
    slack=check_inactivity(old.KNOTS)
    extra,items=exact_credit(credit,RATE)
    assert slack==F(412791,292250000) and extra>CREDIT+47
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
    u=np.arange(40,61,dtype=np.int64)[:,None]*10
    v=np.arange(120,451,dtype=np.int64)[None,:]
    B=278692*10**6+(1404124*v-75628*u)*1000+396183*v*v-50737*u*v+1743*u*u
    gap=int(np.min(B-1000*X[140:161,120:451]))
    assert gap>10**6
    gaps=[int(np.min((a*unit-b*(4*RATE))//(4*unit))) for a,b in [(x,X),(z,Z)]]
    gaps.append((r*unit-R*RATE)//unit)
    assert max(M,R)<=2*s and gaps==[422,436,403],gaps
    witness=dict(strip_sum=int(a0.sum()),core=old.stats(X-credit,M),removal=int(d0.sum()),
                 extension_cells=add,extension_cost=charges,extra_cell_count=count,extra_margin_term=gain,
                 X=old.stats(X,M),Z=old.stats(Z,M),R=R,M=M,rate=RATE,steps=40,node_margins=gaps,
                 shape=list(X.shape),status='PASS')
    lam=F(RATE,unit)
    diff=mu-lam
    loss=sum([M*diff/mu,2*s*diff/(64*lam*mu),4*s*diff/(64*lam*mu),2*s*diff,2*s*(1/lam-1/mu)/8])
    loss+=200*F('1e-12')*2*s
    assert loss<10 and min(gaps[0]-F(149399,400),gaps[1]-F(149399,400),gaps[2]-F(25625,96))>48
    gl,gh=log_bounds(1/lam)
    ncr=math.isqrt(int(8*gl*10**20))
    assert F(ncr,10**10)**2<8*gl<=8*gh<F(ncr+1,10**10)**2
    detail={'strip_credit':CREDIT,'direct_lower_floor':extra//1,
            'chord_lower_floor':credit2//1,'core_upper':str(maxcost),'plane_clearance':str(slack),
            'coefficient_1e10_open_interval':[ncr,ncr+1],'loss_ceiling':10,'remaining_margin_strict':38,
            'least_quadratic_gap_scaled_1e12':gap,'profile':KNOTS,'omega_nodes':pts,
            'triangles':cells,'nonzero':positive}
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
