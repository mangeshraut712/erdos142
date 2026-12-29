from fractions import Fraction as Q
from collections import Counter
from higher import example4
from itertools import zip_longest
from math import log
from pathlib import Path
from catalog import bits

def proof(cost,fee,weights):
    # Certify a claimed optimum independently by residual edge allocation.
    # Scan supports in order of eligible support size, shortest first.
    # The returned count is the number of subproblems visited.
    nodes=0
    def branch(bound,available,edges):
        nonlocal nodes
        nodes+=1
        if bound<=0:return
        used=Counter()
        deg=Counter()
        for x,q in sorted(edges,key=lambda a:(a[0]&available).bit_count()):
            A=list(bits(x&available))
            delta=min([q]+[fee-used[i] for i in A])
            bound-=delta
            if bound<=0:return
            for i in A:
                used[i]+=delta
                deg[i]+=q
        v=max(deg,key=lambda i:(deg[i],i))
        if deg[v]<=fee:
            return
        return v
    # A leaf with no beneficial variable can certify only when the
    # value of keeping every remaining site is at least the target.
    def verify(goal,U,E):
        if goal<=0:return
        assert sum(q for _,q in E)>=goal
        i=branch(goal,U,E)
        if i is None:return
        a=1<<i
        verify(goal,U^a,E)
        verify(goal-fee,U^a,[pair for pair in E if not pair[0]&a])
    union=0
    for x,_ in weights:union|=x
    verify(cost,union,weights)
    return nodes

def main():
    stat=Counter();top={};last=None
    for line,row in zip_longest(open('costs'),open('instances')):
        k,n,t,B,e,fee,D,raw,value,Z,node=map(int,line.split())
        data=list(map(int,row.split()))
        assert data[:7]==[k,n,t,B,e,fee,D] and 2*data[7]+8==len(data)
        E=list(zip(data[8::2],data[9::2]))
        assert not Z&~B and all(x.bit_count()==k and q>0 and not x&~B for x,q in E)
        assert fee*Z.bit_count()+sum(q for x,q in E if not x&Z)==value+e*D
        assert sum(q for _,q in E)==raw+e*D
        if value:
            stat[k,'nodes']+=proof(value+e*D,fee,E)
        else:
            assert all(q==D for x,q in E[:e]) and sum(q for x,q in E[e:])==0
            assert max(sum(q for x,q in E if x>>i&1) for i in bits(B))<=fee
        stat[k,'cases']+=1;stat[k,'empty']+=raw==0
        stat[k,'repair']+=raw>value
        top[k]=max(top.get(k,(Q(-1),)),(Q(value,D*e),n,t,B,e))
        if k!=last and last is not None:print('certified',last,top[last],flush=True)
        last=k
    print('certified',last,top[last],flush=True)
    print(stat)
    example4()
if __name__=='__main__':main()
