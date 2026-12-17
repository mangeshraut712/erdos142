"""Exploratory ordinary-cut variation on top of the shifted upper edge.
Some earlier numeric supports need recomputation in this parameter range.
No certificate is claimed from these scans.
"""
import clip_grid as var
from clip_scan import G,np,sys,Path,json,inspect

def alter(st,a,b,p):
    old=G.old
    old.CUTS[0]=(a,b,-p)
    def adapt(text,x,y):
        assert x in text,x
        return text.replace(x,y)
    sup=inspect.getsource(old.supplements)
    sup=adapt(sup,'380970000-1097*h-80000*int(k)',f'{(a-111)*10**6-30000}-{b-400}*h-{p*1000}*int(k)')
    sup=adapt(sup,'784000000-697*h',f'784000000-{b-800}*h')
    support=vars(old).copy();support['RATE']=rate
    exec(sup,support)
    old.supplements=support['supplements']
    old.stats0=old.stats
    def stats(X,M):
        v,d=np.max(np.abs(np.diff(X,axis=0))),np.max(np.abs(np.diff(X[:,:1001],axis=1)))
        print('range',v,d,flush=True)
        return []
    old.stats=stats
    st=adapt(st,'492*n)-1497*old.grid+80*old.states',f'{a}*n)-{b}*old.grid+{p}*old.states')
    st=adapt(st,'old.verify_profile(X)','None')
    st=adapt(st,'assert strip>2570','print("high",int(strip),flush=True)')
    st=adapt(st,'X),\n                 gate_gap','X),\n                 gate_gap')
    st=adapt(st,'fourth_profile_gap=profile(X)','fourth_profile_gap=0')
    def bonus(u):
        # Lower linear integrand holds only for the selected state.
        data=[]
        for i in range(2001):
            z=(a+p-500+min(b-1500,0))*1000000+500000*u-p*1000*i
            raw=max(564000+1414*(i-1000),(a+p)*1000+b*(i-1000))
            h=max(0,z+b*raw)
            def term(x):return x*x*(3009000000-1500000*u+x)
            val=(term(z)-term(h))//(12*b*561*10**12) if z>0 and raw<=0 and i<=600 else 0
            data.append(val)
        return np.array(data,dtype=np.int64)
    var.bonus=bonus
    scope=vars(var).copy();scope['st']=st
    src=inspect.getsource(var.candidate)
    src=adapt(src,'492*n)-1497*old.grid+80*old.states',f'{a}*n)-{b}*old.grid+{p}*old.states')
    src=adapt(src,'"replay/shift_%d_%d"%(rate,clip)',f'"replay/aff_{a}_{b}_{p}_%d_%d"%(rate,clip)')
    exec(src,scope)
    return scope['candidate'](st)

if __name__=='__main__':
    v=np.load('replay/clip_weights.npz')
    initial=(v['Wg'],int(v['count']),int(v['add']))
    rate,a,b,p=map(int,sys.argv[1:5])
    engine=alter(var.st,a,b,p)
    for clip in map(int,sys.argv[5:]):
        print('rate',rate,'clip',clip,'params',a,b,p,flush=True)
        out=engine(rate,initial,clip)
