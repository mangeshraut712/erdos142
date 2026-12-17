"""Numerical selection of constant clipped upper edge below two."""
from clip_scan import st,G,np,sys,Path,json,inspect

def bonus(u):
    # u is a gap in 1e-3. Lower bound on integrand 1.003+t-.5
    # U1(r) is the larger bound on the last partial interval.
    ans=[]
    for i in range(2001):
        z=69000000+500000*u-80000*i
        raw=564000+1414*(i-1000)
        assert i>600 or raw<0
        h=max(0,z+1497*raw)
        def term(x):return x*x*(3009000000-1500000*u+x)
        if i<=600:
            ans.append((term(z)-term(h))//(12*1497*561*10**12))
        else:ans.append(0)
    assert min(ans)==0
    return np.array(ans,dtype=np.int64)
def candidate(st):
    def repl(a,b):
        nonlocal st
        assert st.count(a)==1,a
        st=st.replace(a,b)
    repl('def compare(rate,initial):','def compare(rate,initial,clip):')
    repl('    a0=old.supplements(0)','''    a0=old.supplements(0)
    state=(2*unit-492*n)-1497*old.grid+80*old.states*old.D
    trim=1000*clip
    a0[state<=2*trim+2400]=0''')
    repl('hh>=-2400','hh>=2*trim-2400')
    repl('delta=d*d*100000//(1497*561)','delta=bonus(clip)')
    repl('    assert int(delta.sum())==395253479','    print("bonus",int(delta.sum()),flush=True)')
    repl('    X=Z=np.full_like(core,s)','''    L=np.maximum(0,2*(trim-hh))-np.maximum(0,-hh)
    quad=np.where(hh<trim,175*((2*trim-hh)**2-np.maximum(0,hh)**2),0)
    X=Z=np.full_like(core,s)''')
    repl('(np.maximum(-hh,0)*(M-1240000000)+999999)//1000000','(L*(M-1260000000)+quad+999999)//1000000')
    repl('X[95:101,500:570].min()', '(X[92:101,460:570]-1000000*(np.arange(460,570)-500)).min()')
    repl('X[195:201,930:1001].min()', '(X[190:201,800:1001]-350000*(np.arange(800,1001)-1000)).min()')
    repl('"replay/clip_%d"%rate', '"replay/shift_%d_%d"%(rate,clip)')
    repl('    assert slack>0 and extra>2500','    assert slack>0 and extra>2500')
    ctx=vars(G).copy()
    ctx['bonus']=bonus
    exec(st,ctx)
    return ctx['compare']
compare=candidate(st)
if __name__=='__main__':
    v=np.load('replay/clip_weights.npz')
    initial=(v['Wg'],int(v['count']),int(v['add']))
    rate=int(sys.argv[1])
    for clip in map(int,sys.argv[2:]):
        print('rate',rate,'clip',clip,flush=True)
        out=compare(rate,initial,clip)
        Path('replay/shift_%d_%d.json'%(rate,clip)).write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
