#!/usr/bin/env python3
"""Exact tests for local rank inequalities, matching cuts and the packing construction.
Tests use non-asymptotic parameters so that the residual case occurs at small n.
No floating arithmetic or external packages.  Bit i corresponds to site i+1.
"""
from fractions import Fraction as Q
from itertools import combinations
from functools import lru_cache
import json, math, collections

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

def sites(v):
    while v:
        i=v&-v
        yield i
        v^=i

def subsets(v, size):
    for j in range(1,min(v.bit_count(),size)+1):
        for c in combinations(sites(v),j):
            yield sum(c)

def aps(n,k):
    res=tuple(sorted(sum(1<<(x+i*h) for i in range(k))
        for x in range(n) for h in range(1,(n-1-x)//(k-1)+1)))
    other=[]
    for c in combinations(range(n),k):
        if len({b-a for a,b in zip(c,c[1:])})==1:
            other.append(sum(1<<x for x in c))
    assert res==tuple(sorted(other))
    return res

class Instance:
    def __init__(self,n,k,edges):
        self.n=n
        self.k=k
        self.full=(1<<n)-1
        self.edges=tuple(sorted(edges))
        assert all(e.bit_count()==k and e<=self.full for e in self.edges)
        self.best=[0]*(1<<n)
        for v in range(1,1<<n):
            # A first failed constraint must lose one of its sites.
            witness=next((e for e in self.edges if e&v==e),0)
            self.best[v]=v if not witness else max((self.best[v^x] for x in sites(witness)),key=int.bit_count)
            assert self.best[v]&v==self.best[v]
        # Independent transform: exhaustive feasibility followed by subset maxima.
        rank=[0 if any(e&v==e for e in self.edges) else v.bit_count() for v in range(1<<n)]
        for x in sites(self.full):
            for v in range(1<<n):
                if v&x:
                    rank[v]=max(rank[v],rank[v^x])
        assert all(rank[v]==self.best[v].bit_count() for v in range(1<<n))
        self.rank=rank

    def cut(self,v,s):
        assert s and s&v==s
        chosen=[]
        endpoints=0
        for e in self.edges:
            if e&v==e and e&s and e&(v^s) and not e&endpoints:
                chosen.append(e)
                endpoints|=e
        assert endpoints.bit_count()==len(chosen)*self.k
        assert not any(e&v==e and e&s and e&(v^s) and not e&endpoints for e in self.edges)
        out=(self.best[s]|self.best[v^s])&~endpoints
        assert self.rank[out]==out.bit_count()
        assert self.rank[s]+self.rank[v^s]-endpoints.bit_count()<=out.bit_count()<=self.rank[v]
        return len(chosen),endpoints

    def lp(self,v,d):
        """Rational primal simplex, returning independently checked primal and dual.
        Dictionary rows contain the coefficients of the nonbasic variables only.
        A slack leaves or enters just like an original variable."""
        if not v:
            return Q(0)
        xs=list(sites(v))
        sets=list(subsets(v,d))
        m=len(xs)
        col=list(range(m))
        row=list(range(m,m+len(sets)))
        tab=[[Q(int(bool(x&s))) for x in xs]+[Q(self.rank[s])] for s in sets]
        tab.append([Q(-1)]*m+[Q(0)])
        steps=0
        while any(a<0 for a in tab[-1][:-1]):
            j=min((j for j,a in enumerate(tab[-1][:-1]) if a<0),key=lambda j:col[j])
            i=min((i for i,r in enumerate(tab[:-1]) if r[j]>0),key=lambda i:(tab[i][-1]/tab[i][j],row[i]))
            a=tab[i][j]
            tab[i]=[u/a for u in tab[i]]
            tab[i][j]=1/a
            for t,r in enumerate(tab):
                if t!=i and r[j]:
                    b=r[j]
                    tab[t]=[u-b*z for u,z in zip(r,tab[i])]
                    tab[t][j]=-b/a
            row[i],col[j]=col[j],row[i]
            steps+=1
            if steps>5000: raise RuntimeError("cycle")
        xval={i:r[-1] for i,r in zip(row,tab)}
        primal=[xval.get(i,Q(0)) for i in range(m)]
        yval={i:b for i,b in zip(col,tab[-1])}
        dual=[yval.get(i+m,Q(0)) for i in range(len(sets))]
        assert min(primal+dual)>=0
        assert all(sum(p for p,x in zip(primal,xs) if x&s)<=self.rank[s] for s in sets)
        assert all(sum(p for p,s in zip(dual,sets) if x&s)>=1 for x in xs)
        opt=tab[-1][-1]
        assert sum(primal)==opt==sum(p*self.rank[s] for p,s in zip(dual,sets))
        assert self.rank[v]<=opt<=len(xs)
        return opt

    def mw(self,v,d,delta):
        """Multiplicative weights with a shared integer denominator in each round."""
        if v==0:return Q(0)
        m=v.bit_count()
        T=math.ceil(2*m*m/(delta*delta))
        vertices=list(sites(v))
        sets=[(tuple(i for i,x in enumerate(vertices) if x&s),self.rank[s]) for s in subsets(v,d)]
        weights=[1]*m
        cover=[Q(0)]*m
        for _ in range(T):
            num,den=-1,1
            for a,b in sets:
                total=sum(weights[i] for i in a)
                if total*den>num*b:
                    num,den=total,b
                    chosen=a
            h=delta.denominator*den
            weights=[w*(h-delta.numerator if i in chosen else h) for i,w in enumerate(weights)]
            if _%20==0:
                t=math.gcd(*weights)
                weights=[w//t for w in weights]
            for i in chosen:cover[i]+=Q(1,den)
        assert min(cover)>0
        return T/min(cover)

    def peel(self,v,d,delta):
        w,chosen,removed=v,0,0
        while w:
            for s in subsets(w,d):
                a,c=self.cut(w,s)
                if a<=delta*s.bit_count():
                    chosen|=self.best[s&~c]
                    removed|=c
                    w&=~(s|c)
                    break
            else:break
        assert self.rank[chosen]==chosen.bit_count()
        assert not chosen&w
        assert removed.bit_count()<=delta*self.k*v.bit_count()
        for s in subsets(w,d):
            assert self.cut(w,s)[0]>delta*s.bit_count()
        return chosen,removed,w

def run():
    counts=collections.Counter()
    best={}
    rational_rounds=[]
    for n,k in [(8,3),(7,4),(7,5)]:
        data=Instance(n,k,aps(n,k))
        for d in [k-1,k,k+1]:
            lp=[data.lp(v,d) for v in range(1<<n)]
            gap=[p-r for p,r in zip(lp,data.rank)]
            counts['local_rank_dual_pairs']+=len(lp)-1
            delta=Q(1,5)
            h=1
            while (1+delta)**h<=d:h+=1
            def score(w):
                return gap[w]-delta*w.bit_count()
            maximizer=[0]*(1<<n)
            for v in range(1,1<<n):
                assert gap[v]>=0
                if v.bit_count()<=d:assert gap[v]==0
                for s in subsets(v,n):
                    a,c=data.cut(v,s)
                    assert gap[v]<=gap[v^s]+gap[s]+k*a
                    counts['cut_inequalities']+=1
                w=max([v]+[maximizer[v^x] for x in sites(v)],key=lambda z:(score(z),-z.bit_count()))
                maximizer[v]=w
                if score(w)>0:
                    for s in subsets(w,d):
                        assert k*data.cut(w,s)[0]>delta*s.bit_count()
                    counts["gap_maximizers"]+=1
                chosen,removed,w=data.peel(v,d,delta)
                assert lp[v]<=chosen.bit_count()+removed.bit_count()+w.bit_count()
                counts["peelings"]+=1
                if w:
                    counts["nonempty_remainders"]+=1
                    for x in sites(w):
                        a=x
                        for _ in range(h):
                            old=a
                            for e in data.edges:
                                if e&w==e and e&old:a|=e
                            if old.bit_count()<=d:
                                assert Q(a.bit_count())>(1+delta)*old.bit_count()
                            if a.bit_count()>d:break
                        assert a.bit_count()>d
                        counts["neighbourhood_checks"]+=1
            top=max(range(1<<n),key=lambda w:gap[w])
            best[f"n{n}k{k}d{d}"]=dict(gap=str(gap[top]),sites=[x.bit_length() for x in sites(top)],rank=data.rank[top],lp=str(lp[top]))
            for w in sorted({data.full,top,data.full^1}):
                a=data.mw(w,d,delta)
                assert lp[w]<=a<=lp[w]/(1-delta)**2
                counts['rational_covers']+=1
                rational_rounds.append([n,k,d,w,str(a),str(lp[w])])
    # All simple 3-graphs on five vertices. Check crossing matchings and rank bounds independently of AP structure.
    es=list(sum(1<<j for j in s) for s in combinations(range(5),3))
    for mask in range(1<<len(es)):
        ex=Instance(5,3,[e for i,e in enumerate(es) if mask>>i&1])
        p=ex.lp(ex.full,3)
        counts['five_site_hypergraphs']+=1
        if p>ex.rank[ex.full]:counts['five_site_gaps']+=1
        for s in subsets(ex.full,2):
            ex.cut(ex.full,s)
            counts['abstract_cuts']+=1
    print(json.dumps(dict(checks=counts,largest_gaps=best,weights=rational_rounds),sort_keys=True,indent=2))

if __name__=="__main__":run()
