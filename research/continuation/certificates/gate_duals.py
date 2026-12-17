"""Rational certificates for replacing the low envelope after clipping the high input.
Normal usage has no nonstandard dependencies. --find writes proposed nonnegative
rational multipliers via a separate feasibility query, --challenge checks the
original inequalities via Z3. In all modes exact linear combination checks run.
"""
import json
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
import sys

HERE=Path(__file__).resolve().parent
root=HERE.parents[2]
e=root/'output/erdos142_dec13/envelope'
GATES=json.loads((HERE/'gates.json').read_bytes())
OLD=json.loads((e/'planes.json').read_bytes())
DATA=HERE/'gate_duals.json'
FIND='--find' in sys.argv
CHALLENGE='--challenge' in sys.argv
if FIND or CHALLENGE:import z3
assert __debug__
U=10**6
knots=[(500,159),(505,151),(520,130),(535,111),(540,105),(555,88),
       (565,77),(580,61),(600,41),(620,22),(640,4),(645,0),(1000,0)]
# For a vector c use the convention c_0 + c_1 r + c_2 t + c_3 b + c_4 v
# + c_5 s + c_6 u >= 0. In the transfer s,u are lower-bound auxiliaries.
class Row(tuple):
    def __add__(x,y):
        if isinstance(y,int):y=y*one
        return Row(a+b for a,b in zip(x,y))
    __radd__=__add__
    def __neg__(x):return Row(-a for a in x)
    def __sub__(x,y):return x+(-y)
    def __rsub__(x,y):return (-x)+y
    def __mul__(x,y):
        assert type(y) is int
        return Row(a*y for a in x)
    __rmul__=__mul__

one,r,t,b,v,s,u=[Row(int(i==j) for j in range(7)) for i in range(7)]
def plane(row):
    A,B,C=row
    return A+B*r+C*t
zero=0*one
D=-436000+1414000*t
P=[r,1-2*r,t,1-2*t,324+1000*t-1169*r]
right=[U*s,U*s-D]+[U*s-plane(x) for g,fs in OLD for x in fs]
def claims():
    assert len(set(x for k,block in OLD for x in map(tuple,block)))<=31
    # Conditions for z in the high part. The two new affine forms
    # give 0.055 + 0.35 D(v) - 0.28 (v-U(b)).
    V=-436000+1414000*v
    H=55000+280*(676+1169*b-1000*v)
    lifted=[u,U*u-V,U*u-H,100*(U*u-H)-35*V]
    region=[r,1-2*r,t,324+1000*t-1169*r,680-1000*t-300*r,
            b+r,1000*v-676-1169*b,1-v-t]
    assert [p for p,rows in GATES]==[p for p,rows in OLD]
    for idx,(p,rows) in enumerate(GATES):
        assert rows and all(B>=0 for A,B,C in rows)
        epi=[U*s,U*s-D]+[U*s-plane(z) for z in rows]
        for j,z in enumerate(rows):
            L=plane(z)
            yield 'ceiling',P,564000+1414000*t-p-L
            yield 'height',P,563999-L
            yield 'left',[r,1-2*r,2*t-1,1-t],D-L
            yield 'inactive',[r,1-2*r,100*t-44,1-2*t,1000*t-176-1169*r],D-L
            for (a,g),(c,w) in zip(knots,knots[1:]):
                start=(c-a)*(1000*t-1169*r+324)-(c-1000*r)*g-(1000*r-a)*w
                yield 'right',[1000*r-a,c-1000*r,start,1-t]+right,U*s-L
            A,B,C=z
            yield 'transfer',region+epi+lifted,U*(s+u)-2*A-B*(r+b)-C*(t+v)-2
        # Uniform slope sufficient for rounding. Only downward slopes enter
        # the discrete height elimination which tests these again per box.
        for q,fs in GATES[max(idx-1,0):idx+2]:
            if q==p:continue
            for z in fs:
                yield 'slope',P+epi,U*s+2*abs(q-p)-plane(z)-1

def as_z3(f,x):return f[0]+sum(a*z for a,z in zip(f[1:],x) if a)
def challenge(A,c):
    x=z3.Reals('r t b v s u')
    solver=z3.SolverFor('QF_LRA')
    solver.add(*(as_z3(row,x)>=0 for row in A))
    solver.add(as_z3(c,x)<0)
    if solver.check()!=z3.unsat:raise ValueError(solver.model())

def find(A,c):
    # Multiply constraints by integer unknowns over Q. Add a slack
    # column for the constant. All rows are represented in exact units.
    cols=A+[one]
    x=[z3.Real('lam'+str(i)) for i in range(len(cols))]
    solver=z3.SolverFor('QF_LRA')
    solver.add(*(z>=0 for z in x))
    for j,coord in enumerate(zip(*cols)):
        if c[j] or any(coord):
            solver.add(sum(a*z for a,z in zip(coord,x) if a)==c[j])
    if solver.check()!=z3.sat:
        challenge(A,c)
        raise ValueError('dual failed')
    model=solver.model()
    return [[i,y.numerator_as_long(),y.denominator_as_long()] for i,z in enumerate(x)
            for y in [model.eval(z)] if y.numerator_as_long()!=0]

def run():
    stored=[] if FIND else json.loads(DATA.read_bytes())
    cnt=Counter()
    terms=big=0
    for j,(tag,A,c) in enumerate(claims()):
        assert all(len(y)==7 and all(type(x) is int for x in y) for y in [*A,c])
        if CHALLENGE:challenge(A,c)
        if FIND:
            try:stored.append(find(A,c))
            except Exception:
                print(tag,j,c,file=sys.stderr)
                raise
        y=[F(0)]*7
        for i,a,d in stored[j]:
            assert 0<=i<=len(A) and a>0 and d>0
            for t0,x in enumerate((A+[one])[i]):y[t0]+=F(a*x,d)
            terms+=1
            big=max(big,a.bit_length(),d.bit_length())
        assert tuple(y)==tuple(c),(j,tag,c,y)
        cnt[tag]+=1
    assert len(stored)==sum(cnt.values())
    if FIND:DATA.write_text('[\n'+',\n'.join(json.dumps(y,separators=(',',':')) for y in stored)+'\n]\n')
    print(json.dumps(dict(tests=cnt,rows=sum(len(x) for p,x in GATES),multipliers=terms,max_bits=big,
                          total=len(stored)),indent=2,sort_keys=True))
if __name__=='__main__':run()
