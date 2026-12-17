import itertools,z3
def test(m,lo,hi,step=1):
    ids=list(range(m))
    us=range(lo,hi+1)
    b={(i,u):z3.Bool('x%d_%d'%(i,u)) for i in ids for u in us}
    s=z3.Solver()
    s.set(timeout=2000)
    for i in ids:
        for u,v,w in itertools.combinations(us,3):
            if u+w==2*v:s.add(z3.Or(*[z3.Not(b[i,a]) for a in (u,v,w)]))
        for u,v in itertools.product(us,repeat=2):
            e=u-v
            if abs(e)>=5:
                s.add(z3.Or(z3.Not(b[i,u]),z3.Not(b[(i+e)%m,v])))
    for i,j in itertools.product(ids, repeat=2):
        for u,v,w in itertools.product(us,repeat=3):
            e=2*v-u-w
            if abs(e)<5:continue
            k=(e+2*j-i)%m
            if k<i:continue
            s.add(z3.Or(z3.Not(b[i,u]),z3.Not(b[j,v]),z3.Not(b[k,w])))
    s.add(z3.PbGe([(v,1) for v in b.values()],2*m+step))
    r=s.check()
    if r==z3.sat:
        md=s.model()
        print('SUCCESS',m,lo,hi,[[u for u in us if md[b[i,u]]] for i in ids],flush=True)
        return True
    print(m,lo,hi,r,flush=True)
    return False
if __name__=='__main__':
 for hi in range(3,9):
    for m in range(2,15):
        if test(m,0,hi):break
