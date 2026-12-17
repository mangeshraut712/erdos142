import itertools,z3,math
def test(p,q,R=4,K=2):
    ids=list(range(R*q))
    b=[z3.Bool('u%d'%i) for i in ids]
    s=z3.Solver()
    s.set(timeout=3000)
    s.add(b[0])
    for i in ids:
        for j in ids:
            for k in range(i,len(b)):
                e=i+k-2*j
                if not e:
                    if k!=i and (j-i)%q==0:s.add(z3.Or(~b[i],~b[j],~b[k]))
                elif abs(e)>=5*p and e%p==0:s.add(z3.Or(~b[i],~b[j],~b[k]))
    s.add(z3.PbGe([(v,1) for v in b],K*q+1))
    r=s.check()
    if r==z3.sat:
        md=s.model()
        print('SUCCESS',p,q,R,[i for i in ids if md[b[i]]],flush=True)
        return True
    print(p,q,R,r,flush=True)
    return False
if __name__=='__main__':
 for R in (4,5,8,10):
    for q in range(2,17):
        for p in range(q-1,q//2,-1):
            if 3*p<=2*q:break
            if math.gcd(q,p)==1:
                if test(p,q,R):break
