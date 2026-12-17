"""Check the printed constants against data, then directly challenge the
envelope statements and re-evaluate the real-variable error ledger."""
from pathlib import Path
from fractions import Fraction as Q
import json, re, hashlib
import z3 as z
assert __debug__
p=Path(__file__).resolve().parents[1]
root=p.parents[1]
ce=root/'output/erdos142_dec13'
g=p/'audit/geometry'
doc=(g/'geometry_rim.tex').read_text()
def extract(s,src,n):
 rows=[]
 for line in s.splitlines():
  line=line.lstrip(' &')
  if not re.match(r'^\d+\s*&',line):continue
  t=list(map(int,re.findall(r'-?\d+',line)))
  assert len(t) in (4,8)
  rows.extend(tuple(t[i:i+4]) for i in range(0,len(t),4))
 assert len(rows)==n
 assert sorted(rows)==sorted((k,*row) for k,fs in json.loads(src.read_bytes()) for row in fs)
 return rows
old=extract((ce/'envelopes.tex').read_text().split('p&A&B&C&p&A&B&C')[1].split(r'\end{array}')[0],ce/'envelope/planes.json',31)
new=extract((p/'GATE_TABLE.tex').read_text(),p/'certificates/gates.json',49)
knots=sorted(set(u[0] for u in new))
assert knots==[0,209000,269000,304000,340000,380000,440000,500000]
def pairs(s):
 a=[list(map(int,v.split('&'))) for v in re.findall(r'1000[yz]&([0-9&]+)',s)]
 return list(zip(a[0]+a[2],a[1]+a[3]))
K=pairs(doc)+[(1000,0)]
r,a,b,v=z.Reals('r a b v')
def U(x):return 676000+1169000*x
def V(x):return 564000+1414000*x
def mx(*xs):
 out=xs[0]
 for y in xs[1:]:out=z.If(out>y,out,y)
 return out
def D(x):return z.If(V(x)>10**6,V(x)-10**6,0)
def forms(table,x,y,k=None):return [i+j*x+l*y for t,i,j,l in table if k==None or t==k]
def E(k):return mx(D(a),*forms(new,r,a,k))
left=[r>=0,r<=Q(1,2),a>=0,a<=Q(1,2),10**6*a>=U(r)-10**6]
s=z.SolverFor("QF_LRA"); tested=0
def exclude(domain,attack):
 global tested
 s.push();s.add(*domain)
 assert s.check()==z.sat
 s.add(attack)
 if s.check()!=z.unsat:raise AssertionError(s.model())
 s.pop();tested+=1
for k in knots:
 exclude(left,z.Or(E(k)>563999,E(k)>V(a)-k))
 if k:
  exclude(left,z.Abs(E(k)-E(prev))>=2*(k-prev))
 prev=k
 mirror=[r>=0,2*r<=1,a>=0,10**6*a>=U(r)-10**6,100*a+30*r<=68,b>=-r,10**6*v>=U(b),v+a<=1]
 J=mx(0,55000-Q(65,100)*D(v)-Q(28,100)*(10**6*v-U(b)))
 exclude(mirror,z.Or(*[2*L+2>E(k)+D(v)+J for L in forms(new,(r+b)/2,(a+v)/2,k)]))
exclude([r>=0,2*r<=1,2*a>=1,a<=1],z.Or(*[l>D(a) for l in forms(new,r,a)]))
for (x,y),(u,w) in zip(K,K[1:]):
 gl=1000*y+1000*(w-y)*(1000*r-x)/(u-x)
 exclude([1000*r>=x,1000*r<=u,10**6*a>=U(r)-10**6+gl,a<=1],z.Or(*[z.And(l>D(a),*[l>o for o in forms(old,r,a)]) for l in forms(new,r,a)]))
assert tested==36
print('direct rational envelope queries',tested)
S=10**9
N=562123001
mu=Q(N,S)
M=802533767*S//N
assert Q(802533767,S)>4*mu**2*Q('.230') and 4*mu**3>Q('.710')
assert Q(802533767,N)>Q('1.42') and M>1400000000
data=(p/'behrend_review/replay/profile.txt').read_bytes()
assert hashlib.sha256(data).hexdigest()=='c66100c93da1e10d3b763da3a3c18c734adb26a86d039604f8a61b811f6d3659'
Y=[list(map(int,line.split())) for line in data.splitlines()]
assert len(Y)==402 and all(len(row)==3002 for row in Y)
X=Y[:201]
for i,row in enumerate(Y):
 assert min(row)>0 and max(row)<=2000000000
 assert row[1000]<=row[1001] and row[1000]<=M<=row[0]+row[1000]
 assert max(abs(r-l) for j,(l,r) in enumerate(zip(row,row[1:])) if j!=1000)<=1700000
 if 0<i<201:assert max(abs(x-y) for x,y in zip(row,Y[i-1]))<=1300000
 if i>=201:assert row==Y[-1] and max(row)<1440000000
 else:assert min(row[:1001])>230000000
assert M<1440000000
assert min(x[0] for x in X[59:75])>=360000000
assert max(x[1000] for x in X[185:])<=1270000000
poly=[int(n) for n in re.findall(r'\d+',doc.split('thousandths at $i/20$')[1].split(r'\end{gathered}')[0])]
assert len(poly)==21
gaps=[10**15]*5
for i in range(-100,101):
 for j,y in enumerate(X[i+100][:1001]):
  if i>=0:
   k=min(19,j//50); h=j-50*k
   minor=20000*((50-h)*poly[k]+h*poly[k+1])+800*(100-i)*(1000-j)
   gaps[0]=min(gaps[0],y-minor)
  if i>=85 and j>=660:gaps[1]=min(gaps[1],y-1249000000-430000*(j-1000))
  if -12<=i<=0 and 443<=j<=610:gaps[2]=min(gaps[2],y-1017000000-900000*(j-500))
  if 40<=i<=60 and 120<=j<=450:
   x=10*i
   P=278692*10**6+1404124000*j-75628000*x+396183*j*j-50737*x*j+1743*x*x
   gaps[3]=min(gaps[3],116*P//100-1000*y)
  if 9<=i<=37 and j<=85:
   gaps[4]=min(gaps[4],124*(290000000-700000*i+1560000*j)//100-y)
assert min(gaps)>0 and gaps[3]>10**6
print('minorant and majorant margins, fourth in trillionths',gaps)
assert Q('1.16')*(Q('.396183')/10**6+Q('.001743')/10**4)/4<Q('1e-6')
assert Q('2.2975')*S/(8*10**6)+Q('.0094')*S/(8*10**4)==Q(6475,16)
assert Q('0.18')*S*Q('.0025')/4<460000//4
assert Q(224000001*2,10**22)<Q('1e-12')
assert 2*10**6*(Q('1e-9')+Q('1e-12'))<1
# Deliberately much larger per-stage allowance than in original.
assert 100*Q('2e-12')*2*S*32<13
assert 32**10*3*S<10**28
assert 802533767*2**64>10**28
print('M',M,'sufficient block dimension via Bernoulli',64*(N-1))
