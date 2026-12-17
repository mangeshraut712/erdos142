"""Explore comparison profiles when clipping the inactive window."""
from pathlib import Path
import inspect,sys
sys.path.insert(0,str(Path('../../certificates').resolve()))
import gate_volume as G
import numpy as np
import json
st=inspect.getsource(G.compare)
def replace(a,b):
    global st
    assert st.count(a)==1,a
    st=st.replace(a,b)
replace('560681<=rate<=560700','560681<=rate<=560730')
replace('d=np.maximum(0,3450-8*np.arange(2*n+1,dtype=np.int64))','d=np.where(np.arange(2001)<590,3450-4*np.arange(2001,dtype=np.int64),0)')
replace('delta=d*d*104000//(4*1497*561)','delta=d*d*100000//(1497*561)')
replace('53154744','395253479')
replace('X[97:101,534:570]','X[95:101,500:570]')
replace('1040000000','1000000000')
replace('1040*10**6','1000*10**6')
replace('    assert surplus>0,(gaps,surplus)','    print("reserve",float(surplus),"cap",quadratic,"rect",rect,flush=True)')
replace('    old.verify_profile(X)', '    np.savez("replay/clip_%d"%rate,X=X,Z=Z,R=R);old.verify_profile(X)')
replace('    assert quadratic>10**6','    print("q",quadratic,flush=True)')
replace('    assert gate>=0,gate','    print("g",gate,flush=True)')
replace('    assert rect>=1000000000','    print("r",rect,flush=True)')
replace('    assert cap<=12324','    print("c",cap,flush=True)')
ctx=vars(G).copy()
exec(st,ctx)
if __name__=='__main__':
    f=Path('replay/clip_weights.npz')
    if not f.exists():
        Wg,count,add=G.weights()
        np.savez(f,Wg=Wg,count=count,add=add)
    v=np.load(f)
    initial=(v['Wg'],int(v['count']),int(v['add']))
    for rate in map(int,sys.argv[1:]):
        print('candidate',rate,flush=True)
        out=ctx['compare'](rate,initial)
        Path('replay/clip_%d.json'%rate).write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
