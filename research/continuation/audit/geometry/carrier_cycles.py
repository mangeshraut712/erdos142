from carrier_graph import *
from periodic import residual

def periods(T,D):
    foll={u[:-1]:u[1:] for u in T}
    assert len(foll)==len(T) and set(foll)==set(foll.values())
    all_={}
    while foll:
        a=min(foll)
        v=a
        w=[]
        while True:
            w.append(v[0])
            v=foll.pop(v)
            if v==a:break
        if sum(w):raise ValueError(('drift',w))
        q=len(w)
        R=residual(w,D)
        all_[tuple(w)]=(q,max(R)-min(R),R)
    return all_
def showcycles(D,k,w):
    G=allwords(D,k,w)
    T,r=core(set(G))
    if T is None:print('noncyclic',D,k,w,len(G),r,flush=True);return
    st=periods(T,D)
    proj={}
    for p,o,a in st.values():proj[p]=min(proj.get(p,F(10)),o)
    print(D,k,w,'n',len(G),'core',len(T),'h',r,'periods',{k:str(v) for k,v in sorted(proj.items())},flush=True)
if __name__=='__main__':
 for D,k,w in [(2,23,F(3,5)),(4,17,F(1,4)),(8,17,F(1,32)),(8,17,F(1,50)),(8,16,F(337,20736)),(8,13,F(1,81)),(8,18,F(1,25)),(2,33,F(2,3)),(2,39,F(7,10))]:
    showcycles(D,k,w)
