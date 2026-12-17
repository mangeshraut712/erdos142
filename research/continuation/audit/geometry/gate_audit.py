"""Independent audit of the terminal cut.

Parse both TeX tables and the Lean source, compare the actual rows after
normalization to direct real-unit formulas. Recheck the Lean witnesses by
exact integer arithmetic. Compute the clipping charge using triangular
cross sections and Bernstein moments, independently of the quadratures.
No upstream code is imported. Python 3.11+ with SymPy.
"""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import product
from pathlib import Path
from math import lcm, gcd, comb, prod
import ast
import json
import re
import sympy as sp

BASE = Path(__file__).resolve().parents[2]
CERT = BASE / 'certificates'
HIST = BASE.parents[1] / 'output/erdos142_dec13'
assert __debug__


def read_table(text):
    blocks = [[], []]
    for line in text.splitlines():
        line = line.strip().rstrip('\\')
        cols = [a.strip() for a in line.split('&')]
        if len(cols) != 8 or any(a and not re.fullmatch(r'-?\d+', a) for a in cols):
            continue
        for j in range(2):
            row = cols[4*j:4*j+4]
            if any(row):
                blocks[j].append(list(map(int, row)))
    groups = {}
    for p, a, b, c in blocks[0]+blocks[1]:
        groups.setdefault(p, []).append([a,b,c])
    assert list(groups) == sorted(groups)
    return [[k,v] for k,v in groups.items()]


oe = (HIST / 'envelopes.tex').read_text().split(r'\paragraph{Convex envelopes.}')[1].split('We will use three properties.')[0]
OLD = read_table(oe)
NEW = read_table((BASE / 'GATE_TABLE.tex').read_text())
assert NEW == json.loads((CERT / 'gates.json').read_text())
assert OLD == json.loads((HIST / 'envelope/planes.json').read_text())
assert sum(len(g) for k,g in OLD)==31 and sum(len(g) for k,g in NEW)==49

r,a,b,v,S,T = axes = sp.symbols('r a b v S T')
q = sp.Rational
nu = q(1,10**6)
half = q(1,2)

def U(x): return q('.676') + q('1.169')*x

def V(x): return q('.564') + q('1.414')*x

def line(row, x=r, y=a):
    l,h,k = row
    return (l + h*x + k*y) * nu

def shape():
    txt = (Path(__file__).parent / 'shaped_window.tex').read_text()
    rs, gs = [], []
    for z in txt.splitlines():
        if z.startswith('1000r&'):
            rs.extend(int(a) for a in re.findall(r'&([0-9]+)',z))
        if z.startswith('1000g&'):
            gs.extend(int(a) for a in re.findall(r'&([0-9]+)',z))
    assert len(rs)==len(gs)==12 and gs[-1]==0
    return [(q(x,1000),q(y,1000)) for x,y in zip(rs+[1000],gs+[0])]

def statements():
    P = [r,half-r,a,half-a,a-U(r)+1]
    left = [r,half-r,a-half,1-a]
    inactive = [r,half-r,a-q('.44'),half-a,a-q('.176')-q('1.169')*r]
    right = []
    knots = shape()
    for (lo,g),(hi,h) in zip(knots,knots[1:]):
        edge = U(r)-1 + ((r-lo)*h+(hi-r)*g)/(hi-lo)
        right.append([r-lo,hi-r,a-edge,1-a,S,S-(V(a)-1)]
                     +[S-line(l) for _,fs in OLD for l in fs])
    # D(v)+J(b,v) = max(D(v), .055+.35D(v)-.28(v-U(b))).
    gate = [T-w for d in (0,V(v)-1) for w in (d, q('.055')+q('.35')*d-q('.28')*(v-U(b)))]
    mixed = [r,half-r,a,a+1-U(r),q('.68')-a-q('.3')*r,b+r,v-U(b),1-a-v]
    for k,(p,rows) in enumerate(NEW):
        epi = [S,S-(V(a)-1)]+[S-line(l) for l in rows]
        for l in rows:
            yield 'ceiling', P, V(a)-p*nu-line(l)
            yield 'height', P, q('.563999')-line(l)
            yield 'left', left, V(a)-1-line(l)
            yield 'inactive', inactive, V(a)-1-line(l)
            for domain in right:
                yield 'right', domain, S-line(l)
            yield 'transfer', mixed+gate+epi, S+T-2*line(l,(r+b)/2,(a+v)/2)-2*nu
        for j in (k-1,k+1):
            if 0<=j<len(NEW):
                nxt, vals = NEW[j]
                for f in vals:
                    yield 'slope', P+epi, S+2*abs(p-nxt)*nu-line(f)-nu

def norm(row):
    div = gcd(*row)
    assert div>0
    return tuple(z//div for z in row)

@cache
def coeff(f):
    p = sp.Poly(f, *axes)
    assert p.total_degree()<=1
    v0 = [p.coeff_monomial(x) for x in (sp.S.One, *axes)]
    den = lcm(*(int(x.q) for x in v0))
    return norm(tuple(int(z*den) for z in v0))

def theorem_key(tag,premises,target):
    return tag, tuple(sorted(premises)), target

def translation():
    src = (BASE / 'lean/GateClosed.lean').read_text()
    domains, batches = {}, {}
    terms = 0
    def vec(row):
        z = tuple(map(int,row.split(',')))
        assert len(z)==7
        return z
    for name,rows in re.findall(r'def (\w+) : List Row := \[([^\]]*)\]', src):
        domains[name] = [vec(item) for item in re.findall(r'⟨([^⟩]*)⟩',rows)]
    for name,rows in re.findall(r'def (\w+) : List Test := \[([^\]]*)\]', src):
        tag = name.split('Batch')[0]
        cert = re.search('def '+name+r'Proof : List Witness := (\[.*?\])\ntheorem', src, re.S)[1]
        tests = re.findall(r'\((\w+),⟨([^⟩]*)⟩\)',rows)
        proofs = ast.literal_eval(cert)
        assert len(tests)==len(proofs)>0
        g = []
        for (p,c),(den,ws) in zip(tests,proofs):
            dom, target = domains[p], vec(c)
            extra = dom+[(1,0,0,0,0,0,0)]
            assert den>0 and all(w>0 and 0<=i<len(extra) for i,w in ws)
            assert all(sum(w*extra[i][j] for i,w in ws)==den*z for j,z in enumerate(target))
            terms += len(ws)
            g.append(theorem_key(tag,[norm(row) for row in dom],norm(target)))
        batches[name] = g
    for c0,a0,b0 in re.findall(r'def (\w+) : List Test := (\w+) \+\+ (\w+)',src):
        assert c0 not in batches
        batches[c0] = batches[a0]+batches[b0]
    lean = Counter(batches['allChecks'])
    direct = Counter(theorem_key(name,[coeff(p) for p in dom],coeff(t)) for name,dom,t in statements())
    assert direct == lean, (list((direct-lean))[:1],list((lean-direct))[:1])
    assert sum(direct.values())==918 and terms==3362
    return dict(terms=terms, tests=Counter(x[0] for x in batches['allChecks']))

def moment(vals):
    # Mean over [0,1] of a product of affine functions given by endpoint pairs.
    n = len(vals)
    return sum(F(prod(z[j] for z,j in zip(vals,bits)), (n+1)*comb(n,sum(bits)))
               for bits in product((0,1),repeat=n))

def charge():
    a0, slope = F('.0915'),F('1.414')
    A,K,L=F('.055'),F('.28'),F('.65')
    beta=F('.436')/slope
    knots=[a0,a0+A/K,beta,beta+A/(slope*L)]
    assert knots==sorted(knots) and knots[-1]<F('.37')
    def D0(v): return max(0, slope*v-F('.436'))
    def P(v): return F('.29')-F('.07')*v+F('1.56')*D0(v)
    def full(v): return A-L*D0(v)
    def tail(v): return max(F(0),full(v)-K*(v-a0))
    for x in knots:
        assert x>=F('.09') and 0<=full(x)<=A and D0(x)+full(x)<F('.085')
    vals=[]
    for lo,hi in zip(knots,knots[1:]):
        def integrate(h):
            # In the triangle Kd+u<=h, the area is h²/(2K), mean u=h/3.
            hpair = (h(lo),h(hi))
            top = tuple(P(x)+F('1.56')*h(x)/3 for x in (lo,hi))
            return (hi-lo)*moment([hpair,hpair,top])/(2*K)
        vals.append(integrate(full)-integrate(tail))
    total = 10**9*sum(vals)/(32*F('1.169')*F('.560684'))
    assert 13578<total<13579
    out = dict(integrals=list(map(str,vals)), intervals=list(map(str,knots)),
               cost=str(total), ceiling=13579)
    assert out == json.loads((CERT / 'gate_volume.json').read_text())['algebra']['high_charge']
    return out

if __name__ == '__main__':
    print(json.dumps(dict(translation=translation(),cut=charge()), indent=2,sort_keys=True))
