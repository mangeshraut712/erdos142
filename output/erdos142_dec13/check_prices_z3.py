"""Second exact check of the length-price lemma using linear integer arithmetic."""
import z3

def prove(i,kind):
    one=z3.RealVal(1)
    ratios=[one*146075/100000,one*146075/100000,one*146744/100000]
    inc=[one*j/100000 for j in [100582,100490,98928]]
    surcharge=[one*j/100000 for j in [16880,18306,17036]]
    length=ratios[i]
    rate=-inc[i]
    height=23
    values=[]
    spent=[]
    S=z3.Solver()
    for h in range(-1,height):
        phase=(i-h)%3
        for typ in range(2):
            u=length if typ==0 else length*(ratios[phase]*ratios[0]/2-one/10000000)
            cost=rate if typ==0 else rate+surcharge[phase]
            k=z3.Int("count_%d_%d"%(h,typ))
            S.add(k>=0)
            if h==0 and typ==kind:
                S.add(k<=1)
                goal=2*u
                budget=goal*cost+one/1000
            values.append(u*k)
            spent.append(u*k*cost)
        length=length/ratios[(phase-1)%3]
        rate=rate+inc[(phase-1)%3]
    # Relax all older contributions to a single real quantity.
    tail=z3.Real("older")
    S.add(tail>=0, z3.Sum(values)+tail>=goal, z3.Sum(values)+tail<=goal+one/10**12)
    S.add(z3.Sum(spent)+tail*rate < budget)
    S.set(timeout=30000)
    result=S.check()
    if result!=z3.unsat:
        raise ArithmeticError(result)
    print("Rational mixed integer test",i,kind,result,flush=True)
if __name__=="__main__":
    for i in range(3):
        for kind in range(2):
            prove(i,kind)
