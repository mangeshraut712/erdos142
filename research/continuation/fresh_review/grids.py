"""Rational membership oracle for geometry_rim.tex and exact tests on
translated modular grids and sections. No production membership code."""
from fractions import Fraction as F
from pathlib import Path
import json,itertools,collections,functools
assert __debug__
p=Path(__file__).resolve().parents[1]
planes=lambda f: [(F(t,10**6),[tuple(F(x,10**6) for x in row) for row in rows]) for t,rows in json.loads(f.read_text())]
gates=planes(p/'certificates/gates.json')
old=sum([a for _,a in planes(p.parents[1]/'output/erdos142_dec13/envelope/planes.json')],[])
assert len(old)==31 and sum(len(a) for _,a in gates)==49
K=[(F(x,1000),F(z,1000)) for x,z in zip([500,505,520,535,540,555,565,580,600,620,640,645],[159,151,130,111,105,88,77,61,41,22,4,0])]
e,nu,gamma,C=map(F,['1e-18','1e-6','1e-9','1.886'])
def U(r):return (676+1169*r)/1000
def V(a):return (564+1414*a)/1000
def W(v,w):return (510+1500*w-100*v)/1000
def D(a):return max(0,V(a)-1)
def B(r):return min((y-r+2*r*z)/(y+r) for y,z in K)
def interp(k,r):
 for (x,y),(u,v) in zip(k,k[1:]):
  if x<=r<=u:return ((u-r)*y+(r-x)*v)/(u-x)
 assert r>k[-1][0]
 return 0
def env(rows,r,a):return max(D(a),max(i+j*r+k*a for i,j,k in rows))
def signed(t):return t if t<3 else t-4
def move(t):return (t-C)*F(3,2)+F('.410')
def lifts(x,lo,hi):
 opts=[(x%2+i,(x-x%2-i)%4) for i in [-2,0,2] if lo<=x%2+i<hi]
 assert len(opts)<2
 return opts
events=collections.Counter()
@functools.lru_cache(100000)
def rec(kind,v,pt):
 j=len(pt)
 w=signed(pt[0]); assert -1<=v<=1
 if j==1:return 0<=w<2
 if w<0 and (j<4 or kind!='P' or w<=F('-.41')):return False
 def cut(r):
  if j==2:return F('.5')+r
  return V(r) if kind=='Z' else W(v,r)
 if w>=1:
  return w>=1+e and signed(pt[1])>=cut(w-2) and rec('P',w-2,pt[1:])
 c=cut(w);h=2-c
 if j<=3:c=min(c,2)
 off=j>=4 and kind!='Z' and h<F('.114')
 if j>=4 and kind!='Z' and h<=F('.114')+F('1e-22'):
  if min(h%gamma,(-h)%gamma)<=F('1e-22'):return False
 if off:
  # Offset lifts have independent lower endpoints. Near h=.114 the upper
  # lift starts *before* the lower lift. Compare each against its own cut.
  lo,hi=F('.772')+h+gamma,1-h
  opts=[(t,b) for t,b in lifts(pt[1],min(lo,hi),C) if t>=(hi if b else lo)]
 else:
  opts=lifts(pt[1],max(0,c-1) if j<10 or w<0 else c-1,c)
 if not opts:return False
 t,b=opts[0]
 if abs(t-1)<e or -e<t<0:return False
 if w<0 and t<F('.443'):
  if j<9:return False
  s,a,y=[x%2 for x in pt[2:5]]
  if not F('.070')<=s<min(1,F('.4955')+F('1.5')*t) or a>=W(t,s):return False
  if a<1 and y>=min(W(s,a),max(F('.444')+F('1.5')*a,(1423+4300*a)/3000)):return False
 if t<1:ok=rec('P' if t<0 else 'T',w,(t%4,)+pt[2:])
 elif kind=='P' and j>=4:
  pre=((pt[2]-move(t))%4,)+pt[3:]
  ok=bool(free(pre,None if b else t))
 else:ok=bool(free(pt[2:],None))
 if ok:
  if off:events['offset']+=1
  if w<0:events['negative restricted' if t<F('.443') else 'negative whole']+=1
  if kind=='P' and t>1 and j>=7:events['translated']+=1
 return ok

@functools.lru_cache(100000)
def free(pt,clip=None):
 if len(pt)<=4:return 'box' if all(0<=x<2 for x in pt) else ''
 w,t,s=pt[:3];r=w%2;a=t%2
 hit=[]
 if 1+e<=w<3 and U(w-2)<=t<3 and rec('Z',w-2,pt[1:]):
  if t>=1 or w<F('1.5') or lifts(s,V(t)-1,V(t))[0][0]>=D(t)+max(0,F('.055')-F('.65')*D(t)-F('.28')*(t-U(w-2))):
   hit.append('H')
 if r<1 and U(r)-1<=a<U(r) and abs(a-1)>=e:
  valid=bool(free(pt[2:])) if a>1 else rec('Z',r,(a,)+pt[2:])
  if valid and a<1:
   sig=lifts(s,V(a)-1,V(a))[0][0]
   valid=sig>=0 or max(F('-.218'),V(a)-1+2*nu)<=sig<-2*nu
  if valid:
   h0=1+a-U(r)
   if w<1:
    if r<F('.5') or (h0>=interp(K,r) and (a>1 or sig>=env(old,r,a))):hit.append('L')
   elif r<F('.5') and a<1:
    if t==a and h0<=B(r)-e:hit.append('Q')
    if a<F('.5') and sig<1:
     H=[(k,env(rows,r,a)) for k,rows in gates]
     if t==a and h0>=B(r) and H[0][1]>=sig+nu:hit.append('Q+')
     if t==a+2 and s==sig%4:
      lo=(V(a)-sig)/2+nu
      if lo<=F('.5') and max([interp(H,lo)]+[y for k,y in H if k>=lo])>=sig+nu:hit.append("Q'")
 assert len(hit)<=1,(pt,hit)
 if not hit:return ''
 label=hit[0]
 if clip is not None:
  delta=max(0,move(clip)-F('.14'))
  if label in ('Q+', "Q'") or (label=='L' and w>=1-delta) or (label=='H' and w>=3-delta):return ''
  if label in ('H','Q') and t<F('2.15')*clip-F('2.9185')+F('1.5')*(w-2):return ''
 return label

def inspect(m,S):
 # Duplicate doubles must get equal scores. On those equivalence classes
 # seek a rank such that at least one proper endpoint outranks its middle.
 cl={x:tuple(2*a%m for a in x) for x in S}
 rules={c:set() for c in cl.values()}
 proper=lost=0
 for x,z in itertools.combinations(S,2):
  mid=tuple((a+b)%m for a,b in zip(x,z))
  if mid in rules:
   rules[mid].add((cl[x],cl[z]));proper+=1;lost+=cl[x]==cl[z]
 levels={}; alive=set(rules)
 while alive:
  top={c for c in alive if not any(a in alive and b in alive for a,b in rules[c])}
  if not top:return None
  for c in top:levels[c]=len(alive)
  alive-=top
 for c,edges in rules.items():
  for a,b in edges:assert max(levels[a],levels[b])>levels[c]
 # score 3^rank gives strict gain for every proper endpoint pair
 return dict(points=len(S),classes=len(rules),proper_pairs=proper,collapsed_pairs=lost,layers=len(set(levels.values())))

def section(m,anchor,k):
 grids=[[ (t+F(4*i,m))%4 for i in range(m)] for t in anchor[:k]]
 S={}
 for x in itertools.product(range(m),repeat=k):
  pt=tuple(g[i] for g,i in zip(grids,x))+anchor[k:]
  tag=free(pt)
  if tag:S[x]=tag
 o=inspect(m,S)
 assert o is not None and S,(m,k,len(S),o)
 return dict(m=m,d=len(anchor),vary=k,parts=dict(collections.Counter(S.values())),**o)
def main():
 t=lambda *xs:tuple(F(x)%4 for x in xs)
 a=t('.2','.2','-.1','.2','.4','.7','1.3','.3','.4','.5','.6')
 seven=[free(tuple((a[i]+2*z)%4 for i,z in enumerate(bits))+a[3:]) for bits in itertools.product(range(2),repeat=3)]
 assert seven.count('L')==4 and seven.count('Q')==2 and seven.count("Q'")==1 and seven.count('')==1,seven
 # An all-four cycle has no rank. Removing just one point breaks the cycle.
 assert inspect(4,[(i,) for i in range(4)]) is None
 assert inspect(4,[(i,) for i in range(3)])['collapsed_pairs']==1
 # A score with gain on proper triples only does not suffice.
 bad=[(0,2,0),(1,1,2),(2,0,0)]
 assert all((x+z-2*y)%4==0 for x,y,z in zip(*bad))
 assert [row.count(2) for row in bad]==[1,1,1]
 f=[0,0,1]
 assert all(f[x]+f[z]>2*f[y] for x,y,z in itertools.product(range(3),repeat=3)
            if x!=z and (x+z-2*y)%4==0)
 assert 2*f[0]<2*f[2] and (0+0-2*2)%4==0
 b=t('0','0','0','0','0')
 c=t('.1','.33','.71','.1','1.2')
 # H chain gives P(7) the low coordinate .57, producing a translated floor.
 d=t('2.2','1.8','.57','1.2','2.4','2.4','2.4','2.4','1.5')
 shifted=list(d);shifted[4]=(shifted[4]+move(d[3]))%4
 assert free(tuple(shifted))=='H'
 offsets=t('2.2','1.8','.95','1.32','2.4','2.4','2.4','2.4','1.5')
 # avoid the discarded h lattice
 off=list(offsets);off[2]+=F(1,10**10);off[4]=(off[4]+move(off[3]))%4
 assert free(tuple(off))=='H'
 plus=t('.45','.42','.20','.3','.2')
 whole=t('.1','.01','-.012','.46','.7','.9','1.45','.3','.4','.5','.6')
 out=[section(4,x,5) for x in (b,c,a,tuple(shifted),tuple(off),plus,whole)]
 assert out[-2]['parts']['Q+']>0
 out+=[section(m,a,4 if m<=12 else 3) for m in (8,12,16,20,24,32)]
 out+=[section(m,a if m==3 else c,3) for m in (3,5,6,8,12,16)]
 assert all(events[key] for key in ['offset','negative restricted','negative whole','translated'])
 print(json.dumps(dict(seven=seven,events=events,sections=out),indent=2))
if __name__=='__main__':main()
