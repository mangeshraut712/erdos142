"""Private finite checks of the induced graph and its two cap filtrations."""
from collections import Counter,defaultdict
from itertools import product,combinations
from math import prod
from random import Random
import json


M=14
T=(0,1,3,4)
R=max(T)+1
labels={sum(v*3**i for i,v in enumerate(x)):x
        for x in product(range(2),repeat=3)}
F=tuple(labels)
K={(x,y):prod(1+int(i==j) for i,j in zip(labels[x],labels[y]))
   for x,y in product(F,repeat=2)}
den=sum(K.values())
cap=max(sum(w for (x,y),w in K.items() if x+y==s) for s in range(2*M))
edges={d:[(x,x+d) for x in F if x+d in labels] for d in range(-M,M+1)}


def source(e,i,l):
    return e[1] if i==l else e[0]


def payload(e,i,l):
    return (l-i)*e[0]+i*e[1]


def caps(l,out):
    for i in range(l+1):
        average=Counter()
        for u,v in product(edges,repeat=2):
            total=Counter();pair_indices=defaultdict(set)
            for x,y in product(edges[u],edges[v]):
                s=payload(x,i,l)+payload(y,i,l)
                assert x not in pair_indices[s]
                pair_indices[s].add(x)
                w=K[source(x,i,l),source(y,i,l)]
                total[s]+=w;average[s]+=w
            assert max(total.values(),default=0)<=cap
            out["fixed_shift_caps"]+=len(total)
        assert sum(average.values())==len(F)**2*den
        assert max(average.values())<=cap*len(F)**2
        out["averaged_caps"]+=len(average)


def graph(l,ds,rho,out):
    rows=defaultdict(list);all_sites=set();intended=set()
    def add(header,index,value,x,u):
        a,b=header
        label=a+(2*l+1)*(b+(2*l+1)*(index+(2*l*R+1)*value))
        assert label<(2*l+1)**2*(2*l*R+1)*(l*M+1)
        assert label not in all_sites
        all_sites.add(label)
        rows[header].append((label,index,value,x,u))
        return label
    root={x:add((0,0),l*rho[x],l*x,x,None) for x in F}
    for u,d in zip(T,ds):
        for x,z in edges[d]:
            A=[root[x]];C=[root[z]];B=[]
            for i in range(1,l):
                A.append(add((i,0),(l-i)*rho[x]+i*u,l*x,x,u))
                C.append(add((0,i),(l-i)*rho[z]+i*u,l*z,z,u))
            for i in range(l+1):
                B.append(add((l-i,i),l*u,payload((x,z),i,l),source((x,z),i,l),u))
            A.append(B[0]);C.append(B[-1])
            intended.update([tuple(sorted(path)) for path in (A,B,C)])
    actual=set()
    for a,b in combinations(sorted(all_sites),2):
        seq=tuple(a+i*(b-a) for i in range(l+1))
        if all(z in all_sites for z in seq):actual.add(seq)
    assert actual==intended
    out["tested_graphs"]+=1
    out["induced_progressions"]+=len(actual)


    for header,row in rows.items():
        masses=Counter();unique={};partners={};groups=defaultdict(set)
        for a,b in product(row,repeat=2):
            total=(a[1]+b[1],a[2]+b[2])
            assert a[0]+b[0] not in unique or unique[a[0]+b[0]]==total
            unique[a[0]+b[0]]=total
            masses[total]+=K[a[3],b[3]]
            if sum(header)==l:
                key=(a[0],total)
                assert key not in partners
                partners[key]=b[0]
                out["disjoint_edge_pairs"]+=1
            else:
                key=(a[3],a[2]+b[2])
                groups[key].add(b[3])
        assert all(len(s)==1 for s in groups.values())
        out["disjoint_root_groups"]+=len(groups)
        n=len(row)
        for trial in range(min(7,n+1)):
            S=row[trial::2] if trial<n else row
            H=sum(K[a[3],b[3]] for a,b in product(S,repeat=2))
            assert H*len(F)**2>=den*len(S)**2
            assert H<=len({a[0]+b[0] for a,b in product(S,repeat=2)})*max(masses.values())
            out["row_inequalities"]+=1


def palette(q,r,out):
    nums=Counter({0:1})
    # Count ordered pairs at fixed sum vector and squared distance.
    for s in product(range(2*q-1),repeat=r):
        nums=Counter({0:1})
        for v in s:
            nxt=Counter()
            for x in range(q):
                if 0<=v-x<q:
                    for t,w in nums.items():nxt[t+(2*x-v)**2]+=w
            nums=nxt
        assert max(nums.values())<=2000*q**(r-2)
        out["palette_sum_data"]+=len(nums)


def main():
    out=Counter()
    assert den==6**3 and cap==2**3 and max(K.values())==2**3
    for x in F:assert sum(K[x,y] for y in F)*len(F)==den
    for s in range(2*R):
        pairs=[(x,y) for x,y in combinations(T,2) if x+y==s]
        assert len({u for p in pairs for u in p})==2*len(pairs)
        assert sum(2*x==s for x in T)<=1
        out["label_matchings"]+=1
    for l in range(2,7):caps(l,out)
    rng=Random(142514)
    shifts=[d for d in range(1,M) if edges[d]]
    for l in range(2,7):
        for _ in range(12):
            ds=[u*rng.choice([-1,1]) for u in rng.sample(shifts,len(T))]
            rho={x:rng.randrange(R) for x in F}
            graph(l,ds,rho,out)
    palette(2,8,out)
    print(json.dumps(dict(out),indent=2,sort_keys=True))


if __name__=="__main__":main()

