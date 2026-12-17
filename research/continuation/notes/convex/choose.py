"""Find a suitable rational finite support. Discovery, not proof."""
from ramp import *
from pathlib import Path
rho=.055
kap=.28
cut=.65
profile=stdprof(rho,0.,cut*1.414)
def planar(rows):
    return np.unique(np.rint(rows*1e6).astype(int),axis=0)/1e6
def good(plane,pts,slack=2.e-6):
    return np.max(plane[0]+plane[1]*pts[:,0]+plane[2]*pts[:,1]-pts[:,2])<=-slack
def cascade(q,steps=2,cap=10):
    r,t=s.mesh(90)
    oldq=planar(s.combine(q))
    current=oldq.copy()
    path=[]
    for step in range(steps):
        current=s.prune(current,s.domain)
        oldh=hull(current,profile,kap)
        candidates=planar(feasible(current,q,profile,kap,slack=1.2e-5))
        new=np.asarray([x for x in candidates if good(x,oldh) and good(x,s.static())])
        proposed=s.prune(np.r_[current,new],s.domain)
        proposed=simple(proposed,r,t,eps=2.e-7,cap=cap)
        path.append(proposed)
        current=planar(np.r_[proposed,current])
    # Reduce the number of planes while maintaining transfer of the remaining ones.
    used=planar(np.vstack([oldq]+path))
    def valid(used):
        m=hull(used,profile,kap)
        return all(good(x,m,1.1e-6) for x in used if not any((x==s.Drows).all(axis=1)))
    summary=lambda z:np.mean(s.calc(z,r,t))
    assert valid(used),q
    peak=summary(used)
    while True:
        ids=sorted((peak-summary(np.delete(used,i,axis=0)),i) for i,x in enumerate(used) if not any((x==s.Drows).all(axis=1)))
        ok=False
        for loss,i in ids:
            if loss>1.e-5:break
            tmp=np.delete(used,i,axis=0)
            if valid(tmp):
                used=tmp
                ok=True
                break
        if not ok:break
    final=[np.rint(1e6*x).astype(int).tolist() for x in used if not any((x==s.Drows).all(axis=1))]
    print(q,len(final),peak-summary(used),min(np.min(np.array(x)) for x in final),flush=True)
    return final
if __name__=='__main__':
    data=[]
    for p,v in old:
        data.append([int(p*1e6+.1),cascade(p)])
    Path('~candidate.json').write_text(json.dumps(data,indent=2)+'\n')
