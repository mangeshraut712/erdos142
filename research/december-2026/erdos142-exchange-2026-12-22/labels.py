"""Exhaust the label masks and check pair frequencies by integer bitsets."""
from itertools import combinations

def match(w,h):
    q=0
    for j in range(h):
        a,b=(w>>(2*j))&1,(w>>(2*j+1))&1
        q|=(b+2*(a^b))<<(2*j)
    return q

def test(h):
    M=1<<(2*h);N=5*M-1
    labels=list(range(1,2*M));core=[]
    for w in range(M):
        u=match(w,h)
        f=(w+2*M,u+4*M,(w^u)+6*M)
        labels.extend(f)
        core.append(f)
    assert len(labels)==len(set(labels))==N and 0 not in labels
    block=[(x,y,x^y) for x,y in combinations(range(1,2*M),2) if y<x^y]
    assert 6*len(block)==(2*M-1)*(2*M-2)
    assert len({ab for F in block+core for ab in combinations(F,2)})==3*len(block+core)
    masks=8*M
    rows=[0]*masks
    columns={}
    for z in labels:
        word=0
        for f in range(masks):
            b=(z&f).bit_count()%2
            rows[f]+=b;word|=b<<f
        assert word.bit_count()==4*M
        columns[z]=word
    for x,y in combinations(labels,2):
        assert (columns[x]&columns[y]).bit_count()==2*M
    for x,y,z in core+block:
        assert not x^y^z and not columns[x]&columns[y]&columns[z]
    assert sum(rows)*2==masks*N and sum((2*x-N)**2 for x in rows)==masks*N
    print('binary labels',N,'edges',len(core+block),'masks',masks,'pairs',N*(N-1)//2)
def subsets(M):
    E=[(1<<x)|(1<<y)|(1<<(x^y)) for x,y in combinations(range(1,2*M),2) if y<x^y]
    for j in range(1<<(2*M-1)):
        k=j.bit_count()
        g=sum((f&(j<<1))==f for f in E)
        assert 3*g>=k*(k-M)
    print('block',M,'subsets',1<<(2*M-1))
if __name__=='__main__':
    for h in range(1,5):test(h)
    for M in (2,4,8):subsets(M)


def sparse():
    tests=0;groups=0
    for M in (16,24,32,40,48,64):
        for K in range(4,M//4+1):
            pairs=set()
            for shift in range(1,M):
                for h in range(M//K):
                    G=[(x,(x+shift)%M) for x in range(h*K,(h+1)*K)]
                    assert all(i!=j for i,j in G)
                    assert len({i for i,j in G})==len({j for i,j in G})==K
                    assert pairs.isdisjoint(G)
                    pairs.update(G);groups+=1
            for s in range(K//4+1):
                for z in range(3*M+1):
                    for w in range(-M,M):
                        t=w+s-z
                        four=4*max(M-z,0)+4*s*max(0,K-z)+M*max(0,w)
                        assert four>=4*M-8*max(0,-t)+2*K*max(t,0)
                        tests+=1
    print('sparse slopes',tests,'groups',groups)
if __name__=='__main__':sparse()

