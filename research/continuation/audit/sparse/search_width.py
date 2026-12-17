"""Exploratory real-alphabet test across periodic high labels."""
from itertools import product

def constraints(k,M,signs=None):
    if signs is None:
        signs = [s for s in product((-1,0,1),repeat=k-2) if any(s)]
    for s in signs:
        p = [0,0]
        for e in s:
            p.append(2*p[-1]-p[-2]+e)
        if max((p[j]-p[i]-1)/(j-i) for i in range(k) for j in range(i+1,k)) >= min(
          (p[j]-p[i]+1)/(j-i) for i in range(k) for j in range(i+1,k)):
            continue
        for x,d in product(range(M),repeat=2):
            residues = [(x+i*d+p[i])%M for i in range(k)]
            yield p,residues

def code(k,low,width,verbose=False):
    failures = 0
    for p,ii in constraints(k,len(low)):
        L = [p[i]+low[u] for i,u in enumerate(ii)]
        U = [L[i]+width[u] for i,u in enumerate(ii)]
        delta = max((L[j]-U[i])/(j-i) for i in range(k) for j in range(i+1,k))
        gamma = min((U[j]-L[i])/(j-i) for i in range(k) for j in range(i+1,k))
        if delta < gamma-1e-8:
            failures += 1
            if verbose:print("bad",p,ii,delta,gamma)
    return failures

if __name__=='__main__':
    for k in range(3,8):
        print(k,code(k,[0,.2],[.8,.4],k==4))

def solve(k,M,den=60,lower=0,timeout=5000,spread=False):
    import z3 as z
    L=[z.Int("l%d"%i) for i in range(M)]
    U=[z.Int("u%d"%i) for i in range(M)]
    S=z.Optimize()
    S.set(timeout=timeout)
    for i in range(M):
        S.add(L[i]>=0,U[i]<=den,U[i]>L[i])
        if spread:S.add(U[i]-L[i]==U[0]-L[0])
    S.add(L[0]==0)
    objective=sum(U[i]-L[i] for i in range(M))
    S.add(objective>lower*den*M)
    S.maximize(objective)
    for p,ii in constraints(k,M):
        l=[p[i]*den+L[u] for i,u in enumerate(ii)]
        u=[p[i]*den+U[v] for i,v in enumerate(ii)]
        # y_i in [l_i,u_i) affine impossible iff a middle site
        # is strictly above/below the interpolation of every pair.
        S.add(z.Or([z.Or(
          (j-i)*l[h]>=(j-h)*u[i]+(h-i)*u[j],
          (j-i)*u[h]<=(j-h)*l[i]+(h-i)*l[j])
          for i in range(k) for h in range(i+1,k) for j in range(h+1,k)]))
    stat=S.check()
    if stat==z.unsat:return 'unsat'
    try:
        data=[(S.model()[a].as_long(),S.model()[b].as_long()) for a,b in zip(L,U)]
    except:return str(stat)
    assert code(k,[a/den for a,b in data],[(b-a)/den for a,b in data])==0
    return str(stat),data,sum(b-a for a,b in data)/(den*M)

