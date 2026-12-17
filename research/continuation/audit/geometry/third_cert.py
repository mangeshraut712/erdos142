"""Two-language certificate for the fourth-coordinate supplement.
Run through third_replay.sh. No optimizer and no exploratory files needed.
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
RATE=560679
CREDIT=2500
from third_bounds import support,volume,profile
import outer_cert
TOP=5800
def cpp_replay(path):
    outer_cert.RATE=RATE
    outer_cert.cpp_replay(path)
    st=path.read_text()
    def replace(a,b):
        nonlocal st
        assert st.count(a)==1
        st=st.replace(a,b)
    replace('int main() {',Path('third_cost.h').read_text()+'\nint main() {')
    replace('final_mass(FZ,M)+diff-removed+2500;','final_mass(FZ,M)+diff-removed+2500+5800;')
    replace('            strip_tests(X);',r'''            strip_tests(X);
            const I fourth=fourth_cost(), extra_gap=fourth_profile(X);''')
    replace('            print_list("X",sx);',r'''            print_list("X",sx);
            std::cout << "  \"fourth_floor\": " << fourth << ",\n";
            std::cout << "  \"fourth_profile_gap\": " << extra_gap << ",\n";''')
    path.write_text(st)
from outer_cert import geometry_tests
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
    stats=volume(RATE)
    assert stats["floor"]>=TOP
    for step in range(41):
        M=R*unit//RATE
        assert 0<M<=4*s and 0<X.min()<=X.max()<=4*s
        assert 0<Z.min()<=Z.max()<=4*s
        I=old.primitive(X)
        z=old.ordinary(I,M,plans[1])
        x=old.ordinary(I,M,plans[0])
        x[:,:n+1]+=4*a0-d0
        gain=old.extra_mass(X,weights)
        r=old.mass(old.primitive(Z),M,plans[2],G,W)+gain-charges+CREDIT+TOP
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
    assert max(M,R)<=2*s and gaps==[442,469,478],gaps
    witness=dict(fourth_floor=stats["floor"],fourth_profile_gap=profile(X),strip_sum=int(a0.sum()),core=old.stats(X-credit,M),removal=int(d0.sum()),
                 extension_cells=add,extension_cost=charges,extra_cell_count=count,extra_margin_term=gain,
                 X=old.stats(X,M),Z=old.stats(Z,M),R=R,M=M,rate=RATE,steps=40,node_margins=gaps,
                 shape=list(X.shape),status='PASS')
    lam=F(RATE,unit)
    diff=mu-lam
    loss=sum([M*diff/mu,2*s*diff/(64*lam*mu),4*s*diff/(64*lam*mu),2*s*diff,2*s*(1/lam-1/mu)/8])
    loss+=200*F('1e-12')*2*s
    assert loss<10 and min(gaps[0]-F(149399,400),gaps[1]-F(149399,400),gaps[2]-F(25625,96))>68
    gl,gh=log_bounds(1/lam)
    ncr=math.isqrt(int(8*gl*10**20))
    assert F(ncr,10**10)**2<8*gl<=8*gh<F(ncr+1,10**10)**2
    detail={'fourth_volume':stats,'support':support(),'fourth_credit':TOP,'strip_credit':CREDIT,'direct_lower_floor':extra//1,
            'chord_lower_floor':credit2//1,'core_upper':str(maxcost),'plane_clearance':str(slack),
            'coefficient_1e10_open_interval':[ncr,ncr+1],'loss_ceiling':10,'remaining_margin_strict':58,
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
