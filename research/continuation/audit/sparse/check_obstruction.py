#!/usr/bin/env python3
"""Private exact finite checks for the induced-set sharpness construction."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations
import json

P_CHECK = 101
INV = [pow(v,-1,P_CHECK) if v else None for v in range(P_CHECK)]

def rank(rows):
    """Sparse elimination mod 101. Four rows of norm 2 have minors ≤16."""
    basis={}
    for row in rows:
        vector=dict(row)
        while vector:
            pivot=min(vector)
            scale=vector[pivot]
            if pivot not in basis:
                unit=INV[scale]
                basis[pivot]={i:c*unit%P_CHECK for i,c in vector.items()}
                break
            for i,c in basis[pivot].items():
                val=(vector.get(i,0)-scale*c)%P_CHECK
                if val:
                    vector[i]=val
                elif i in vector:
                    del vector[i]
    return len(basis)


def pattern_check():
    answer=Counter()
    slots=[]
    old_neighbours=[set() for i in range(12)]
    spec=[(j,4+2*j,(j+1)%4,5+2*j) for j in range(4)]
    for row in spec:
        for i,j in combinations(row,2):
            old_neighbours[max(i,j)].add(min(i,j))
    def visit(w):
        t=len(slots)
        if t==12:
            rows=[{slots[a]:1,slots[b]:1,slots[c]:-1,slots[d]:-1} for a,b,c,d in spec]
            q=rank(rows)
            assert all(len(row)==4 for row in rows)
            assert (q==4 and w==12) or w-2*q<=3,(w,q,slots)
            answer[f"rank_{q}_sites_{w}"]+=1
            return
        taken={slots[j] for j in old_neighbours[t]}
        for value in range(w+1):
            if value in taken:
                continue
            slots.append(value)
            visit(w+(value==w))
            slots.pop()
    visit(0)
    assert answer["rank_4_sites_12"]==1

    # In the generic trace assignment, a prescribed sum has exactly two
    # pair representations among the twelve slots as an identity.
    x=[tuple(int(i==j) for i in range(8)) for j in range(8)]
    labels=x[:4]
    targets=x[4:]
    for t in range(4):
        for j in (t,(t+1)%4):
            labels.append(tuple(a-b for a,b in zip(targets[t],x[j])))
    assert len(set(labels))==12
    for t,r in enumerate(targets):
        representations={(i,j) for i,j in combinations(range(12),2)
                         if tuple(a+b for a,b in zip(labels[i],labels[j]))==r}
        assert representations=={(t,4+2*t),((t+1)%4,5+2*t)}
    return dict(identification_patterns=sum(answer.values()),rank_frequencies=dict(answer),
                generic_forced_sum_identities=8)


def witness_check(P):
    counts=Counter()
    residues=set(range(P))
    for A in combinations(range(P),2):
        for B in combinations(sorted(residues-set(A)),3):
            counts["injections_up_to_reordering"]+=1
            sols={}
            for v in range(P):
                U=[(x,y) for x,y in combinations(B,2) if (x+y)%P==v]
                W=[(x,y) for x in A for y in B if (x+y)%P==v]
                if len(U)==1 and len(W)==1 and sum(A)%P!=v:
                    assert len(set(U[0]+W[0]))==4
                    sols[v]=U+W
            if not sols:
                continue
            counts["nonempty_candidate_families"]+=1
            counts["candidate_residues"]+=len(sols)
            all_low={2*x for x in A+B}
            for mask in range(1,1<<len(sols)):
                selected=[x for i,x in enumerate(sols) if mask>>i&1]
                high={v+i*P for v in selected for i in (0,1)}
                if high&all_low:
                    counts["high_low_collision_trials"]+=1
                    continue
                labels=all_low|high
                marked={tuple(sorted((2*x,2*y,x+y))) for v in selected for x,y in sols[v]}
                assert len(marked)==2*len(selected)
                actual={(x,y,z) for x,y,z in combinations(sorted(labels),3) if x+z==2*y}
                assert marked<=actual
                removed={x for e in actual-marked for x in e}
                retained=[e for e in actual if not set(e)&removed]
                assert all(e in marked for e in retained)
                assert all(any(x in {2*y for y in B} for x in e) for e in retained)
                counts["lift_and_cleanup_trials"]+=1
                counts["retained_progressions"]+=len(retained)
    return dict(counts)


def parameter_check():
    # For u=2^s use tau=e^{-u}≤1/u² and log(4u³)≤2+3s.
    # The factor 2 sqrt(x)|log x|/(1+x) is ≤2 since
    # e^{v/2}≥1+v/2+v²/8 ≥ v for v=|log x|≥0.
    results=[]
    for delta,K in ((F(1,2),10),(F(1,10),100),(F(1,100),1000),(F(1,1000),10**9)):
        eps=delta/100
        for s in range(10,50):
            u=2**s
            c=u**4
            # e^u≥u^8/8! supplies an elementary bound even for a=2c tau.
            tau_max=F(40320,u**8)
            if not (2*c*tau_max*(2+tau_max)<1 and c*eps**2/8>2*(1+u)
                    and c*eps**3/8>3 and c>4/eps**2):
                continue
            lhs=(1-3*eps)*(1-eps)**2*(1-delta/4)/(1+tau_max)
            rhs=(1-delta)*(1+F(2,u))**2+F(K,u*u)
            if lhs<=rhs:
                continue
            zhigh_max=1+(1+eps)*tau_max
            entropy_min=2*(1-F(2+3*s,u))-(1+eps)*zhigh_max
            penalty_max=(1-delta/4)*zhigh_max
            if entropy_min>penalty_max:
                results.append(dict(delta=str(delta),K=K,s=s,u=u))
                break
        else:
            raise ValueError("parameter search failed")
    return results

if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Enable Python assertions.")
    data=pattern_check()
    data["parameter_checks"]=parameter_check()
    data["witness_trials"]={str(P):witness_check(P) for P in (7,11,13)}
    print(json.dumps(data,indent=2,sort_keys=True))

