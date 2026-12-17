"""Private exact tests of the translated-fiber graph and the two filtrations."""
from collections import Counter,defaultdict
from itertools import product,combinations
from random import Random
from fractions import Fraction as F
from math import prod
import json


digits={a+3*b:(a,b) for a,b in product(range(2),repeat=2)}
C=tuple(digits)
X=(0,1,3,4)
R=5
P=7
T=(0,1,3,4)
U=5
N_X=len(X)
K={(a,b):prod(1+int(u==v) for u,v in zip(digits[a],digits[b])) for a,b in product(C,repeat=2)}
Kmax=max(K.values())
cap=max(sum(K[a,b] for a,b in product(C,repeat=2) if a+b==s) for s in range(2*R))
den=sum(K.values())


def averages(result):
    shifts=list(range(-R,R+1))
    allowed={d:[c for c in C if c+d in C] for d in shifts}
    for l in range(2,7):
        for i in range(l+1):
            weight=Counter()
            for d,e in product(shifts,repeat=2):
                blocks=defaultdict(list)
                for c,b in product(allowed[d],allowed[e]):
                    s=l*(c+b)+i*(d+e)
                    a,v=(c,b) if i<l else (c+d,b+e)
                    blocks[s].append((K[a,v],{c,c+d,b,b+e}))
                    weight[s]+=K[a,v]
                for pairs in blocks.values():
                    assert sum(w for w,tags in pairs)<=cap
                    counts=Counter(c for _,tags in pairs for c in tags)
                    assert max(counts.values())<=4
                    assert all(sum(bool(tags&t) for _,t in pairs)<=13 for _,tags in pairs)
                    result['dependency_groups']+=len(pairs)
            assert sum(weight.values())==len(C)**2*den
            assert max(weight.values())<=len(C)**2*cap
            result['index_shift_averages']+=len(weight)


def graph(l,rng,result):
    M=11
    shifts={u:(rng.choice([-1,1])*h,rng.randrange(-2,3)) for u,h in zip(T,rng.sample(range(1,5),4))}
    trans={c:rng.randrange(P) for c in C}
    root_label={(c,x):rng.randrange(U) for c in C for x in X}
    root=set(root_label)
    H=(2*l+1)**2;A=2*l*U+1;B=18*l
    labels=set();intent=set();rows=defaultdict(list)
    def add(header,b,s,t,c):
        r,m=header
        num=r+(2*l+1)*m+H*(b+A*(s+B*t))
        assert num not in labels and 0<=num<H*A*B*2*l*P
        assert (num%H==0)==(header==(0,0))
        labels.add(num)
        rows[header].append((num,b,s,t,c))
        return num
    orig={}
    for c,x in root:
        b=root_label[c,x]
        orig[c,x]=add((0,0),l*b,l*c,l*(x+trans[c]),c)
        for j in (1,2):
            w=F(orig[c,x],H*A*l*3**j)%1
            assert w==((c+F(b,A))/3**j)%1
            result['root_phase_identities']+=1
    groups=defaultdict(Counter)
    for u,(h,d) in shifts.items():
        for c,x in root:
            v=c+d;z=(x+h)%M
            if (v,z) not in root:continue
            assert z==x+h
            a,b=x+trans[c],z+trans[v]
            ab=[orig[c,x]]
            ac=[orig[v,z]]
            for i in range(1,l):
                ab.append(add((i,0),(l-i)*root_label[c,x]+i*u,l*c,l*a,c))
                ac.append(add((0,i),(l-i)*root_label[v,z]+i*u,l*v,l*b,v))
            bc=[]
            for i in range(l+1):
                s=l*c+i*d
                t=(l-i)*a+i*b
                assert t-((l-i)*trans[c]+i*trans[v])==l*x+i*h
                bc.append(add((l-i,i),l*u,s,t,c if i<l else v))
                groups[u,c,i][t]+=1
                result['translated_interpolations']+=1
            ab.append(bc[0]);ac.append(bc[-1])
            intent.update(tuple(sorted(path)) for path in [ab,ac,bc])
    assert all(max(counter.values())==1 for counter in groups.values())
    actual=set()
    for a,b in combinations(sorted(labels),2):
        p=tuple(a+(b-a)*i for i in range(l+1))
        if all(v in labels for v in p):actual.add(p)
    assert actual==intent
    result['induced_progressions']+=len(actual)
    result['translated_graphs']+=1

    for row in rows.values():
        truth={};mass=Counter()
        for a,b in product(row,repeat=2):
            sums=tuple(a[j]+b[j] for j in range(1,4))
            assert truth.setdefault(a[0]+b[0],sums)==sums
            mass[sums]+=K[a[4],b[4]]
        for cut in [row,row[1::2],row[::3]]:
            w=sum(K[a[4],b[4]] for a,b in product(cut,repeat=2))
            assert w*len(C)**2>=den*len(cut)**2
            assert w<=max(mass.values())*len({a[0]+b[0] for a,b in product(cut,repeat=2)})
            result['row_pair_bounds']+=1


def translations(result):
    # Repeated labels and every overlap pattern are included.
    for l in range(2,7):
        for i in range(l+1):
            types=set()
            for a,b,c,d in product(C,repeat=4):
                coeff=Counter()
                for u,w in [(a,l-i),(b,i),(c,l-i),(d,i)]:
                    coeff[u]+=w
                types.add(tuple(sorted(w for w in coeff.values() if w>0)))
            for weights in types:
                assert sum(weights)==2*l
                counts=Counter(sum(w*x for w,x in zip(weights,vals))
                               for vals in product(range(P),repeat=len(weights)))
                assert max(counts.values())<=P**(len(weights)-1)
                result['translation_distributions']+=1


def main():
    result=Counter()
    averages(result)
    translations(result)
    rng=Random(142700)
    for l in range(2,7):
        for _ in range(10):graph(l,rng,result)
    print(json.dumps(dict(result),sort_keys=True,indent=2))


if __name__=='__main__':main()

