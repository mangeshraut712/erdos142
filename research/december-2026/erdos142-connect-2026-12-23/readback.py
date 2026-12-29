"""Read concrete AnTT statements back. Cross-check their inputs against step loops
and the separately integrated carry law in patterns.py, including deleted sites."""
import re,sys,subprocess
from pathlib import Path
from collections import Counter
from higher import terms
from itertools import combinations
from hashlib import sha256
from fractions import Fraction
from catalog import bits

def generated(name):
    s=subprocess.check_output([sys.executable,name+'.py'])
    assert sha256(s).hexdigest() in Path(name.removesuffix('gen')+'.log').read_text()
    return s.decode()
def head(s,name):
    return s.split('pub '+name+' : ',1)[1].split('\n'+name+' ',1)[0].splitlines()
def edges(s,name,sites,k):
    H=head(s,name)
    us=['u'+str(i) for i in sites]
    ls=['l'+str(i) for i in range(len(H)-3)]
    assert H[0]=='('+' '.join(us+ls)+' : ℕ) →'
    assert H[1].split()==[x for u in us for x in (u,'≤','1','→')]
    seq=[]
    for row,l in zip(H[2:-1],ls):
        x,r=row.strip().split(' ≤ ')
        assert r==str(k-1)+' + '+l+' →'
        site=[int(z) for z in re.findall(r'u([0-9]+)',x)]
        assert len(site)==len(set(site))==k and all(v in sites for v in site)
        assert x.strip('()')==' + '.join(f'u{i}' for i in site)
        seq.append(tuple(site))
    return seq,H[-1].strip()
def form(letter,sites):
    return '('+' + '.join(letter+str(i) for i in sites)+')'
def ordinary(s,n,k,name):
    E,ineq=edges(s,name,range(n),k)
    want=[tuple(range(a,a+d*k,d)) for d in range(1,n) for a in range(n-d*(k-1))]
    assert Counter(E)==Counter(want)
    return E,ineq

def witness(s,name,V,E,weights,mult,score):
    H=head(s,name)
    assert len(H)==2+len(E)
    lhs,rhs=H[-1].strip().split(' ≤ ')
    prefix=str(mult)+' * ('
    assert rhs.startswith(prefix) and rhs.endswith(')')
    mask=[int(t) for t in rhs[len(prefix):-1].split(' + ')]
    assert set(mask)<={0,1} and len(mask)==len(V)
    values=dict(zip(V,mask))
    assert lhs==weights+' + '+str(score)
    for j,key in enumerate(E):
        assert H[j+1].split()==[v for site in key for v in (f'l{j}','≤',str(values[site]),'→')]
    return {x for x in V if values[x]}
def certify():
    counts=Counter()
    main=Path('src/Rows.antt').read_text()
    wide=generated('widegen')
    data=generated('unique')
    for source,n,k,pattern in [(main,8,3,'eight'),(main,17,3,'score[0-9]+'),(main,17,4,'fourAt[0-9]+'),(wide,23,3,'b23t[0-9]+|full23'),(wide,24,3,'b24t[0-9]+|full24')]:
        names=re.findall(r'^pub ('+pattern+r') :',source,re.M)
        assert len(names)=={(8,3):1,(17,3):7,(17,4):6,(23,3):9,(24,3):8}[n,k]
        for name in names:
            E,ineq=ordinary(source,n,k,name)
            J=form('u',range(n));G=form('l',range(len(E)))
            if name.startswith('full'):
                assert ineq==f'{n-19} * ({J} - {n-14}) * ({J} - {n-14}) ≤ 9 * {G}'
            else:
                assert re.fullmatch(r'[0-9]+ \* '+re.escape(J)+r' ≤ [0-9]+ \+ 1 \* '+re.escape(G),ineq)
            counts['old']+=len(E)
            counts['intervals']+=1
    E,ineq=ordinary(data,17,4,'unique')
    V=list(bits(121527))
    assert ineq=='36 * '+form('u',range(17))+' + 12 + '+form('u',sorted(set(range(17))-set(V)))+' ≤ 414 + 18 * '+form('l',range(40))+' + '+form('u',V)
    assert witness(data,'optimal',range(17),E,' + '.join(f'1 * l{i}' for i in range(40)),2,23)==set(V)
    counts['old']+=len(E)
    ordinary_inside=[x for x in E if set(x)<=set(V)]
    assert ordinary_inside==[(5,7,9,11)]
    p=[0]*17
    for i,j in combinations(ordinary_inside[0],2):
        p[i]|=1<<j;p[j]|=1<<i
    for t,target in enumerate([24,28,24,28,34,32,22,28,32,16,16,22,32,16,8,30],1):
        seq,ineq=edges(data,'minimum'+str(t),V,4)
        lhs,rhs=ineq.split(' ≤ 184 + ')
        assert lhs=='16 * '+form('u',V)+' + '+str(target)
        w=[int(i) for i in re.findall(r'([0-9]+) \* l',rhs)]
        assert len(w)==len(seq) and rhs==' + '.join(f'{a} * l{i}' for i,a in enumerate(w))
        actual={sum(1<<x for x in entry):Fraction(a,8) for entry,a in zip(seq,w)}
        expected=terms(4,17,t,121527,p,17)
        expected[sum(1<<x for x in ordinary_inside[0])]=1
        assert len(actual)==len(seq) and actual==expected
        sites=witness(data,'witness'+str(t),V,seq,rhs,16,184-target)
        assert sum(a for entry,a in zip(seq,w) if sites.issuperset(entry))==16*len(sites)-(184-target)
        counts['weighted']+=len(seq)
        counts['heights']+=1
    print(counts)
    for wrong in [data.replace('≤ 3 + l0','≤ 4 + l0',1),data.replace('(u0 + u1 + u2 + u3)','(u0 + u1 + u2 + u4)',1)]:
        try:ordinary(wrong,17,4,'unique')
        except AssertionError:continue
        raise ValueError('A defective input was accepted')
    print('Rejected an altered edge bound and an altered progression.')
if __name__=='__main__':certify()
