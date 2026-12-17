"""Rerun the dual witness with the extra strip at negative coordinates.

Both update implementations are obtained by checked source substitutions
to the previous local replay. The C++ calculation also directly tests the
lower corners of the new profile rectangle.
"""
import argparse,inspect,sys,json
from fractions import Fraction as F
from pathlib import Path
import third_cert as prior
from third_cert import np,old
assert __debug__
RATE=560681

def cpp_replay(path):
    prior.RATE=RATE
    prior.cpp_replay(path)
    st=path.read_text()
    def replace(a,b):
        nonlocal st
        assert st.count(a)==1,a
        st=st.replace(a,b)
    replace('x[i]+=a0.shift[i];',r'''x[i]+=a0.shift[i];
            const I r=i%cols-(N+1);
            if (r>=0 && 4*r<=1725) {
                const I d=1725-4*r;
                const I delta=quotient(Wide(104000)*d*d,1497*561);
                x[i]+=delta;
                z[i]+=delta;
            }''')
    replace('            strip_tests(X);',r'''            strip_tests(X);
            I rect=2*B;
            for(I i=J-3;i<=J;++i)for(I j=534;j<=569;++j)
                rect=std::min(rect,X[i*cols+j]);
            require(rect>=1040000000);''')
    replace('            print_list("X",sx);',r'''            print_list("X",sx);
            std::cout << "  \"rectangle_minimum\": " << rect << ",\n";''')
    path.write_text(st)

def run():
    st=inspect.getsource(prior.run)
    def replace(a,b):
        nonlocal st
        assert st.count(a)==1,a
        st=st.replace(a,b)
    replace('x[:,:n+1]+=4*a0-d0','''x[:,:n+1]+=4*a0-d0
        d=np.maximum(0,3450-8*np.arange(2*n+1,dtype=np.int64))
        delta=d*d*104000//(4*1497*561)
        for A in (x,z):A[:,n+1:]+=delta''')
    replace('(103583,4368,2616)','(103582,4368,2616)')
    replace('[442,469,478]','[444,472,484]')
    replace('witness=dict(fourth_floor=', '''rect=int(X[97:101,534:570].min())
    assert rect>=1040000000
    witness=dict(rectangle_minimum=rect,fourth_floor=''')
    context=vars(prior).copy()
    context.update(RATE=RATE)
    exec(st,context)
    out,details=context["run"]()
    mu=F(RATE,10**6)+F(1,10**9)
    assert mu<F(561,1000)
    loss=F(1040*10**6)*2*F(80,1000)**2/(16*F('1.497')*F('.561')*8*1000**2)
    assert loss<F(1,8)
    assert F(444)-F(149399,400)-loss-10>60
    details['chord_loss']=str(loss)
    details['remaining_margin_strict']=60
    return out,details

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
