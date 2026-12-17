"""Independent C++ and Python lower comparisons for the altered terminal cut.
The old deletion uses the old planes even when new ones determine the added cells.
"""
import os,sys,json,argparse,math
from pathlib import Path
from fractions import Fraction as F
from gate_charge import charge
from gate_duals import GATES,root,HERE
g=HERE.parents[0]/'audit/geometry'
e=root/'output/erdos142_dec13/envelope'
os.environ['E']=str(e)
sys.path[:0]=[str(g),str(e)]
from negative_cert import cpp_replay as predecessor
import negative_cert
from third_cert import old,geometry_tests,evaluate,KNOTS,check_inactivity,exact_credit,volume,support,profile,log_bounds
import numpy as np
assert __debug__

def cpp(rate,path):
    negative_cert.RATE=rate
    from contextlib import chdir
    path=path.resolve()
    with chdir(g): predecessor(path)
    source=path.read_text()
    def change(a,b):
        nonlocal source
        assert source.count(a)==1,a
        source=source.replace(a,b)
    q=source.index('    const std::array<Panel,8> data=')
    p=source.index('    static I floor_ratio',q)
    prior=source[q:p]
    def panel(knot):
        v,rows=knot
        return '{'+str(v)+',{'+','.join('{'+','.join(map(str,line))+'}' for line in rows)+'}}'
    fresh='    const std::array<Panel,8> data={{\n        '+',\n        '.join(map(panel,GATES))+'\n    }};\n'
    change(prior,prior.replace(' data=',' olddata=')+fresh)
    change('for(const auto& panel:region.data)','for(const auto& panel:region.olddata)')
    change('final_mass(FZ,M)+diff-removed+2500+5800;','final_mass(FZ,M)+diff-removed+2500+5800-'+str(charge(rate)['ceiling'])+';')
    change('            strip_tests(X);',r'''            strip_tests(X);
            I gate=B;
            for(I j=9;j<=37;j++)for(I t=0;t<=85;t++){
                I cap=290000000-700000*j+1560000*t;
                gate=std::min(gate,cap-X[(J+j)*cols+t]);
            }
            require(gate>=0);
            std::cout << std::flush;''')
    change('            print_list("X",sx);',r'''            print_list("X",sx);
            std::cout << "  \"gate_gap\": " << gate << ",\n";''')
    path.write_text(source)

def weights():
    old.NODES=KNOTS
    geometry_tests()
    prior=old.KNOTS
    try:
        old.KNOTS=GATES
        return old.extra_cells()
    finally:old.KNOTS=prior

def compare(rate,initial):
    old.RATE=rate
    n,j,unit,s=old.N,old.J,old.UNIT,old.BASE
    assert (n,j,unit,s,old.D,old.STEPS)==(1000,100,10**6,10**9,10,40)
    assert 4*s*12*unit*old.D<2**63
    assert 560681<=rate<=560700
    lam=F(rate,unit)
    mu=lam+F(1,10**9)
    pts=geometry_tests()
    Wg,count,add=initial
    lowcharge,cells,positive=evaluate(rate)
    assert cells==4368 and positive==2616
    price=charge(rate)
    plans=[old.cut(i) for i in range(3)]
    G,W=old.geometry()
    a0=old.supplements(0)
    core=np.zeros((2*j+1,3*n+2),dtype=np.int64)
    core[:,:n+1]=(a0*unit+rate-1)//rate
    I=old.primitive(core)
    hh=(2*unit-492*n)-1497*old.grid+80*old.states*old.D
    base=I(old.grid,(unit-hh).clip(0,unit))
    top=I(old.grid,np.full_like(old.grid,unit))
    deduct=2*np.where((hh>=-2400)&(hh<=244800),top-base+2,0)
    slack=check_inactivity(old.KNOTS)
    extra,items=exact_credit(core,rate)
    assert slack>0 and extra>2500
    a1=old.supplements(1)
    assert np.all(a1==a1[0])
    v=core[188:,:1001]
    cap=F(int((2*v.sum(axis=1)-v[:,0]-v[:,-1]).max()),4000)
    assert cap<=12324
    lower=a1[0,880:1000]+a1[0,881:1001]-2*(12324+40)
    assert np.min(lower)>0
    strip=sum(F((i+493)*int(l),32000*1169*mu) for i,l in enumerate(lower,880))
    assert strip>2570
    fourth=volume(rate)
    assert fourth['floor']>=5800
    d=np.maximum(0,3450-8*np.arange(2*n+1,dtype=np.int64))
    delta=d*d*104000//(4*1497*561)
    assert int(delta.sum())==53154744
    X=Z=np.full_like(core,s)
    R=s
    for i in range(41):
        M=R*unit//rate
        assert 0<M<=4*s and 0<X.min()<=X.max()<=4*s
        assert 0<Z.min()<=Z.max()<=4*s
        I=old.primitive(X)
        x=old.ordinary(I,M,plans[0])
        z=old.ordinary(I,M,plans[1])
        x[:,:n+1]+=4*a0-deduct
        x[:,n+1:]+=delta
        z[:,n+1:]+=delta
        gain=old.extra_mass(X,Wg)
        r=old.mass(old.primitive(Z),M,plans[2],G,W)+gain-lowcharge+2500+5800-price['ceiling']
        if i==40:break
        X,Z,R=(x-1600)*unit//(4*rate),(z-1600)*unit//(4*rate),(r-320)*unit//rate
    old.verify_profile(X)
    a=np.arange(40,61,dtype=np.int64)[:,None]*10
    b=np.arange(120,451,dtype=np.int64)[None,:]
    B=278692*10**6+(1404124*b-75628*a)*1000+396183*b*b-50737*a*b+1743*a*a
    quadratic=int(np.min(B-1000*X[140:161,120:451]))
    assert quadratic>10**6
    j0=np.arange(9,38,dtype=np.int64)[:,None]
    v0=np.arange(86,dtype=np.int64)[None,:]
    gate=int(np.min(290000000-700000*j0+1560000*v0-X[109:138,:86]))
    assert gate>=0,gate
    rect=int(X[97:101,534:570].min())
    assert rect>=1040000000
    gaps=[int(np.min((a*unit-b*(4*rate))//(4*unit))) for a,b in [(x,X),(z,Z)]]
    gaps.append((r*unit-R*rate)//unit)
    print('rate',rate,'gain',gain,'charge',price['ceiling'],'gaps',gaps,'gate',gate,file=sys.stderr)
    assert max(M,R)<=2*s
    diff=mu-lam
    loss=sum([M*diff/mu,2*s*diff/(64*lam*mu),4*s*diff/(64*lam*mu),2*s*diff,2*s*(1/lam-1/mu)/8])
    loss+=200*F('1e-12')*2*s
    neg=F(1040*10**6)*2*F(80,1000)**2/(16*F('1.497')*F('.561')*8*1000**2)
    assert neg<F(1,8) and loss<10
    surplus=min(min(gaps[:2])-F(149399,400)-neg,gaps[2]-F(25625,96))-10
    assert surplus>0,(gaps,surplus)
    gl,gh=log_bounds(1/lam)
    idx=math.isqrt(int(8*gl*10**20))
    assert F(idx,10**10)**2<8*gl<=8*gh<F(idx+1,10**10)**2
    witness=dict(rectangle_minimum=rect,fourth_floor=fourth['floor'],fourth_profile_gap=profile(X),
                 gate_gap=gate,strip_sum=int(a0.sum()),core=old.stats(X-core,M),removal=int(deduct.sum()),
                 extension_cells=add,extension_cost=lowcharge,extra_cell_count=count,extra_margin_term=gain,
                 X=old.stats(X,M),Z=old.stats(Z,M),R=R,M=M,rate=rate,steps=40,node_margins=gaps,
                 shape=list(X.shape),status='PASS')
    algebra=dict(high_charge=price,fourth_volume=fourth,support=support(),quadratic_gap=quadratic,
                 strip_floor=extra//1,chord_floor=strip//1,core_cap=str(cap),omega_nodes=pts,
                 rate_loss_upper=str(loss),negative_loss=str(neg),remaining_lower=str(surplus),
                 coefficient_times_1e10=[idx,idx+1])
    return {'algebra':algebra,'witness':witness}

if __name__=='__main__':
    a=argparse.ArgumentParser()
    a.add_argument('rate',type=int)
    a.add_argument('--write-cpp',type=Path)
    args=a.parse_args()
    if args.write_cpp:cpp(args.rate,args.write_cpp)
    else:print(json.dumps(compare(args.rate,weights()),indent=2,sort_keys=True))
