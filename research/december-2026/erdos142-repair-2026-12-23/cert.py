"""Self-contained residual bounds for common deletion and fixed price."""
from collections import Counter
from itertools import combinations
from catalog import bits
from fractions import Fraction as F
from objective import terms
from cases import weighted

def setup(n):
    if n==58:
        B=269634868012891631
        _,E,H=list(weighted(5,n,B,n))[46]
        return B,85,6,46,{47:[(x,int(w*6)) for x,w in (E|H).items()]}
    B={49:555244782352511,50:1110498154379391}[n]
    E,H=terms(n,B)
    D=22 if n==49 else 2
    fee=180 if n==49 else 17
    return B,fee,D,len(E),{t:[(x,D) for x in E]+[(x,D//2) for x in H[t]] for t in range(1,n)}

def tree(n,targets,threshold,limit=20000,form=False):
    B,v,D,e,F=setup(n)
    nodes=0
    def walk(Z,U):
        nonlocal nodes
        nodes+=1
        if nodes>limit:raise ValueError('node limit')
        bestv=[]
        for t in targets:
            W=[(x,w) for x,w in F[t] if not x&Z]
            value=v*Z.bit_count()+sum(w for x,w in W)-D*e
            if value<threshold:continue
            d=Counter()
            for x,w in W:
                for i in bits(x&U):d[i]+=w
            gain={i:D0-v for i,D0 in d.items() if D0>v}
            low=value-sum(gain.values())
            if low>=threshold:return (t,low,value,tuple(gain.items()),Z,U)
            bestv.append((low,t,gain))
        if not bestv:raise ArithmeticError(Z)
        bestv.sort(reverse=True)
        candidates=Counter()
        for low,t,gain in bestv:
            for x,g in gain.items():candidates[x]+=g/(threshold-low)
        i=max(candidates,key=candidates.get)
        x=1<<i
        return (i,walk(Z|x,U^x),walk(Z,U^x))
    try:return nodes if False else (walk(0,B),nodes)
    except ArithmeticError as ex:return None,(nodes,list(bits(ex.args[0])))

def trials():
    for n,h,S in [(49,694,[15,17,47,48,16,14,19,18]),(50,67,[49,47,48,15,17]),(58,382,[47])]:
        print(n,h)
        for l in range(1,len(S)+1):
            T,c=tree(n,S[:l],h)
            print(S[:l],c)
if __name__=='__main__':trials()
